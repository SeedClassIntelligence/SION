"""Phase 2 — Canonical C01-C33 Contract Registry, Content SeamValidator,
Pluggable H03 SeedFlow Socket, C16 Tool Eligibility Gate, and Append-Only Trace.

Governed strictly by:
  - SCIA / SION Master Architectural Tree (2026-12-17)
  - 11_sion_scia_unified_collection/02_CONTRACTS_C01-C33/HARNESS_CONTRACT_MATRIX.csv
  - 11_sion_scia_unified_collection/08_FRESH_CONTRACT_ACCEPTANCE/00_FRESH_ACCEPTANCE_REPORT.md

Normative Live Sequence Enforced in Code:
  C01 -> C02 -> C03 -> C05 -> C06 -> C07 -> C08 -> C09 -> C10 -> C11 -> C12 ->
  C13 -> C15 (Immutable Plan) -> C14 (Exact-Version Approval) ->
  C16 (Per-Action Eligibility: availability != permission) -> C17 (Dispatch) ->
  C20 -> C21 -> C22 -> C24 -> C25
"""
from __future__ import annotations

import secrets
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Callable, Mapping

from sion_core.contracts import OriginalSeedEnvelope
from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, canonical_digest
from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.contracts import (
    H00_MASTER_COMPONENT,
    H01_GOVERNANCE_COMPONENT,
    H02_INTAKE_COMPONENT,
    H03_SEEDFLOW_COMPONENT,
    H04_HANDOFF_COMPONENT,
    H05_CSS_REGISTRY_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    H08_EXECUTION_COMPONENT,
    EpistemologicalPackage,
    HarnessContractEnvelope,
    HarnessContractError,
    seal_harness_contract,
    verify_harness_contract,
)


_AUTH_RANK = {"A0": 0, "A1": 1, "A2": 2, "A3": 3, "A4": 4}
_EXPECTED_SF_IDS = frozenset(f"SF-{i:02d}" for i in range(1, 44))


# ── 1. Canonical C01-C33 Contract Registry ──────────────────────────────────


@dataclass(frozen=True)
class ContractDefinition:
    """Canonical metadata for one contract in the reconciled SCIA C01-C33 catalog
    (HARNESS_CONTRACT_MATRIX.csv + 01_SHARED_REQUIREMENTS.md + Founder U4/U8 rulings).
    """

    contract_id: str
    name: str
    owning_harness: str
    producer: str
    consumer: str
    acceptance_verdict: str  # ACCEPT_FULL | ACCEPT_CLARIFY | HOLD_LITERAL_SEQUENCE
    runtime_types: tuple[str, ...]
    normative_note: str
    validator: str = H01_GOVERNANCE_COMPONENT
    disposition: str = "COMPLETE_UNDER_JULY"
    mutability_class: str = "IMMUTABLE_SEALED"  # IMMUTABLE_SEALED | APPEND_ONLY | CONTROLLED_MUTABLE_THEN_SEALED
    legal_next_or_loop: tuple[str, ...] = ()
    required_payload_fields: tuple[str, ...] = ()
    allowed_producers: frozenset[str] = frozenset()
    allowed_consumers: frozenset[str] = frozenset()


C01_TO_C33_REGISTRY: Mapping[str, ContractDefinition] = MappingProxyType(
    {
    "C01": ContractDefinition(
        "C01", "Raw Intake Contract", "H02", H02_INTAKE_COMPONENT, H02_INTAKE_COMPONENT,
        "ACCEPT_CLARIFY", ("IntakeSubmission", "SeedOriginRecord"),
        "SION Greeter internal role receives raw input; never bypasses intake to execution.",
        validator=H02_INTAKE_COMPONENT, disposition="CORRECT_AND_COMPLETE", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C02", "C04"), required_payload_fields=("raw_input", "creator_id"),
        allowed_producers=frozenset({H02_INTAKE_COMPONENT, H00_MASTER_COMPONENT}),
        allowed_consumers=frozenset({H02_INTAKE_COMPONENT, H01_GOVERNANCE_COMPONENT}),
    ),
    "C02": ContractDefinition(
        "C02", "SeedPacket Contract", "H02", H02_INTAKE_COMPONENT, H03_SEEDFLOW_COMPONENT,
        "ACCEPT_FULL", ("CognitiveHandoffPackage",),
        "Confirmed IntentLock + immutable CognitiveHandoffPackage with SIG-0.",
        validator=H04_HANDOFF_COMPONENT, disposition="CORRECT_AND_COMPLETE", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C03", "C04"), required_payload_fields=("locked_intent", "normalized_intent", "origin_seed_id", "origin_digest"),
        allowed_producers=frozenset({H02_INTAKE_COMPONENT}),
        allowed_consumers=frozenset({H03_SEEDFLOW_COMPONENT, H04_HANDOFF_COMPONENT}),
    ),
    "C03": ContractDefinition(
        "C03", "SeedFlow Stage Contract", "H03", H03_SEEDFLOW_COMPONENT, H03_SEEDFLOW_COMPONENT,
        "ACCEPT_FULL", ("ProcessorReceipt",),
        "All 43 deterministic methods (13/17/13) with unique receipts; zero LLM brain (Founder U4).",
        validator=H03_SEEDFLOW_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C03", "C04", "C05"), required_payload_fields=("processor_id",),
        allowed_producers=frozenset({H03_SEEDFLOW_COMPONENT}),
        allowed_consumers=frozenset({H03_SEEDFLOW_COMPONENT, H04_HANDOFF_COMPONENT}),
    ),
    "C04": ContractDefinition(
        "C04", "Clarification Contract", "H02", H02_INTAKE_COMPONENT, H02_INTAKE_COMPONENT,
        "ACCEPT_FULL", ("LoopReentryContract",),
        "Explicit human clarification loop; timeout never implies consent.",
        validator=H02_INTAKE_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C02", "C03"), required_payload_fields=("question",),
        allowed_producers=frozenset({H02_INTAKE_COMPONENT, H00_MASTER_COMPONENT, H03_SEEDFLOW_COMPONENT}),
        allowed_consumers=frozenset({H02_INTAKE_COMPONENT, H00_MASTER_COMPONENT}),
    ),
    "C05": ContractDefinition(
        "C05", "Cognitive Completion Contract", "H03", H03_SEEDFLOW_COMPONENT, H04_HANDOFF_COMPONENT,
        "ACCEPT_FULL", ("EpistemologicalPackage",),
        "Completion evidence verified by 43 receipts; grants no tool or asset authority.",
        validator=H04_HANDOFF_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C06", "C31"), required_payload_fields=("processor_count", "processor_receipts", "ucs", "vrm", "eri"),
        allowed_producers=frozenset({H03_SEEDFLOW_COMPONENT}),
        allowed_consumers=frozenset({H04_HANDOFF_COMPONENT}),
    ),
    "C06": ContractDefinition(
        "C06", "Cognitive Handoff Contract", "H04", H04_HANDOFF_COMPONENT, H06_SEEDLINK_COMPONENT,
        "ACCEPT_CLARIFY", ("FrozenHandoffReceipt", "EpistemologicalPackage"),
        "Founder U8 ratified: H04 Handoff owns emitting downstream SeedLinkHandoffPackage to H06 SeedLink (distinct from upstream C02 CognitiveHandoffPackage).",
        validator=H04_HANDOFF_COMPONENT, disposition="CORRECT_AND_COMPLETE", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C07", "C31"), required_payload_fields=("receipt_id", "from_state", "to_state", "wrapped_content_digest"),
        allowed_producers=frozenset({H04_HANDOFF_COMPONENT}),
        allowed_consumers=frozenset({H06_SEEDLINK_COMPONENT}),
    ),
    "C07": ContractDefinition(
        "C07", "Capability Request Contract", "H06", H06_SEEDLINK_COMPONENT, H05_CSS_REGISTRY_COMPONENT,
        "ACCEPT_CLARIFY", ("RegistryAccessAuthorization",),
        "Bounded need-based query owned strictly by H06 SeedLink; H04 Handoff never queries CSS or selects.",
        validator=H05_CSS_REGISTRY_COMPONENT, disposition="CLARIFY_OWNER", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C08",), required_payload_fields=("authorization_id", "requester_harness", "allowed_operations"),
        allowed_producers=frozenset({H06_SEEDLINK_COMPONENT, H00_MASTER_COMPONENT}),
        allowed_consumers=frozenset({H05_CSS_REGISTRY_COMPONENT}),
    ),
    "C08": ContractDefinition(
        "C08", "Capability Resolution Contract", "H05", H05_CSS_REGISTRY_COMPONENT, H06_SEEDLINK_COMPONENT,
        "ACCEPT_CLARIFY", ("ModularCompetenceRecord",),
        "CSS exposes eligible admitted assets only; CSS never decides mission selection or activates experts.",
        validator=H05_CSS_REGISTRY_COMPONENT, disposition="CLARIFY_BOUNDARY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C09",), required_payload_fields=("module_id",),
        allowed_producers=frozenset({H05_CSS_REGISTRY_COMPONENT}),
        allowed_consumers=frozenset({H06_SEEDLINK_COMPONENT}),
    ),
    "C09": ContractDefinition(
        "C09", "Capability Assembly Contract", "H06", H06_SEEDLINK_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT,
        "ACCEPT_FULL", ("SeedLinkExecutionStack",),
        "REUSE -> COMPOSE -> CONSTRUCT sealed ActiveIntelligenceStack with 4-organ DNA.",
        validator=H04_HANDOFF_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C10", "C11", "C12"), required_payload_fields=("coupled_entries", "four_organ_dna_verified", "fit_score"),
        allowed_producers=frozenset({H06_SEEDLINK_COMPONENT}),
        allowed_consumers=frozenset({H07_EXPERT_RUNTIME_COMPONENT, H04_HANDOFF_COMPONENT}),
    ),
    "C10": ContractDefinition(
        "C10", "Know-How Invocation Contract", "H07", H07_EXPERT_RUNTIME_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT,
        "ACCEPT_FULL", ("UnifiedIntelligencePackage",),
        "Bounded internal know-how cognition; never grants tool execution leases.",
        validator=H07_EXPERT_RUNTIME_COMPONENT, disposition="RETAIN_WITH_BOUNDARIES", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C11", "C12"), required_payload_fields=(),
        allowed_producers=frozenset({H07_EXPERT_RUNTIME_COMPONENT}),
        allowed_consumers=frozenset({H07_EXPERT_RUNTIME_COMPONENT}),
    ),
    "C11": ContractDefinition(
        "C11", "Expert Result Contract", "H07", H07_EXPERT_RUNTIME_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT,
        "ACCEPT_CLARIFY", ("UnifiedIntelligencePackage",),
        "Attributable evidence-backed expert findings routed to Expert Runtime synthesis (never SeedLink).",
        validator=H07_EXPERT_RUNTIME_COMPONENT, disposition="CORRECT_ROUTING", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C12", "C13"), required_payload_fields=("integrated_solution",),
        allowed_producers=frozenset({H07_EXPERT_RUNTIME_COMPONENT}),
        allowed_consumers=frozenset({H07_EXPERT_RUNTIME_COMPONENT}),
    ),
    "C12": ContractDefinition(
        "C12", "Synthesis Contract", "H07", H07_EXPERT_RUNTIME_COMPONENT, H08_EXECUTION_COMPONENT,
        "ACCEPT_CLARIFY", ("UnifiedIntelligencePackage",),
        "Expert Runtime synthesizes while preserving dissent; never grants action authority.",
        validator=H04_HANDOFF_COMPONENT, disposition="CLARIFY_OWNER", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C13", "C15"), required_payload_fields=("integrated_solution", "key_reasoning_paths"),
        allowed_producers=frozenset({H07_EXPERT_RUNTIME_COMPONENT}),
        allowed_consumers=frozenset({H08_EXECUTION_COMPONENT, H04_HANDOFF_COMPONENT}),
    ),
    "C13": ContractDefinition(
        "C13", "Execution Proposal Contract", "H07", H07_EXPERT_RUNTIME_COMPONENT, H08_EXECUTION_COMPONENT,
        "ACCEPT_FULL", ("UnifiedIntelligencePackage", "GovernanceS5Request"),
        "Recommendation feeds immutable C15 plan before C14 approval.",
        validator=H01_GOVERNANCE_COMPONENT, disposition="CORRECT_ORDER_AND_OWNER", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C15",), required_payload_fields=("recommended_steps",),
        allowed_producers=frozenset({H07_EXPERT_RUNTIME_COMPONENT}),
        allowed_consumers=frozenset({H08_EXECUTION_COMPONENT, H01_GOVERNANCE_COMPONENT}),
    ),
    "C14": ContractDefinition(
        "C14", "Approved Execution Contract", "H01", H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT,
        "ACCEPT_CLARIFY", ("ExecutionLease", "GovernanceS5Decision"),
        "Exact-version Governance/Human approval bound strictly to immutable C15 plan_digest.",
        validator=H01_GOVERNANCE_COMPONENT, disposition="CORRECT_AND_COMPLETE", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C16",), required_payload_fields=("lease_id", "permitted_tools", "expires_at"),
        allowed_producers=frozenset({H01_GOVERNANCE_COMPONENT}),
        allowed_consumers=frozenset({H08_EXECUTION_COMPONENT, H00_MASTER_COMPONENT}),
    ),
    "C15": ContractDefinition(
        "C15", "ExecutionGraph Contract", "H08", H08_EXECUTION_COMPONENT, H01_GOVERNANCE_COMPONENT,
        "HOLD_LITERAL_SEQUENCE", ("ExecutionPlanPackage", "ExecutionTraceGraph"),
        "Normative order C13 -> C15 immutable plan -> C14 approval; trace append-only & separate.",
        validator=H04_HANDOFF_COMPONENT, disposition="CORRECT_ORDER_AND_MUTABILITY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C14",), required_payload_fields=("plan_id", "plan_version", "plan_digest", "nodes", "edges"),
        allowed_producers=frozenset({H08_EXECUTION_COMPONENT}),
        allowed_consumers=frozenset({H01_GOVERNANCE_COMPONENT, H04_HANDOFF_COMPONENT, H08_EXECUTION_COMPONENT}),
    ),
    "C16": ContractDefinition(
        "C16", "Tool Eligibility Contract", "H08", H08_EXECUTION_COMPONENT, H08_EXECUTION_COMPONENT,
        "ACCEPT_FULL", ("ToolEligibilityRecord",),
        "Per-action eligibility + authorization check: availability != permission.",
        validator=H01_GOVERNANCE_COMPONENT, disposition="CORRECT_AUTHORITY_CLASSIFICATION", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C17", "C30"), required_payload_fields=("eligibility_id", "tool_name", "eligible_to_execute"),
        allowed_producers=frozenset({H08_EXECUTION_COMPONENT}),
        allowed_consumers=frozenset({H08_EXECUTION_COMPONENT}),
    ),
    "C17": ContractDefinition(
        "C17", "Tool Invocation Contract", "H08", H08_EXECUTION_COMPONENT, H08_EXECUTION_COMPONENT,
        "ACCEPT_CLARIFY", ("ExecutionReceipt",),
        "SION Executor internal role dispatches approved plan nodes via ToolInvoker/ToolChain.",
        validator=H08_EXECUTION_COMPONENT, disposition="CORRECT_CALL_PATH", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C20", "C21", "C22", "C30"), required_payload_fields=(),
        allowed_producers=frozenset({H08_EXECUTION_COMPONENT}),
        allowed_consumers=frozenset({H08_EXECUTION_COMPONENT}),
    ),
    "C18": ContractDefinition(
        "C18", "Agent Invocation Contract", "H07", H07_EXPERT_RUNTIME_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT,
        "ACCEPT_FULL", ("UnifiedIntelligencePackage",),
        "Bounded delegated external agent invocation (e.g. read-only BIONETIKS); never outer loop.",
        validator=H01_GOVERNANCE_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C11", "C20", "C22"), required_payload_fields=(),
        allowed_producers=frozenset({H07_EXPERT_RUNTIME_COMPONENT}),
        allowed_consumers=frozenset({H07_EXPERT_RUNTIME_COMPONENT}),
    ),
    "C19": ContractDefinition(
        "C19", "Model Invocation Contract", "H01", H07_EXPERT_RUNTIME_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT,
        "ACCEPT_CLARIFY", ("ExternalLLMRequest", "ExternalLLMResponse"),
        "Founder U4 ratified: bounded model participation restricted strictly to H07 Expert Runtime & optional H02 greeting voice; NEVER H03 SeedFlow or H08 Executor.",
        validator=H01_GOVERNANCE_COMPONENT, disposition="CLARIFY_PROVIDER_AND_COGNITION_BOUNDARY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C11", "C20"), required_payload_fields=(),
        allowed_producers=frozenset({H07_EXPERT_RUNTIME_COMPONENT, H02_INTAKE_COMPONENT}),
        allowed_consumers=frozenset({H07_EXPERT_RUNTIME_COMPONENT, H02_INTAKE_COMPONENT}),
    ),
    "C20": ContractDefinition(
        "C20", "Observation Contract", "H08", H08_EXECUTION_COMPONENT, H08_EXECUTION_COMPONENT,
        "ACCEPT_FULL", ("ExecutionReceipt",),
        "Raw correlated tool observation; evidence is not truth until C22 verification.",
        validator=H08_EXECUTION_COMPONENT, disposition="RETAIN_WITH_BOUNDARIES", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C21", "C22", "C23"), required_payload_fields=(),
        allowed_producers=frozenset({H08_EXECUTION_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT}),
        allowed_consumers=frozenset({H08_EXECUTION_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT}),
    ),
    "C21": ContractDefinition(
        "C21", "Execution Outcome Contract", "H08", H08_EXECUTION_COMPONENT, H08_EXECUTION_COMPONENT,
        "ACCEPT_FULL", ("ExecutionOutcomePackage",),
        "Aggregated truthful outcome disclosing partial work, failures, and rollback evidence.",
        validator=H08_EXECUTION_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C22", "C24", "C31"), required_payload_fields=("status", "plan_id"),
        allowed_producers=frozenset({H08_EXECUTION_COMPONENT}),
        allowed_consumers=frozenset({H08_EXECUTION_COMPONENT, H00_MASTER_COMPONENT}),
    ),
    "C22": ContractDefinition(
        "C22", "Verification Contract", "H08", H08_EXECUTION_COMPONENT, H08_EXECUTION_COMPONENT,
        "ACCEPT_FULL", ("ExecutionOutcomePackage",),
        "Verifies observed effects against expected criteria; never fabricates success.",
        validator=H08_EXECUTION_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C24", "C25", "C31"), required_payload_fields=("status",),
        allowed_producers=frozenset({H08_EXECUTION_COMPONENT}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT, H08_EXECUTION_COMPONENT}),
    ),
    "C23": ContractDefinition(
        "C23", "Evidence Package Contract", "H00", H00_MASTER_COMPONENT, H00_MASTER_COMPONENT,
        "ACCEPT_FULL", ("GovernanceAuditBindingContract",),
        "Cross-cutting hash-verified evidence custody throughout mission lifecycle.",
        validator=H01_GOVERNANCE_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C22", "C25", "C26"), required_payload_fields=("ledger_head_digest",),
        allowed_producers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT}),
    ),
    "C24": ContractDefinition(
        "C24", "Continuity Contract", "H08", H08_EXECUTION_COMPONENT, H00_MASTER_COMPONENT,
        "ACCEPT_CLARIFY", ("MissionReflectionRecord", "SRT1InjectionHookContract"),
        "Active regular SRT-1 living continuity + post-run reflection; zero independent stop or execution authority.",
        validator=H00_MASTER_COMPONENT, disposition="CLARIFY_LIFECYCLE_AUTHORITY", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C25", "C31"), required_payload_fields=(),
        allowed_producers=frozenset({H08_EXECUTION_COMPONENT, "sion.organ.s7.srt1"}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT, H08_EXECUTION_COMPONENT}),
    ),
    "C25": ContractDefinition(
        "C25", "Obligation Quiescence Contract", "H00", H08_EXECUTION_COMPONENT, H00_MASTER_COMPONENT,
        "ACCEPT_FULL", ("RuntimeFinalizationContract",),
        "Informs Master finalization with terminal commit evidence; never replaces Master.",
        validator=H00_MASTER_COMPONENT, disposition="CORRECT_COMPLETION_BOUNDARY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C26",), required_payload_fields=("final_status",),
        allowed_producers=frozenset({H08_EXECUTION_COMPONENT, H00_MASTER_COMPONENT, "sion.organ.s8.memory"}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT}),
    ),
    "C26": ContractDefinition(
        "C26", "Memory Admission Contract", "H01", H01_GOVERNANCE_COMPONENT, H05_CSS_REGISTRY_COMPONENT,
        "ACCEPT_CLARIFY", ("GovernanceModulePromotionDecision", "GovernanceS8Decision", "MergeLease"),
        "Separates SRT-1 continuity, substantive validation, Governance permission, and store insertion.",
        validator=H01_GOVERNANCE_COMPONENT, disposition="CORRECT_OWNER_AND_MEMORY_CLASSES", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=(), required_payload_fields=(),
        allowed_producers=frozenset({H01_GOVERNANCE_COMPONENT}),
        allowed_consumers=frozenset({H05_CSS_REGISTRY_COMPONENT, "sion.organ.s8.memory"}),
    ),
    "C27": ContractDefinition(
        "C27", "State Access Contract", "H00", H00_MASTER_COMPONENT, H00_MASTER_COMPONENT,
        "ACCEPT_FULL", ("RuntimeSessionStateContract",),
        "Semantic owner controls working state; no cross-harness silent overwrite.",
        validator=H00_MASTER_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="CONTROLLED_MUTABLE_THEN_SEALED",
        legal_next_or_loop=(), required_payload_fields=(),
        allowed_producers=frozenset({H00_MASTER_COMPONENT}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT}),
    ),
    "C28": ContractDefinition(
        "C28", "Event Contract", "H00", H00_MASTER_COMPONENT, H00_MASTER_COMPONENT,
        "ACCEPT_FULL", ("RuntimeObservationEvent",),
        "Append-only observation/oversight events; events never self-authorize transitions.",
        validator=H00_MASTER_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="APPEND_ONLY",
        legal_next_or_loop=(), required_payload_fields=(),
        allowed_producers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H02_INTAKE_COMPONENT, H03_SEEDFLOW_COMPONENT, H04_HANDOFF_COMPONENT, H05_CSS_REGISTRY_COMPONENT, H06_SEEDLINK_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT, H08_EXECUTION_COMPONENT}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT, "sion.organ.l5.mco"}),
    ),
    "C29": ContractDefinition(
        "C29", "Authority Contract", "H01", H01_GOVERNANCE_COMPONENT, H00_MASTER_COMPONENT,
        "ACCEPT_CLARIFY", ("GovernanceEntryDecision", "GovernanceOverrideDenial"),
        "Constitutional authority evaluation subordinate to Original Seed & SCIA.",
        validator=H01_GOVERNANCE_COMPONENT, disposition="CLARIFY_AUTHORITY_PRECEDENCE", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=("C14", "C26"), required_payload_fields=(),
        allowed_producers=frozenset({H01_GOVERNANCE_COMPONENT}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT, H08_EXECUTION_COMPONENT}),
    ),
    "C30": ContractDefinition(
        "C30", "Error Contract", "H00", H00_MASTER_COMPONENT, H00_MASTER_COMPONENT,
        "ACCEPT_FULL", ("RuntimeFailureContract",),
        "Explicit domain failure capture and containment routing; never swallowed as success.",
        validator=H00_MASTER_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C31", "C25"), required_payload_fields=("failure_id", "reason_code"),
        allowed_producers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT}),
    ),
    "C31": ContractDefinition(
        "C31", "Recovery Contract", "H00", H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT,
        "ACCEPT_FULL", ("GovernanceRecoveryRequest", "GovernanceRecoveryDecision", "LoopReentryContract"),
        "Bounded, H01-approved loop re-entry and verified recovery.",
        validator=H01_GOVERNANCE_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="APPEND_ONLY",
        legal_next_or_loop=("C15", "C20", "C22"), required_payload_fields=(),
        allowed_producers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT}),
    ),
    "C32": ContractDefinition(
        "C32", "Traceability Contract", "H00", H00_MASTER_COMPONENT, H00_MASTER_COMPONENT,
        "ACCEPT_FULL", ("FrozenHandoffReceipt", "RuntimeTransitionContract"),
        "Cryptographic SIG-0..SIG-7 chain preserving Original Seed creator attribution.",
        validator=H00_MASTER_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="APPEND_ONLY",
        legal_next_or_loop=(), required_payload_fields=(),
        allowed_producers=frozenset({H00_MASTER_COMPONENT, H04_HANDOFF_COMPONENT}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT}),
    ),
    "C33": ContractDefinition(
        "C33", "Version Compatibility Contract", "H00", H00_MASTER_COMPONENT, H00_MASTER_COMPONENT,
        "ACCEPT_FULL", ("HarnessContractEnvelope",),
        "Explicit schema_version & constitution/policy digest verification at every boundary.",
        validator=H00_MASTER_COMPONENT, disposition="COMPLETE_UNDER_JULY", mutability_class="IMMUTABLE_SEALED",
        legal_next_or_loop=(), required_payload_fields=(),
        allowed_producers=frozenset({H00_MASTER_COMPONENT}),
        allowed_consumers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT}),
    ),
    }
)


def validate_contract_exchange(
    contract_id: str,
    *,
    producer_component: str,
    consumer_component: str,
    payload: Mapping[str, Any] | None = None,
    previous_contract_id: str | None = None,
) -> ContractDefinition:
    """Enforce reconciled HARNESS_CONTRACT_MATRIX.csv producer/consumer/field/transition law (6-level validation)."""
    cdef = C01_TO_C33_REGISTRY.get(contract_id)
    if cdef is None:
        raise HarnessContractError(f"C01-C33 Registry violation: unknown contract_id {contract_id!r}.")

    valid_producers = cdef.allowed_producers or frozenset({cdef.producer})
    valid_consumers = cdef.allowed_consumers or frozenset({cdef.consumer})
    if producer_component not in valid_producers:
        raise HarnessContractError(
            f"Contract {contract_id} ({cdef.name}) producer authority violation: "
            f"{producer_component!r} not in allowed producers {sorted(valid_producers)}."
        )
    if consumer_component not in valid_consumers:
        raise HarnessContractError(
            f"Contract {contract_id} ({cdef.name}) consumer boundary violation: "
            f"{consumer_component!r} not in allowed consumers {sorted(valid_consumers)}."
        )
    if payload is not None:
        if not isinstance(payload, Mapping):
            raise HarnessContractError(
                f"Contract {contract_id} ({cdef.name}) payload schema violation: expected Mapping, got {type(payload).__name__}."
            )
        if cdef.required_payload_fields:
            missing: list[str] = []
            for f in cdef.required_payload_fields:
                if f not in payload:
                    missing.append(f)
                    continue
                val = payload.get(f)
                if val in (None, "", (), []) or (isinstance(val, str) and not val.strip()):
                    missing.append(f)
            if missing:
                raise HarnessContractError(
                    f"Contract {contract_id} ({cdef.name}) payload schema violation: missing or blank required field(s) {missing}."
                )
    if previous_contract_id is not None:
        prev_def = C01_TO_C33_REGISTRY.get(previous_contract_id)
        if prev_def is None:
            raise HarnessContractError(f"C01-C33 Registry violation: unknown previous_contract_id {previous_contract_id!r}.")
        if prev_def.legal_next_or_loop and contract_id not in prev_def.legal_next_or_loop:
            raise HarnessContractError(
                f"Contract transition violation: {previous_contract_id} -> {contract_id} is prohibited "
                f"(legal_next_or_loop={prev_def.legal_next_or_loop})."
            )
        validate_contract_sequence((previous_contract_id, contract_id))
    return cdef


CANONICAL_LIVE_CONTRACT_SEQUENCE: tuple[str, ...] = (
    "C01",
    "C02",
    "C03",
    "C05",
    "C06",
    "C07",
    "C08",
    "C09",
    "C10",
    "C11",
    "C12",
    "C13",
    "C15",  # Immutable ExecutionGraph Plan FIRST
    "C14",  # Exact-Version Governance/Human Approval SECOND
    "C16",  # Per-Action Tool Eligibility (availability != permission) THIRD
    "C17",  # Approved Tool Dispatch FOURTH
    "C20",
    "C21",
    "C22",
    "C24",
    "C25",
)


def validate_contract_sequence(observed_ids: tuple[str, ...] | list[str]) -> None:
    """Validate that an observed live contract sequence obeys the normative C01-C33 ordering.

    Hard invariants enforced:
      1. Every contract ID must exist in C01_TO_C33_REGISTRY.
      2. C15 (ExecutionGraph immutable plan) MUST strictly precede C14 (Approved Execution Contract).
      3. C16 (Tool Eligibility) MUST appear after C14 and strictly precede C17 (Tool Invocation).
      4. Live spine contracts present must follow CANONICAL_LIVE_CONTRACT_SEQUENCE order.
    """
    seq = tuple(observed_ids)
    for cid in seq:
        if cid not in C01_TO_C33_REGISTRY:
            raise HarnessContractError(f"Unknown contract ID in sequence: {cid!r}")

    if "C14" in seq:
        if "C15" not in seq or seq.index("C14") < seq.index("C15"):
            raise HarnessContractError(
                "Contract ordering violation (C15 HOLD_LITERAL_SEQUENCE): "
                "C15 immutable ExecutionGraph plan MUST exist and strictly precede C14 exact-version approval."
            )
    if "C16" in seq:
        if "C15" not in seq or "C14" not in seq or not (seq.index("C15") < seq.index("C14") < seq.index("C16")):
            raise HarnessContractError(
                "Contract ordering violation: C16 Tool Eligibility requires prior C15 plan and C14 approval."
            )
    if "C17" in seq:
        if "C14" not in seq or "C15" not in seq or "C16" not in seq:
            raise HarnessContractError(
                "Contract ordering violation: C17 Tool Invocation requires C15 plan, C14 approval, and C16 eligibility."
            )
        if not (seq.index("C15") < seq.index("C14") < seq.index("C16") < seq.index("C17")):
            raise HarnessContractError(
                "Contract ordering violation: live execution MUST strictly obey C15 -> C14 -> C16 -> C17."
            )

    order_index = {cid: idx for idx, cid in enumerate(CANONICAL_LIVE_CONTRACT_SEQUENCE)}
    last_idx = -1
    last_cid = ""
    for cid in seq:
        if cid in order_index:
            cur_idx = order_index[cid]
            if cur_idx < last_idx:
                raise HarnessContractError(
                    f"Contract sequence regression: {cid} appeared after {last_cid} "
                    f"(violates canonical live path)."
                )
            last_idx = cur_idx
            last_cid = cid


# ── 2. Plan Digest Helper & Real Kahn's DAG Acyclicity Check ────────────────


def compute_execution_plan_digest(
    *,
    plan_id: str,
    plan_version: str,
    mission_id: str,
    nodes: tuple[dict[str, Any], ...] | list[dict[str, Any]],
    edges: tuple[dict[str, Any], ...] | list[dict[str, Any]],
    rollback_map: dict[str, str],
) -> str:
    """Canonical SHA-256 digest binding exact plan version, nodes, edges, and rollback map."""
    return canonical_digest(
        {
            "plan_id": plan_id,
            "plan_version": plan_version,
            "mission_id": mission_id,
            "nodes": list(nodes),
            "edges": list(edges),
            "rollback_map": dict(rollback_map),
        }
    )


def verify_dag_acyclicity_and_order(
    nodes: tuple[dict[str, Any], ...] | list[dict[str, Any]],
    edges: tuple[dict[str, Any], ...] | list[dict[str, Any]],
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Run deterministic Kahn's topological sort and longest-path critical path over non-rollback edges.

    Raises HarnessContractError on any dependency cycle or dangling edge reference.
    """
    node_ids = [str(n["node_id"]) for n in nodes if n.get("node_type") != "ROLLBACK"]
    node_id_set = set(node_ids)
    adjacency: dict[str, list[str]] = {nid: [] for nid in node_ids}
    indegree: dict[str, int] = {nid: 0 for nid in node_ids}

    for edge in edges:
        etype = str(edge.get("edge_type") or "DEPENDENCY")
        if etype == "ROLLBACK":
            continue
        src = str(edge["from"])
        dst = str(edge["to"])
        if src not in node_id_set or dst not in node_id_set:
            raise HarnessContractError(f"ExecutionGraph edge references unknown node: {src!r} -> {dst!r}")
        adjacency[src].append(dst)
        indegree[dst] += 1

    queue = sorted(nid for nid in node_ids if indegree[nid] == 0)
    ordered: list[str] = []
    longest: dict[str, int] = {nid: 0 for nid in node_ids}
    predecessor: dict[str, str | None] = {nid: None for nid in node_ids}

    while queue:
        cur = queue.pop(0)
        ordered.append(cur)
        for nxt in adjacency[cur]:
            if longest[cur] + 1 > longest[nxt]:
                longest[nxt] = longest[cur] + 1
                predecessor[nxt] = cur
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
                queue.sort()

    if len(ordered) != len(node_ids):
        raise HarnessContractError(
            f"CYCLIC_DEPENDENCY: ExecutionGraph is not a DAG "
            f"({len(node_ids) - len(ordered)} node(s) unreachable via Kahn's topological sort)."
        )

    end_node = max(ordered, key=lambda nid: longest[nid]) if ordered else None
    crit: list[str] = []
    cursor = end_node
    while cursor is not None:
        crit.append(cursor)
        cursor = predecessor[cursor]
    crit.reverse()
    return tuple(ordered), tuple(crit)


# ── 3. Content SeamValidator (H04 Substance Enforcement) ────────────────────


class SeamValidator:
    """Enforces substantive cognitive & structural content at every H04 seam crossing."""

    @staticmethod
    def validate_seam(from_state: str, to_state: str, envelope: HarnessContractEnvelope) -> None:
        p = envelope.payload
        ctype = envelope.contract_type

        if (from_state, to_state) == ("S0", "S1") or ctype == "CognitiveHandoffPackage":
            if not str(p.get("locked_intent") or "").strip():
                raise HarnessContractError("SeamValidator(S0->S1 / C02): empty locked_intent.")
            if not str(p.get("normalized_intent") or "").strip():
                raise HarnessContractError("SeamValidator(S0->S1 / C02): empty normalized_intent.")
            if not p.get("clarification_resolved"):
                raise HarnessContractError("SeamValidator(S0->S1 / C02): clarification_resolved must be True.")
            if not str(p.get("origin_seed_id") or "").strip() or not str(p.get("origin_digest") or "").strip():
                raise HarnessContractError("SeamValidator(S0->S1 / C02): missing SIG-0 origin lineage.")

        elif (from_state, to_state) == ("S1", "S2") or ctype == "EpistemologicalPackage":
            if p.get("llm_invoked"):
                raise HarnessContractError("SeamValidator(S1->S2 / C05): SeedFlow llm_invoked must be False.")
            if (
                p.get("processor_count") != 43
                or (p.get("phase1_count"), p.get("phase2_count"), p.get("phase3_count")) != (13, 17, 13)
            ):
                raise HarnessContractError("SeamValidator(S1->S2 / C05): requires exact 43 processors (13/17/13).")
            receipts = p.get("processor_receipts") or ()
            if len(receipts) != 43:
                raise HarnessContractError("SeamValidator(S1->S2 / C05): requires exactly 43 processor receipts.")
            seen_ids = {str(r.get("processor_id") or "") for r in receipts if isinstance(r, dict)}
            if len(seen_ids) != 43 or seen_ids != _EXPECTED_SF_IDS:
                raise HarnessContractError(
                    f"SeamValidator(S1->S2 / C05): duplicate or missing SF-01..SF-43 receipt IDs "
                    f"(unique={len(seen_ids)})."
                )
            if not isinstance(p.get("ucs"), dict) or not p["ucs"]:
                raise HarnessContractError("SeamValidator(S1->S2 / C05): empty UCS frame.")
            if not isinstance(p.get("vrm"), dict) or not p["vrm"]:
                raise HarnessContractError("SeamValidator(S1->S2 / C05): empty VRM frame.")
            if not isinstance(p.get("eri"), dict) or not p["eri"]:
                raise HarnessContractError("SeamValidator(S1->S2 / C05): empty ERI frame.")
            if float(p.get("readiness_score") or 0.0) <= 0.0:
                raise HarnessContractError("SeamValidator(S1->S2 / C06): readiness_score must be > 0.")

        elif (from_state, to_state) == ("S2", "S3") or ctype == "SeedLinkExecutionStack":
            if not p.get("coupled_entries"):
                raise HarnessContractError("SeamValidator(S2->S3 / C09): empty coupled_entries.")
            if not p.get("four_organ_dna_verified"):
                raise HarnessContractError("SeamValidator(S2->S3 / C09): four_organ_dna_verified must be True.")
            if float(p.get("fit_score") or 0.0) <= 0.0:
                raise HarnessContractError("SeamValidator(S2->S3 / C09): fit_score must be > 0.")
            for entry in p["coupled_entries"]:
                if not isinstance(entry, dict) or not str(entry.get("module_id") or "").strip():
                    raise HarnessContractError("SeamValidator(S2->S3 / C09): coupled entry missing module_id.")

        elif (from_state, to_state) == ("S3", "S4") or ctype == "UnifiedIntelligencePackage":
            if not str(p.get("integrated_solution") or "").strip():
                raise HarnessContractError("SeamValidator(S3->S4 / C12): empty integrated_solution.")
            paths = p.get("key_reasoning_paths") or ()
            if not paths or not any(str(x).strip() for x in paths):
                raise HarnessContractError(
                    "SeamValidator(S3->S4 / C12): key_reasoning_paths must contain real substantive reasoning."
                )
            steps = p.get("recommended_steps") or ()
            if not steps:
                raise HarnessContractError("SeamValidator(S3->S4 / C13): empty recommended_steps.")
            for step in steps:
                if not isinstance(step, dict) or not str(step.get("description") or "").strip() or not str(step.get("tool_name") or "").strip():
                    raise HarnessContractError(
                        "SeamValidator(S3->S4 / C13): every recommended step requires description and tool_name."
                    )

        elif (from_state, to_state) == ("S4", "S5") or ctype == "ExecutionPlanPackage":
            nodes = p.get("nodes") or ()
            edges = p.get("edges") or ()
            rollback_map = dict(p.get("rollback_map") or {})
            plan_version = str(p.get("plan_version") or "1.0.0")
            if not nodes or not edges:
                raise HarnessContractError("SeamValidator(S4->S5 / C15): ExecutionPlanPackage requires nodes and edges.")
            # Verify cryptographic plan_digest parity over exact immutable graph content
            expected_digest = compute_execution_plan_digest(
                plan_id=str(p.get("plan_id") or ""),
                plan_version=plan_version,
                mission_id=str(p.get("mission_id") or ""),
                nodes=nodes,
                edges=edges,
                rollback_map=rollback_map,
            )
            if str(p.get("plan_digest") or "") != expected_digest:
                raise HarnessContractError(
                    "SeamValidator(S4->S5 / C15): plan_digest mismatch — immutable plan content tampered."
                )
            # Verify strict Kahn's DAG acyclicity
            verify_dag_acyclicity_and_order(nodes, edges)
            # Verify mandatory rollback coverage on Medium/High/Critical ACTION nodes
            for node in nodes:
                if node.get("node_type") == "ACTION" and node.get("risk_tier") in {"Medium", "High", "Critical"}:
                    if node.get("node_id") not in rollback_map:
                        raise HarnessContractError(
                            f"SeamValidator(S4->S5 / C15): Medium/High/Critical node {node.get('node_id')!r} missing rollback."
                        )


# ── 4. Pluggable H03 SeedFlow Socket (Preserves Founder's Independent SeedFlow Work) ──


class SeedFlowSocket:
    """H03 — Pluggable contract-enforced socket around SeedFlow (C02 -> C03 -> C05 -> C06).

    Allows any revised deterministic SeedFlow implementation to plug cleanly into SION's body
    without modifying MasterHarness, while preserving H03's isolated Ed25519 key and enforcing
    verified S0 CognitiveHandoffPackage entry and EpistemologicalPackage sealing.
    """

    component_id: str = H03_SEEDFLOW_COMPONENT
    llm_enabled: bool = False

    def __init__(
        self,
        *,
        processor: Callable[..., EpistemologicalPackage | HarnessContractEnvelope],
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry,
        constitution_version: str,
        policy_digest: str,
    ) -> None:
        self._processor = processor
        self._signer = signer
        self._key_registry = key_registry
        self._constitution_version = constitution_version
        self._policy_digest = policy_digest

    def process(
        self,
        s0_envelope: HarnessContractEnvelope,
        *,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        if not isinstance(s0_envelope, HarnessContractEnvelope):
            raise HarnessContractError("H03 SeedFlowSocket refused non-envelope raw input.")
        ok, reason = verify_harness_contract(
            s0_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H02_INTAKE_COMPONENT}),
            expected_contract_type="CognitiveHandoffPackage",
        )
        if not ok:
            raise HarnessContractError(f"H03 SeedFlowSocket rejected unverified S0 intake package: {reason}")

        raw_out = self._processor(
            s0_envelope,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )
        if isinstance(raw_out, HarnessContractEnvelope):
            ok_out, out_reason = verify_harness_contract(
                raw_out,
                self._key_registry,
                expected_constitution_version=self._constitution_version,
                expected_policy_digest=self._policy_digest,
                expected_attribution=creator_attribution,
                allowed_issuers=frozenset({H03_SEEDFLOW_COMPONENT}),
                expected_parent_sig_id=s0_envelope.sig_id,
                expected_contract_type="EpistemologicalPackage",
            )
            if not ok_out:
                raise HarnessContractError(f"H03 SeedFlowSocket rejected unverified plugin envelope: {out_reason}")
            if raw_out.mission_id != s0_envelope.mission_id:
                raise HarnessContractError("H03 SeedFlowSocket rejected plugin envelope with mismatched mission_id.")
            SeamValidator.validate_seam("S1", "S2", raw_out)
            return raw_out
        if isinstance(raw_out, EpistemologicalPackage):
            raw_out.validate()
            sealed = seal_harness_contract(
                contract_id=raw_out.package_id,
                payload_obj=raw_out,
                sig_stage="SIG-2",
                sig_id=f"SIG-2:{raw_out.package_id}",
                parent_sig_id=s0_envelope.sig_id,
                mission_id=s0_envelope.mission_id,
                target_component_id=H06_SEEDLINK_COMPONENT,
                constitution_version=self._constitution_version,
                policy_digest=self._policy_digest,
                issued_at=now_utc,
                creator_attribution=creator_attribution,
                signer=self._signer,
            )
            SeamValidator.validate_seam("S1", "S2", sealed)
            return sealed
        raise HarnessContractError(
            f"H03 SeedFlowSocket plugin returned unsupported type {type(raw_out).__name__}; "
            "expected EpistemologicalPackage or HarnessContractEnvelope."
        )


# ── 5. C16 Tool Eligibility Contract (Availability != Permission) ───────────


@dataclass(frozen=True)
class ToolEligibilityRecord:
    """C16 — Per-action tool eligibility & boundary check record (availability != permission)."""

    eligibility_id: str
    plan_id: str
    plan_version: str
    plan_digest: str
    node_id: str
    tool_name: str
    tool_available: bool
    lease_id: str | None
    eligible_to_execute: bool
    reason_code: str
    checked_at: str
    contract_type: str = "ToolEligibilityRecord"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def evaluate_tool_eligibility(
    *,
    tool_name: str,
    plan_id: str,
    plan_version: str,
    plan_digest: str,
    node_id: str,
    node_authority_class: str,
    tool_registry: Any,
    lease_envelope: OriginalSeedEnvelope | None,
    revoked_leases: set[str],
    now_utc: str,
) -> ToolEligibilityRecord:
    """Evaluate C16 Tool Eligibility strictly enforcing that tool availability != permission."""
    eid = f"c16_{secrets.token_hex(6)}"
    registered = tool_registry.get(tool_name)
    available = registered is not None

    if lease_envelope is None:
        return ToolEligibilityRecord(
            eligibility_id=eid,
            plan_id=plan_id,
            plan_version=plan_version,
            plan_digest=plan_digest,
            node_id=node_id,
            tool_name=tool_name,
            tool_available=available,
            lease_id=None,
            eligible_to_execute=False,
            reason_code="AVAILABILITY_IS_NOT_PERMISSION",
            checked_at=now_utc,
        )

    lease_id = lease_envelope.contract_id
    if lease_id in revoked_leases:
        return ToolEligibilityRecord(
            eligibility_id=eid,
            plan_id=plan_id,
            plan_version=plan_version,
            plan_digest=plan_digest,
            node_id=node_id,
            tool_name=tool_name,
            tool_available=available,
            lease_id=lease_id,
            eligible_to_execute=False,
            reason_code="LEASE_REVOKED",
            checked_at=now_utc,
        )

    exp_raw = str(lease_envelope.payload.get("expires_at") or "").strip()
    if not exp_raw:
        return ToolEligibilityRecord(
            eligibility_id=eid,
            plan_id=plan_id,
            plan_version=plan_version,
            plan_digest=plan_digest,
            node_id=node_id,
            tool_name=tool_name,
            tool_available=available,
            lease_id=lease_id,
            eligible_to_execute=False,
            reason_code="LEASE_EXPIRY_MISSING",
            checked_at=now_utc,
        )
    effective_now = (now_utc or "").strip() or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if exp_raw:
        try:
            exp_dt = datetime.fromisoformat(exp_raw.replace("Z", "+00:00"))
            now_dt = datetime.fromisoformat(effective_now.replace("Z", "+00:00"))
            if exp_dt.tzinfo is None:
                exp_dt = exp_dt.replace(tzinfo=timezone.utc)
            if now_dt.tzinfo is None:
                now_dt = now_dt.replace(tzinfo=timezone.utc)
            if now_dt > exp_dt:
                return ToolEligibilityRecord(
                    eligibility_id=eid,
                    plan_id=plan_id,
                    plan_version=plan_version,
                    plan_digest=plan_digest,
                    node_id=node_id,
                    tool_name=tool_name,
                    tool_available=available,
                    lease_id=lease_id,
                    eligible_to_execute=False,
                    reason_code="LEASE_EXPIRED",
                    checked_at=now_utc,
                )
        except ValueError:
            return ToolEligibilityRecord(
                eligibility_id=eid,
                plan_id=plan_id,
                plan_version=plan_version,
                plan_digest=plan_digest,
                node_id=node_id,
                tool_name=tool_name,
                tool_available=available,
                lease_id=lease_id,
                eligible_to_execute=False,
                reason_code="MALFORMED_LEASE_EXPIRY",
                checked_at=now_utc,
            )

    permitted_tools = frozenset(str(t) for t in (lease_envelope.payload.get("permitted_tools") or ()))
    if tool_name not in permitted_tools:
        return ToolEligibilityRecord(
            eligibility_id=eid,
            plan_id=plan_id,
            plan_version=plan_version,
            plan_digest=plan_digest,
            node_id=node_id,
            tool_name=tool_name,
            tool_available=available,
            lease_id=lease_id,
            eligible_to_execute=False,
            reason_code="TOOL_NOT_IN_APPROVED_LEASE",
            checked_at=now_utc,
        )

    if not available:
        return ToolEligibilityRecord(
            eligibility_id=eid,
            plan_id=plan_id,
            plan_version=plan_version,
            plan_digest=plan_digest,
            node_id=node_id,
            tool_name=tool_name,
            tool_available=False,
            lease_id=lease_id,
            eligible_to_execute=False,
            reason_code="UNREGISTERED_TOOL",
            checked_at=now_utc,
        )

    lease_rank = _AUTH_RANK.get(str(lease_envelope.payload.get("authority_class") or "A0"), 0)
    reg_rank = _AUTH_RANK.get(str(registered.authority_class), 4)
    node_rank = _AUTH_RANK.get(str(node_authority_class), 4)
    if reg_rank > lease_rank or node_rank > lease_rank:
        return ToolEligibilityRecord(
            eligibility_id=eid,
            plan_id=plan_id,
            plan_version=plan_version,
            plan_digest=plan_digest,
            node_id=node_id,
            tool_name=tool_name,
            tool_available=True,
            lease_id=lease_id,
            eligible_to_execute=False,
            reason_code="AUTHORITY_EXCEEDS_LEASE",
            checked_at=now_utc,
        )

    return ToolEligibilityRecord(
        eligibility_id=eid,
        plan_id=plan_id,
        plan_version=plan_version,
        plan_digest=plan_digest,
        node_id=node_id,
        tool_name=tool_name,
        tool_available=True,
        lease_id=lease_id,
        eligible_to_execute=True,
        reason_code="ELIGIBLE_AND_AUTHORIZED",
        checked_at=now_utc,
    )


# ── 6. Append-Only ExecutionTraceGraph (Separate from Immutable C15 Plan) ───


@dataclass(frozen=True)
class ExecutionTraceEvent:
    event_id: str
    seq_no: int
    node_id: str
    status: str  # ELIGIBILITY_CHECKED | DISPATCHED | VERIFIED | DENIED | FAILED | ROLLED_BACK
    detail: str
    receipt_id: str | None
    recorded_at: str


class ExecutionTraceGraph:
    """Append-only execution trace strictly separated from immutable C15 ExecutionPlanPackage."""

    def __init__(self, *, plan_id: str, plan_version: str, plan_digest: str, mission_id: str) -> None:
        self.plan_id = plan_id
        self.plan_version = plan_version
        self.plan_digest = plan_digest
        self.mission_id = mission_id
        self._events: list[ExecutionTraceEvent] = []

    def append(
        self,
        *,
        node_id: str,
        status: str,
        detail: str,
        recorded_at: str,
        receipt_id: str | None = None,
    ) -> ExecutionTraceEvent:
        evt = ExecutionTraceEvent(
            event_id=f"trc_{secrets.token_hex(6)}",
            seq_no=len(self._events) + 1,
            node_id=node_id,
            status=status,
            detail=detail,
            receipt_id=receipt_id,
            recorded_at=recorded_at,
        )
        self._events.append(evt)
        return evt

    @property
    def events(self) -> tuple[ExecutionTraceEvent, ...]:
        return tuple(self._events)

    def to_dict(self) -> dict[str, Any]:
        return {
            "plan_id": self.plan_id,
            "plan_version": self.plan_version,
            "plan_digest": self.plan_digest,
            "mission_id": self.mission_id,
            "events": [asdict(e) for e in self._events],
        }
