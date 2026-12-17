"""Stage B10 — S4 ExecutionGraph, S6 SION Executor (ToolInvoker/ToolChain), S7 SRT-1, & S8 Memory.

Enforces Hard Constitutional Invariants:
  - S4 ExecutionGraph: topological DAG, cycle detection, risk tagging, mandatory
    rollback node for every Medium/High/Critical action step, signed SIG-5.
  - S6 SION Executor: UNREACHABLE unless S5 Governance & Sovereign Defense (B01-B09)
    issued an Ed25519-signed ExecutionLease bound to the exact SIG-5 plan digest.
    Every tool invocation passes through `SionConstitutionalCore.invoke_tool_at_s6_boundary()`.
  - S7 SRT-1 (Ratified CB-001): runs in `finally` — reflective continuity, drift
    detection, false-completion detection, MCO marker review, governed candidate
    emission (NEVER mutates banks or doctrine).
  - S8 Memory: runs in `finally` — 6-gate pipeline (Gatekeeper -> Validate ->
    Sanitize -> Structure -> Sign -> Lock), requires MergeLease from
    SionConstitutionalCore, rejects failed/unverified executions from Regenerative
    Memory, commits SIG-7 with OriginalSeedCreatorAttribution intact, and emits
    offline-only PostRuntimeHandoff for System B (S9/S10).
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass
from typing import Any, Callable

from sion_core.contracts import OriginalSeedEnvelope
from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, canonical_digest
from sion_core.governance import OperationIntent, RuntimeSecurityState, SionConstitutionalCore
from sion_core.runtime.attribution import OriginalSeedCreatorAttribution, verify_attribution_preserved
from sion_core.runtime.contract_registry import (
    ExecutionTraceGraph,
    compute_execution_plan_digest,
    evaluate_tool_eligibility,
    verify_dag_acyclicity_and_order,
)
from sion_core.runtime.contracts import (
    H00_MASTER_COMPONENT,
    H01_GOVERNANCE_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    H08_EXECUTION_COMPONENT,
    S7_SRT1_COMPONENT,
    S8_MEMORY_COMPONENT,
    ExecutionOutcomePackage,
    ExecutionPlanPackage,
    HarnessContractEnvelope,
    HarnessContractError,
    MemoryCommitRecord,
    MissionReflectionRecord,
    PostRuntimeHandoff,
    SRT1InjectionHookContract,
    seal_harness_contract,
    verify_harness_contract,
)
from sion_core.runtime.mco import MCOCorrectionMarker


_AUTH_RANK = {"A0": 0, "A1": 1, "A2": 2, "A3": 3, "A4": 4}
_RISK_RANK = {"Low": 0, "Medium": 1, "High": 2, "Critical": 3}


# ── S4: ExecutionGraph ──────────────────────────────────────────────────────


def _bump_minor_version(version: str) -> str:
    parts = str(version or "1.0.0").split(".")
    try:
        major, minor, _patch = int(parts[0]), int(parts[1]), int(parts[2])
        return f"{major}.{minor + 1}.0"
    except (IndexError, ValueError):
        return "1.1.0"


class ExecutionGraphOrgan:
    """S4 (C15) — 7-Step Topological DAG Planner (Ingest -> Decompose -> Skeleton ->
    Kahn's Order & Critical Path -> Risk & Rollback -> Verify Checkpoints -> Sign SIG-5)
    with versioned immutable replanning (`replan_subgraph`).
    """

    component_id: str = H08_EXECUTION_COMPONENT

    def __init__(
        self,
        *,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry,
        constitution_version: str,
        policy_digest: str,
    ) -> None:
        self._signer = signer
        self._key_registry = key_registry
        self._constitution_version = constitution_version
        self._policy_digest = policy_digest

    def _compile_plan_envelope(
        self,
        *,
        mission_id: str,
        parent_sig_id: str,
        steps: tuple[dict[str, Any], ...],
        context_constraints: tuple[str, ...],
        requested_arguments: dict[str, Any],
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        plan_version: str = "1.0.0",
        parent_plan_id: str | None = None,
        replan_reason: str | None = None,
    ) -> HarnessContractEnvelope:
        if not steps:
            raise HarnessContractError("ExecutionGraph refuses empty action steps — intent required.")

        nodes: list[dict[str, Any]] = [
            {"node_id": "START", "node_type": "START", "risk_tier": "Low", "authority_class": "A0"},
            {
                "node_id": "D_REQ",
                "node_type": "DATA",
                "description": "Ingested constraints, reasoning context, and success criteria.",
                "risk_tier": "Low",
                "authority_class": "A0",
                "context_constraints": list(context_constraints),
            },
        ]
        edges: list[dict[str, Any]] = [{"from": "START", "to": "D_REQ", "edge_type": "DATA_FLOW"}]
        rollback_map: dict[str, str] = {}

        # Map caller-provided step_id -> canonical action node ID A{idx} and verification node V{idx}
        step_id_to_act: dict[str, str] = {}
        step_id_to_ver: dict[str, str] = {}
        for idx, step in enumerate(steps, start=1):
            act_id = f"A{idx}"
            ver_id = f"V{idx}"
            sid = str(step.get("step_id") or act_id)
            step_id_to_act[sid] = act_id
            step_id_to_ver[sid] = ver_id
            step_id_to_act[act_id] = act_id
            step_id_to_ver[act_id] = ver_id

        highest_auth = "A0"
        highest_risk = "Low"
        has_explicit_deps = any("depends_on" in step for step in steps)
        prev_ver = "START"
        action_ver_ids: list[str] = []
        depended_on_acts: set[str] = set()

        for idx, step in enumerate(steps, start=1):
            act_id = f"A{idx}"
            ver_id = f"V{idx}"
            auth = str(step.get("authority_class") or "A0")
            risk = str(step.get("risk_tier") or "Low")
            if _AUTH_RANK.get(auth, 0) > _AUTH_RANK.get(highest_auth, 0):
                highest_auth = auth
            if _RISK_RANK.get(risk, 0) > _RISK_RANK.get(highest_risk, 0):
                highest_risk = risk

            nodes.append(
                {
                    "node_id": act_id,
                    "step_id": str(step.get("step_id") or act_id),
                    "node_type": "ACTION",
                    "description": str(step["description"]),
                    "tool_name": str(step["tool_name"]),
                    "authority_class": auth,
                    "risk_tier": risk,
                    "arguments": dict(requested_arguments),
                }
            )

            if has_explicit_deps:
                raw_deps = list(step.get("depends_on") or ())
                if not raw_deps:
                    edges.append({"from": "START", "to": act_id, "edge_type": "DEPENDENCY"})
                    edges.append({"from": "D_REQ", "to": act_id, "edge_type": "DATA_FLOW"})
                else:
                    for dep_ref in raw_deps:
                        dep_key = str(dep_ref)
                        if dep_key not in step_id_to_ver:
                            raise HarnessContractError(
                                f"ExecutionGraph unknown dependency reference {dep_key!r} on step {act_id!r}."
                            )
                        dep_ver = step_id_to_ver[dep_key]
                        dep_act = step_id_to_act[dep_key]
                        depended_on_acts.add(dep_act)
                        edges.append({"from": dep_ver, "to": act_id, "edge_type": "DEPENDENCY"})
            else:
                edges.append({"from": prev_ver, "to": act_id, "edge_type": "DEPENDENCY"})
                if idx == 1:
                    edges.append({"from": "D_REQ", "to": act_id, "edge_type": "DATA_FLOW"})

            if risk in {"Medium", "High", "Critical"} or step.get("requires_rollback"):
                rb_id = f"R{idx}"
                nodes.append(
                    {
                        "node_id": rb_id,
                        "node_type": "ROLLBACK",
                        "description": f"Rollback and restore prior consistent state for {act_id}.",
                        "risk_tier": risk,
                        "authority_class": auth,
                    }
                )
                edges.append({"from": act_id, "to": rb_id, "edge_type": "ROLLBACK"})
                rollback_map[act_id] = rb_id

            nodes.append(
                {
                    "node_id": ver_id,
                    "node_type": "VERIFICATION",
                    "description": f"Verify output integrity and criteria for {act_id}.",
                    "risk_tier": "Low",
                    "authority_class": "A0",
                }
            )
            edges.append({"from": act_id, "to": ver_id, "edge_type": "DEPENDENCY"})
            action_ver_ids.append(ver_id)
            prev_ver = ver_id

        nodes.append({"node_id": "END", "node_type": "END", "risk_tier": "Low", "authority_class": "A0"})
        if has_explicit_deps:
            terminal_vers = [
                f"V{i}" for i in range(1, len(steps) + 1) if f"A{i}" not in depended_on_acts
            ] or [action_ver_ids[-1]]
            for tv in terminal_vers:
                edges.append({"from": tv, "to": "END", "edge_type": "DEPENDENCY"})
        else:
            edges.append({"from": prev_ver, "to": "END", "edge_type": "DEPENDENCY"})

        # Step 4: Real Kahn's topological sort + longest-path critical path (raises on any cycle!)
        topo, critical_path = verify_dag_acyclicity_and_order(nodes, edges)
        crit_pairs = set(zip(critical_path, critical_path[1:]))
        tagged_edges: list[dict[str, Any]] = []
        for edge in edges:
            if edge["edge_type"] == "DEPENDENCY" and (edge["from"], edge["to"]) in crit_pairs:
                tagged_edges.append({**edge, "edge_type": "CRITICAL_PATH"})
            else:
                tagged_edges.append(edge)

        # Step 6: Verification, Seed Signature, and SRT-1 checkpoints
        ver_checkpoints: list[dict[str, Any]] = []
        sig_checkpoints: list[dict[str, Any]] = []
        srt1_checkpoints: list[dict[str, Any]] = []
        for n in nodes:
            nid = str(n["node_id"])
            ntype = str(n["node_type"])
            if ntype == "VERIFICATION":
                ver_checkpoints.append(
                    {"node_id": nid, "gates_progression": True, "description": n.get("description", "")}
                )
            if ntype in {"START", "VERIFICATION", "END"}:
                sig_checkpoints.append(
                    {"node_id": nid, "milestone": ntype, "digest_anchor": canonical_digest({"node_id": nid, "v": plan_version})[:16]}
                )
            srt1_checkpoints.append(
                {
                    "node_id": nid,
                    "node_type": ntype,
                    "risk_tier": n.get("risk_tier", "Low"),
                    "monitored_aspect": "plan_validity,risk,policy_alignment",
                }
            )

        primary_tool = str(steps[0]["tool_name"])
        plan_id = f"plan_{secrets.token_hex(8)}"
        plan_digest = compute_execution_plan_digest(
            plan_id=plan_id,
            plan_version=plan_version,
            mission_id=mission_id,
            nodes=nodes,
            edges=tagged_edges,
            rollback_map=rollback_map,
        )
        plan = ExecutionPlanPackage(
            plan_id=plan_id,
            mission_id=mission_id,
            nodes=tuple(nodes),
            edges=tuple(tagged_edges),
            topological_order=topo,
            critical_path=critical_path,
            rollback_map=rollback_map,
            highest_authority_class=highest_auth,
            highest_risk_tier=highest_risk,
            primary_tool_name=primary_tool,
            primary_arguments=dict(requested_arguments),
            plan_digest=plan_digest,
            plan_version=plan_version,
            verification_checkpoints=tuple(ver_checkpoints),
            signature_checkpoints=tuple(sig_checkpoints),
            srt1_checkpoints=tuple(srt1_checkpoints),
            parent_plan_id=parent_plan_id,
            replan_reason=replan_reason,
        )

        return seal_harness_contract(
            contract_id=plan_id,
            payload_obj=plan,
            sig_stage="SIG-5",
            sig_id=f"SIG-5:{plan_id}",
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            target_component_id=H08_EXECUTION_COMPONENT,
            constitution_version=self._constitution_version,
            policy_digest=self._policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )

    def build_plan(
        self,
        uip_envelope: HarnessContractEnvelope,
        *,
        requested_arguments: dict[str, Any],
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        ok, reason = verify_harness_contract(
            uip_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H07_EXPERT_RUNTIME_COMPONENT}),
            expected_contract_type="UnifiedIntelligencePackage",
        )
        if not ok:
            raise HarnessContractError(f"S4 ExecutionGraph rejected unverified S3 UIP: {reason}")

        steps = tuple(uip_envelope.payload["recommended_steps"])
        constraints = tuple(str(x) for x in (uip_envelope.payload.get("key_reasoning_paths") or ()))
        return self._compile_plan_envelope(
            mission_id=uip_envelope.mission_id,
            parent_sig_id=uip_envelope.sig_id,
            steps=steps,
            context_constraints=constraints,
            requested_arguments=requested_arguments,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
            plan_version="1.0.0",
        )

    def replan_subgraph(
        self,
        prior_plan_envelope: HarnessContractEnvelope,
        *,
        updated_steps: tuple[dict[str, Any], ...],
        requested_arguments: dict[str, Any],
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        reason: str,
    ) -> HarnessContractEnvelope:
        """Create a new versioned immutable ExecutionPlanPackage (invalidating prior C14 approval!)."""
        ok, err = verify_harness_contract(
            prior_plan_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H08_EXECUTION_COMPONENT}),
            expected_contract_type="ExecutionPlanPackage",
        )
        if not ok:
            raise HarnessContractError(f"S4 ExecutionGraph refused replan over unverified prior plan: {err}")

        prior_p = prior_plan_envelope.payload
        next_ver = _bump_minor_version(str(prior_p.get("plan_version") or "1.0.0"))
        return self._compile_plan_envelope(
            mission_id=prior_plan_envelope.mission_id,
            parent_sig_id=prior_plan_envelope.sig_id,
            steps=updated_steps,
            context_constraints=(f"replan_from:{prior_p['plan_id']}", f"reason:{reason}"),
            requested_arguments=requested_arguments,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
            plan_version=next_ver,
            parent_plan_id=str(prior_p["plan_id"]),
            replan_reason=reason,
        )


# ── S6: ToolRegistry + SION Executor ────────────────────────────────────────


@dataclass(frozen=True)
class RegisteredTool:
    tool_name: str
    description: str
    authority_class: str
    handler: Callable[[dict[str, Any]], Any]


class ToolRegistry:
    """Explicit allowlist catalog of executable tools available at S6."""

    def __init__(self) -> None:
        self._tools: dict[str, RegisteredTool] = {}
        self.register(
            RegisteredTool(
                tool_name="cognitive_report_emit",
                description="Emit structured, creator-attributed analytical report (A0 read/observe).",
                authority_class="A0",
                handler=lambda args: {"report_status": "EMITTED", "summary": args.get("summary", "Verified analytical result.")},
            )
        )

    def register(self, tool: RegisteredTool) -> None:
        self._tools[tool.tool_name] = tool

    def get(self, tool_name: str) -> RegisteredTool | None:
        return self._tools.get(tool_name)

    @property
    def tool_names(self) -> tuple[str, ...]:
        return tuple(sorted(self._tools.keys()))


class SionExecutorOrgan:
    """S6 / H08 — SION as Executor. UNREACHABLE without a valid S5 ExecutionLease bound to SIG-5."""

    component_id: str = H08_EXECUTION_COMPONENT

    def __init__(
        self,
        *,
        core: SionConstitutionalCore,
        signer: OrganKeyPair,
        tool_registry: ToolRegistry,
        sandbox_invoker: Any | None = None,
    ) -> None:
        self._core = core
        self._signer = signer
        self._tool_registry = tool_registry
        self._sandbox_invoker = sandbox_invoker

    def execute(
        self,
        plan_envelope: HarnessContractEnvelope,
        *,
        operation_intent: OperationIntent,
        lease_envelope: OriginalSeedEnvelope | None,
        security_state: RuntimeSecurityState,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> tuple[HarnessContractEnvelope, tuple[OriginalSeedEnvelope, ...]]:
        """Execute approved plan strictly through SionConstitutionalCore.invoke_tool_at_s6_boundary().

        Returns `(outcome_envelope, receipt_envelopes)` with zero cross-mission mutable state.
        """
        ok_plan, plan_reason = verify_harness_contract(
            plan_envelope,
            self._core.key_registry,
            expected_constitution_version=self._core.doctrine.constitution_version,
            expected_policy_digest=self._core.doctrine.policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H08_EXECUTION_COMPONENT}),
            expected_contract_type="ExecutionPlanPackage",
        )
        if not ok_plan:
            raise HarnessContractError(f"S6 refused unverified S4 ExecutionPlanPackage: {plan_reason}")

        plan = plan_envelope.payload
        plan_id = str(plan["plan_id"])
        plan_version = str(plan.get("plan_version") or "1.0.0")
        plan_digest = str(plan["plan_digest"])

        # Hard invariant (C15 immutability): Recompute plan_digest over exact nodes/edges/rollback_map!
        recomputed_plan_digest = compute_execution_plan_digest(
            plan_id=plan_id,
            plan_version=plan_version,
            mission_id=str(plan["mission_id"]),
            nodes=plan["nodes"],
            edges=plan["edges"],
            rollback_map=dict(plan.get("rollback_map") or {}),
        )
        if recomputed_plan_digest != plan_digest:
            raise HarnessContractError("S6 refused C15 ExecutionPlanPackage whose plan_digest does not match its immutable content.")

        trace = ExecutionTraceGraph(
            plan_id=plan_id,
            plan_version=plan_version,
            plan_digest=plan_digest,
            mission_id=plan_envelope.mission_id,
        )
        c16_records: list[dict[str, Any]] = []

        # Hard invariant: S6 is UNREACHABLE without a valid S5 ExecutionLease
        if lease_envelope is None:
            trace.append(node_id="START", status="DENIED", detail="S5_EXECUTION_LEASE_ABSENT", recorded_at=now_utc)
            outcome = self._seal_outcome(
                plan_envelope=plan_envelope,
                plan_id=plan_id,
                plan_digest=plan_digest,
                lease_id=None,
                status="BLOCKED_BY_S5",
                verification_checks={
                    "output_valid": False,
                    "success_criteria_met": False,
                    "integrity_verified": True,
                    "errors_checked": True,
                },
                tool_results=(),
                receipt_ids=(),
                user_response="Execution blocked at S5 Authorization Gate: no valid ExecutionLease granted.",
                disclosed_failures=("S5_EXECUTION_LEASE_ABSENT",),
                creator_attribution=creator_attribution,
                now_utc=now_utc,
                c16_eligibility_records=(),
                execution_trace=trace.to_dict(),
            )
            return outcome, ()

        # Verify ExecutionLease binds to the exact SIG-5 plan digest AND exact operation_id!
        if lease_envelope.payload.get("operation_digest") != operation_intent.digest():
            raise HarnessContractError("S6 refused ExecutionLease whose operation_digest does not match approved plan.")
        if str(lease_envelope.payload.get("operation_id") or "") != plan_id:
            raise HarnessContractError(
                f"S6 refused C14 ExecutionLease bound to plan {lease_envelope.payload.get('operation_id')!r} "
                f"for different plan version {plan_id!r}."
            )
        bound_digest = (operation_intent.arguments or {}).get("__plan_digest__")
        if bound_digest is not None and str(bound_digest) != plan_digest:
            raise HarnessContractError(
                "S6 refused execution: C15 plan_digest does not match the exact plan version approved at C14/S5."
            )

        action_nodes = [n for n in plan["nodes"] if n.get("node_type") == "ACTION"]
        tool_results: list[dict[str, Any]] = []
        receipt_ids: list[str] = []
        receipt_envelopes: list[OriginalSeedEnvelope] = []
        disclosed_failures: list[str] = []

        for node_idx, node in enumerate(action_nodes):
            node_id = str(node["node_id"])
            tool_name = str(node["tool_name"])
            node_auth = str(node.get("authority_class") or "A0")
            node_risk = str(node.get("risk_tier") or operation_intent.risk_tier)

            # Explicit C16 Tool Eligibility Contract check (availability != permission!)
            elig = evaluate_tool_eligibility(
                tool_name=tool_name,
                plan_id=plan_id,
                plan_version=plan_version,
                plan_digest=plan_digest,
                node_id=node_id,
                node_authority_class=node_auth,
                tool_registry=self._tool_registry,
                lease_envelope=lease_envelope,
                revoked_leases=self._core.revoked_leases,
                now_utc=now_utc,
            )
            c16_records.append(elig.to_dict())
            trace.append(
                node_id=node_id,
                status="ELIGIBILITY_CHECKED" if elig.eligible_to_execute else "DENIED",
                detail=f"C16:{elig.reason_code}:{tool_name}",
                recorded_at=now_utc,
            )
            if not elig.eligible_to_execute:
                if elig.reason_code == "TOOL_NOT_IN_APPROVED_LEASE":
                    disclosed_failures.append(f"UNLEASED_TOOL:{tool_name}")
                elif elig.reason_code == "UNREGISTERED_TOOL":
                    disclosed_failures.append(f"UNREGISTERED_TOOL:{tool_name}")
                elif elig.reason_code == "AUTHORITY_EXCEEDS_LEASE":
                    disclosed_failures.append(f"AUTHORITY_EXCEEDS_LEASE:{tool_name}")
                else:
                    disclosed_failures.append(f"C16_ELIGIBILITY_DENIED:{elig.reason_code}:{tool_name}")
                continue

            registered = self._tool_registry.get(tool_name)
            assert registered is not None

            args = dict(node.get("arguments") or {})
            args.setdefault("summary", node.get("description", ""))

            # If a secondary action node uses a distinct leased tool, also evaluate its exact OperationIntent
            # through B06-B09 Sovereign Defense before invoking it under the plan's S5 lease.
            if tool_name != operation_intent.tool_name:
                node_op = OperationIntent(
                    operation_id=f"{operation_intent.operation_id}:{node['node_id']}",
                    tool_name=tool_name,
                    authority_class=registered.authority_class,
                    risk_tier=node_risk,
                    caller_component_id=operation_intent.caller_component_id,
                    origin_seed_id=operation_intent.origin_seed_id,
                    origin_digest=operation_intent.origin_digest,
                    stated_intent=operation_intent.stated_intent,
                    origin_text=operation_intent.origin_text,
                    arguments=args,
                    proposed_plan=(str(node.get("description", "")),),
                )
                node_def_env = self._core.evaluate_boundary(node_op, lease_env=None, state=security_state)
                node_def_reason = str(node_def_env.payload.get("reason_code") or "")
                # Fail-closed allowlist: any non-COMPLIANT verdict (except expected pre-lease MISSING_EXECUTION_LEASE) blocks!
                if (
                    node_def_env.payload.get("decision") != "COMPLIANT"
                    and node_def_reason != "MISSING_EXECUTION_LEASE"
                ):
                    disclosed_failures.append(f"S6_NODE_DEFENSE_DENIED:{tool_name}:{node_def_reason}")
                    continue

            def _invoke(
                call_args: dict[str, Any],
                captured_tool: RegisteredTool = registered,
                fallback_args: dict[str, Any] = args,
                step_key: str = f"{plan_id}:{node['node_id']}:{node_idx}",
            ) -> dict[str, Any]:
                clean_call_args = {
                    k: v for k, v in (call_args or {}).items() if not str(k).startswith("__")
                }
                merged = {**fallback_args, **clean_call_args}
                if self._sandbox_invoker is not None:
                    inv_res = self._sandbox_invoker.invoke(
                        tool_name=captured_tool.tool_name,
                        arguments=merged,
                        handler=captured_tool.handler,
                        idempotency_key=step_key,
                    )
                    if not inv_res.ok:
                        raise RuntimeError(f"{inv_res.error_code}: {inv_res.error_detail}")
                    res = inv_res.output
                else:
                    res = captured_tool.handler(merged)
                return res if isinstance(res, dict) else {"value": res}

            decision_env, receipt_env = self._core.invoke_tool_at_s6_boundary(
                op=operation_intent,
                lease_env=lease_envelope,
                state=security_state,
                handler=_invoke,
            )
            permitted = bool(decision_env.payload.get("execution_permitted"))
            if receipt_env is not None:
                receipt_ids.append(receipt_env.contract_id)
                receipt_envelopes.append(receipt_env)

            if not permitted or receipt_env is None:
                reason_tag = str(decision_env.payload.get("reason_code", "DENIED"))
                trace.append(node_id=node_id, status="DENIED", detail=f"S6_BOUNDARY_DENIED:{reason_tag}", recorded_at=now_utc)
                disclosed_failures.append(
                    f"S6_BOUNDARY_DENIED:{reason_tag}"
                )
                continue

            # CRITICAL (C11/PROBE1): Check actual ExecutionReceipt status! Never mark FAILED/ROLLED_BACK as SUCCESS!
            receipt_status = str(receipt_env.payload.get("status") or "FAILED").upper()
            if receipt_status != "SUCCESS":
                trace.append(
                    node_id=node_id,
                    status="ROLLED_BACK" if receipt_status == "ROLLED_BACK" else "FAILED",
                    detail=f"S6_TOOL_{receipt_status}:{tool_name}",
                    receipt_id=receipt_env.contract_id,
                    recorded_at=now_utc,
                )
                disclosed_failures.append(
                    f"S6_TOOL_{receipt_status}:{tool_name}:{receipt_env.contract_id}"
                )
                continue

            output_digest = receipt_env.payload.get("output_digest")
            trace.append(
                node_id=node_id,
                status="VERIFIED",
                detail=f"C17_VERIFIED:{tool_name}",
                receipt_id=receipt_env.contract_id,
                recorded_at=now_utc,
            )
            tool_results.append(
                {
                    "node_id": node["node_id"],
                    "tool_name": tool_name,
                    "result_digest": output_digest,
                    "output_digest": output_digest,
                    "status": receipt_status,
                    "receipt_id": receipt_env.contract_id,
                }
            )

        if disclosed_failures and not tool_results:
            if any("S6_TOOL_ROLLED_BACK" in f for f in disclosed_failures):
                status = "ROLLED_BACK"
            elif any(
                tag in f
                for f in disclosed_failures
                for tag in ("S6_BOUNDARY_DENIED", "UNLEASED_TOOL", "AUTHORITY_EXCEEDS_LEASE", "S6_NODE_DEFENSE_DENIED")
            ):
                status = "BLOCKED_BY_S5"
            else:
                status = "FAILURE_NEEDS_RETRY"
        elif disclosed_failures:
            status = "PARTIAL_SUCCESS"
        else:
            status = "SUCCESS"

        checks = {
            "output_valid": len(tool_results) > 0 and status == "SUCCESS",
            "success_criteria_met": status == "SUCCESS" and not disclosed_failures,
            "integrity_verified": len(receipt_ids) >= len(tool_results) and all(
                bool(tr.get("result_digest")) for tr in tool_results
            ),
            "errors_checked": True,
        }
        user_response = (
            f"SION delivered verified result for mission {plan_envelope.mission_id} "
            f"(Attributed to {creator_attribution.creator_display_name} / {creator_attribution.origin_seed_id})."
            if status == "SUCCESS"
            else f"SION disclosed {status} for mission {plan_envelope.mission_id}: {', '.join(disclosed_failures)}"
        )

        outcome = self._seal_outcome(
            plan_envelope=plan_envelope,
            plan_id=plan_id,
            plan_digest=plan_digest,
            lease_id=lease_envelope.contract_id,
            status=status,
            verification_checks=checks,
            tool_results=tuple(tool_results),
            receipt_ids=tuple(receipt_ids),
            user_response=user_response,
            disclosed_failures=tuple(disclosed_failures),
            creator_attribution=creator_attribution,
            now_utc=now_utc,
            c16_eligibility_records=tuple(c16_records),
            execution_trace=trace.to_dict(),
        )
        return outcome, tuple(receipt_envelopes)

    def _seal_outcome(
        self,
        *,
        plan_envelope: HarnessContractEnvelope,
        plan_id: str,
        plan_digest: str,
        lease_id: str | None,
        status: str,
        verification_checks: dict[str, bool],
        tool_results: tuple[dict[str, Any], ...],
        receipt_ids: tuple[str, ...],
        user_response: str,
        disclosed_failures: tuple[str, ...],
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        c16_eligibility_records: tuple[dict[str, Any], ...] = (),
        execution_trace: dict[str, Any] | None = None,
    ) -> HarnessContractEnvelope:
        outcome_id = f"out_{secrets.token_hex(8)}"
        payload = ExecutionOutcomePackage(
            outcome_id=outcome_id,
            mission_id=plan_envelope.mission_id,
            plan_id=plan_id,
            plan_digest=plan_digest,
            lease_id=lease_id,
            status=status,
            verification_checks=verification_checks,
            tool_results=tool_results,
            receipt_ids=receipt_ids,
            user_response=user_response,
            disclosed_failures=disclosed_failures,
            c16_eligibility_records=c16_eligibility_records,
            execution_trace=execution_trace,
        )
        return seal_harness_contract(
            contract_id=outcome_id,
            payload_obj=payload,
            sig_stage="SIG-6",
            sig_id=f"SIG-6:{outcome_id}",
            parent_sig_id=plan_envelope.sig_id,
            mission_id=plan_envelope.mission_id,
            target_component_id=S7_SRT1_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )


# ── S7: SRT-1 Reflection Organ (Ratified CB-001) ───────────────────────────


class SRT1ReflectionOrgan:
    """S7 — Ratified CB-001 Seed Reflection Tool (Mode C Mission Reflection).

    Operates in `finally` over immutable signed artifacts (SIG-0..SIG-6) + MCO
    correction markers. Detects drift, false completion, and reusable intelligence
    candidates (`candidate_pending_governance`). NEVER mutates banks or doctrine.
    """

    component_id: str = S7_SRT1_COMPONENT

    def __init__(
        self,
        *,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry,
        constitution_version: str,
        policy_digest: str,
    ) -> None:
        self._signer = signer
        self._key_registry = key_registry
        self._constitution_version = constitution_version
        self._policy_digest = policy_digest

    def evaluate_injection_hook(
        self,
        *,
        mission_id: str,
        injection_point: str,
        active_state: str,
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        current_envelope: HarnessContractEnvelope | None = None,
        mco_markers: tuple[MCOCorrectionMarker, ...] = (),
        outcome_envelope: HarnessContractEnvelope | None = None,
        mission_failed_or_contained: bool = False,
        notes: str = "",
    ) -> HarnessContractEnvelope:
        """Real SRT-1 Injection Point evaluation signed by S7_SRT1_COMPONENT's own isolated key."""
        drift_reasons: list[str] = []
        if current_envelope is not None:
            ok_attr, attr_reason = verify_attribution_preserved(creator_attribution, current_envelope.to_dict())
            if not ok_attr:
                drift_reasons.append(f"ATTRIBUTION_DRIFT:{attr_reason}")
        if mco_markers:
            severe = [
                m
                for m in mco_markers
                if (
                    "ALERT" in str(getattr(m, "reason_code", "")).upper()
                    or "INCIDENT" in str(getattr(m, "reason_code", "")).upper()
                    or str(getattr(m, "severity", "")).upper() in {"ALERT", "HIGH", "CRITICAL"}
                )
            ]
            if severe:
                drift_reasons.append(f"MCO_SEVERE_MARKERS:{len(severe)}")
        if outcome_envelope is not None and outcome_envelope.payload.get("status") not in {"SUCCESS", None}:
            drift_reasons.append(f"OUTCOME_NON_SUCCESS:{outcome_envelope.payload.get('status')}")
        if mission_failed_or_contained:
            drift_reasons.append("MISSION_FAILED_OR_CONTAINED")

        drift_detected = bool(drift_reasons)
        if injection_point in {"POST_EXECUTION", "POST_MEMORY"}:
            directive = "REALIGN" if drift_detected else "REFLECT"
        elif drift_detected:
            directive = "INTERRUPT" if injection_point == "MID_EXECUTION" else "REALIGN"
        else:
            directive = "CONTINUE"

        eval_notes = notes or (
            f"SRT-1 drift detected: {', '.join(drift_reasons)}"
            if drift_detected
            else f"SRT-1 continuity verified at {injection_point} ({active_state})."
        )
        hid = f"srt1h_{secrets.token_hex(6)}"
        payload = SRT1InjectionHookContract(
            hook_id=hid,
            mission_id=mission_id,
            injection_point=injection_point,
            active_state=active_state,
            drift_detected=drift_detected,
            action_directive=directive,
            recorded_at=now_utc,
            notes=eval_notes,
        )
        return seal_harness_contract(
            contract_id=hid,
            payload_obj=payload,
            sig_stage="SIG-OBS",
            sig_id=f"SRT1H:{hid}",
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            target_component_id=H00_MASTER_COMPONENT,
            constitution_version=self._constitution_version,
            policy_digest=self._policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )

    def verify_llm_output_continuity(
        self,
        *,
        raw_input: str,
        llm_output: str,
        creator_attribution: OriginalSeedCreatorAttribution,
    ) -> tuple[bool, str]:
        """Portable SRT-1 continuity check for external LLM responses (Gate 8 of 8-Gate Return Filter)."""
        from sion_core.runtime.seedflow_kernel import IntentAnchorGuard
        from sion_core.signal_analysis import normalize_signal_text

        norm_out = normalize_signal_text(llm_output)
        if not norm_out or len(norm_out) < 12:
            return False, "SRT1_EMPTY_OR_DEGENERATE_OUTPUT"
        anchor = IntentAnchorGuard.lock(raw_input)
        ok_fid, fid_reason = anchor.verify_fidelity(norm_out)
        if not ok_fid:
            lower_out = norm_out.lower()
            hits = sum(1 for tok in anchor.anchor_tokens if tok in lower_out)
            if (hits / max(1, len(anchor.anchor_tokens))) < 0.25:
                return False, f"SRT1_INTENT_CONTINUITY_DRIFT:{fid_reason}"
        try:
            creator_attribution.validate()
        except Exception as exc:  # noqa: BLE001
            return False, f"SRT1_ATTRIBUTION_INVALID:{exc}"
        return True, "SRT1_CONTINUITY_VERIFIED"

    def reflect(
        self,
        *,
        mission_id: str,
        stage_envelopes: tuple[HarnessContractEnvelope, ...],
        outcome_envelope: HarnessContractEnvelope | None,
        mco_markers: tuple[MCOCorrectionMarker, ...],
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        drift_findings: list[dict[str, Any]] = []
        false_completion_reasons: list[str] = []
        reusable_candidates: list[dict[str, Any]] = []

        # 1. Verify attribution preservation and lineage continuity across every artifact
        for env in stage_envelopes:
            ok_attr, attr_reason = verify_attribution_preserved(creator_attribution, env.to_dict())
            if not ok_attr:
                drift_findings.append({"stage": env.sig_stage, "drift_code": attr_reason})

        # 2. False-completion detection (CB-001 §4 #6)
        if outcome_envelope is not None:
            out_p = outcome_envelope.payload
            if out_p.get("status") == "SUCCESS":
                if not out_p.get("receipt_ids"):
                    false_completion_reasons.append("CLAIMED_SUCCESS_WITHOUT_EXECUTION_RECEIPT")
                if not out_p.get("lease_id"):
                    false_completion_reasons.append("CLAIMED_SUCCESS_WITHOUT_S5_LEASE")
                if not all(out_p.get("verification_checks", {}).values()):
                    false_completion_reasons.append("CLAIMED_SUCCESS_WITH_FAILED_VERIFICATION_CHECKS")

        # 3. Extract governed reusable intelligence candidates (never auto-admitted)
        for env in stage_envelopes:
            if env.contract_type == "SeedLinkExecutionStack":
                for mod in env.payload.get("constructed_modules") or ():
                    reusable_candidates.append(
                        {
                            "candidate_id": mod["module_id"],
                            "kind": "CONSTRUCTED_MIKH_CANDIDATE",
                            "status": "candidate_pending_governance",
                            "content_digest": mod["content_digest"],
                        }
                    )

        false_comp = bool(false_completion_reasons)
        intent_ok = not bool(drift_findings) and not false_comp

        if false_comp:
            finding_outcome = "Correct"
        elif drift_findings:
            finding_outcome = "Escalate"
        elif outcome_envelope is None or outcome_envelope.payload.get("status") == "BLOCKED_BY_S5":
            finding_outcome = "Preserve"
        else:
            finding_outcome = "Complete"

        reflection_id = f"srt1_{secrets.token_hex(8)}"
        parent_sig = outcome_envelope.sig_id if outcome_envelope is not None else (
            stage_envelopes[-1].sig_id if stage_envelopes else creator_attribution.origin_seed_id
        )
        record = MissionReflectionRecord(
            reflection_id=reflection_id,
            mission_id=mission_id,
            mode="C_MISSION_REFLECTION",
            intent_fidelity_verified=intent_ok,
            drift_findings=tuple(drift_findings),
            false_completion_detected=false_comp,
            false_completion_reasons=tuple(false_completion_reasons),
            mco_markers_reviewed=tuple(m.marker_id for m in mco_markers),
            reusable_candidates=tuple(reusable_candidates),
            finding_outcome=finding_outcome,
        )
        return seal_harness_contract(
            contract_id=reflection_id,
            payload_obj=record,
            sig_stage="SIG-6",
            sig_id=f"SIG-6:SRT1:{reflection_id}",
            parent_sig_id=parent_sig,
            mission_id=mission_id,
            target_component_id=S8_MEMORY_COMPONENT,
            constitution_version=self._constitution_version,
            policy_digest=self._policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )


# ── S8: Memory Organ (Reflex · Regenerative · Lineage · Griot Wisdom) ──────


class MemorySystemOrgan:
    """S8 — Validated, MergeLease-gated Memory System (SIG-7) + Offline S9/S10 Handoff."""

    component_id: str = S8_MEMORY_COMPONENT

    def __init__(
        self,
        *,
        core: SionConstitutionalCore,
        signer: OrganKeyPair,
    ) -> None:
        self._core = core
        self._signer = signer
        self._reflex_memory: list[dict[str, Any]] = []
        self._regenerative_memory: list[dict[str, Any]] = []
        self._lineage_index: dict[str, tuple[str, ...]] = {}
        self._griot_wisdom_archive: list[dict[str, Any]] = []
        self._offline_handoff_queue: list[HarnessContractEnvelope] = []

    @property
    def regenerative_records(self) -> tuple[dict[str, Any], ...]:
        return tuple(self._regenerative_memory)

    @property
    def regenerative_memory(self) -> tuple[dict[str, Any], ...]:
        return tuple(self._regenerative_memory)

    def hydrate_from_verified_records(
        self,
        *,
        regenerative: tuple[dict[str, Any], ...] = (),
        lineage: tuple[dict[str, Any], ...] = (),
        griot: tuple[dict[str, Any], ...] = (),
    ) -> None:
        """Restore cryptographically verified S8 memory records on cold organism startup."""
        existing_regen_ids = {r.get("mission_id") for r in self._regenerative_memory}
        for rec in regenerative:
            if rec.get("mission_id") not in existing_regen_ids:
                self._regenerative_memory.append(dict(rec))
                existing_regen_ids.add(rec.get("mission_id"))
        for rec in lineage:
            mid = rec.get("mission_id")
            chain = rec.get("sig_chain")
            if mid and isinstance(chain, list):
                self._lineage_index[str(mid)] = tuple(str(x) for x in chain)
        existing_griot_ids = {r.get("mission_id") for r in self._griot_wisdom_archive}
        for rec in griot:
            if rec.get("mission_id") not in existing_griot_ids:
                self._griot_wisdom_archive.append(dict(rec))
                existing_griot_ids.add(rec.get("mission_id"))

    @property
    def lineage_index(self) -> dict[str, tuple[str, ...]]:
        return dict(self._lineage_index)

    @property
    def offline_handoff_queue(self) -> tuple[HarnessContractEnvelope, ...]:
        return tuple(self._offline_handoff_queue)

    def pre_run_recall(self, domain: str) -> tuple[dict[str, Any], ...]:
        """Pre-S1 recall of validated Regenerative Memory matching a domain."""
        return tuple(rec for rec in self._regenerative_memory if domain in rec.get("domains", ()))

    def commit(
        self,
        *,
        mission_id: str,
        reflection_envelope: HarnessContractEnvelope,
        outcome_envelope: HarnessContractEnvelope | None,
        execution_lease_env: OriginalSeedEnvelope | None,
        execution_receipt_env: OriginalSeedEnvelope | None,
        sig_chain: tuple[str, ...],
        domains: tuple[str, ...],
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        lease_expires_at: str,
        governance_s8_decision: HarnessContractEnvelope | None = None,
    ) -> tuple[HarnessContractEnvelope, HarnessContractEnvelope | None]:
        """Execute 6-gate S8 commit (Gatekeeper -> Validate -> Sanitize -> Structure -> Sign -> Lock)."""
        ok_ref, ref_reason = verify_harness_contract(
            reflection_envelope,
            self._core.key_registry,
            expected_constitution_version=self._core.doctrine.constitution_version,
            expected_policy_digest=self._core.doctrine.policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({S7_SRT1_COMPONENT}),
            expected_contract_type="MissionReflectionRecord",
        )
        if not ok_ref:
            raise HarnessContractError(f"S8 Memory rejected unverified S7 SRT-1 reflection: {ref_reason}")

        gov_s8_permitted = True
        if governance_s8_decision is not None:
            ok_g8, g8_reason = verify_harness_contract(
                governance_s8_decision,
                self._core.key_registry,
                expected_constitution_version=self._core.doctrine.constitution_version,
                expected_policy_digest=self._core.doctrine.policy_digest,
                expected_attribution=creator_attribution,
                allowed_issuers=frozenset({H01_GOVERNANCE_COMPONENT}),
                expected_contract_type="GovernanceS8Decision",
            )
            if not ok_g8:
                raise HarnessContractError(f"S8 Memory rejected unverified H01 GovernanceS8Decision: {g8_reason}")
            gov_s8_permitted = bool(governance_s8_decision.payload.get("commit_permitted"))

        ref_p = reflection_envelope.payload
        outcome_ok = (
            gov_s8_permitted
            and outcome_envelope is not None
            and outcome_envelope.payload.get("status") == "SUCCESS"
            and execution_lease_env is not None
            and execution_receipt_env is not None
            and execution_receipt_env.payload.get("status") == "SUCCESS"
        )
        gates_passed: list[str] = ["GATEKEEPER_SRT1_VERIFIED"]

        # Bounded reflex snapshot (ring-buffer cap 5000) for session awareness
        reflex_id = f"rfx_{secrets.token_hex(6)}"
        if len(self._reflex_memory) >= 5000:
            del self._reflex_memory[:1000]
        self._reflex_memory.append(
            {
                "reflex_id": reflex_id,
                "mission_id": mission_id,
                "outcome_status": outcome_envelope.payload.get("status") if outcome_envelope else "NO_EXECUTION",
                "creator_attribution": creator_attribution.to_dict(),
                "recorded_at": now_utc,
            }
        )

        # Memory Principle: "Failed or unverified execution != Regenerative Memory"
        if not outcome_ok or not ref_p.get("intent_fidelity_verified") or ref_p.get("false_completion_detected"):
            commit_id = f"mem_{secrets.token_hex(8)}"
            rejection = (
                "FALSE_COMPLETION_DETECTED"
                if ref_p.get("false_completion_detected")
                else ("INTENT_DRIFT_DETECTED" if not ref_p.get("intent_fidelity_verified") else "EXECUTION_NOT_VERIFIED_SUCCESS")
            )
            self._lineage_index[mission_id] = sig_chain
            rec = MemoryCommitRecord(
                commit_id=commit_id,
                mission_id=mission_id,
                merge_lease_id=None,
                committed_to_regenerative=False,
                committed_to_lineage=True,
                reflex_snapshot_id=reflex_id,
                gates_passed=tuple(gates_passed),
                rejection_reason=rejection,
                lineage_sig_chain=sig_chain,
            )
            env = seal_harness_contract(
                contract_id=commit_id,
                payload_obj=rec,
                sig_stage="SIG-7",
                sig_id=f"SIG-7:{commit_id}",
                parent_sig_id=reflection_envelope.sig_id,
                mission_id=mission_id,
                target_component_id=S8_MEMORY_COMPONENT,
                constitution_version=self._core.doctrine.constitution_version,
                policy_digest=self._core.doctrine.policy_digest,
                issued_at=now_utc,
                creator_attribution=creator_attribution,
                signer=self._signer,
            )
            return env, None

        gates_passed.extend(["VALIDATE_TRUTH_AND_FIDELITY", "SANITIZE_SAFE_CONTENT", "STRUCTURE_CANONICAL_SCHEMA"])

        # Acquire cryptographically signed MergeLease from SionConstitutionalCore (FW-03)
        structured_payload = {
            "mission_id": mission_id,
            "domains": list(domains),
            "outcome_id": outcome_envelope.contract_id,
            "reflection_id": reflection_envelope.contract_id,
            "creator_attribution": creator_attribution.to_dict(),
            "sig_chain": list(sig_chain),
        }
        merge_lease_env = self._core.issue_merge_lease(
            execution_lease_env=execution_lease_env,
            execution_receipt_env=execution_receipt_env,
            target_resource=f"REGENERATIVE_MEMORY:{mission_id}",
            human_approval_ref=f"ORIGIN_CREATOR:{creator_attribution.creator_id}",
            issued_at=now_utc,
            expires_at=lease_expires_at,
        )
        gates_passed.extend(["SIGN_MERGE_LEASE_AUTHORIZED", "LOCK_IMMUTABLE_LINEAGE"])

        commit_id = f"mem_{secrets.token_hex(8)}"
        sig_7_id = f"SIG-7:{commit_id}"
        full_chain = sig_chain + (sig_7_id,)
        self._regenerative_memory.append(
            {
                "commit_id": commit_id,
                "sig_id": sig_7_id,
                "merge_lease_id": merge_lease_env.contract_id,
                **structured_payload,
            }
        )
        self._lineage_index[mission_id] = full_chain
        self._griot_wisdom_archive.append(
            {
                "wisdom_id": f"grt_{secrets.token_hex(6)}",
                "mission_id": mission_id,
                "domains": list(domains),
                "origin_seed_id": creator_attribution.origin_seed_id,
                "creator_id": creator_attribution.creator_id,
                "sig_id": sig_7_id,
            }
        )

        rec = MemoryCommitRecord(
            commit_id=commit_id,
            mission_id=mission_id,
            merge_lease_id=merge_lease_env.contract_id,
            committed_to_regenerative=True,
            committed_to_lineage=True,
            reflex_snapshot_id=reflex_id,
            gates_passed=tuple(gates_passed),
            rejection_reason=None,
            lineage_sig_chain=full_chain,
        )
        commit_env = seal_harness_contract(
            contract_id=commit_id,
            payload_obj=rec,
            sig_stage="SIG-7",
            sig_id=sig_7_id,
            parent_sig_id=reflection_envelope.sig_id,
            mission_id=mission_id,
            target_component_id=S8_MEMORY_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )

        # Emit strictly offline System B PostRuntimeHandoff (REC-04 Law of Separation)
        handoff_id = f"prh_{secrets.token_hex(8)}"
        candidate_ids = tuple(c["candidate_id"] for c in (ref_p.get("reusable_candidates") or ()))
        handoff = PostRuntimeHandoff(
            handoff_id=handoff_id,
            mission_id=mission_id,
            source_commit_id=commit_id,
            reflection_id=reflection_envelope.contract_id,
            eligible_for_s9_regeneration=True,
            candidate_module_ids=candidate_ids,
            queued_at=now_utc,
            offline_only=True,
        )
        handoff_env = seal_harness_contract(
            contract_id=handoff_id,
            payload_obj=handoff,
            sig_stage="SIG-7",
            sig_id=f"SIG-7:OFFLINE:{handoff_id}",
            parent_sig_id=sig_7_id,
            mission_id=mission_id,
            target_component_id="SION_SYSTEM_B_OFFLINE_S9_S10",
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )
        self._offline_handoff_queue.append(handoff_env)
        return commit_env, handoff_env
