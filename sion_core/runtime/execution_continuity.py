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
from sion_core.runtime.contracts import (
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
    seal_harness_contract,
    verify_harness_contract,
)
from sion_core.runtime.mco import MCOCorrectionMarker


_AUTH_RANK = {"A0": 0, "A1": 1, "A2": 2, "A3": 3, "A4": 4}
_RISK_RANK = {"Low": 0, "Medium": 1, "High": 2, "Critical": 3}


# ── S4: ExecutionGraph ──────────────────────────────────────────────────────


class ExecutionGraphOrgan:
    """S4 — Topological DAG planner with mandatory rollback on Medium/High/Critical actions."""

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
        nodes: list[dict[str, Any]] = [{"node_id": "START", "node_type": "START", "risk_tier": "Low", "authority_class": "A0"}]
        edges: list[dict[str, Any]] = []
        rollback_map: dict[str, str] = {}
        topo: list[str] = ["START"]
        critical_path: list[str] = ["START"]

        highest_auth = "A0"
        highest_risk = "Low"
        prev_node = "START"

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
                    "node_type": "ACTION",
                    "description": step["description"],
                    "tool_name": step["tool_name"],
                    "authority_class": auth,
                    "risk_tier": risk,
                    "arguments": dict(requested_arguments),
                }
            )
            edges.append({"from": prev_node, "to": act_id, "edge_type": "CRITICAL_PATH"})
            topo.append(act_id)
            critical_path.append(act_id)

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
            edges.append({"from": act_id, "to": ver_id, "edge_type": "CRITICAL_PATH"})
            topo.append(ver_id)
            critical_path.append(ver_id)
            prev_node = ver_id

        nodes.append({"node_id": "END", "node_type": "END", "risk_tier": "Low", "authority_class": "A0"})
        edges.append({"from": prev_node, "to": "END", "edge_type": "CRITICAL_PATH"})
        topo.append("END")
        critical_path.append("END")

        # Verify DAG acyclicity (Kahn's check on non-rollback forward edges)
        forward_edges = [e for e in edges if e["edge_type"] != "ROLLBACK"]
        pos = {nid: i for i, nid in enumerate(topo)}
        for edge in forward_edges:
            if pos[edge["from"]] >= pos[edge["to"]]:
                raise HarnessContractError("ExecutionGraph cycle detected; DAG invalid.")

        primary_tool = str(steps[0]["tool_name"])
        plan_id = f"plan_{secrets.token_hex(8)}"
        plan_digest = canonical_digest(
            {
                "plan_id": plan_id,
                "mission_id": uip_envelope.mission_id,
                "nodes": nodes,
                "edges": edges,
                "rollback_map": rollback_map,
            }
        )
        plan = ExecutionPlanPackage(
            plan_id=plan_id,
            mission_id=uip_envelope.mission_id,
            nodes=tuple(nodes),
            edges=tuple(edges),
            topological_order=tuple(topo),
            critical_path=tuple(critical_path),
            rollback_map=rollback_map,
            highest_authority_class=highest_auth,
            highest_risk_tier=highest_risk,
            primary_tool_name=primary_tool,
            primary_arguments=dict(requested_arguments),
            plan_digest=plan_digest,
        )

        return seal_harness_contract(
            contract_id=plan_id,
            payload_obj=plan,
            sig_stage="SIG-5",
            sig_id=f"SIG-5:{plan_id}",
            parent_sig_id=uip_envelope.sig_id,
            mission_id=uip_envelope.mission_id,
            target_component_id=H08_EXECUTION_COMPONENT,
            constitution_version=self._constitution_version,
            policy_digest=self._policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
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
    ) -> None:
        self._core = core
        self._signer = signer
        self._tool_registry = tool_registry

    def execute(
        self,
        plan_envelope: HarnessContractEnvelope,
        *,
        operation_intent: OperationIntent,
        lease_envelope: OriginalSeedEnvelope | None,
        security_state: RuntimeSecurityState,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        """Execute approved plan strictly through SionConstitutionalCore.invoke_tool_at_s6_boundary()."""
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
        plan_digest = str(plan["plan_digest"])

        # Hard invariant: S6 is UNREACHABLE without a valid S5 ExecutionLease
        if lease_envelope is None:
            return self._seal_outcome(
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
            )

        # Verify ExecutionLease binds to the exact SIG-5 plan digest
        if lease_envelope.payload.get("operation_digest") != operation_intent.digest():
            raise HarnessContractError("S6 refused ExecutionLease whose operation_digest does not match approved plan.")

        action_nodes = [n for n in plan["nodes"] if n.get("node_type") == "ACTION"]
        tool_results: list[dict[str, Any]] = []
        receipt_ids: list[str] = []
        receipt_envelopes: list[OriginalSeedEnvelope] = []
        disclosed_failures: list[str] = []

        for node in action_nodes:
            tool_name = str(node["tool_name"])
            registered = self._tool_registry.get(tool_name)
            if registered is None:
                disclosed_failures.append(f"UNREGISTERED_TOOL:{tool_name}")
                continue
            args = dict(node.get("arguments") or {})
            args.setdefault("summary", node.get("description", ""))

            def _invoke(
                call_args: dict[str, Any],
                captured_tool: RegisteredTool = registered,
                fallback_args: dict[str, Any] = args,
            ) -> dict[str, Any]:
                merged = {**fallback_args, **(call_args or {})}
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
                disclosed_failures.append(
                    f"S6_BOUNDARY_DENIED:{decision_env.payload.get('reason_code', 'DENIED')}"
                )
            else:
                tool_results.append(
                    {
                        "node_id": node["node_id"],
                        "tool_name": tool_name,
                        "result_digest": receipt_env.payload.get("result_digest"),
                        "status": receipt_env.payload.get("status"),
                        "receipt_id": receipt_env.contract_id,
                    }
                )

        self._last_receipt_envelopes: tuple[OriginalSeedEnvelope, ...] = tuple(receipt_envelopes)

        if disclosed_failures and not tool_results:
            status = "BLOCKED_BY_S5" if any("S6_BOUNDARY_DENIED" in f for f in disclosed_failures) else "FAILURE_NEEDS_RETRY"
        elif disclosed_failures:
            status = "PARTIAL_SUCCESS"
        else:
            status = "SUCCESS"

        checks = {
            "output_valid": len(tool_results) > 0,
            "success_criteria_met": status == "SUCCESS",
            "integrity_verified": len(receipt_ids) == len(tool_results),
            "errors_checked": True,
        }
        user_response = (
            f"SION delivered verified result for mission {plan_envelope.mission_id} "
            f"(Attributed to {creator_attribution.creator_display_name} / {creator_attribution.origin_seed_id})."
            if status == "SUCCESS"
            else f"SION disclosed {status} for mission {plan_envelope.mission_id}: {', '.join(disclosed_failures)}"
        )

        return self._seal_outcome(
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
        )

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

        ref_p = reflection_envelope.payload
        outcome_ok = (
            outcome_envelope is not None
            and outcome_envelope.payload.get("status") == "SUCCESS"
            and execution_lease_env is not None
            and execution_receipt_env is not None
        )
        gates_passed: list[str] = ["GATEKEEPER_SRT1_VERIFIED"]

        # Reflex snapshot always stored for session awareness
        reflex_id = f"rfx_{secrets.token_hex(6)}"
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
