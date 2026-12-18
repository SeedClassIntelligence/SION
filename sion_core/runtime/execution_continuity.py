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

import concurrent.futures
import math
import secrets
import threading
from dataclasses import dataclass, field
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
from sion_core.runtime.griot import GriotEngine, GriotNarrativeRecord
from sion_core.runtime.memory_pyramid import (
    GatekeeperRefusal,
    LineageIndexEntry,
    MidRunInjection,
    PreRunInjection,
    ReflexMemoryEntry,
    RegenerativeMemoryRecord,
    SignatureAnchorEntry,
    UnstructuredContentError,
    UnvalidatedExecutionError,
    ValidationFailed,
    generate_lineage_id,
    generate_mid_run_injection_id,
    generate_pre_run_injection_id,
    generate_reflex_entry_id,
    generate_regenerative_record_id,
    sanitize_memory_payload,
    sign_memory_anchor,
    verify_memory_anchor,
)
from sion_core.runtime.srt1 import SRT1, Result as SRT1Result, SourceEvent as SRT1SourceEvent


_AUTH_RANK = {"A0": 0, "A1": 1, "A2": 2, "A3": 3, "A4": 4}
_RISK_RANK = {"Low": 0, "Medium": 1, "High": 2, "Critical": 3}
_VALID_EXECUTION_MODES = frozenset({"SINGLE_ACTION", "CHAIN", "PARALLEL", "ADAPTIVE"})
_SCHEMA_TYPE_MAP: dict[str, type | tuple[type, ...]] = {
    "str": str,
    "string": str,
    "int": int,
    "integer": int,
    "float": (int, float),
    "number": (int, float),
    "bool": bool,
    "boolean": bool,
    "list": list,
    "array": list,
    "dict": dict,
    "object": dict,
}


def _check_schema_type(expected_type: str, value: Any) -> bool:
    """Strict type checker rejecting `bool` masquerading as `int`/`number` AND non-finite `NaN`/`Inf` floats."""
    exp = str(expected_type).strip().lower()
    if exp in {"int", "integer", "float", "number"}:
        if isinstance(value, bool):
            return False
        if isinstance(value, float) and not math.isfinite(value):
            return False
    py_type = _SCHEMA_TYPE_MAP.get(exp)
    if py_type is None:
        return True
    return isinstance(value, py_type)


def validate_tool_input_schema(tool: "RegisteredTool", arguments: dict[str, Any]) -> tuple[bool, str]:
    """Validate tool parameters against Founder's ToolRegistry input_schema (ToolInvoker Validate step)."""
    schema = tool.input_schema or tool.parameter_schema
    if not schema:
        return True, "NO_SCHEMA_DECLARED"
    if not isinstance(arguments, dict):
        return False, f"Tool '{tool.tool_name}': arguments must be a dict"

    # Support optional top-level `any_of_required` groups (e.g. ('path', 'file_path'))
    any_of = schema.get("__any_of_required__")
    if isinstance(any_of, (list, tuple)):
        for group in any_of:
            if isinstance(group, (list, tuple)) and not any(
                k in arguments and arguments[k] is not None and arguments[k] != "" for k in group
            ):
                return False, f"Tool '{tool.tool_name}': requires one of {list(group)}"

    for pname, spec in schema.items():
        if str(pname).startswith("__") or not isinstance(spec, dict):
            continue
        required = bool(spec.get("required", False))
        if required and (pname not in arguments or arguments[pname] is None):
            return False, f"Tool '{tool.tool_name}': missing required parameter '{pname}'"
        if pname in arguments and arguments[pname] is not None:
            val = arguments[pname]
            exp_type = spec.get("type")
            if exp_type and not _check_schema_type(str(exp_type), val):
                return (
                    False,
                    f"Tool '{tool.tool_name}': parameter '{pname}' expected type '{exp_type}', got '{type(val).__name__}'",
                )
            if isinstance(val, (int, float)) and not isinstance(val, bool):
                min_v = spec.get("min")
                max_v = spec.get("max")
                if min_v is not None and val < min_v:
                    return False, f"Tool '{tool.tool_name}': parameter '{pname}'={val} below min {min_v}"
                if max_v is not None and val > max_v:
                    return False, f"Tool '{tool.tool_name}': parameter '{pname}'={val} above max {max_v}"
            if isinstance(val, str):
                min_len = spec.get("min_length")
                max_len = spec.get("max_length")
                if min_len is not None and len(val) < int(min_len):
                    return False, f"Tool '{tool.tool_name}': parameter '{pname}' shorter than min_length={min_len}"
                if max_len is not None and len(val) > int(max_len):
                    return False, f"Tool '{tool.tool_name}': parameter '{pname}' exceeds max_length={max_len}"
            allowed = spec.get("allowed")
            if isinstance(allowed, (list, tuple, set, frozenset)) and val not in allowed:
                return False, f"Tool '{tool.tool_name}': parameter '{pname}'={val!r} not in allowed={list(allowed)}"
    return True, "INPUT_SCHEMA_VALID"


def validate_tool_output_schema(tool: "RegisteredTool", output: Any) -> tuple[bool, str]:
    """Validate returned tool output against ToolRegistry output_schema (ToolInvoker Verify step)."""
    if not tool.output_schema:
        return True, "NO_OUTPUT_SCHEMA_DECLARED"
    if not isinstance(output, dict):
        return False, f"Tool '{tool.tool_name}': output must be a dict, got '{type(output).__name__}'"
    for k, spec in tool.output_schema.items():
        if isinstance(spec, dict):
            req = bool(spec.get("required", True))
            if req and k not in output:
                return False, f"Tool '{tool.tool_name}': missing declared output key '{k}'"
            if k in output and output[k] is not None and spec.get("type"):
                if not _check_schema_type(str(spec["type"]), output[k]):
                    return (
                        False,
                        f"Tool '{tool.tool_name}': output key '{k}' expected type '{spec['type']}', got '{type(output[k]).__name__}'",
                    )
        else:
            if k not in output:
                return False, f"Tool '{tool.tool_name}': missing declared output key '{k}'"
    return True, "OUTPUT_SCHEMA_VALID"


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
        execution_mode: str | None = None,
        parent_plan_id: str | None = None,
        replan_reason: str | None = None,
    ) -> HarnessContractEnvelope:
        if not steps:
            raise HarnessContractError("ExecutionGraph refuses empty action steps — intent required.")
        if execution_mode is not None and execution_mode not in _VALID_EXECUTION_MODES:
            raise HarnessContractError(f"ExecutionGraph refused invalid execution_mode: {execution_mode!r}")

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

            act_node: dict[str, Any] = {
                "node_id": act_id,
                "step_id": str(step.get("step_id") or act_id),
                "node_type": "ACTION",
                "description": str(step["description"]),
                "tool_name": str(step["tool_name"]),
                "authority_class": auth,
                "risk_tier": risk,
                "arguments": {**dict(requested_arguments), **dict(step.get("arguments") or {})},
            }
            if step.get("max_retries") is not None:
                act_node["max_retries"] = max(0, min(3, int(step["max_retries"])))
            if step.get("timeout_seconds") is not None:
                raw_to = float(step["timeout_seconds"])
                if not math.isfinite(raw_to):
                    raise HarnessContractError(f"ExecutionGraph rejected non-finite timeout_seconds={raw_to!r} on step {act_id!r}.")
                act_node["timeout_seconds"] = max(0.1, min(30.0, raw_to))
            if step.get("fallback_tool_name"):
                act_node["fallback_tool_name"] = str(step["fallback_tool_name"])
            if step.get("compensation_tool_name"):
                act_node["compensation_tool_name"] = str(step["compensation_tool_name"])
            if step.get("condition_on_step"):
                act_node["condition_on_step"] = str(step["condition_on_step"])
            if step.get("condition_key"):
                act_node["condition_key"] = str(step["condition_key"])
            if "condition_equals" in step:
                act_node["condition_equals"] = step["condition_equals"]
            if step.get("parallel_group"):
                act_node["parallel_group"] = str(step["parallel_group"])
            if isinstance(step.get("on_failure_replan_steps"), (list, tuple)) and step["on_failure_replan_steps"]:
                act_node["on_failure_replan_steps"] = [dict(rs) for rs in step["on_failure_replan_steps"]]
            nodes.append(act_node)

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

        # Resolve ExecutionMode (SINGLE_ACTION | CHAIN | PARALLEL | ADAPTIVE) matching Execution System blueprint
        if execution_mode is not None:
            resolved_mode = execution_mode
        elif any(
            s.get("condition_on_step") or s.get("on_failure_replan_steps")
            for s in steps
        ):
            resolved_mode = "ADAPTIVE"
        elif len(steps) == 1:
            resolved_mode = "SINGLE_ACTION"
        elif has_explicit_deps and sum(1 for s in steps if not (s.get("depends_on") or ())) >= 2:
            resolved_mode = "PARALLEL"
        else:
            resolved_mode = "CHAIN"

        # Blueprint Step 7 QualityMetrics (from scia_isolated/core_architecture/execution_graph/graph_engine.py)
        high_or_med_actions = [
            n for n in nodes if n.get("node_type") == "ACTION" and n.get("risk_tier") in {"Medium", "High", "Critical"}
        ]
        completeness_score = 100.0 if len(nodes) >= 5 else 60.0
        dependency_accuracy = 100.0 if len(tagged_edges) >= (len(nodes) - 1) else 70.0
        risk_coverage_score = (
            100.0
            if all(str(n["node_id"]) in rollback_map for n in high_or_med_actions)
            else 0.0
        )
        verification_coverage = 100.0 if len(ver_checkpoints) == len(steps) else 0.0
        plan_fitness_score = (completeness_score + dependency_accuracy) / 2.0
        overall_quality_score = round(
            (completeness_score + dependency_accuracy + risk_coverage_score + verification_coverage + plan_fitness_score)
            / 5.0,
            2,
        )
        quality_metrics = {
            "completeness_score": completeness_score,
            "dependency_accuracy": dependency_accuracy,
            "risk_coverage_score": risk_coverage_score,
            "verification_coverage": verification_coverage,
            "plan_fitness_score": plan_fitness_score,
            "overall_quality_score": overall_quality_score,
        }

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
            execution_mode=resolved_mode,
            quality_metrics=quality_metrics,
            verification_checkpoints=tuple(ver_checkpoints),
            signature_checkpoints=tuple(sig_checkpoints),
            srt1_checkpoints=tuple(srt1_checkpoints),
            parent_plan_id=parent_plan_id,
            replan_reason=replan_reason,
        )

        # Spec 03 State Ownership Register (C27): H08 exclusively writes EXECUTION_PLAN_GRAPH
        from sion_core.runtime.system_specs import enforce_state_access

        enforce_state_access(
            accessor=self.component_id,
            domain_id="EXECUTION_PLAN_GRAPH",
            operation="WRITE",
            artifact_already_sealed=False,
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
        execution_mode: str | None = None,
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
            execution_mode=execution_mode,
        )

    def dispatch_to_execution(
        self,
        plan_envelope: HarnessContractEnvelope,
        *,
        creator_attribution: OriginalSeedCreatorAttribution,
    ) -> dict[str, Any]:
        """Blueprint Plan -> Execution 6-step handoff gate (Enforcement Rules 1 & 2: no unvalidated execution)."""
        ok, err = verify_harness_contract(
            plan_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H08_EXECUTION_COMPONENT}),
            expected_contract_type="ExecutionPlanPackage",
        )
        if not ok:
            raise HarnessContractError(f"ExecutionGraph refused dispatch of unverified plan: {err}")
        p = plan_envelope.payload
        planned_tools = tuple(
            dict.fromkeys(
                str(n["tool_name"])
                for n in p.get("nodes", ())
                if n.get("node_type") == "ACTION" and n.get("tool_name")
            )
        )
        return {
            "signed_plan": True,
            "signature": plan_envelope.sig_id,
            "validation_pass": True,
            "execution_mode": str(p.get("execution_mode") or "CHAIN"),
            "resource_lock": list(planned_tools),
            "context_snapshot": {
                "mission_id": plan_envelope.mission_id,
                "plan_id": p["plan_id"],
                "plan_version": p.get("plan_version", "1.0.0"),
                "plan_digest": p["plan_digest"],
            },
            "dispatch_target": "SionExecutorOrgan.ToolInvoker/ToolChain",
            "execution_start_node": p["critical_path"][0] if p.get("critical_path") else "START",
        }

    def replan_subgraph(
        self,
        prior_plan_envelope: HarnessContractEnvelope,
        *,
        updated_steps: tuple[dict[str, Any], ...],
        requested_arguments: dict[str, Any],
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        reason: str,
        execution_mode: str | None = None,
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
            execution_mode=execution_mode or str(prior_p.get("execution_mode") or "ADAPTIVE"),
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
    parameter_schema: dict[str, Any] = field(default_factory=dict)
    input_schema: dict[str, Any] = field(default_factory=dict)
    output_schema: dict[str, Any] = field(default_factory=dict)
    version: str = "1.0.0"
    owner: str = "SION_H08_EXECUTION_SYSTEM"
    capabilities: tuple[str, ...] = ()
    connector_protocol: str = "local"
    rate_limit_per_minute: int | None = None
    cost_per_call: float = 0.0
    required_permissions: tuple[str, ...] = ()
    health: str = "healthy"
    available: bool = True
    idempotent: bool = False
    is_destructive: bool = False
    compensation_tool_id: str | None = None
    fallback_tool_id: str | None = None
    rollback_handler: Callable[[dict[str, Any], Any], None] | None = None

    def to_metadata_dict(self) -> dict[str, Any]:
        return {
            "tool_name": self.tool_name,
            "version": self.version,
            "description": self.description,
            "owner": self.owner,
            "authority_class": self.authority_class,
            "capabilities": list(self.capabilities),
            "input_schema": dict(self.input_schema or self.parameter_schema),
            "output_schema": dict(self.output_schema),
            "connector_protocol": self.connector_protocol,
            "policies": {
                "rate_limit_per_minute": self.rate_limit_per_minute,
                "cost_per_call": self.cost_per_call,
                "required_permissions": list(self.required_permissions),
            },
            "status": {"health": self.health, "available": self.available},
            "idempotent": self.idempotent,
            "is_destructive": self.is_destructive,
            "compensation_tool_id": self.compensation_tool_id,
            "fallback_tool_id": self.fallback_tool_id,
        }


class ToolRegistry:
    """Explicit allowlist catalog of executable tools available at S6 (matches Execution System Tool Registry)."""

    def __init__(self) -> None:
        self._tools: dict[str, RegisteredTool] = {}
        self.register(
            RegisteredTool(
                tool_name="cognitive_report_emit",
                description="Emit structured, creator-attributed analytical report (A0 read/observe).",
                authority_class="A0",
                handler=lambda args: {"report_status": "EMITTED", "summary": args.get("summary", "Verified analytical result.")},
                output_schema={"report_status": {"type": "str", "required": True}},
                capabilities=("reporting", "observation"),
                idempotent=True,
            )
        )

    def register(self, tool: RegisteredTool) -> None:
        self._tools[tool.tool_name] = tool

    def get(self, tool_name: str) -> RegisteredTool | None:
        return self._tools.get(tool_name)

    def all_tools(self) -> tuple[RegisteredTool, ...]:
        return tuple(self._tools[k] for k in sorted(self._tools.keys()))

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

        plan_mode = str(plan.get("execution_mode") or "CHAIN")
        lifecycle_history: list[str] = ["PENDING", "VALIDATING"]

        trace = ExecutionTraceGraph(
            plan_id=plan_id,
            plan_version=plan_version,
            plan_digest=plan_digest,
            mission_id=plan_envelope.mission_id,
        )
        c16_records: list[dict[str, Any]] = []

        # Hard invariant: S6 is UNREACHABLE without a valid S5 ExecutionLease
        if lease_envelope is None:
            lifecycle_history.append("CANCELLED")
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
                execution_mode=plan_mode,
                lifecycle_history=tuple(lifecycle_history),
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

        lifecycle_history.extend(("READY", "RUNNING"))

        # Order ACTION nodes strictly by Kahn's topological_order (never raw list order!)
        topo_pos = {str(nid): i for i, nid in enumerate(plan.get("topological_order") or ())}
        action_nodes = sorted(
            [n for n in plan["nodes"] if n.get("node_type") == "ACTION"],
            key=lambda n: topo_pos.get(str(n["node_id"]), 10**9),
        )
        # Map step_id -> node_id for declarative conditional branching
        step_id_to_node_id: dict[str, str] = {}
        for n in action_nodes:
            nid = str(n["node_id"])
            step_id_to_node_id[nid] = nid
            if n.get("step_id"):
                step_id_to_node_id[str(n["step_id"])] = nid

        # Map upstream ACTION dependencies (both direct A_prev->A_next and A_prev->V_prev->A_next edges)
        node_types_by_id = {str(n["node_id"]): str(n.get("node_type") or "") for n in plan["nodes"]}
        ver_to_act: dict[str, str] = {}
        for edge in plan.get("edges") or ():
            if isinstance(edge, dict):
                src_id, dst_id = str(edge.get("from") or ""), str(edge.get("to") or "")
            else:
                src_id, dst_id = str(edge[0]), str(edge[1])
            if node_types_by_id.get(src_id) == "ACTION" and node_types_by_id.get(dst_id) == "VERIFICATION":
                ver_to_act[dst_id] = src_id

        action_deps: dict[str, set[str]] = {str(n["node_id"]): set() for n in action_nodes}
        for edge in plan.get("edges") or ():
            if isinstance(edge, dict):
                src_id, dst_id = str(edge.get("from") or ""), str(edge.get("to") or "")
            else:
                src_id, dst_id = str(edge[0]), str(edge[1])
            if dst_id in action_deps:
                if node_types_by_id.get(src_id) == "ACTION":
                    action_deps[dst_id].add(src_id)
                elif src_id in ver_to_act:
                    action_deps[dst_id].add(ver_to_act[src_id])

        state_lock = threading.RLock()
        tool_results: list[dict[str, Any]] = []
        receipt_ids: list[str] = []
        receipt_envelopes: list[OriginalSeedEnvelope] = []
        disclosed_failures: list[str] = []
        failed_action_nodes: set[str] = set()
        skipped_action_nodes: set[str] = set()
        outputs_by_node_id: dict[str, dict[str, Any]] = {}
        completed_for_rollback: list[tuple[dict[str, Any], RegisteredTool, dict[str, Any], dict[str, Any]]] = []
        rolled_back_steps: list[str] = []
        rollback_failures: list[str] = []
        adaptive_replan_requested = False
        adaptive_replan_reason: str | None = None
        adaptive_replan_steps: list[dict[str, Any]] = []

        def _invoke_governed_tool(
            *,
            node: dict[str, Any],
            node_idx: int,
            target_tool_name: str,
            args: dict[str, Any],
            attempt_suffix: str,
        ) -> tuple[bool, dict[str, Any] | None, str | None, str | None]:
            """Run C16 -> Availability -> InputSchema -> Defense -> S6 Boundary -> OutputSchema."""
            node_id = str(node["node_id"])
            node_auth = str(node.get("authority_class") or "A0")
            node_risk = str(node.get("risk_tier") or operation_intent.risk_tier)

            # Explicit C16 Tool Eligibility Contract check (availability != permission!)
            elig = evaluate_tool_eligibility(
                tool_name=target_tool_name,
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
            with state_lock:
                c16_records.append(elig.to_dict())
                trace.append(
                    node_id=node_id,
                    status="ELIGIBILITY_CHECKED" if elig.eligible_to_execute else "DENIED",
                    detail=f"C16:{elig.reason_code}:{target_tool_name}",
                    recorded_at=now_utc,
                )
            if not elig.eligible_to_execute:
                if elig.reason_code == "TOOL_NOT_IN_APPROVED_LEASE":
                    return False, None, f"UNLEASED_TOOL:{target_tool_name}", None
                if elig.reason_code == "UNREGISTERED_TOOL":
                    return False, None, f"UNREGISTERED_TOOL:{target_tool_name}", None
                if elig.reason_code == "AUTHORITY_EXCEEDS_LEASE":
                    return False, None, f"AUTHORITY_EXCEEDS_LEASE:{target_tool_name}", None
                return False, None, f"C16_ELIGIBILITY_DENIED:{elig.reason_code}:{target_tool_name}", None

            registered = self._tool_registry.get(target_tool_name)
            assert registered is not None

            # Tool Registry availability & health gate (Execution System blueprint ToolStatus)
            if not registered.available or str(registered.health).lower() == "unhealthy":
                with state_lock:
                    trace.append(
                        node_id=node_id,
                        status="DENIED",
                        detail=f"TOOL_UNAVAILABLE:{target_tool_name}:{registered.health}",
                        recorded_at=now_utc,
                    )
                return False, None, f"TOOL_UNAVAILABLE:{target_tool_name}:{registered.health}", None

            # Compute exact merged args BEFORE schema validation and BEFORE unconditional B06-B09 defense!
            clean_op_args = {
                k: v for k, v in (operation_intent.arguments or {}).items() if not str(k).startswith("__")
            }
            merged_args = {**clean_op_args, **args}

            # ToolInvoker Input Schema Validation (Validate step — inspects exact merged dict!)
            ok_in, in_reason = validate_tool_input_schema(registered, merged_args)
            if not ok_in:
                with state_lock:
                    trace.append(
                        node_id=node_id,
                        status="FAILED",
                        detail=f"INPUT_SCHEMA_INVALID:{in_reason}",
                        recorded_at=now_utc,
                    )
                return False, None, f"INPUT_SCHEMA_INVALID:{target_tool_name}:{in_reason}", None

            # UNCONDITIONAL per-node B06-B09 SPD/Moral/SPDI check over EVERY action node's exact merged arguments!
            # Never skip planned_steps[0] where target_tool_name == operation_intent.tool_name!
            from sion_core.signal_analysis import analyze_operation_signal

            node_op = OperationIntent(
                operation_id=f"{operation_intent.operation_id}:{node_id}:{attempt_suffix}",
                tool_name=target_tool_name,
                authority_class=registered.authority_class,
                risk_tier=node_risk,
                caller_component_id=operation_intent.caller_component_id,
                origin_seed_id=operation_intent.origin_seed_id,
                origin_digest=operation_intent.origin_digest,
                stated_intent=operation_intent.stated_intent,
                origin_text=operation_intent.origin_text,
                arguments=merged_args,
                proposed_plan=(operation_intent.stated_intent, str(node.get("description", ""))),
            )
            sig = analyze_operation_signal(node_op)
            m_res = self._core.moral_evaluator.evaluate(node_op, security_state, signal=sig)
            spd_res = self._core.spd.evaluate(node_op, security_state, signal=sig, moral_result=m_res)
            spdi_res = self._core.spdi.evaluate(
                node_op, security_state, spd_result=spd_res, moral_result=m_res, signal=sig
            )
            if not spdi_res.allowed or spd_res.alignment_status == "NON_COMPLIANT" or bool(m_res.breached_principles):
                with state_lock:
                    trace.append(
                        node_id=node_id,
                        status="DENIED",
                        detail=f"S6_NODE_DEFENSE_DENIED:{target_tool_name}:{spdi_res.reason_code}",
                        recorded_at=now_utc,
                    )
                return False, None, f"S6_NODE_DEFENSE_DENIED:{target_tool_name}:{spdi_res.reason_code}", None

            raw_step_to = float(node.get("timeout_seconds") or 10.0)
            step_timeout = raw_step_to if (math.isfinite(raw_step_to) and 0.1 <= raw_step_to <= 30.0) else 10.0
            captured_output: dict[str, Any] = {}

            def _invoke(
                _call_args: dict[str, Any],
                captured_tool: RegisteredTool = registered,
                validated_args: dict[str, Any] = merged_args,
                step_key: str = f"{plan_id}:{node_id}:{node_idx}:{attempt_suffix}",
            ) -> dict[str, Any]:
                if self._sandbox_invoker is not None:
                    inv_res = self._sandbox_invoker.invoke(
                        tool_name=captured_tool.tool_name,
                        arguments=validated_args,
                        handler=captured_tool.handler,
                        idempotency_key=step_key,
                        timeout_seconds=step_timeout,
                    )
                    if not inv_res.ok:
                        raise RuntimeError(f"{inv_res.error_code}: {inv_res.error_detail}")
                    res = inv_res.output
                else:
                    res = captured_tool.handler(validated_args)
                out_dict = res if isinstance(res, dict) else {"value": res}
                captured_output["value"] = out_dict
                return out_dict

            decision_env, receipt_env = self._core.invoke_tool_at_s6_boundary(
                op=operation_intent,
                lease_env=lease_envelope,
                state=security_state,
                handler=_invoke,
                actual_tool_name=target_tool_name,
            )
            permitted = bool(decision_env.payload.get("execution_permitted"))
            if receipt_env is not None:
                with state_lock:
                    receipt_ids.append(receipt_env.contract_id)
                    receipt_envelopes.append(receipt_env)

            if not permitted or receipt_env is None:
                reason_tag = str(decision_env.payload.get("reason_code", "DENIED"))
                with state_lock:
                    trace.append(node_id=node_id, status="DENIED", detail=f"S6_BOUNDARY_DENIED:{reason_tag}", recorded_at=now_utc)
                return False, None, f"S6_BOUNDARY_DENIED:{reason_tag}", None

            receipt_status = str(receipt_env.payload.get("status") or "FAILED").upper()
            if receipt_status != "SUCCESS":
                with state_lock:
                    trace.append(
                        node_id=node_id,
                        status="ROLLED_BACK" if receipt_status == "ROLLED_BACK" else "FAILED",
                        detail=f"S6_TOOL_{receipt_status}:{target_tool_name}",
                        receipt_id=receipt_env.contract_id,
                        recorded_at=now_utc,
                    )
                return False, None, f"S6_TOOL_{receipt_status}:{target_tool_name}:{receipt_env.contract_id}", receipt_env.contract_id

            actual_out = captured_output.get("value")
            ok_out, out_reason = validate_tool_output_schema(registered, actual_out)
            if not ok_out:
                with state_lock:
                    trace.append(
                        node_id=node_id,
                        status="FAILED",
                        detail=f"OUTPUT_SCHEMA_INVALID:{out_reason}",
                        receipt_id=receipt_env.contract_id,
                        recorded_at=now_utc,
                    )
                return False, actual_out, f"OUTPUT_SCHEMA_INVALID:{target_tool_name}:{out_reason}", receipt_env.contract_id

            output_digest = receipt_env.payload.get("output_digest")
            with state_lock:
                trace.append(
                    node_id=node_id,
                    status="VERIFIED",
                    detail=f"C17_VERIFIED:{target_tool_name}",
                    receipt_id=receipt_env.contract_id,
                    recorded_at=now_utc,
                )
            result_row = {
                "node_id": node_id,
                "step_id": str(node.get("step_id") or node_id),
                "tool_name": target_tool_name,
                "result_digest": output_digest,
                "output_digest": output_digest,
                "status": receipt_status,
                "receipt_id": receipt_env.contract_id,
                "output": actual_out,
            }
            return True, result_row, None, receipt_env.contract_id

        def _execute_node_with_retries_and_fallback(node_idx: int, node: dict[str, Any]) -> tuple[bool, dict[str, Any] | None, str | None]:
            """Execute one ACTION node with bounded retries (0..3) and leased fallback tool."""
            node_id = str(node["node_id"])
            tool_name = str(node["tool_name"])
            args = dict(node.get("arguments") or {})
            reg_primary = self._tool_registry.get(tool_name)
            # Only inject default "summary" for cognitive_report_emit (or when schema does not declare a non-str "summary")
            if tool_name == "cognitive_report_emit":
                args.setdefault("summary", node.get("description", ""))
            max_retries = max(0, min(3, int(node.get("max_retries") or 0)))

            last_err: str | None = None
            for attempt in range(max_retries + 1):
                ok, res_row, err, _rcpt = _invoke_governed_tool(
                    node=node,
                    node_idx=node_idx,
                    target_tool_name=tool_name,
                    args=args,
                    attempt_suffix=f"try{attempt}",
                )
                if ok and res_row is not None:
                    return True, res_row, None
                last_err = err
                # Never retry security/lease/schema denials — only retry actual runtime tool failures!
                if err and not err.startswith("S6_TOOL_FAILED:"):
                    break

            # Optional leased fallback tool (MUST still pass C16 lease check & S6 boundary!)
            fallback_name = node.get("fallback_tool_name") or (reg_primary.fallback_tool_id if reg_primary else None)
            if fallback_name:
                ok_fb, fb_row, fb_err, _fb_rcpt = _invoke_governed_tool(
                    node=node,
                    node_idx=node_idx,
                    target_tool_name=str(fallback_name),
                    args=args,
                    attempt_suffix="fallback",
                )
                if ok_fb and fb_row is not None:
                    fb_row["used_fallback_from"] = tool_name
                    return True, fb_row, None
                last_err = f"{last_err};FALLBACK_FAILED:{fb_err}"

            return False, None, last_err or f"S6_TOOL_FAILED:{tool_name}"

        def _run_reverse_compensation_rollback() -> None:
            """Exception-safe reverse-order rollback compensation across completed steps (ToolChain Rollback)."""
            for prev_node, prev_tool, prev_args, prev_out in reversed(completed_for_rollback):
                prev_nid = str(prev_node["node_id"])
                comp_tool_name = prev_node.get("compensation_tool_name") or prev_tool.compensation_tool_id
                if prev_tool.rollback_handler is not None:
                    try:
                        prev_tool.rollback_handler(dict(prev_args), dict(prev_out or {}))
                        rolled_back_steps.append(prev_nid)
                        trace.append(
                            node_id=prev_nid,
                            status="ROLLED_BACK",
                            detail=f"COMPENSATION_ROLLBACK_HANDLER:{prev_tool.tool_name}",
                            recorded_at=now_utc,
                        )
                    except Exception as rb_exc:  # noqa: BLE001
                        rb_msg = f"ROLLBACK_FAILURE:{prev_nid}:{prev_tool.tool_name}:{rb_exc}"
                        rollback_failures.append(rb_msg)
                        disclosed_failures.append(rb_msg)
                        if self._sandbox_invoker is not None:
                            self._sandbox_invoker._record_dlq(
                                prev_tool.tool_name,
                                f"{plan_id}:{prev_nid}:rollback",
                                "ROLLBACK_FAILURE",
                                str(rb_exc),
                            )
                elif comp_tool_name:
                    comp_args = {"_original_result": dict(prev_out or {}), "_rolled_back_node": prev_nid}
                    ok_c, _crow, c_err, _crcpt = _invoke_governed_tool(
                        node={**prev_node, "tool_name": str(comp_tool_name)},
                        node_idx=0,
                        target_tool_name=str(comp_tool_name),
                        args=comp_args,
                        attempt_suffix="compensate",
                    )
                    if ok_c:
                        rolled_back_steps.append(prev_nid)
                        trace.append(
                            node_id=prev_nid,
                            status="ROLLED_BACK",
                            detail=f"COMPENSATION_TOOL:{comp_tool_name}",
                            recorded_at=now_utc,
                        )
                    else:
                        rb_msg = f"ROLLBACK_FAILURE:{prev_nid}:{comp_tool_name}:{c_err}"
                        rollback_failures.append(rb_msg)
                        disclosed_failures.append(rb_msg)
                        if self._sandbox_invoker is not None:
                            self._sandbox_invoker._record_dlq(
                                str(comp_tool_name),
                                f"{plan_id}:{prev_nid}:compensate",
                                "ROLLBACK_FAILURE",
                                str(c_err),
                            )

        def _evaluate_condition(node: dict[str, Any]) -> tuple[bool, str]:
            """Safe declarative conditional branch check (ZERO eval/exec!)."""
            cond_step = node.get("condition_on_step")
            if not cond_step:
                return True, ""
            ref_nid = step_id_to_node_id.get(str(cond_step), str(cond_step))
            if ref_nid not in outputs_by_node_id:
                return False, f"CONDITION_UNMET:missing_step:{cond_step}"
            prior_out = outputs_by_node_id[ref_nid]
            cond_key = node.get("condition_key")
            if not cond_key:
                return True, ""
            actual_val = prior_out.get(str(cond_key))
            if "condition_equals" in node:
                if actual_val != node["condition_equals"]:
                    return False, f"CONDITION_FALSE:{cond_step}.{cond_key}={actual_val!r}!={node['condition_equals']!r}"
                return True, ""
            if not bool(actual_val):
                return False, f"CONDITION_FALSY:{cond_step}.{cond_key}"
            return True, ""

        # ── Execute by Blueprint ExecutionMode (SINGLE_ACTION | CHAIN | PARALLEL | ADAPTIVE) ──
        if plan_mode == "PARALLEL" and len(action_nodes) > 1:
            # Tiered DAG wave execution (independent ready nodes run concurrently; dependent nodes wait for tier!)
            remaining_nodes: list[tuple[int, dict[str, Any]]] = list(enumerate(action_nodes))
            processed_nodes: set[str] = set()
            halted_parallel = False

            while remaining_nodes:
                if halted_parallel:
                    for _nidx, rem in remaining_nodes:
                        rnid = str(rem["node_id"])
                        failed_action_nodes.add(rnid)
                        trace.append(
                            node_id=rnid,
                            status="SKIPPED",
                            detail="PARALLEL_TIER_HALTED_AFTER_UPSTREAM_FAILURE",
                            recorded_at=now_utc,
                        )
                        disclosed_failures.append(f"DEPENDENCY_FAILED:{rnid}:parallel_wave_halted")
                    break

                ready_tier = [
                    (idx, n)
                    for idx, n in remaining_nodes
                    if all(dep in processed_nodes for dep in action_deps.get(str(n["node_id"]), set()))
                ]
                if not ready_tier:
                    break
                ready_ids = {str(n["node_id"]) for _, n in ready_tier}
                remaining_nodes = [(idx, n) for idx, n in remaining_nodes if str(n["node_id"]) not in ready_ids]

                tier_outcomes: list[tuple[int, dict[str, Any], bool, dict[str, Any] | None, str | None]] = []
                if len(ready_tier) > 1:
                    lifecycle_history.append("WAITING")
                    with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, len(ready_tier))) as pool:
                        fut_map = {
                            pool.submit(_execute_node_with_retries_and_fallback, idx, n): (idx, n)
                            for idx, n in ready_tier
                        }
                        for fut in concurrent.futures.as_completed(fut_map):
                            idx, n = fut_map[fut]
                            ok, row, err = fut.result()
                            tier_outcomes.append((idx, n, ok, row, err))
                    lifecycle_history.append("RUNNING")
                else:
                    idx, n = ready_tier[0]
                    ok, row, err = _execute_node_with_retries_and_fallback(idx, n)
                    tier_outcomes.append((idx, n, ok, row, err))

                # Sort deterministically by topological index before mutating results
                tier_outcomes.sort(key=lambda item: item[0])
                tier_had_failure = False
                for _idx, n, ok, row, err in tier_outcomes:
                    nid = str(n["node_id"])
                    processed_nodes.add(nid)
                    if ok and row is not None:
                        actual_tool_obj = self._tool_registry.get(str(row["tool_name"]))
                        out_payload = row.get("output") if isinstance(row.get("output"), dict) else {}
                        outputs_by_node_id[nid] = out_payload
                        if actual_tool_obj is not None:
                            completed_for_rollback.append((n, actual_tool_obj, dict(n.get("arguments") or {}), out_payload))
                        tool_results.append({k: v for k, v in row.items() if k != "output"})
                    else:
                        tier_had_failure = True
                        failed_action_nodes.add(nid)
                        disclosed_failures.append(str(err or f"S6_TOOL_FAILED:{n['tool_name']}"))
                if tier_had_failure:
                    halted_parallel = True
                    _run_reverse_compensation_rollback()
        else:
            # SINGLE_ACTION, CHAIN, or ADAPTIVE sequential topological execution with branching & replan signaling
            for node_idx, node in enumerate(action_nodes):
                node_id = str(node["node_id"])

                # Dependency failure gate: never execute downstream node if an upstream prerequisite failed/denied!
                failed_prereqs = sorted(action_deps.get(node_id, set()) & failed_action_nodes)
                if failed_prereqs:
                    failed_action_nodes.add(node_id)
                    trace.append(
                        node_id=node_id,
                        status="SKIPPED",
                        detail=f"DEPENDENCY_FAILED:{','.join(failed_prereqs)}",
                        recorded_at=now_utc,
                    )
                    disclosed_failures.append(f"DEPENDENCY_FAILED:{node_id}:upstream={','.join(failed_prereqs)}")
                    continue

                # Declarative conditional branching (CHAIN / ADAPTIVE)
                cond_ok, cond_reason = _evaluate_condition(node)
                if not cond_ok:
                    skipped_action_nodes.add(node_id)
                    trace.append(
                        node_id=node_id,
                        status="SKIPPED",
                        detail=cond_reason,
                        recorded_at=now_utc,
                    )
                    continue

                ok, row, err = _execute_node_with_retries_and_fallback(node_idx, node)
                if ok and row is not None:
                    actual_tool_obj = self._tool_registry.get(str(row["tool_name"]))
                    out_payload = row.get("output") if isinstance(row.get("output"), dict) else {}
                    outputs_by_node_id[node_id] = out_payload
                    if actual_tool_obj is not None:
                        completed_for_rollback.append((node, actual_tool_obj, dict(node.get("arguments") or {}), out_payload))
                    tool_results.append({k: v for k, v in row.items() if k != "output"})

                    # Adaptive feedback signal emitted cleanly by a tool result (strictly gated by H00 -> S4 -> S5!)
                    if (
                        plan_mode == "ADAPTIVE"
                        and bool(out_payload.get("needs_replan"))
                        and isinstance(out_payload.get("replan_steps"), list)
                        and out_payload["replan_steps"]
                    ):
                        adaptive_replan_requested = True
                        adaptive_replan_reason = str(out_payload.get("replan_reason") or f"ADAPTIVE_STEP_SIGNAL:{node_id}")
                        adaptive_replan_steps = [dict(rs) for rs in out_payload["replan_steps"] if isinstance(rs, dict)]
                        break
                else:
                    failed_action_nodes.add(node_id)
                    err_str = str(err or f"S6_TOOL_FAILED:{node['tool_name']}")
                    disclosed_failures.append(err_str)

                    # Adaptive recovery signal on step failure (if plan declared recovery steps)
                    if (
                        plan_mode == "ADAPTIVE"
                        and isinstance(node.get("on_failure_replan_steps"), list)
                        and node["on_failure_replan_steps"]
                        and not any(
                            tag in err_str
                            for tag in ("S6_BOUNDARY_DENIED", "UNLEASED_TOOL", "AUTHORITY_EXCEEDS_LEASE", "S6_NODE_DEFENSE_DENIED")
                        )
                    ):
                        adaptive_replan_requested = True
                        adaptive_replan_reason = f"ADAPTIVE_FAILURE_RECOVERY:{node_id}:{err_str}"
                        adaptive_replan_steps = [dict(rs) for rs in node["on_failure_replan_steps"] if isinstance(rs, dict)]

                    # Run exception-safe reverse-order rollback compensation on real execution failures
                    did_rollback = False
                    if completed_for_rollback and any(
                        tag in err_str
                        for tag in ("S6_TOOL_FAILED", "S6_TOOL_ROLLED_BACK", "INPUT_SCHEMA_INVALID", "OUTPUT_SCHEMA_INVALID")
                    ):
                        _run_reverse_compensation_rollback()
                        did_rollback = True
                    # Halt remaining steps immediately if rollback executed or an adaptive replan was requested!
                    if adaptive_replan_requested or did_rollback:
                        break

        if rolled_back_steps and not rollback_failures and disclosed_failures:
            status = "ROLLED_BACK"
            lifecycle_history.append("FAILED")
        elif disclosed_failures and not tool_results:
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
            lifecycle_history.append("FAILED")
        elif disclosed_failures:
            status = "PARTIAL_SUCCESS"
            lifecycle_history.append("PARTIAL")
        elif skipped_action_nodes and tool_results:
            status = "SUCCESS"
            lifecycle_history.append("COMPLETED")
        else:
            status = "SUCCESS"
            lifecycle_history.append("COMPLETED")

        new_dlq: list[dict[str, Any]] = []
        if self._sandbox_invoker is not None:
            plan_prefix = f"{plan_id}:"
            for d_entry in self._sandbox_invoker.dlq:
                if str(d_entry.idempotency_key).startswith(plan_prefix):
                    new_dlq.append(
                        {
                            "dlq_id": d_entry.dlq_id,
                            "tool_name": d_entry.tool_name,
                            "idempotency_key": d_entry.idempotency_key,
                            "error_code": d_entry.error_code,
                            "error_detail": d_entry.error_detail,
                            "recorded_at": d_entry.recorded_at,
                        }
                    )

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
            execution_mode=plan_mode,
            lifecycle_history=tuple(lifecycle_history),
            rolled_back_steps=tuple(rolled_back_steps),
            dlq_entries=tuple(new_dlq),
            adaptive_replan_requested=adaptive_replan_requested,
            adaptive_replan_reason=adaptive_replan_reason,
            adaptive_replan_steps=tuple(adaptive_replan_steps),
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
        execution_mode: str = "CHAIN",
        lifecycle_history: tuple[str, ...] = (),
        rolled_back_steps: tuple[str, ...] = (),
        dlq_entries: tuple[dict[str, Any], ...] = (),
        adaptive_replan_requested: bool = False,
        adaptive_replan_reason: str | None = None,
        adaptive_replan_steps: tuple[dict[str, Any], ...] = (),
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
            execution_mode=execution_mode,
            lifecycle_history=lifecycle_history,
            rolled_back_steps=rolled_back_steps,
            dlq_entries=dlq_entries,
            adaptive_replan_requested=adaptive_replan_requested,
            adaptive_replan_reason=adaptive_replan_reason,
            adaptive_replan_steps=adaptive_replan_steps,
        )
        # Spec 03 State Ownership Register (C27): H08 appends EXECUTION_TRACE_GRAPH outcome
        from sion_core.runtime.system_specs import enforce_state_access

        enforce_state_access(
            accessor=self.component_id,
            domain_id="EXECUTION_TRACE_GRAPH",
            operation="APPEND",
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
    """S7 — Ratified CB-001 Living Seed Reflection Tool (Mode C Mission Reflection + Living Continuity).

    Embeds the real living SRT-1 Continuity State engine (SeedClassIntelligence/SRT1) inside SION:
      - Maintains versioned Living Continuity Streams (items, relationships, lineage, seeds, branches,
        snapshots, deterministic replay recovery, and SRT1-INV-004..039 post-state validation).
      - Runs conservative 6-trigger push continuity (`check_push`) across all 5 injection points and Gate 8.
      - Operates in `finally` over immutable signed artifacts (SIG-0..SIG-6) + MCO correction markers.
      - NEVER acts as the source of moral/spiritual authority (Original Seed owns that) and NEVER
        mutates banks or doctrine directly.
    """

    component_id: str = S7_SRT1_COMPONENT

    def __init__(
        self,
        *,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry,
        constitution_version: str,
        policy_digest: str,
        srt1_db_path: str = ":memory:",
    ) -> None:
        self._signer = signer
        self._key_registry = key_registry
        self._constitution_version = constitution_version
        self._policy_digest = policy_digest
        self._engine = SRT1(db_path=srt1_db_path, snapshot_every=5)

    @property
    def engine(self) -> SRT1:
        return self._engine

    def bind_continuity_db(self, db_path: str) -> None:
        """Bind living SRT-1 continuity storage to a durable SQLite WAL database path."""
        if getattr(self._engine.store, "path", None) == db_path:
            return
        old = self._engine
        self._engine = SRT1(db_path=db_path, snapshot_every=5)
        try:
            old.close()
        except Exception:  # noqa: BLE001
            pass

    def close(self) -> None:
        self._engine.close()

    def create_continuity_stream(self, title: str | None = None) -> str:
        return self._engine.create_stream(title)

    def observe_continuity_event(
        self,
        stream_id: str,
        content: str,
        *,
        source_type: str = "USER_INPUT",
        external_source_id: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> SRT1Result:
        ev = SRT1SourceEvent(
            content=content,
            source_type=source_type,
            stream_id=stream_id,
            external_source_id=external_source_id,
            source_metadata=metadata,
        )
        return self._engine.observe(ev, stream_id=stream_id)

    def check_push_continuity(self, stream_id: str, draft_text: str) -> dict[str, Any] | None:
        return self._engine.check_push(stream_id, draft_text)

    def get_living_state(self, stream_id: str, scope: list[str] | None = None) -> dict[str, Any]:
        return self._engine.get_state(stream_id, scope=scope)

    def get_continuity_context(self, stream_id: str, task: str, **options: Any) -> dict[str, Any]:
        return self._engine.get_context(stream_id, task, **options)

    def reclaim_continuity_target(self, stream_id: str, target: str, *, commit: bool = True) -> dict[str, Any]:
        return self._engine.reclaim(stream_id, target, commit=commit)

    def recover_continuity(self, stream_id: str) -> dict[str, Any]:
        return self._engine.recover(stream_id)

    def verify_continuity(self, stream_id: str, target: str | None = None) -> dict[str, Any]:
        return self._engine.verify(stream_id, target=target)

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
        stream_id: str | None = None,
        draft_text: str | None = None,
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

        # Live SRT-1 conservative push continuity check against active living stream!
        if stream_id and draft_text:
            try:
                push_pkt = self._engine.check_push(stream_id, draft_text)
                if push_pkt:
                    drift_reasons.extend(f"SRT1_PUSH:{r}" for r in push_pkt.get("reasons", ()))
            except KeyError:
                pass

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
        # Spec 03 State Ownership Register (C27): S7 SRT-1 appends SRT1_CONTINUITY_STREAM
        from sion_core.runtime.system_specs import enforce_state_access

        enforce_state_access(
            accessor=self.component_id,
            domain_id="SRT1_CONTINUITY_STREAM",
            operation="APPEND",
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
        stream_id: str | None = None,
    ) -> tuple[bool, str]:
        """Portable SRT-1 continuity check for external LLM responses (Gate 8 of 8-Gate Return Filter)."""
        from sion_core.runtime.seedflow_kernel import IntentAnchorGuard
        from sion_core.signal_analysis import normalize_signal_text

        norm_out = normalize_signal_text(llm_output)
        if not norm_out or len(norm_out) < 12:
            return False, "SRT1_EMPTY_OR_DEGENERATE_OUTPUT"

        # CRITICAL: Run live SRT-1 push check FIRST (unconditionally!) before lexical overlap early-return,
        # so SUPERSEDED_RESURFACED & CONSTRAINT_AT_RISK can NEVER be bypassed by low-overlap tool calls!
        if stream_id:
            try:
                push_pkt = self._engine.check_push(stream_id, norm_out)
                if push_pkt:
                    blocking = [
                        r
                        for r in push_pkt.get("reasons", ())
                        if r in {"SUPERSEDED_RESURFACED", "CONSTRAINT_AT_RISK", "REPEATED_CORRECTIONS", "INTENT_DEPARTURE"}
                    ]
                    if blocking:
                        return False, f"SRT1_PUSH_CONTINUITY_VIOLATION:{','.join(blocking)}"
            except KeyError:
                pass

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
        stream_id: str | None = None,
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

        # 4. Record mission reflection trace into living SRT-1 continuity stream & verify replay integrity!
        living_version = 0
        if stream_id:
            try:
                out_status = outcome_envelope.payload.get("status") if outcome_envelope is not None else "NO_EXECUTION"
                reasoning_line = (
                    f"REASONING: Mission {mission_id} reflected at S7 with outcome={out_status}, "
                    f"drift_count={len(drift_findings)}, false_completion={bool(false_completion_reasons)} "
                    f"| | attribution_preserved={not bool(drift_findings)} | handoff_to_s8_memory"
                )
                self.observe_continuity_event(
                    stream_id,
                    reasoning_line,
                    source_type="SYSTEM_EVENT",
                    external_source_id=f"s7_reflect:{mission_id}",
                )
                ver = self._engine.verify(stream_id)
                living_version = int(ver.get("state_version", 0))
                if not ver.get("ok"):
                    drift_findings.append(
                        {"stage": "S7_SRT1", "drift_code": f"SRT1_REPLAY_INTEGRITY:{';'.join(ver.get('problems', ()))}"}
                    )
            except KeyError:
                pass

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
            srt1_stream_id=stream_id,
            srt1_state_version=living_version,
        )
        # Spec 03 State Ownership Register (C27): S7 SRT-1 appends SRT1_CONTINUITY_STREAM
        from sion_core.runtime.system_specs import enforce_state_access

        enforce_state_access(
            accessor=self.component_id,
            domain_id="SRT1_CONTINUITY_STREAM",
            operation="APPEND",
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


# ── S8: Memory Organ (4-Layer Memory Pyramid + 6-Gate Enforcement + Griot) ─


class MemorySystemOrgan:
    """S8 — Validated, MergeLease-gated 4-Layer Memory Pyramid (SIG-7) + Offline S9/S10 Handoff.

    4 Layers:
      1. Reflex Memory        — volatile in-memory working awareness (never auto-persisted)
      2. Regenerative Memory  — long-term validated cross-session intelligence
      3. Lineage Index        — immutable provenance & evolution graph
      4. Signature Anchor     — permanent Ed25519 cryptographic integrity anchor (NEVER sha256-only)
    """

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
        self._reflex_entries: dict[str, ReflexMemoryEntry] = {}
        self._regenerative_memory: list[dict[str, Any]] = []
        self._regenerative_records: list[RegenerativeMemoryRecord] = []
        self._lineage_index: dict[str, tuple[str, ...]] = {}
        self._lineage_entries: list[LineageIndexEntry] = []
        self._signature_anchors: list[SignatureAnchorEntry] = []
        self.griot = GriotEngine(signer=signer, key_registry=core.key_registry)
        self._griot_wisdom_archive: list[dict[str, Any]] = []
        self._offline_handoff_queue: list[HarnessContractEnvelope] = []
        self._trusted_historical_s8_keys: dict[str, set[str]] = {}

    @property
    def griot_records(self) -> tuple[GriotNarrativeRecord, ...]:
        """Read-only SIG-7 Griot narrative & contextual continuity records."""
        return self.griot.narrative_records

    @property
    def regenerative_records(self) -> tuple[dict[str, Any], ...]:
        return tuple(self._regenerative_memory)

    @property
    def regenerative_memory(self) -> tuple[dict[str, Any], ...]:
        return tuple(self._regenerative_memory)

    @property
    def lineage_entries(self) -> tuple[LineageIndexEntry, ...]:
        return tuple(self._lineage_entries)

    @property
    def signature_anchors(self) -> tuple[SignatureAnchorEntry, ...]:
        return tuple(self._signature_anchors)

    # ── Layer 1: Reflex Memory (Volatile Short-Term) ─────────────────────────

    def store_reflex(
        self,
        session_id: str,
        content: Any,
        context_type: str = "working_memory",
        tags: list[str] | None = None,
    ) -> ReflexMemoryEntry:
        entry = ReflexMemoryEntry(
            entry_id=generate_reflex_entry_id(),
            session_id=session_id,
            context_type=context_type,
            content=content,
            tags=list(tags or []),
        )
        if len(self._reflex_entries) >= 5000:
            oldest_keys = list(self._reflex_entries.keys())[:1000]
            for k in oldest_keys:
                self._reflex_entries.pop(k, None)
        self._reflex_entries[entry.entry_id] = entry
        return entry

    def get_reflex(self, session_id: str) -> list[ReflexMemoryEntry]:
        return [e for e in self._reflex_entries.values() if e.session_id == session_id]

    def clear_reflex(self, session_id: str | None = None) -> int:
        if session_id is None:
            count = len(self._reflex_entries)
            self._reflex_entries.clear()
            return count
        to_remove = [eid for eid, e in self._reflex_entries.items() if e.session_id == session_id]
        for eid in to_remove:
            self._reflex_entries.pop(eid, None)
        return len(to_remove)

    # ── Lifecycle A: Pre-Run Injection (Before S1) ───────────────────────────

    def pre_run_injection(
        self,
        session_id: str,
        *,
        query: str = "",
        domains: tuple[str, ...] = (),
        constraints: tuple[str, ...] | list[str] = (),
        limit: int = 10,
    ) -> PreRunInjection:
        retrieved_reflex = [e.to_dict() for e in self.get_reflex(session_id)]
        retrieved_regen: list[dict[str, Any]] = []
        seen_ids: set[str] = set()
        query_terms = {w.lower() for w in query.split() if len(w) >= 4}
        dom_set = {d.lower() for d in domains}

        for rec in self._regenerative_memory:
            rec_id = str(rec.get("commit_id") or rec.get("record_id") or rec.get("mission_id") or "")
            rec_domains = {str(d).lower() for d in (rec.get("domains") or ())}
            haystack = str(rec).lower()
            domain_hit = bool(dom_set and (dom_set & rec_domains))
            query_hit = bool(query_terms and any(t in haystack for t in query_terms))
            if (domain_hit or query_hit) and rec_id not in seen_ids:
                retrieved_regen.append(dict(rec))
                seen_ids.add(rec_id)
                if len(retrieved_regen) >= limit:
                    break

        return PreRunInjection(
            injection_id=generate_pre_run_injection_id(),
            session_id=session_id,
            retrieved_reflex=retrieved_reflex,
            retrieved_regenerative=retrieved_regen,
            constraints_enforced=[str(c) for c in constraints],
            context_assembled=True,
        )

    # ── Lifecycle B: Mid-Run Injection (Via SRT-1) ───────────────────────────

    def mid_run_injection(
        self,
        session_id: str,
        *,
        drift_detected: bool = False,
        lessons: list[str] | None = None,
    ) -> MidRunInjection:
        clean_lessons = [str(x) for x in (lessons or ()) if str(x).strip()]
        return MidRunInjection(
            injection_id=generate_mid_run_injection_id(),
            session_id=session_id,
            drift_detected=bool(drift_detected),
            lessons_injected=clean_lessons if drift_detected else [],
            course_corrected=bool(drift_detected and clean_lessons),
        )

    # ── 6-Gate Ordered Pyramid Commit (Gatekeeper->Validate->Sanitize->Structure->Sign->Lock) ──

    def commit_pyramid_record(
        self,
        *,
        session_id: str,
        content: dict[str, Any],
        author: str,
        validated: bool,
        pattern_tags: list[str] | tuple[str, ...] | None = None,
        origin: str = "mission_execution",
        related_ids: list[str] | tuple[str, ...] | None = None,
        sig_chain: tuple[str, ...] | list[str] = (),
        now_utc: str | None = None,
    ) -> tuple[RegenerativeMemoryRecord, LineageIndexEntry, SignatureAnchorEntry, tuple[str, ...]]:
        """Execute all 6 ordered SRT-1 Memory Pyramid gates and anchor Layer 4 with real Ed25519."""
        gates: list[str] = []

        # Gate 1: Gatekeeper — anonymous writes refused
        if not str(session_id or "").strip() or not str(author or "").strip():
            raise GatekeeperRefusal("S8 Memory Pyramid Gate 1 refused anonymous write (missing session_id or author).")
        gates.append("gatekeeper")

        # Memory Principle 2: unverified execution != memory
        if not validated:
            raise UnvalidatedExecutionError(
                f"S8 Memory Pyramid refused unvalidated commit for session {session_id!r}."
            )

        # Gate 2: Validate — empty content refused
        if content is None or (isinstance(content, (dict, list, str)) and len(content) == 0):
            raise ValidationFailed("S8 Memory Pyramid Gate 2 refused empty content.")
        gates.append("validate")

        # Gate 4/3 structural boundary: reject raw unstructured strings before sanitization
        if isinstance(content, str) or not isinstance(content, dict):
            raise UnstructuredContentError("S8 Memory Pyramid Gate 4 refused raw unstructured content (dict required).")

        # Gate 3: Sanitize — remove None/empty noise & block null-byte injection
        sanitized = sanitize_memory_payload(content)
        if not sanitized:
            raise ValidationFailed("S8 Memory Pyramid Gate 3 sanitized content down to empty payload.")
        gates.append("sanitize")

        # Gate 4: Structure — encode canonical RegenerativeMemoryRecord + LineageIndexEntry
        structured = dict(sanitized)
        gates.append("structure")

        rec = RegenerativeMemoryRecord(
            record_id=generate_regenerative_record_id(),
            session_id=str(session_id),
            content=structured,
            author=str(author),
            validated=True,
            pattern_tags=[str(t) for t in (pattern_tags or ())],
            created_at=now_utc or "",
        )
        if not rec.created_at:
            rec = RegenerativeMemoryRecord(
                record_id=rec.record_id,
                session_id=rec.session_id,
                content=rec.content,
                author=rec.author,
                validated=rec.validated,
                pattern_tags=rec.pattern_tags,
            )

        lineage_entry = LineageIndexEntry(
            lineage_id=generate_lineage_id(),
            subject_id=rec.record_id,
            origin=origin,
            related_ids=[str(x) for x in (related_ids or ())],
            evolution_history=[f"committed by {author} at {rec.created_at}"],
            author=str(author),
            sig_chain=[str(s) for s in sig_chain],
            created_at=rec.created_at,
        )

        # Gate 5: Sign — real Ed25519 Layer 4 SignatureAnchorEntry using S8_MEMORY_COMPONENT signer
        anchor = sign_memory_anchor(
            record=rec,
            author=str(author),
            signer=self._signer,
            sig_chain=sig_chain,
            now_utc=rec.created_at,
        )
        gates.append("sign")

        # Gate 6: Lock — append-only immutable lock into Layers 2, 3, and 4
        self._regenerative_records.append(rec)
        self._lineage_entries.append(lineage_entry)
        self._signature_anchors.append(anchor)
        gates.append("lock")

        return rec, lineage_entry, anchor, tuple(gates)

    def verify_signature_anchor(self, anchor: SignatureAnchorEntry) -> bool:
        """Verify Ed25519 signature of a Layer 4 SignatureAnchorEntry against SION's trusted OrganKeyRegistry
        (or externally pinned historical S8 keys hydrated from verified cold-restart storage).
        """
        return verify_memory_anchor(
            anchor,
            key_registry=self._core.key_registry,
            expected_component_id=S8_MEMORY_COMPONENT,
            trusted_historical_keys=self._trusted_historical_s8_keys,
        )

    def pyramid_status(self) -> dict[str, int]:
        return {
            "reflex_entries": len(self._reflex_entries),
            "regenerative_records": len(self._regenerative_memory),
            "lineage_entries": len(self._lineage_entries),
            "signature_anchors": len(self._signature_anchors),
            "griot_records": len(self._griot_wisdom_archive),
        }

    def hydrate_from_verified_records(
        self,
        *,
        regenerative: tuple[dict[str, Any], ...] = (),
        lineage: tuple[dict[str, Any], ...] = (),
        griot: tuple[dict[str, Any], ...] = (),
        griot_primordial_truths: tuple[dict[str, Any], ...] = (),
        lineage_entries: tuple[dict[str, Any], ...] = (),
        signature_anchors: tuple[dict[str, Any], ...] = (),
        trusted_historical_s8_keys: dict[str, set[str]] | None = None,
    ) -> int:
        """Restore cryptographically verified S8 memory pyramid records on cold organism startup."""
        if trusted_historical_s8_keys:
            for kid, pks in trusted_historical_s8_keys.items():
                self._trusted_historical_s8_keys.setdefault(kid, set()).update(pks)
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
        existing_le_ids = {e.lineage_id for e in self._lineage_entries}
        for le_dict in lineage_entries:
            lid = str(le_dict.get("lineage_id") or "")
            if lid and lid not in existing_le_ids:
                self._lineage_entries.append(LineageIndexEntry.from_dict(le_dict))
                existing_le_ids.add(lid)
        existing_anc_ids = {a.anchor_id for a in self._signature_anchors}
        for anc_dict in signature_anchors:
            aid = str(anc_dict.get("anchor_id") or "")
            if aid and aid not in existing_anc_ids:
                self._signature_anchors.append(SignatureAnchorEntry.from_dict(anc_dict))
                existing_anc_ids.add(aid)
        if griot_primordial_truths:
            self.griot.hydrate_primordial_truths(griot_primordial_truths)
        griot_restored = self.griot.hydrate_verified_records(
            griot,
            trusted_historical_s8_keys=trusted_historical_s8_keys,
        )
        # Only append cryptographically verified GriotNarrativeRecord snapshots into _griot_wisdom_archive!
        existing_griot_record_ids = {
            r.get("record_id") or r.get("wisdom_id") for r in self._griot_wisdom_archive
        }
        for verified_rec in self.griot.narrative_records:
            if verified_rec.record_id not in existing_griot_record_ids:
                self._griot_wisdom_archive.append(verified_rec.to_dict())
                existing_griot_record_ids.add(verified_rec.record_id)
        return griot_restored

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

        # Layer 1: Bounded volatile reflex snapshot (ring-buffer cap 5000) for session awareness
        reflex_entry = self.store_reflex(
            session_id=mission_id,
            content={
                "mission_id": mission_id,
                "outcome_status": outcome_envelope.payload.get("status") if outcome_envelope else "NO_EXECUTION",
                "creator_attribution": creator_attribution.to_dict(),
                "recorded_at": now_utc,
            },
            context_type="mission_snapshot",
            tags=[str(d) for d in domains],
        )
        reflex_id = reflex_entry.entry_id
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
        # Spec 08 Memory Boundary Specification (C26): enforce separated store writer + substantive validation + H01 governance + MergeLease
        from sion_core.runtime.system_specs import enforce_memory_boundary

        enforce_memory_boundary(
            writer_component=self.component_id,
            target_layer="REGENERATIVE",
            has_substantive_validation=bool(ref_p.get("intent_fidelity_verified") and not ref_p.get("false_completion_detected")),
            has_governance_decision=bool(gov_s8_permitted),
            has_merge_lease=merge_lease_env is not None,
        )
        gates_passed.extend(["SIGN_MERGE_LEASE_AUTHORIZED", "LOCK_IMMUTABLE_LINEAGE"])

        commit_id = f"mem_{secrets.token_hex(8)}"
        sig_7_id = f"SIG-7:{commit_id}"
        full_chain = sig_chain + (sig_7_id,)

        # Commit through the real 4-Layer Memory Pyramid (Layers 2, 3, and Ed25519 Layer 4 Signature Anchor!)
        _pyr_rec, pyr_lineage, pyr_anchor, _pyr_gates = self.commit_pyramid_record(
            session_id=mission_id,
            content={
                "commit_id": commit_id,
                "sig_id": sig_7_id,
                "merge_lease_id": merge_lease_env.contract_id,
                **structured_payload,
            },
            author=creator_attribution.creator_id,
            validated=True,
            pattern_tags=list(domains),
            origin=creator_attribution.origin_seed_id,
            related_ids=[outcome_envelope.contract_id, reflection_envelope.contract_id],
            sig_chain=full_chain,
            now_utc=now_utc,
        )

        self._regenerative_memory.append(
            {
                "commit_id": commit_id,
                "record_id": _pyr_rec.record_id,
                "lineage_id": pyr_lineage.lineage_id,
                "signature_anchor_id": pyr_anchor.anchor_id,
                "sig_id": sig_7_id,
                "merge_lease_id": merge_lease_env.contract_id,
                **structured_payload,
            }
        )
        self._lineage_index[mission_id] = full_chain
        griot_rec = self.griot.preserve_context(
            mission_id=mission_id,
            domains=domains,
            creator_attribution=creator_attribution,
            contributor_context=(
                f"Mission originated by {creator_attribution.creator_display_name} "
                f"({creator_attribution.creator_id}) under Original Seed {creator_attribution.origin_seed_id}."
            ),
            origin_circumstances=(
                f"Verified S0-S8 execution outcome {outcome_envelope.contract_id} "
                f"and S7 reflection {reflection_envelope.contract_id} across domains {list(domains)}."
            ),
            cultural_and_narrative_meaning=(
                str(outcome_envelope.payload.get("user_response") or "").strip()
                or f"Verified mission {mission_id} preserving Original Seed lineage and human context."
            ),
            epistemic_category="verified_event",
            decontextualization_warnings=(
                f"Preserve attribution to {creator_attribution.creator_display_name} "
                f"({creator_attribution.origin_seed_id}) and mission scope ({', '.join(domains)}) "
                "before reusing or evolving this knowledge.",
            ),
            linked_regenerative_record_ids=(_pyr_rec.record_id, commit_id),
            lineage_sig_chain=full_chain,
            signature_anchor_id=pyr_anchor.anchor_id,
            sig_id=sig_7_id,
            now_utc=now_utc,
        )
        self._griot_wisdom_archive.append(griot_rec.to_dict())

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
            signature_anchor_id=pyr_anchor.anchor_id,
            lineage_entry_id=pyr_lineage.lineage_id,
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
