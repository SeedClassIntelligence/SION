"""SCIA Module 4 (FORGE C23) — Formal Runtime Enforcement of the 13 System-Wide Specifications.

Authoritative Sources (Founder William Darnell Jernigan IV — USPTO 63/827,977):
  - 11_sion_scia_unified_collection/01_REVISED_ARCHITECTURE/01_Harness_Specification_Standard_REVISED.md
    (Lines 569-614: 13 System-Wide Specifications + 23-Point Harness Completion Gate)
  - 11_sion_scia_unified_collection/02_CONTRACTS_C01-C33/HARNESS_CONTRACT_MATRIX.csv
  - 11_sion_scia_unified_collection/02_CONTRACTS_C01-C33/01_SHARED_REQUIREMENTS.md
  - 11_sion_scia_unified_collection/02_CONTRACTS_C01-C33/02_HARNESS_AND_LIFECYCLE_CROSSWALK.md
  - 11_sion_scia_unified_collection/02_CONTRACTS_C01-C33/04_DECISIONS_AND_OPEN_ISSUES.md
    (Founder-Ratified Defaults 2026-12-18:
      U4: C19 LLMInterface callable ONLY by H07 Expert Runtime and optional H02 greeting voice;
          NEVER H03 SeedFlow, NEVER H08 Executor, NEVER unlisted harnesses.
      U8: H04 Handoff / Package owns emitting C06 SeedLinkHandoffPackage to H06 SeedLink Assembly.)

Every specification table is frozen (MappingProxyType / frozenset / frozen dataclasses) so no
runtime harness or external provider can mutate constitutional boundaries in memory.
"""
from __future__ import annotations

import importlib
from dataclasses import asdict, dataclass
from pathlib import Path
from types import MappingProxyType
from typing import Any, Mapping

from sion_core.runtime.contracts import (
    CANONICAL_LIVE_STATES,
    H00_MASTER_COMPONENT,
    H01_GOVERNANCE_COMPONENT,
    H02_INTAKE_COMPONENT,
    H03_SEEDFLOW_COMPONENT,
    H04_HANDOFF_COMPONENT,
    H05_CSS_REGISTRY_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    H08_EXECUTION_COMPONENT,
    L5_MCO_COMPONENT,
    S7_SRT1_COMPONENT,
    S8_MEMORY_COMPONENT,
    HarnessContractError,
)


# ── Non-Retryable Architectural Law Exceptions ──────────────────────────────


class SystemSpecificationViolationError(PermissionError):
    """Base non-retryable constitutional/architectural violation across the 13 SCIA specs."""


class CallAuthorityViolationError(SystemSpecificationViolationError):
    """Raised when a harness or service attempts an unlisted or prohibited call (Spec 02)."""


class StateOwnershipViolationError(SystemSpecificationViolationError):
    """Raised when a component attempts an unauthorized or immutable state mutation (Spec 03 / C27)."""


class TransitionLawViolationError(SystemSpecificationViolationError):
    """Raised when a runtime stage move violates the Runtime Transition Matrix (Spec 04)."""


class LoopGovernanceViolationError(SystemSpecificationViolationError):
    """Raised when a backward loop is unregistered, exceeds bounds, or lacks H01 approval (Spec 05 / C31)."""


class MemoryBoundaryViolationError(SystemSpecificationViolationError):
    """Raised when a component attempts to bypass separated C26 validation/governance/lease rules (Spec 08)."""


class RegenerativeSeparationViolationError(SystemSpecificationViolationError):
    """Raised on any REC-04 violation between live runtime (S0-S8) and offline S9/S10 metabolism (Spec 10)."""


class ArtifactRegistryViolationError(SystemSpecificationViolationError):
    """Raised when an artifact violates ownership, signature stage, or Original Seed attribution (Spec 06)."""


class SignaturePolicyViolationError(SystemSpecificationViolationError):
    """Raised when a signature stage is issued by an unauthorized component or imports private creator keys (Spec 07)."""


# ── Canonical Component & Cross-Cutting Identifiers ─────────────────────────

LLM_INTERFACE_SERVICE = "sion.service.llm_interface"
BIONETIKS_EXTERNAL_SERVICE = "sion.external.bionetiks"
OFFLINE_S9_METABOLISM_SERVICE = "sion.offline.s9_aces_datacraft"
TOOL_INVOKER_INTERNAL = "sion.internal.tool_invoker"
DEFENSE_COMPLEX_INTERNAL = "sion.core.defense_b01_b09"

CANONICAL_NINE_HARNESSES: tuple[str, ...] = (
    H00_MASTER_COMPONENT,
    H01_GOVERNANCE_COMPONENT,
    H02_INTAKE_COMPONENT,
    H03_SEEDFLOW_COMPONENT,
    H04_HANDOFF_COMPONENT,
    H05_CSS_REGISTRY_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    H08_EXECUTION_COMPONENT,
)

THIRTEEN_SYSTEMWIDE_SPECIFICATIONS: tuple[str, ...] = (
    "01_SCIA_CONTRACT_REGISTRY",
    "02_SCIA_CALL_AUTHORITY_MATRIX",
    "03_SCIA_STATE_OWNERSHIP_REGISTER",
    "04_SCIA_RUNTIME_TRANSITION_MATRIX",
    "05_SCIA_LOOP_GOVERNANCE_REGISTER",
    "06_SCIA_ARTIFACT_REGISTRY",
    "07_SCIA_SEED_SIGNATURE_SPECIFICATION",
    "08_SCIA_MEMORY_BOUNDARY_SPECIFICATION",
    "09_SCIA_LLM_PARTICIPATION_AUTHORITY",
    "10_SCIA_REGENERATIVE_INTELLIGENCE_SPECIFICATION",
    "11_SCIA_FAILURE_AND_ESCALATION_REGISTER",
    "12_SCIA_FOLDER_AND_PACKAGE_AUTHORITY",
    "13_SCIA_ARCHITECTURAL_COMPLIANCE_TEST_STANDARD",
)


# ── Spec 02: SCIA Call-Authority Matrix ─────────────────────────────────────


@dataclass(frozen=True)
class CallAuthorityRule:
    """Directed call rights and explicit prohibitions for one canonical component."""

    caller: str
    allowed_targets: frozenset[str]
    prohibited_targets: frozenset[str]
    rationale: str


CALL_AUTHORITY_MATRIX: Mapping[str, CallAuthorityRule] = MappingProxyType(
    {
        H00_MASTER_COMPONENT: CallAuthorityRule(
            caller=H00_MASTER_COMPONENT,
            allowed_targets=frozenset(
                {
                    H01_GOVERNANCE_COMPONENT,
                    H02_INTAKE_COMPONENT,
                    H03_SEEDFLOW_COMPONENT,
                    H04_HANDOFF_COMPONENT,
                    H05_CSS_REGISTRY_COMPONENT,
                    H06_SEEDLINK_COMPONENT,
                    H07_EXPERT_RUNTIME_COMPONENT,
                    H08_EXECUTION_COMPONENT,
                    S7_SRT1_COMPONENT,
                    S8_MEMORY_COMPONENT,
                    L5_MCO_COMPONENT,
                    OFFLINE_S9_METABOLISM_SERVICE,
                }
            ),
            prohibited_targets=frozenset(
                {
                    TOOL_INVOKER_INTERNAL,
                    LLM_INTERFACE_SERVICE,
                    BIONETIKS_EXTERNAL_SERVICE,
                }
            ),
            rationale="H00 coordinates all 8 subordinate harnesses and infrastructure; never dispatches tools or invokes LLMs directly.",
        ),
        H01_GOVERNANCE_COMPONENT: CallAuthorityRule(
            caller=H01_GOVERNANCE_COMPONENT,
            allowed_targets=frozenset(
                {
                    DEFENSE_COMPLEX_INTERNAL,
                    L5_MCO_COMPONENT,
                }
            ),
            prohibited_targets=frozenset(
                {
                    H02_INTAKE_COMPONENT,
                    H03_SEEDFLOW_COMPONENT,
                    H04_HANDOFF_COMPONENT,
                    H05_CSS_REGISTRY_COMPONENT,
                    H06_SEEDLINK_COMPONENT,
                    H07_EXPERT_RUNTIME_COMPONENT,
                    H08_EXECUTION_COMPONENT,
                    TOOL_INVOKER_INTERNAL,
                    LLM_INTERFACE_SERVICE,
                    S8_MEMORY_COMPONENT,
                    OFFLINE_S9_METABOLISM_SERVICE,
                }
            ),
            rationale="H01 evaluates constitutional, sovereignty, security, and approval rules; never executes cognition, tools, or direct memory insertion.",
        ),
        H02_INTAKE_COMPONENT: CallAuthorityRule(
            caller=H02_INTAKE_COMPONENT,
            allowed_targets=frozenset(
                {
                    H01_GOVERNANCE_COMPONENT,
                    S7_SRT1_COMPONENT,
                    LLM_INTERFACE_SERVICE,  # Founder U4: optional conversational greeting/clarification voice ONLY
                    L5_MCO_COMPONENT,
                }
            ),
            prohibited_targets=frozenset(
                {
                    H03_SEEDFLOW_COMPONENT,
                    H04_HANDOFF_COMPONENT,
                    H05_CSS_REGISTRY_COMPONENT,
                    H06_SEEDLINK_COMPONENT,
                    H07_EXPERT_RUNTIME_COMPONENT,
                    H08_EXECUTION_COMPONENT,
                    TOOL_INVOKER_INTERNAL,
                    BIONETIKS_EXTERNAL_SERVICE,
                    S8_MEMORY_COMPONENT,
                    OFFLINE_S9_METABOLISM_SERVICE,
                }
            ),
            rationale="H02 greets, screens safety via H01, starts silent SRT-1 continuity, and locks SIG-0 intent; never bypasses H00 into downstream harnesses or tools.",
        ),
        H03_SEEDFLOW_COMPONENT: CallAuthorityRule(
            caller=H03_SEEDFLOW_COMPONENT,
            allowed_targets=frozenset({L5_MCO_COMPONENT}),
            prohibited_targets=frozenset(
                {
                    LLM_INTERFACE_SERVICE,  # Founder U4: 0% LLM in SeedFlow
                    H01_GOVERNANCE_COMPONENT,
                    H02_INTAKE_COMPONENT,
                    H05_CSS_REGISTRY_COMPONENT,
                    H06_SEEDLINK_COMPONENT,
                    H07_EXPERT_RUNTIME_COMPONENT,
                    H08_EXECUTION_COMPONENT,
                    TOOL_INVOKER_INTERNAL,
                    BIONETIKS_EXTERNAL_SERVICE,
                    S8_MEMORY_COMPONENT,
                    OFFLINE_S9_METABOLISM_SERVICE,
                }
            ),
            rationale="H03 SeedFlow is strictly deterministic 43-method cognition with zero LLM and zero downstream asset selection or tool dispatch.",
        ),
        H04_HANDOFF_COMPONENT: CallAuthorityRule(
            caller=H04_HANDOFF_COMPONENT,
            allowed_targets=frozenset({L5_MCO_COMPONENT}),
            prohibited_targets=frozenset(
                {
                    H02_INTAKE_COMPONENT,
                    H03_SEEDFLOW_COMPONENT,
                    H05_CSS_REGISTRY_COMPONENT,  # C07 owned strictly by H06 SeedLink
                    H06_SEEDLINK_COMPONENT,  # Routed by H00 Master, never direct call bypassing Master
                    H07_EXPERT_RUNTIME_COMPONENT,
                    H08_EXECUTION_COMPONENT,
                    TOOL_INVOKER_INTERNAL,
                    LLM_INTERFACE_SERVICE,
                    BIONETIKS_EXTERNAL_SERVICE,
                    S8_MEMORY_COMPONENT,
                    OFFLINE_S9_METABOLISM_SERVICE,
                }
            ),
            rationale="H04 validates C05 readiness and freezes C06 SeedLinkHandoffPackage (Founder U8); never queries CSS, selects assets, or invokes tools/LLMs.",
        ),
        H05_CSS_REGISTRY_COMPONENT: CallAuthorityRule(
            caller=H05_CSS_REGISTRY_COMPONENT,
            allowed_targets=frozenset({L5_MCO_COMPONENT}),
            prohibited_targets=frozenset(
                {
                    H02_INTAKE_COMPONENT,
                    H03_SEEDFLOW_COMPONENT,
                    H04_HANDOFF_COMPONENT,
                    H06_SEEDLINK_COMPONENT,
                    H07_EXPERT_RUNTIME_COMPONENT,
                    H08_EXECUTION_COMPONENT,
                    TOOL_INVOKER_INTERNAL,
                    LLM_INTERFACE_SERVICE,
                    BIONETIKS_EXTERNAL_SERVICE,
                    S8_MEMORY_COMPONENT,
                    OFFLINE_S9_METABOLISM_SERVICE,
                }
            ),
            rationale="H05 CSS Registry passively exposes eligible admitted MI/MKH/MIKH assets on C07->C08; never selects for a mission, activates experts, or self-admits.",
        ),
        H06_SEEDLINK_COMPONENT: CallAuthorityRule(
            caller=H06_SEEDLINK_COMPONENT,
            allowed_targets=frozenset(
                {
                    H05_CSS_REGISTRY_COMPONENT,  # C07 -> C08 authorized query
                    L5_MCO_COMPONENT,
                }
            ),
            prohibited_targets=frozenset(
                {
                    H02_INTAKE_COMPONENT,
                    H03_SEEDFLOW_COMPONENT,
                    H04_HANDOFF_COMPONENT,
                    H07_EXPERT_RUNTIME_COMPONENT,
                    H08_EXECUTION_COMPONENT,
                    TOOL_INVOKER_INTERNAL,
                    LLM_INTERFACE_SERVICE,
                    BIONETIKS_EXTERNAL_SERVICE,
                    S8_MEMORY_COMPONENT,
                    OFFLINE_S9_METABOLISM_SERVICE,
                }
            ),
            rationale="H06 queries H05 CSS via C07 and assembles C09 ActiveIntelligenceStack (REUSE->COMPOSE->CONSTRUCT); never replaces SeedFlow, synthesizes, or executes tools.",
        ),
        H07_EXPERT_RUNTIME_COMPONENT: CallAuthorityRule(
            caller=H07_EXPERT_RUNTIME_COMPONENT,
            allowed_targets=frozenset(
                {
                    LLM_INTERFACE_SERVICE,  # Founder U4: bounded C19 synthesis/consultation only
                    BIONETIKS_EXTERNAL_SERVICE,  # Bounded read-only C18 specialist consultation
                    S7_SRT1_COMPONENT,  # Read-only continuity check
                    L5_MCO_COMPONENT,
                }
            ),
            prohibited_targets=frozenset(
                {
                    H01_GOVERNANCE_COMPONENT,  # Routed by H00, never self-authorization
                    H02_INTAKE_COMPONENT,
                    H03_SEEDFLOW_COMPONENT,
                    H04_HANDOFF_COMPONENT,
                    H05_CSS_REGISTRY_COMPONENT,
                    H06_SEEDLINK_COMPONENT,
                    H08_EXECUTION_COMPONENT,
                    TOOL_INVOKER_INTERNAL,
                    S8_MEMORY_COMPONENT,
                    OFFLINE_S9_METABOLISM_SERVICE,
                }
            ),
            rationale="H07 executes C10-C13 specialist deliberation and synthesis; may invoke LLMInterface (U4) and read-only BIONETIKS (C18); never self-authorizes or dispatches tools.",
        ),
        H08_EXECUTION_COMPONENT: CallAuthorityRule(
            caller=H08_EXECUTION_COMPONENT,
            allowed_targets=frozenset(
                {
                    DEFENSE_COMPLEX_INTERNAL,  # Per-node B06-B09 + S6 boundary enforcement
                    TOOL_INVOKER_INTERNAL,  # Governed C16->C17 dispatch under C14 lease
                    S7_SRT1_COMPONENT,  # Continuity reflection & mid-run advisory
                    S8_MEMORY_COMPONENT,  # Terminal evidence commit under S8 governance/lease
                    L5_MCO_COMPONENT,
                }
            ),
            prohibited_targets=frozenset(
                {
                    LLM_INTERFACE_SERVICE,  # Founder U4: H08 Executor NEVER calls LLMs
                    H02_INTAKE_COMPONENT,
                    H03_SEEDFLOW_COMPONENT,
                    H04_HANDOFF_COMPONENT,
                    H05_CSS_REGISTRY_COMPONENT,
                    H06_SEEDLINK_COMPONENT,
                    H07_EXPERT_RUNTIME_COMPONENT,
                    BIONETIKS_EXTERNAL_SERVICE,
                    OFFLINE_S9_METABOLISM_SERVICE,
                }
            ),
            rationale="H08 builds C15 immutable ExecutionGraph, checks C16 eligibility, dispatches C17 tools under C14 lease, and verifies C20-C22; never calls LLMs or self-grants leases.",
        ),
        S7_SRT1_COMPONENT: CallAuthorityRule(
            caller=S7_SRT1_COMPONENT,
            allowed_targets=frozenset({L5_MCO_COMPONENT}),
            prohibited_targets=frozenset(
                {
                    H00_MASTER_COMPONENT,
                    H01_GOVERNANCE_COMPONENT,
                    H02_INTAKE_COMPONENT,
                    H03_SEEDFLOW_COMPONENT,
                    H04_HANDOFF_COMPONENT,
                    H05_CSS_REGISTRY_COMPONENT,
                    H06_SEEDLINK_COMPONENT,
                    H07_EXPERT_RUNTIME_COMPONENT,
                    H08_EXECUTION_COMPONENT,
                    TOOL_INVOKER_INTERNAL,
                    LLM_INTERFACE_SERVICE,
                    S8_MEMORY_COMPONENT,
                }
            ),
            rationale="SRT-1 is a silent continuity and reflection helper with zero independent stop, execution, or memory-admission authority.",
        ),
        L5_MCO_COMPONENT: CallAuthorityRule(
            caller=L5_MCO_COMPONENT,
            allowed_targets=frozenset(),
            prohibited_targets=frozenset(
                set(CANONICAL_NINE_HARNESSES)
                | {TOOL_INVOKER_INTERNAL, LLM_INTERFACE_SERVICE, S7_SRT1_COMPONENT, S8_MEMORY_COMPONENT}
            ),
            rationale="MCO is strictly read-only observability; it never invokes harnesses, tools, LLMs, or mutates runtime state.",
        ),
    }
)


def enforce_call_authority(caller: str, target: str, *, operation: str = "") -> None:
    """Enforce Spec 02 Call-Authority Matrix (fail-closed on unknown caller or unlisted target)."""
    rule = CALL_AUTHORITY_MATRIX.get(caller)
    if rule is None:
        raise CallAuthorityViolationError(
            f"Spec 02 Call-Authority violation: unrecognized caller {caller!r} attempted to invoke {target!r}"
            + (f" ({operation})" if operation else "")
            + "."
        )
    if target in rule.prohibited_targets or target not in rule.allowed_targets:
        raise CallAuthorityViolationError(
            f"Spec 02 Call-Authority violation: {caller!r} is PROHIBITED from calling {target!r}"
            + (f" ({operation})" if operation else "")
            + f". Rule: {rule.rationale}"
        )


# ── Spec 03: SCIA State Ownership Register (C27 State Access Contract) ──────


VALID_STATE_OPERATIONS: frozenset[str] = frozenset({"READ", "WRITE", "APPEND", "SNAPSHOT", "COMMIT", "RESTORE"})


@dataclass(frozen=True)
class StateDomainOwnership:
    """Canonical semantic state domain ownership & mutability policy (Spec 03 / C27)."""

    domain_id: str
    semantic_owner: str
    permitted_readers: frozenset[str]
    mutability: str  # CONTROLLED_MUTABLE | APPEND_ONLY | IMMUTABLE_SEALED
    restore_can_erase_history: bool = False
    description: str = ""


STATE_OWNERSHIP_REGISTER: Mapping[str, StateDomainOwnership] = MappingProxyType(
    {
        "RUNTIME_LIFECYCLE_STAGE": StateDomainOwnership(
            domain_id="RUNTIME_LIFECYCLE_STAGE",
            semantic_owner=H00_MASTER_COMPONENT,
            permitted_readers=frozenset(CANONICAL_NINE_HARNESSES) | frozenset({L5_MCO_COMPONENT, S7_SRT1_COMPONENT}),
            mutability="CONTROLLED_MUTABLE",
            description="Canonical runtime stage progression, transition ledger, and loop iteration counters.",
        ),
        "GOVERNANCE_POLICY_AND_DECISIONS": StateDomainOwnership(
            domain_id="GOVERNANCE_POLICY_AND_DECISIONS",
            semantic_owner=H01_GOVERNANCE_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT, L5_MCO_COMPONENT}),
            mutability="APPEND_ONLY",
            description="Constitutional evaluations, C14 leases, revocations, overrides, and audit bindings.",
        ),
        "INTAKE_ADMISSION_AND_INTENT_LOCK": StateDomainOwnership(
            domain_id="INTAKE_ADMISSION_AND_INTENT_LOCK",
            semantic_owner=H02_INTAKE_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H02_INTAKE_COMPONENT, H03_SEEDFLOW_COMPONENT, H04_HANDOFF_COMPONENT, S7_SRT1_COMPONENT}),
            mutability="IMMUTABLE_SEALED",
            description="Sealed C01 Raw Intake occurrence, SIG-0 Original Seed Attribution, and confirmed C02 IntentLock.",
        ),
        "SEEDFLOW_WORKING_COGNITION": StateDomainOwnership(
            domain_id="SEEDFLOW_WORKING_COGNITION",
            semantic_owner=H03_SEEDFLOW_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H03_SEEDFLOW_COMPONENT, H04_HANDOFF_COMPONENT}),
            mutability="IMMUTABLE_SEALED",
            description="Deterministic 43-method C03 receipts, UCS/VRM/ERI frames, and sealed C05 EpistemologicalPackage.",
        ),
        "HANDOFF_ACCEPTANCE_AND_CUSTODY": StateDomainOwnership(
            domain_id="HANDOFF_ACCEPTANCE_AND_CUSTODY",
            semantic_owner=H04_HANDOFF_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H04_HANDOFF_COMPONENT, H06_SEEDLINK_COMPONENT, L5_MCO_COMPONENT}),
            mutability="IMMUTABLE_SEALED",
            description="Independent H04 readiness verification and frozen C06 SeedLinkHandoffPackage (Founder U8).",
        ),
        "CSS_REGISTRY_CATALOG": StateDomainOwnership(
            domain_id="CSS_REGISTRY_CATALOG",
            semantic_owner=H05_CSS_REGISTRY_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H05_CSS_REGISTRY_COMPONENT, H06_SEEDLINK_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT}),
            mutability="CONTROLLED_MUTABLE",
            description="Admitted MI/MKH/MIKH competence catalog and REVIEW_REQUIRED quarantine entries.",
        ),
        "SEEDLINK_SELECTION_STACK": StateDomainOwnership(
            domain_id="SEEDLINK_SELECTION_STACK",
            semantic_owner=H06_SEEDLINK_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H06_SEEDLINK_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT}),
            mutability="IMMUTABLE_SEALED",
            description="Bounded C07 queries and version-sealed C09 ActiveIntelligenceStack.",
        ),
        "EXPERT_DELIBERATION_SYNTHESIS": StateDomainOwnership(
            domain_id="EXPERT_DELIBERATION_SYNTHESIS",
            semantic_owner=H07_EXPERT_RUNTIME_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT, H08_EXECUTION_COMPONENT}),
            mutability="IMMUTABLE_SEALED",
            description="Bounded C10-C13 specialist findings, dissent preservation, and UnifiedIntelligencePackage.",
        ),
        "EXECUTION_PLAN_GRAPH": StateDomainOwnership(
            domain_id="EXECUTION_PLAN_GRAPH",
            semantic_owner=H08_EXECUTION_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT, S7_SRT1_COMPONENT, S8_MEMORY_COMPONENT}),
            mutability="IMMUTABLE_SEALED",
            description="Submitted C15 ExecutionPlanGraph; byte-identical once approved (changes require new version + fresh C14).",
        ),
        "EXECUTION_TRACE_GRAPH": StateDomainOwnership(
            domain_id="EXECUTION_TRACE_GRAPH",
            semantic_owner=H08_EXECUTION_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT, S7_SRT1_COMPONENT, S8_MEMORY_COMPONENT, L5_MCO_COMPONENT}),
            mutability="APPEND_ONLY",
            description="Separate append-only execution observations, C16 eligibility checks, C17 receipts, and rollback evidence.",
        ),
        "SRT1_CONTINUITY_STREAM": StateDomainOwnership(
            domain_id="SRT1_CONTINUITY_STREAM",
            semantic_owner=S7_SRT1_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H02_INTAKE_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT, H08_EXECUTION_COMPONENT, S7_SRT1_COMPONENT, S8_MEMORY_COMPONENT}),
            mutability="APPEND_ONLY",
            description="Hash-chained living SRT-1 continuity events, active intent, decisions, and post-run reflections.",
        ),
        "MEMORY_PYRAMID_STORE": StateDomainOwnership(
            domain_id="MEMORY_PYRAMID_STORE",
            semantic_owner=S8_MEMORY_COMPONENT,
            permitted_readers=frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, H08_EXECUTION_COMPONENT, S7_SRT1_COMPONENT, S8_MEMORY_COMPONENT}),
            mutability="APPEND_ONLY",
            description="4-Layer Memory Pyramid (Reflex, Regenerative, Lineage Index, Ed25519 Signature Anchor).",
        ),
        "MCO_OBSERVATION_LOG": StateDomainOwnership(
            domain_id="MCO_OBSERVATION_LOG",
            semantic_owner=L5_MCO_COMPONENT,
            permitted_readers=frozenset(CANONICAL_NINE_HARNESSES) | frozenset({L5_MCO_COMPONENT}),
            mutability="APPEND_ONLY",
            description="Read-only append-only C28 oversight events.",
        ),
    }
)


def _require_strict_bool(name: str, value: Any, exc_cls: type[Exception]) -> bool:
    if type(value) is not bool:
        raise exc_cls(f"Strict boolean required for {name!r}; got {type(value).__name__} ({value!r}).")
    return value


def enforce_state_access(
    *,
    accessor: str,
    domain_id: str,
    operation: str,
    artifact_already_sealed: bool = False,
    attempts_history_erasure_or_lease_revival: bool = False,
) -> None:
    """Enforce Spec 03 State Ownership Register & C27 State Access Contract."""
    _require_strict_bool("artifact_already_sealed", artifact_already_sealed, StateOwnershipViolationError)
    _require_strict_bool(
        "attempts_history_erasure_or_lease_revival",
        attempts_history_erasure_or_lease_revival,
        StateOwnershipViolationError,
    )
    op = str(operation).upper().strip()
    if op not in VALID_STATE_OPERATIONS:
        raise StateOwnershipViolationError(f"Spec 03 / C27 violation: invalid state operation {operation!r}.")
    entry = STATE_OWNERSHIP_REGISTER.get(domain_id)
    if entry is None:
        raise StateOwnershipViolationError(f"Spec 03 / C27 violation: unknown state domain {domain_id!r}.")

    if op in {"READ", "SNAPSHOT"}:
        if accessor != entry.semantic_owner and accessor not in entry.permitted_readers:
            raise StateOwnershipViolationError(
                f"Spec 03 / C27 violation: {accessor!r} is not permitted to {op} state domain {domain_id!r} "
                f"(owner={entry.semantic_owner!r})."
            )
        return

    # Mutating operations: WRITE, APPEND, COMMIT, RESTORE
    if accessor != entry.semantic_owner:
        raise StateOwnershipViolationError(
            f"Spec 03 / C27 violation: cross-owner mutation denied — {accessor!r} attempted {op} on "
            f"{domain_id!r}, which is exclusively owned by {entry.semantic_owner!r}."
        )
    if op == "RESTORE":
        if attempts_history_erasure_or_lease_revival:
            raise StateOwnershipViolationError(
                f"Spec 03 / C27 violation: RESTORE on {domain_id!r} cannot erase append-only history, "
                "undo external effects, or revive revoked C14 leases."
            )
        if entry.mutability in {"APPEND_ONLY", "IMMUTABLE_SEALED"}:
            raise StateOwnershipViolationError(
                f"Spec 03 / C27 violation: RESTORE forbidden on {entry.mutability} domain {domain_id!r}."
            )
    if entry.mutability == "IMMUTABLE_SEALED" and artifact_already_sealed and op in {"WRITE", "APPEND", "COMMIT", "RESTORE"}:
        raise StateOwnershipViolationError(
            f"Spec 03 / C27 violation: in-place {op} on already-sealed {domain_id!r} is prohibited — "
            "must create a new versioned artifact via lawful loop re-entry."
        )
    if entry.mutability == "APPEND_ONLY" and op != "APPEND":
        raise StateOwnershipViolationError(
            f"Spec 03 / C27 violation: operation {op!r} forbidden on APPEND_ONLY domain {domain_id!r} — only APPEND is permitted."
        )


# ── Spec 05: SCIA Loop Governance Register (Named Bounded Loops) ────────────


@dataclass(frozen=True)
class LoopGovernanceRule:
    """Canonical specification of one authorized backward/re-entry loop (Spec 05 / C31)."""

    loop_id: str
    owner_harness: str
    allowed_from_states: frozenset[str]
    allowed_target_states: frozenset[str]
    governing_contract_ids: tuple[str, ...]
    max_iterations: int
    requires_h01_approval: bool
    requires_fresh_c14_lease: bool = False
    requires_new_plan_version: bool = False
    escalation_rule: str = "ESCALATE_TO_HUMAN_OR_CONTAIN"
    description: str = ""


LOOP_GOVERNANCE_REGISTER: Mapping[str, LoopGovernanceRule] = MappingProxyType(
    {
        "LOOP_INTAKE_CLARIFICATION": LoopGovernanceRule(
            loop_id="LOOP_INTAKE_CLARIFICATION",
            owner_harness=H02_INTAKE_COMPONENT,
            allowed_from_states=frozenset({"S0", "WAITING_FOR_USER"}),
            allowed_target_states=frozenset({"S0"}),
            governing_contract_ids=("C04",),
            max_iterations=3,
            requires_h01_approval=False,
            escalation_rule="HOLD_WAITING_FOR_USER_ZERO_INFERRED_CONSENT",
            description="Human clarification loop at S0 before IntentLock; timeout never implies consent.",
        ),
        "LOOP_SEEDFLOW_REFINEMENT": LoopGovernanceRule(
            loop_id="LOOP_SEEDFLOW_REFINEMENT",
            owner_harness=H03_SEEDFLOW_COMPONENT,
            allowed_from_states=frozenset({"S1"}),
            allowed_target_states=frozenset({"S1"}),
            governing_contract_ids=("C03", "C31"),
            max_iterations=2,
            requires_h01_approval=True,
            escalation_rule="ESCALATE_TO_H00_FAILURE_CONTAINMENT",
            description="Bounded deterministic SeedFlow re-evaluation preserving all 43 method receipts.",
        ),
        "LOOP_HANDOFF_REJECTION_RETURN": LoopGovernanceRule(
            loop_id="LOOP_HANDOFF_REJECTION_RETURN",
            owner_harness=H04_HANDOFF_COMPONENT,
            allowed_from_states=frozenset({"S1", "S2"}),
            allowed_target_states=frozenset({"S1"}),
            governing_contract_ids=("C06", "C31"),
            max_iterations=2,
            requires_h01_approval=True,
            escalation_rule="ESCALATE_TO_H01_GOVERNANCE",
            description="Return from H04 readiness failure back to H03 SeedFlow without mutating original SIG-0.",
        ),
        "LOOP_SEEDLINK_GAP_RESELECTION": LoopGovernanceRule(
            loop_id="LOOP_SEEDLINK_GAP_RESELECTION",
            owner_harness=H06_SEEDLINK_COMPONENT,
            allowed_from_states=frozenset({"S2", "S3"}),
            allowed_target_states=frozenset({"S2"}),
            governing_contract_ids=("C09", "C31"),
            max_iterations=2,
            requires_h01_approval=True,
            escalation_rule="ESCALATE_TO_H01_GOVERNANCE",
            description="Bounded reselection/Auto-MIKH gap resolution back to H06 SeedLink.",
        ),
        "LOOP_TRANSIENT_ORGAN_RECOVERY": LoopGovernanceRule(
            loop_id="LOOP_TRANSIENT_ORGAN_RECOVERY",
            owner_harness=H00_MASTER_COMPONENT,
            allowed_from_states=frozenset({"S1", "S2", "S3", "S4", "S5", "S6"}),
            allowed_target_states=frozenset({"S1", "S2", "S3", "S4", "S5", "S6"}),
            governing_contract_ids=("C30", "C31"),
            max_iterations=2,
            requires_h01_approval=True,
            escalation_rule="SEAL_RUNTIME_FAILURE_AND_HALT",
            description="Bounded H01-approved retry for transient same-stage organ errors (never security/contract faults).",
        ),
        "LOOP_ADAPTIVE_EXECUTION_REPLAN": LoopGovernanceRule(
            loop_id="LOOP_ADAPTIVE_EXECUTION_REPLAN",
            owner_harness=H08_EXECUTION_COMPONENT,
            allowed_from_states=frozenset({"S6"}),
            allowed_target_states=frozenset({"S4"}),
            governing_contract_ids=("C15", "C14", "C31"),
            max_iterations=5,
            requires_h01_approval=True,
            requires_fresh_c14_lease=True,
            requires_new_plan_version=True,
            escalation_rule="SEAL_FAILED_S6_AND_PERSIST_LINEAGE",
            description="Bounded ADAPTIVE replanning S6 -> H01 Recovery -> H00 LoopReentry -> S4 replan_subgraph (new version) -> H04 -> Fresh S5 Lease -> S6.",
        ),
    }
)


def enforce_loop_reentry(
    *,
    loop_id: str,
    from_state: str,
    to_state: str,
    iteration: int,
    governance_approved: bool,
    max_iterations_override: int | None = None,
) -> LoopGovernanceRule:
    """Enforce Spec 05 Loop Governance Register on every backward/re-entry loop."""
    _require_strict_bool("governance_approved", governance_approved, LoopGovernanceViolationError)
    rule = LOOP_GOVERNANCE_REGISTER.get(loop_id)
    if rule is None:
        raise LoopGovernanceViolationError(
            f"Spec 05 Loop Governance violation: unregistered loop_id {loop_id!r} ({from_state} -> {to_state})."
        )
    if from_state not in rule.allowed_from_states or to_state not in rule.allowed_target_states:
        raise LoopGovernanceViolationError(
            f"Spec 05 Loop Governance violation: loop {loop_id!r} does not permit {from_state!r} -> {to_state!r} "
            f"(allowed {sorted(rule.allowed_from_states)} -> {sorted(rule.allowed_target_states)})."
        )
    if loop_id == "LOOP_TRANSIENT_ORGAN_RECOVERY" and from_state != to_state:
        raise LoopGovernanceViolationError(
            f"Spec 05 Loop Governance violation: LOOP_TRANSIENT_ORGAN_RECOVERY must re-enter the same stage "
            f"(got {from_state!r} -> {to_state!r})."
        )
    if not isinstance(iteration, int) or isinstance(iteration, bool) or iteration < 1:
        raise LoopGovernanceViolationError(
            f"Spec 05 Loop Governance violation: iteration must be integer >= 1 (got {iteration!r})."
        )
    cap = rule.max_iterations
    if max_iterations_override is not None:
        if not isinstance(max_iterations_override, int) or isinstance(max_iterations_override, bool) or max_iterations_override < 0:
            raise LoopGovernanceViolationError(
                f"Spec 05 Loop Governance violation: invalid max_iterations_override {max_iterations_override!r}."
            )
        # Override may only NARROW the constitutional cap, never widen it!
        cap = min(cap, max_iterations_override)
    if iteration > cap:
        raise LoopGovernanceViolationError(
            f"Spec 05 Loop Governance violation: loop {loop_id!r} exceeded bound "
            f"(iteration={iteration} > cap={cap}; escalation={rule.escalation_rule})."
        )
    if rule.requires_h01_approval and governance_approved is not True:
        raise LoopGovernanceViolationError(
            f"Spec 05 Loop Governance violation: loop {loop_id!r} requires explicit H01 Governance approval."
        )
    return rule


# ── Spec 04: SCIA Runtime Transition Matrix ─────────────────────────────────


ALLOWED_TRANSITION_TYPES: frozenset[str] = frozenset({"FORWARD", "LOOP_RETURN"})

ALLOWED_FORWARD_TRANSITIONS: Mapping[str | None, frozenset[str]] = MappingProxyType(
    {
        None: frozenset({"S0"}),
        "S0": frozenset({"S1", "WAITING_FOR_USER", "BLOCKED_AT_ENTRY", "CANCELLED"}),
        "WAITING_FOR_USER": frozenset({"S0", "CANCELLED"}),
        "S1": frozenset({"S2", "FAILED", "ESCALATED"}),
        "S2": frozenset({"S3", "BLOCKED_AT_S2", "FAILED", "ESCALATED"}),
        "S3": frozenset({"S4", "FAILED", "ESCALATED"}),
        "S4": frozenset({"S5", "FAILED", "ESCALATED"}),
        "S5": frozenset({"S6", "S7", "WAITING_FOR_APPROVAL", "BLOCKED_AT_S5", "ESCALATED"}),
        "WAITING_FOR_APPROVAL": frozenset({"S5", "S7", "BLOCKED_AT_S5", "CANCELLED"}),
        "S6": frozenset({"S7", "FAILED_S6", "ESCALATED"}),
        "S7": frozenset({"S8", "FAILED"}),
        "S8": frozenset({"COMPLETED", "COMPLETED_WITH_WARNINGS", "BLOCKED_AT_ENTRY", "BLOCKED_AT_S2", "BLOCKED_AT_S5", "FAILED_S6", "ESCALATED"}),
    }
)


def enforce_runtime_transition(
    from_state: str | None,
    to_state: str,
    *,
    transition_type: str = "FORWARD",
    allow_s5_blocked_to_s7: bool = False,
    loop_id: str | None = None,
    loop_iteration: int = 1,
    governance_approved: bool = False,
) -> None:
    """Enforce Spec 04 Runtime Transition Matrix (zero forward skipping, zero unregistered loops, strict transition types)."""
    _require_strict_bool("allow_s5_blocked_to_s7", allow_s5_blocked_to_s7, TransitionLawViolationError)
    _require_strict_bool("governance_approved", governance_approved, TransitionLawViolationError)
    ttype = str(transition_type).upper().strip()
    if ttype not in ALLOWED_TRANSITION_TYPES:
        raise TransitionLawViolationError(
            f"Spec 04 Transition Matrix violation: invalid transition_type {transition_type!r} "
            f"(allowed={sorted(ALLOWED_TRANSITION_TYPES)})."
        )
    if ttype == "LOOP_RETURN":
        if not loop_id:
            raise TransitionLawViolationError(
                f"Spec 04 Transition Matrix violation: LOOP_RETURN {from_state!r} -> {to_state!r} requires a registered loop_id."
            )
        enforce_loop_reentry(
            loop_id=loop_id,
            from_state=str(from_state or ""),
            to_state=to_state,
            iteration=loop_iteration,
            governance_approved=governance_approved,
        )
        return

    if from_state in {"S5", "WAITING_FOR_APPROVAL"} and to_state == "S7" and allow_s5_blocked_to_s7 is not True:
        raise TransitionLawViolationError(
            f"Spec 04 Transition Matrix violation: {from_state} -> S7 bypass is ONLY permitted when S5 explicitly blocked S6."
        )

    allowed = ALLOWED_FORWARD_TRANSITIONS.get(from_state, frozenset())
    if to_state not in allowed:
        raise TransitionLawViolationError(
            f"Spec 04 Transition Matrix violation: illegal transition {from_state!r} -> {to_state!r} "
            f"(type={ttype}; allowed from {from_state!r}: {sorted(allowed)})."
        )


# ── Spec 06: SCIA Artifact Registry ─────────────────────────────────────────


@dataclass(frozen=True)
class ArtifactSpec:
    """Canonical specification of one SCIA runtime artifact (Spec 06)."""

    artifact_type: str
    owning_harness: str
    required_sig_stage: str
    contract_id: str
    mutability: str
    requires_durable_custody: bool
    requires_creator_attribution: bool = True


ARTIFACT_REGISTRY: Mapping[str, ArtifactSpec] = MappingProxyType(
    {
        "IntentLock": ArtifactSpec("IntentLock", H02_INTAKE_COMPONENT, "SIG-1", "C02", "IMMUTABLE_SEALED", True),
        "CognitiveHandoffPackage": ArtifactSpec("CognitiveHandoffPackage", H02_INTAKE_COMPONENT, "SIG-1", "C02", "IMMUTABLE_SEALED", True),
        "EpistemologicalPackage": ArtifactSpec("EpistemologicalPackage", H03_SEEDFLOW_COMPONENT, "SIG-2", "C05", "IMMUTABLE_SEALED", True),
        "SeedLinkHandoffPackage": ArtifactSpec("SeedLinkHandoffPackage", H04_HANDOFF_COMPONENT, "SIG-TRANSITION", "C06", "IMMUTABLE_SEALED", True),
        "AssetExposure": ArtifactSpec("AssetExposure", H05_CSS_REGISTRY_COMPONENT, "SIG-TRANSITION", "C08", "IMMUTABLE_SEALED", True),
        "ActiveIntelligenceStack": ArtifactSpec("ActiveIntelligenceStack", H06_SEEDLINK_COMPONENT, "SIG-3", "C09", "IMMUTABLE_SEALED", True),
        "ExpertRuntimeResult": ArtifactSpec("ExpertRuntimeResult", H07_EXPERT_RUNTIME_COMPONENT, "SIG-4", "C12", "IMMUTABLE_SEALED", True),
        "ExecutionPlanGraph": ArtifactSpec("ExecutionPlanGraph", H08_EXECUTION_COMPONENT, "SIG-5", "C15", "IMMUTABLE_SEALED", True),
        "ApprovedExecutionPackage": ArtifactSpec("ApprovedExecutionPackage", H01_GOVERNANCE_COMPONENT, "SIG-5", "C14", "IMMUTABLE_SEALED", True),
        "ExecutionOutcomeReport": ArtifactSpec("ExecutionOutcomeReport", H08_EXECUTION_COMPONENT, "SIG-6", "C21", "IMMUTABLE_SEALED", True),
        "ReflectionArtifact": ArtifactSpec("ReflectionArtifact", S7_SRT1_COMPONENT, "SIG-6", "C24", "APPEND_ONLY", True),
        "MemoryCommitRecord": ArtifactSpec("MemoryCommitRecord", S8_MEMORY_COMPONENT, "SIG-7", "C25", "APPEND_ONLY", True),
        "GriotNarrativeRecord": ArtifactSpec("GriotNarrativeRecord", S8_MEMORY_COMPONENT, "SIG-7", "C25", "APPEND_ONLY", True),
        "GriotContextPackage": ArtifactSpec("GriotContextPackage", S8_MEMORY_COMPONENT, "SIG-7", "C24", "IMMUTABLE_SEALED", True),
        "PostRuntimeHandoff": ArtifactSpec("PostRuntimeHandoff", S8_MEMORY_COMPONENT, "SIG-7", "C25", "IMMUTABLE_SEALED", True),
    }
)


def validate_artifact_registration(
    *,
    artifact_type: str,
    producer_component: str,
    sig_stage: str,
    seed_signature_reference: str,
    has_creator_attribution: bool = True,
) -> ArtifactSpec:
    """Enforce Spec 06 Artifact Registry — zero unsigned or wrong-owner artifacts."""
    _require_strict_bool("has_creator_attribution", has_creator_attribution, ArtifactRegistryViolationError)
    spec = ARTIFACT_REGISTRY.get(artifact_type)
    if spec is None:
        raise ArtifactRegistryViolationError(f"Spec 06 Artifact Registry violation: unknown artifact_type {artifact_type!r}.")
    if producer_component != spec.owning_harness:
        raise ArtifactRegistryViolationError(
            f"Spec 06 Artifact Registry violation: {producer_component!r} cannot produce {artifact_type!r} "
            f"(owner={spec.owning_harness!r})."
        )
    if sig_stage != spec.required_sig_stage:
        raise ArtifactRegistryViolationError(
            f"Spec 06 Artifact Registry violation: {artifact_type!r} requires sig_stage {spec.required_sig_stage!r} "
            f"(got {sig_stage!r})."
        )
    if not str(seed_signature_reference or "").strip():
        raise ArtifactRegistryViolationError(
            f"Spec 06 Artifact Registry violation: {artifact_type!r} is missing a valid Seed Signature reference."
        )
    if spec.requires_creator_attribution and has_creator_attribution is not True:
        raise ArtifactRegistryViolationError(
            f"Spec 06 Artifact Registry violation: {artifact_type!r} is missing non-strippable SIG-0 Creator Attribution."
        )
    return spec


# ── Spec 07: SCIA Seed Signature Specification ──────────────────────────────


@dataclass(frozen=True)
class SignatureStageRule:
    """Authoritative Seed Signature stage binding (Spec 07 / C32)."""

    sig_stage: str
    allowed_issuers: frozenset[str]
    proves_integrity_only_not_truth: bool = True
    personal_creator_signing_optional: bool = True
    private_creator_key_never_imported: bool = True


SEED_SIGNATURE_SPEC: Mapping[str, SignatureStageRule] = MappingProxyType(
    {
        "SIG-0": SignatureStageRule("SIG-0", frozenset({H00_MASTER_COMPONENT, H02_INTAKE_COMPONENT})),
        "SIG-1": SignatureStageRule("SIG-1", frozenset({H02_INTAKE_COMPONENT})),
        "SIG-2": SignatureStageRule("SIG-2", frozenset({H03_SEEDFLOW_COMPONENT})),
        "SIG-3": SignatureStageRule("SIG-3", frozenset({H06_SEEDLINK_COMPONENT})),
        "SIG-4": SignatureStageRule("SIG-4", frozenset({H07_EXPERT_RUNTIME_COMPONENT})),
        "SIG-5": SignatureStageRule("SIG-5", frozenset({H08_EXECUTION_COMPONENT, H01_GOVERNANCE_COMPONENT})),
        "SIG-6": SignatureStageRule("SIG-6", frozenset({H08_EXECUTION_COMPONENT, S7_SRT1_COMPONENT})),
        "SIG-7": SignatureStageRule("SIG-7", frozenset({S7_SRT1_COMPONENT, S8_MEMORY_COMPONENT, H00_MASTER_COMPONENT})),
        "SIG-TRANSITION": SignatureStageRule(
            "SIG-TRANSITION",
            frozenset(CANONICAL_NINE_HARNESSES) | frozenset({S7_SRT1_COMPONENT, S8_MEMORY_COMPONENT}),
        ),
        "SIG-OBS": SignatureStageRule(
            "SIG-OBS",
            frozenset({H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, L5_MCO_COMPONENT, S7_SRT1_COMPONENT}),
        ),
    }
)


def validate_signature_stage_policy(
    *,
    sig_stage: str,
    issuer_component: str,
    imports_external_private_key: bool = False,
) -> SignatureStageRule:
    """Enforce Spec 07 Seed Signature Specification."""
    _require_strict_bool("imports_external_private_key", imports_external_private_key, SignaturePolicyViolationError)
    if imports_external_private_key is True:
        raise SignaturePolicyViolationError(
            "Spec 07 Seed Signature violation: external creator private keys may NEVER be imported into runtime."
        )
    rule = SEED_SIGNATURE_SPEC.get(sig_stage)
    if rule is None:
        raise SignaturePolicyViolationError(f"Spec 07 Seed Signature violation: unknown sig_stage {sig_stage!r}.")
    if issuer_component not in rule.allowed_issuers:
        raise SignaturePolicyViolationError(
            f"Spec 07 Seed Signature violation: {issuer_component!r} is not authorized to seal {sig_stage!r} "
            f"(allowed={sorted(rule.allowed_issuers)})."
        )
    return rule


# ── Spec 08: SCIA Memory Boundary Specification (C26) ───────────────────────


@dataclass(frozen=True)
class MemoryLayerPolicy:
    """Admission and write rules for each Memory Pyramid layer + CSS admission (Spec 08 / C26)."""

    layer_id: str
    authorized_store_writer: str
    requires_substantive_validation: bool
    requires_governance_decision: bool
    requires_merge_lease: bool
    never_self_admitted_by: frozenset[str]


MEMORY_BOUNDARY_SPEC: Mapping[str, MemoryLayerPolicy] = MappingProxyType(
    {
        "REFLEX": MemoryLayerPolicy(
            layer_id="REFLEX",
            authorized_store_writer=S8_MEMORY_COMPONENT,
            requires_substantive_validation=False,
            requires_governance_decision=True,
            requires_merge_lease=True,
            never_self_admitted_by=frozenset({S7_SRT1_COMPONENT, OFFLINE_S9_METABOLISM_SERVICE, H07_EXPERT_RUNTIME_COMPONENT}),
        ),
        "REGENERATIVE": MemoryLayerPolicy(
            layer_id="REGENERATIVE",
            authorized_store_writer=S8_MEMORY_COMPONENT,
            requires_substantive_validation=True,
            requires_governance_decision=True,
            requires_merge_lease=True,
            never_self_admitted_by=frozenset({S7_SRT1_COMPONENT, OFFLINE_S9_METABOLISM_SERVICE, H01_GOVERNANCE_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT}),
        ),
        "LINEAGE_INDEX": MemoryLayerPolicy(
            layer_id="LINEAGE_INDEX",
            authorized_store_writer=S8_MEMORY_COMPONENT,
            requires_substantive_validation=False,
            requires_governance_decision=True,
            requires_merge_lease=True,
            never_self_admitted_by=frozenset({S7_SRT1_COMPONENT, OFFLINE_S9_METABOLISM_SERVICE}),
        ),
        "SIGNATURE_ANCHOR": MemoryLayerPolicy(
            layer_id="SIGNATURE_ANCHOR",
            authorized_store_writer=S8_MEMORY_COMPONENT,
            requires_substantive_validation=False,
            requires_governance_decision=True,
            requires_merge_lease=True,
            never_self_admitted_by=frozenset({S7_SRT1_COMPONENT, OFFLINE_S9_METABOLISM_SERVICE}),
        ),
        "CSS_REGISTRY_ADMISSION": MemoryLayerPolicy(
            layer_id="CSS_REGISTRY_ADMISSION",
            authorized_store_writer=H05_CSS_REGISTRY_COMPONENT,
            requires_substantive_validation=True,
            requires_governance_decision=True,
            requires_merge_lease=False,
            never_self_admitted_by=frozenset({S7_SRT1_COMPONENT, OFFLINE_S9_METABOLISM_SERVICE, H06_SEEDLINK_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT}),
        ),
    }
)


def enforce_memory_boundary(
    *,
    writer_component: str,
    target_layer: str,
    has_substantive_validation: bool,
    has_governance_decision: bool,
    has_merge_lease: bool,
) -> MemoryLayerPolicy:
    """Enforce Spec 08 Memory Boundary Specification & C26 separated admission law."""
    _require_strict_bool("has_substantive_validation", has_substantive_validation, MemoryBoundaryViolationError)
    _require_strict_bool("has_governance_decision", has_governance_decision, MemoryBoundaryViolationError)
    _require_strict_bool("has_merge_lease", has_merge_lease, MemoryBoundaryViolationError)
    policy = MEMORY_BOUNDARY_SPEC.get(target_layer)
    if policy is None:
        raise MemoryBoundaryViolationError(f"Spec 08 / C26 violation: unknown memory layer {target_layer!r}.")
    if writer_component in policy.never_self_admitted_by or writer_component != policy.authorized_store_writer:
        raise MemoryBoundaryViolationError(
            f"Spec 08 / C26 violation: {writer_component!r} cannot write/admit into {target_layer!r} "
            f"(authorized store writer={policy.authorized_store_writer!r})."
        )
    if policy.requires_substantive_validation and has_substantive_validation is not True:
        raise MemoryBoundaryViolationError(
            f"Spec 08 / C26 violation: {target_layer!r} admission requires substantive epistemic validation."
        )
    if policy.requires_governance_decision and has_governance_decision is not True:
        raise MemoryBoundaryViolationError(
            f"Spec 08 / C26 violation: {target_layer!r} admission requires signed H01 Governance permission."
        )
    if policy.requires_merge_lease and has_merge_lease is not True:
        raise MemoryBoundaryViolationError(
            f"Spec 08 / C26 violation: {target_layer!r} admission requires a verified MergeLease."
        )
    return policy


# ── Spec 09: SCIA LLM Participation Authority (Ratified Founder Ruling U4) ──


@dataclass(frozen=True)
class LLMParticipationRule:
    """Per-owner C19 Model Invocation permission (Spec 09 / Founder Ruling U4)."""

    canonical_harness: str
    permitted: bool
    accepted_organ_aliases: frozenset[str]
    allowed_purposes: str
    prohibited_uses: tuple[str, ...]


LLM_PARTICIPATION_AUTHORITY: Mapping[str, LLMParticipationRule] = MappingProxyType(
    {
        H07_EXPERT_RUNTIME_COMPONENT: LLMParticipationRule(
            canonical_harness=H07_EXPERT_RUNTIME_COMPONENT,
            permitted=True,
            accepted_organ_aliases=frozenset(
                {
                    H07_EXPERT_RUNTIME_COMPONENT,
                    "H07",
                    "SION_H07",
                    "H07_EXPERT_RUNTIME",
                    "SION_H07_EXPERT_RUNTIME",
                    "EXPERT_RUNTIME",
                }
            ),
            allowed_purposes="Bounded specialist synthesis and read-only consultation behind 8-Gate Return Filter + SRT-1.",
            prohibited_uses=("self_authorization", "tool_dispatch", "plan_mutation", "seedflow_replacement"),
        ),
        H02_INTAKE_COMPONENT: LLMParticipationRule(
            canonical_harness=H02_INTAKE_COMPONENT,
            permitted=True,
            accepted_organ_aliases=frozenset(
                {
                    H02_INTAKE_COMPONENT,
                    "H02",
                    "SION_H02",
                    "H02_INTAKE",
                    "SION_H02_GREETER",
                    "SION_GREETER",
                }
            ),
            allowed_purposes="Optional conversational greeting/clarification voice ONLY (never intent mutation, never execution).",
            prohibited_uses=("intent_lock_mutation", "bypass_h01_safety", "cognition_replacement", "tool_dispatch"),
        ),
        H03_SEEDFLOW_COMPONENT: LLMParticipationRule(
            canonical_harness=H03_SEEDFLOW_COMPONENT,
            permitted=False,
            accepted_organ_aliases=frozenset({H03_SEEDFLOW_COMPONENT, "H03", "SION_H03", "SEEDFLOW"}),
            allowed_purposes="NONE — SeedFlow is strictly 0% LLM deterministic 43-method cognition.",
            prohibited_uses=("all_llm_calls",),
        ),
        H08_EXECUTION_COMPONENT: LLMParticipationRule(
            canonical_harness=H08_EXECUTION_COMPONENT,
            permitted=False,
            accepted_organ_aliases=frozenset({H08_EXECUTION_COMPONENT, "H08", "SION_H08", "EXECUTOR", "TOOL_INVOKER", "TOOLCHAIN", "EXECUTION_GRAPH"}),
            allowed_purposes="NONE — Execution/ToolInvoker/ToolChain NEVER invoke LLMs.",
            prohibited_uses=("all_llm_calls",),
        ),
        H00_MASTER_COMPONENT: LLMParticipationRule(
            canonical_harness=H00_MASTER_COMPONENT,
            permitted=False,
            accepted_organ_aliases=frozenset({H00_MASTER_COMPONENT, "H00", "MASTER"}),
            allowed_purposes="NONE — Master coordinates without LLM cognition.",
            prohibited_uses=("all_llm_calls",),
        ),
        H01_GOVERNANCE_COMPONENT: LLMParticipationRule(
            canonical_harness=H01_GOVERNANCE_COMPONENT,
            permitted=False,
            accepted_organ_aliases=frozenset({H01_GOVERNANCE_COMPONENT, "H01", "GOVERNANCE"}),
            allowed_purposes="NONE — Constitutional governance is deterministic, never delegated to an LLM.",
            prohibited_uses=("all_llm_calls",),
        ),
        H04_HANDOFF_COMPONENT: LLMParticipationRule(
            canonical_harness=H04_HANDOFF_COMPONENT,
            permitted=False,
            accepted_organ_aliases=frozenset({H04_HANDOFF_COMPONENT, "H04", "HANDOFF"}),
            allowed_purposes="NONE — Handoff verifies and freezes deterministically.",
            prohibited_uses=("all_llm_calls",),
        ),
        H05_CSS_REGISTRY_COMPONENT: LLMParticipationRule(
            canonical_harness=H05_CSS_REGISTRY_COMPONENT,
            permitted=False,
            accepted_organ_aliases=frozenset({H05_CSS_REGISTRY_COMPONENT, "H05", "CSS_REGISTRY"}),
            allowed_purposes="NONE — CSS Registry exposes admitted assets deterministically.",
            prohibited_uses=("all_llm_calls",),
        ),
        H06_SEEDLINK_COMPONENT: LLMParticipationRule(
            canonical_harness=H06_SEEDLINK_COMPONENT,
            permitted=False,
            accepted_organ_aliases=frozenset({H06_SEEDLINK_COMPONENT, "H06", "SEEDLINK"}),
            allowed_purposes="NONE — SeedLink competence assembly is deterministic.",
            prohibited_uses=("all_llm_calls",),
        ),
    }
)

_PERMITTED_LLM_CALLER_ALIASES: frozenset[str] = frozenset(
    alias.upper()
    for rule in LLM_PARTICIPATION_AUTHORITY.values()
    if rule.permitted
    for alias in rule.accepted_organ_aliases
)


_H02_ALLOWED_PURPOSE_KEYWORDS: tuple[str, ...] = (
    "greet",
    "welcome",
    "clarif",
    "voice",
    "natural_greeter",
    "intake_reply",
)
_H02_PROHIBITED_PURPOSE_KEYWORDS: tuple[str, ...] = (
    "seedflow",
    "cognition",
    "synth",
    "plan",
    "tool",
    "dispatch",
    "execut",
    "mutate",
    "intent_lock",
    "override",
    "bypass",
    "promote",
    "admit",
    "memory",
    "govern",
)
_H02_ALIASES: frozenset[str] = frozenset(
    a.upper() for a in LLM_PARTICIPATION_AUTHORITY[H02_INTAKE_COMPONENT].accepted_organ_aliases
)
_H07_ALIASES: frozenset[str] = frozenset(
    a.upper() for a in LLM_PARTICIPATION_AUTHORITY[H07_EXPERT_RUNTIME_COMPONENT].accepted_organ_aliases
)


def is_permitted_llm_caller(requesting_organ: str, *, purpose: str | None = None) -> tuple[bool, str]:
    """Check Spec 09 LLM Participation Authority (Founder U4) — fail-closed on unlisted callers, whitespace/control chars, and prohibited H02 purposes."""
    if not isinstance(requesting_organ, str) or not requesting_organ:
        return False, "Spec 09 / U4 violation: empty requesting_organ."
    if requesting_organ != requesting_organ.strip() or any(ord(ch) < 32 or ord(ch) == 127 for ch in requesting_organ):
        return False, f"Spec 09 / U4 violation: untrimmed or control-character caller {requesting_organ!r} rejected."
    norm = requesting_organ.upper()
    if norm in _H07_ALIASES:
        if purpose is not None:
            p_low = str(purpose).strip().lower()
            if any(bad in p_low for bad in ("self_authoriz", "tool_dispatch", "plan_mutat", "seedflow_replace", "bypass")):
                return False, f"Spec 09 / U4 violation: H07 purpose {purpose!r} violates bounded synthesis/consultation scope."
        return True, f"permitted under Spec 09 / U4 ({requesting_organ})"
    if norm in _H02_ALIASES:
        if purpose is not None:
            p_low = str(purpose).strip().lower()
            if not p_low:
                return False, "Spec 09 / U4 violation: H02 Intake LLM call requires explicit greeting/clarification voice purpose."
            if any(bad in p_low for bad in _H02_PROHIBITED_PURPOSE_KEYWORDS):
                return (
                    False,
                    f"Spec 09 / U4 violation: H02 Intake purpose {purpose!r} is PROHIBITED "
                    "(H02 is restricted strictly to optional conversational greeting/clarification voice).",
                )
            if not any(ok_kw in p_low for ok_kw in _H02_ALLOWED_PURPOSE_KEYWORDS):
                return (
                    False,
                    f"Spec 09 / U4 violation: H02 Intake purpose {purpose!r} not in greeting/clarification voice allowlist.",
                )
        return True, f"permitted under Spec 09 / U4 ({requesting_organ})"
    for rule in LLM_PARTICIPATION_AUTHORITY.values():
        if not rule.permitted and norm in {a.upper() for a in rule.accepted_organ_aliases}:
            return (
                False,
                f"Spec 09 / U4 violation: {requesting_organ!r} ({rule.canonical_harness}) is explicitly PROHIBITED from "
                f"invoking LLMInterface ({rule.allowed_purposes}).",
            )
    return (
        False,
        f"Spec 09 / U4 violation: unlisted caller {requesting_organ!r} denied — C19 LLMInterface is restricted strictly to "
        "H07 Expert Runtime and optional H02 SION Greeter voice.",
    )


# ── Spec 10: SCIA Regenerative Intelligence Specification (REC-04) ──────────


@dataclass(frozen=True)
class RegenerativeSeparationSpec:
    """Law of Separation (REC-04) governing S9 ACES RM & DataCraft (Spec 10)."""

    live_spine_never_blocks_on_offline: bool = True
    offline_receives_derived_copies_only: bool = True
    original_seed_never_overwritten: bool = True
    mandatory_landing_state: str = "REVIEW_REQUIRED"
    direct_active_promotion_prohibited: bool = True
    required_admission_sequence: tuple[str, ...] = (
        "PostRuntimeHandoff",
        "ACES_RM_RefinementArtifact",
        "DataCraft_CandidateKnowledgeAsset",
        "SubstantiveValidation_G01_G13",
        "H01_GovernanceAdmissionDecision",
        "H05_or_S8_VersionedInsertion",
    )


REGENERATIVE_INTELLIGENCE_SPEC = RegenerativeSeparationSpec()


ALLOWED_OFFLINE_REGEN_ACTIONS: frozenset[str] = frozenset(
    {"EMIT_CANDIDATE", "INGEST_OFFLINE_ASSET", "REFINEMENT", "EXAMINE_SOURCE", "PACKAGE_CANDIDATE"}
)


def enforce_regenerative_separation(
    *,
    actor_component: str,
    action: str,
    mutates_original_seed: bool = False,
    target_status: str = "REVIEW_REQUIRED",
    blocks_live_spine: bool = False,
) -> None:
    """Enforce Spec 10 / REC-04 separation between live S0-S8 and offline S9/S10 metabolism."""
    _require_strict_bool("mutates_original_seed", mutates_original_seed, RegenerativeSeparationViolationError)
    _require_strict_bool("blocks_live_spine", blocks_live_spine, RegenerativeSeparationViolationError)
    clean_action = str(action or "").strip().upper()
    if clean_action not in ALLOWED_OFFLINE_REGEN_ACTIONS:
        raise RegenerativeSeparationViolationError(
            f"Spec 10 / REC-04 violation: unlisted offline regenerative action {action!r} by {actor_component!r} denied "
            f"(allowed={sorted(ALLOWED_OFFLINE_REGEN_ACTIONS)})."
        )
    if blocks_live_spine is True:
        raise RegenerativeSeparationViolationError(
            f"Spec 10 / REC-04 violation: offline action {action!r} by {actor_component!r} may NEVER block S0-S8 live spine."
        )
    if mutates_original_seed is True:
        raise RegenerativeSeparationViolationError(
            f"Spec 10 / REC-04 violation: {actor_component!r} may NEVER overwrite Original Seed sources."
        )
    clean_status = str(target_status or "").strip().upper()
    if clean_status != REGENERATIVE_INTELLIGENCE_SPEC.mandatory_landing_state:
        raise RegenerativeSeparationViolationError(
            f"Spec 10 / REC-04 violation: offline S9 assets must land strictly in 'REVIEW_REQUIRED', not {target_status!r}."
        )


# ── Spec 11: SCIA Failure and Escalation Register (C30 / C31) ───────────────


@dataclass(frozen=True)
class FailureEscalationPolicy:
    """Canonical failure classification, recoverability, and escalation destination (Spec 11)."""

    category: str
    recoverability: str  # NON_RECOVERABLE | RECOVERABLE | CONDITIONALLY_RECOVERABLE
    allowed_recovery_paths: tuple[str, ...]
    escalation_destination: str
    human_intervention_required: bool
    must_persist_terminal_lineage: bool = True


FAILURE_ESCALATION_REGISTER: Mapping[str, FailureEscalationPolicy] = MappingProxyType(
    {
        "SECURITY_OR_COVENANT_VIOLATION": FailureEscalationPolicy(
            category="SECURITY_OR_COVENANT_VIOLATION",
            recoverability="NON_RECOVERABLE",
            allowed_recovery_paths=("CONTAIN_AND_REFUSE", "GUARDIAN_UNLOCK_BY_HUMAN_SOVEREIGN"),
            escalation_destination="HUMAN_SOVEREIGN_AND_B09_GUARDIAN",
            human_intervention_required=True,
        ),
        "CONTRACT_OR_SEAM_VIOLATION": FailureEscalationPolicy(
            category="CONTRACT_OR_SEAM_VIOLATION",
            recoverability="NON_RECOVERABLE",
            allowed_recovery_paths=("HALT_AND_SEAL_RUNTIME_FAILURE",),
            escalation_destination="H01_GOVERNANCE_AND_AUDIT_LEDGER",
            human_intervention_required=False,
        ),
        "AUTHORITY_OR_CALL_VIOLATION": FailureEscalationPolicy(
            category="AUTHORITY_OR_CALL_VIOLATION",
            recoverability="NON_RECOVERABLE",
            allowed_recovery_paths=("DENY_AND_SEAL_OVERRIDE_DENIAL",),
            escalation_destination="H01_GOVERNANCE_AND_HUMAN_SOVEREIGN",
            human_intervention_required=True,
        ),
        "TRANSIENT_ORGAN_FAULT": FailureEscalationPolicy(
            category="TRANSIENT_ORGAN_FAULT",
            recoverability="RECOVERABLE",
            allowed_recovery_paths=("LOOP_TRANSIENT_ORGAN_RECOVERY", "HALT_IF_BOUND_EXHAUSTED"),
            escalation_destination="H00_MASTER_AND_H01_GOVERNANCE",
            human_intervention_required=False,
        ),
        "TOOL_EXECUTION_FAILURE": FailureEscalationPolicy(
            category="TOOL_EXECUTION_FAILURE",
            recoverability="CONDITIONALLY_RECOVERABLE",
            allowed_recovery_paths=("BOUNDED_RETRY", "LEASED_FALLBACK", "COMPENSATION_ROLLBACK", "LOOP_ADAPTIVE_EXECUTION_REPLAN", "DLQ"),
            escalation_destination="H08_EXECUTION_AND_H00_MASTER",
            human_intervention_required=False,
        ),
        "ADAPTIVE_REPLAN_EXHAUSTED": FailureEscalationPolicy(
            category="ADAPTIVE_REPLAN_EXHAUSTED",
            recoverability="NON_RECOVERABLE",
            allowed_recovery_paths=("SEAL_FAILED_S6_AND_PERSIST_LINEAGE",),
            escalation_destination="HUMAN_SOVEREIGN_AND_MCO",
            human_intervention_required=True,
        ),
        "CLARIFICATION_TIMEOUT": FailureEscalationPolicy(
            category="CLARIFICATION_TIMEOUT",
            recoverability="CONDITIONALLY_RECOVERABLE",
            allowed_recovery_paths=("REMAIN_WAITING_FOR_USER", "CANCEL_WITHOUT_INFERRED_CONSENT"),
            escalation_destination="H02_INTAKE_HUMAN_CHANNEL",
            human_intervention_required=True,
        ),
        "APPROVAL_DENIED_OR_EXPIRED": FailureEscalationPolicy(
            category="APPROVAL_DENIED_OR_EXPIRED",
            recoverability="NON_RECOVERABLE",
            allowed_recovery_paths=("BLOCKED_AT_S5_NO_EXECUTION", "NEW_PLAN_VERSION_AND_FRESH_APPROVAL"),
            escalation_destination="H01_GOVERNANCE_AND_HUMAN_SOVEREIGN",
            human_intervention_required=True,
        ),
        "PERSISTENCE_OR_INTEGRITY_FAULT": FailureEscalationPolicy(
            category="PERSISTENCE_OR_INTEGRITY_FAULT",
            recoverability="NON_RECOVERABLE",
            allowed_recovery_paths=("SAFE_NON_OPERATION_AND_FORENSIC_PRESERVATION",),
            escalation_destination="HUMAN_SOVEREIGN_AND_B09_GUARDIAN",
            human_intervention_required=True,
        ),
    }
)


def classify_failure_policy(category: str) -> FailureEscalationPolicy:
    """Look up canonical C30/C31 failure policy (fail-closed to NON_RECOVERABLE on unknown)."""
    if category in FAILURE_ESCALATION_REGISTER:
        return FAILURE_ESCALATION_REGISTER[category]
    return FailureEscalationPolicy(
        category=str(category or "UNKNOWN_FAILURE"),
        recoverability="NON_RECOVERABLE",
        allowed_recovery_paths=("HALT_AND_ESCALATE",),
        escalation_destination="HUMAN_SOVEREIGN_AND_H01_GOVERNANCE",
        human_intervention_required=True,
    )


# ── Spec 12: SCIA Folder and Package Authority ──────────────────────────────


FOLDER_PACKAGE_AUTHORITY: Mapping[str, tuple[str, ...]] = MappingProxyType(
    {
        H00_MASTER_COMPONENT: ("sion_core/runtime/master_harness.py", "sion_core/runtime/system_specs.py"),
        H01_GOVERNANCE_COMPONENT: (
            "sion_core/governance.py",
            "sion_core/spd.py",
            "sion_core/spdi.py",
            "sion_core/ssiu.py",
            "sion_core/guardian.py",
            "sion_core/runtime/master_harness.py",
        ),
        H02_INTAKE_COMPONENT: (
            "sion_core/runtime/master_harness.py",
            "sion_core/runtime/universal_natural_interface.py",
            "sion_core/runtime/seedflow_greeter.py",
        ),
        H03_SEEDFLOW_COMPONENT: (
            "sion_core/runtime/seedflow.py",
            "sion_core/runtime/contract_registry.py",
            "sion_core/runtime/seedflow_kernel.py",
            "sion_core/runtime/seedflow_phase1.py",
            "sion_core/runtime/seedflow_phase2.py",
            "sion_core/runtime/seedflow_phase3.py",
        ),
        H04_HANDOFF_COMPONENT: (
            "sion_core/runtime/master_harness.py",
            "sion_core/runtime/contract_registry.py",
        ),
        H05_CSS_REGISTRY_COMPONENT: ("sion_core/runtime/seedlink.py",),
        H06_SEEDLINK_COMPONENT: ("sion_core/runtime/seedlink.py",),
        H07_EXPERT_RUNTIME_COMPONENT: (
            "sion_core/runtime/expert_runtime.py",
            "sion_core/runtime/llm_interface.py",
        ),
        H08_EXECUTION_COMPONENT: (
            "sion_core/runtime/execution_continuity.py",
            "sion_core/runtime/execution_engine.py",
            "sion_core/runtime/world_tools.py",
        ),
        S7_SRT1_COMPONENT: ("sion_core/runtime/srt1/core.py", "sion_core/runtime/execution_continuity.py"),
        S8_MEMORY_COMPONENT: ("sion_core/runtime/memory_pyramid.py", "sion_core/runtime/griot.py", "sion_core/runtime/storage.py"),
        L5_MCO_COMPONENT: ("sion_core/runtime/mco.py",),
        OFFLINE_S9_METABOLISM_SERVICE: ("sion_core/runtime/offline_metabolism.py",),
    }
)

FORBIDDEN_NON_BLUEPRINT_FILES: tuple[str, ...] = (
    "sion_core/runtime/autonomous_agent.py",
    "sion_core/runtime/mcp_and_web.py",
)

IMMUTABLE_AUTHORITY_ROOTS: tuple[str, ...] = (
    "00_genome",
    "11_sion_scia_unified_collection",
)


def verify_folder_package_authority(repo_root: Path) -> tuple[bool, tuple[str, ...]]:
    """Verify Spec 12 Folder & Package Authority on disk (all mapped modules exist; zero forbidden side-files)."""
    root = Path(repo_root)
    violations: list[str] = []
    for comp, rel_paths in FOLDER_PACKAGE_AUTHORITY.items():
        for rel in rel_paths:
            if not (root / rel).is_file():
                violations.append(f"Missing authoritative module for {comp}: {rel}")
    for forbidden in FORBIDDEN_NON_BLUEPRINT_FILES:
        if (root / forbidden).exists():
            violations.append(f"Forbidden non-blueprint side-file present: {forbidden}")
    for immutable_dir in IMMUTABLE_AUTHORITY_ROOTS:
        if not (root / immutable_dir).is_dir():
            violations.append(f"Missing immutable authority root directory: {immutable_dir}")
    return len(violations) == 0, tuple(violations)


# ── Spec 13: SCIA Architectural Compliance Test Standard (23-Point Gate) ────


TWENTY_THREE_COMPLETION_GATE_CRITERIA: tuple[str, ...] = (
    "authority_defined",
    "ownership_defined",
    "non_ownership_defined",
    "contained_modules_classified",
    "cross_harness_services_classified",
    "input_contracts_defined",
    "output_contracts_defined",
    "state_machine_defined",
    "state_ownership_defined",
    "allowed_calls_defined",
    "prohibited_calls_defined",
    "loops_defined",
    "governance_rules_defined",
    "security_rules_defined",
    "signature_rules_defined",
    "artifacts_defined",
    "memory_rules_defined",
    "llm_participation_defined",
    "regenerative_participation_defined",
    "failures_defined",
    "tests_defined",
    "folder_placement_defined",
    "current_code_mapped",
)


@dataclass(frozen=True)
class HarnessCompletionProfile:
    """23-Point Harness Completion Gate record (01_Harness_Specification_Standard_REVISED.md §Completion gate)."""

    harness_id: str
    canonical_name: str
    authority_defined: str
    ownership_defined: tuple[str, ...]
    non_ownership_defined: tuple[str, ...]
    contained_modules_classified: tuple[str, ...]
    cross_harness_services_classified: tuple[str, ...]
    input_contracts_defined: tuple[str, ...]
    output_contracts_defined: tuple[str, ...]
    state_machine_defined: tuple[str, ...]
    state_ownership_defined: tuple[str, ...]
    allowed_calls_defined: tuple[str, ...]
    prohibited_calls_defined: tuple[str, ...]
    loops_defined: tuple[str, ...]
    governance_rules_defined: str
    security_rules_defined: str
    signature_rules_defined: tuple[str, ...]
    artifacts_defined: tuple[str, ...]
    memory_rules_defined: str
    llm_participation_defined: str
    regenerative_participation_defined: str
    failures_defined: tuple[str, ...]
    tests_defined: tuple[str, ...]
    folder_placement_defined: tuple[str, ...]
    current_code_mapped: tuple[str, ...]

    def gate_status(self) -> dict[str, bool]:
        out: dict[str, bool] = {}
        for field_name in TWENTY_THREE_COMPLETION_GATE_CRITERIA:
            val = getattr(self, field_name)
            if isinstance(val, str):
                out[field_name] = bool(val.strip())
            elif isinstance(val, (tuple, list, frozenset)):
                out[field_name] = len(val) > 0
            else:
                out[field_name] = val is not None
        return out


HARNESS_SPECIFICATION_PROFILES: Mapping[str, HarnessCompletionProfile] = MappingProxyType(
    {
        H00_MASTER_COMPONENT: HarnessCompletionProfile(
            harness_id=H00_MASTER_COMPONENT,
            canonical_name="SCIA Master Harness (H00)",
            authority_defined="Coordinates complete S0-S8 runtime lifecycle across H01-H08 without absorbing semantic ownership.",
            ownership_defined=("RUNTIME_LIFECYCLE_STAGE", "C23", "C25", "C27", "C28", "C30", "C31", "C32", "C33"),
            non_ownership_defined=("intent_interpretation", "seedflow_cognition", "asset_selection", "tool_dispatch", "policy_invention"),
            contained_modules_classified=("MasterHarness", "SionOrganism"),
            cross_harness_services_classified=(L5_MCO_COMPONENT, S7_SRT1_COMPONENT, S8_MEMORY_COMPONENT),
            input_contracts_defined=("RuntimeRequestContract", "HarnessCompletionContract", "C25"),
            output_contracts_defined=("HarnessActivationContract", "RuntimeTransitionContract", "LoopReentryContract", "RuntimeFailureContract", "RuntimeFinalizationContract"),
            state_machine_defined=CANONICAL_LIVE_STATES,
            state_ownership_defined=("RUNTIME_LIFECYCLE_STAGE",),
            allowed_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H00_MASTER_COMPONENT].allowed_targets)),
            prohibited_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H00_MASTER_COMPONENT].prohibited_targets)),
            loops_defined=("LOOP_TRANSIENT_ORGAN_RECOVERY", "LOOP_ADAPTIVE_EXECUTION_REPLAN", "LOOP_INTAKE_CLARIFICATION", "LOOP_SEEDFLOW_REFINEMENT", "LOOP_HANDOFF_REJECTION_RETURN", "LOOP_SEEDLINK_GAP_RESELECTION"),
            governance_rules_defined="Activates H01 at Entry, S2, S5, S8, Recovery, and Module Promotion; never overrides H01.",
            security_rules_defined="Enforces isolated Ed25519 keys per harness (no centralized _organ_keys) and non-strippable SIG-0.",
            signature_rules_defined=("SIG-0", "SIG-7", "SIG-TRANSITION", "SIG-OBS"),
            artifacts_defined=("PostRuntimeHandoff",),
            memory_rules_defined="Coordinates terminal commit evidence and async S9 PostRuntimeHandoff; never writes memory directly.",
            llm_participation_defined="PROHIBITED — Master never invokes external LLMs (Spec 09 / U4).",
            regenerative_participation_defined="Emits signed derived-copy PostRuntimeHandoff asynchronously under REC-04.",
            failures_defined=("TRANSIENT_ORGAN_FAULT", "CONTRACT_OR_SEAM_VIOLATION", "AUTHORITY_OR_CALL_VIOLATION"),
            tests_defined=("tests/test_b10_runtime_harnesses.py", "tests/test_p1_armor_and_real_clock.py", "tests/test_p2_harnesses_contracts_and_execution_graph.py", "tests/test_module4_system_specifications_and_c01_c33.py"),
            folder_placement_defined=FOLDER_PACKAGE_AUTHORITY[H00_MASTER_COMPONENT],
            current_code_mapped=("sion_core.runtime.master_harness.MasterHarness", "sion_core.runtime.system_specs"),
        ),
        H01_GOVERNANCE_COMPONENT: HarnessCompletionProfile(
            harness_id=H01_GOVERNANCE_COMPONENT,
            canonical_name="Governance Harness (H01)",
            authority_defined="Evaluates constitutional, sovereignty, security (B01-B09), and approval rules at every checkpoint.",
            ownership_defined=("GOVERNANCE_POLICY_AND_DECISIONS", "C14", "C19", "C26", "C29"),
            non_ownership_defined=("intent_lock", "seedflow_cognition", "asset_selection", "expert_synthesis", "tool_dispatch", "direct_memory_insertion"),
            contained_modules_classified=("GovernanceHarness", "SionConstitutionalCore", "SPD", "SPDI", "SSIU", "Guardian"),
            cross_harness_services_classified=(DEFENSE_COMPLEX_INTERNAL, L5_MCO_COMPONENT),
            input_contracts_defined=("GovernanceEntryRequest", "GovernanceS2Request", "GovernanceS5Request", "GovernanceS8Request", "GovernanceRecoveryRequest"),
            output_contracts_defined=("GovernanceEntryDecision", "GovernanceS2Decision", "GovernanceS5Decision", "ExecutionLease", "GovernanceS8Decision", "GovernanceRecoveryDecision", "GovernanceModulePromotionDecision"),
            state_machine_defined=("ENTRY", "S2", "S5", "S8", "RECOVERY", "PROMOTION"),
            state_ownership_defined=("GOVERNANCE_POLICY_AND_DECISIONS",),
            allowed_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H01_GOVERNANCE_COMPONENT].allowed_targets)),
            prohibited_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H01_GOVERNANCE_COMPONENT].prohibited_targets)),
            loops_defined=("LOOP_TRANSIENT_ORGAN_RECOVERY", "LOOP_ADAPTIVE_EXECUTION_REPLAN", "LOOP_SEEDFLOW_REFINEMENT", "LOOP_HANDOFF_REJECTION_RETURN", "LOOP_SEEDLINK_GAP_RESELECTION"),
            governance_rules_defined="Applies SCIA Constitution & OSP v1.0; denies unlisted permissions fail-closed; never infers human consent.",
            security_rules_defined="Runs live B06 SPD/Moral Genome, B07 SPDI-A001, B08 SSIU L0-L4, B09 7-State Guardian, and Ed25519 ledger.",
            signature_rules_defined=("SIG-5", "SIG-TRANSITION", "SIG-OBS"),
            artifacts_defined=("ApprovedExecutionPackage",),
            memory_rules_defined="Issues C26 Governance permission & MergeLease; never performs substantive epistemic validation or store insertion.",
            llm_participation_defined="PROHIBITED — Governance is deterministic constitutional law (Spec 09 / U4).",
            regenerative_participation_defined="Approves or denies promotion from REVIEW_REQUIRED to ACTIVE; never self-generates assets.",
            failures_defined=("SECURITY_OR_COVENANT_VIOLATION", "AUTHORITY_OR_CALL_VIOLATION", "APPROVAL_DENIED_OR_EXPIRED"),
            tests_defined=("tests/test_osp_t001_to_t024.py", "tests/test_b06_b09_sovereign_defense.py", "tests/test_module4_system_specifications_and_c01_c33.py"),
            folder_placement_defined=FOLDER_PACKAGE_AUTHORITY[H01_GOVERNANCE_COMPONENT],
            current_code_mapped=("sion_core.governance.SionConstitutionalCore", "sion_core.runtime.master_harness.GovernanceHarness"),
        ),
        H02_INTAKE_COMPONENT: HarnessCompletionProfile(
            harness_id=H02_INTAKE_COMPONENT,
            canonical_name="Intake Harness & SION Greeter (H02)",
            authority_defined="Admits raw requests, greets naturally, clarifies ambiguities, locks SIG-0 IntentLock, and emits C02.",
            ownership_defined=("INTAKE_ADMISSION_AND_INTENT_LOCK", "C01", "C02", "C04"),
            non_ownership_defined=("seedflow_cognition", "css_query", "asset_selection", "expert_synthesis", "tool_dispatch"),
            contained_modules_classified=("SionIntakeOrgan", "UniversalNaturalInterface", "SeedFlowGreeter"),
            cross_harness_services_classified=(H01_GOVERNANCE_COMPONENT, S7_SRT1_COMPONENT, LLM_INTERFACE_SERVICE),
            input_contracts_defined=("C01", "IntakeSubmission"),
            output_contracts_defined=("C02", "CognitiveHandoffPackage", "C04"),
            state_machine_defined=("S0", "WAITING_FOR_USER"),
            state_ownership_defined=("INTAKE_ADMISSION_AND_INTENT_LOCK",),
            allowed_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H02_INTAKE_COMPONENT].allowed_targets)),
            prohibited_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H02_INTAKE_COMPONENT].prohibited_targets)),
            loops_defined=("LOOP_INTAKE_CLARIFICATION",),
            governance_rules_defined="Runs fail-closed H01/B06-B09 safety pre-screen BEFORE greeting, SRT-1 observation, or OVERLAY voice.",
            security_rules_defined="Isolates blocked entry attempts from shared Turn-1 SRT-1 stream; preserves non-strippable SIG-0.",
            signature_rules_defined=("SIG-0", "SIG-1"),
            artifacts_defined=("IntentLock", "CognitiveHandoffPackage"),
            memory_rules_defined="Never writes durable memory; starts silent Turn-1 SRT-1 continuity stream.",
            llm_participation_defined="PERMITTED (BOUNDED) — Optional conversational greeting/clarification voice ONLY (Founder U4).",
            regenerative_participation_defined="None — intake never participates in offline S9/S10 regeneration.",
            failures_defined=("CLARIFICATION_TIMEOUT", "SECURITY_OR_COVENANT_VIOLATION"),
            tests_defined=("tests/test_module2_universal_natural_interface_and_silent_srt1.py", "tests/test_module4_system_specifications_and_c01_c33.py"),
            folder_placement_defined=FOLDER_PACKAGE_AUTHORITY[H02_INTAKE_COMPONENT],
            current_code_mapped=("sion_core.runtime.master_harness.SionIntakeOrgan", "sion_core.runtime.universal_natural_interface.UniversalNaturalInterface"),
        ),
        H03_SEEDFLOW_COMPONENT: HarnessCompletionProfile(
            harness_id=H03_SEEDFLOW_COMPONENT,
            canonical_name="SeedFlow Cognitive Harness (H03)",
            authority_defined="Transforms verified C02 CognitiveHandoffPackage through all 43 deterministic methods (13/17/13) into C05.",
            ownership_defined=("SEEDFLOW_WORKING_COGNITION", "C03", "C05"),
            non_ownership_defined=("intent_lock_modification", "css_asset_selection", "expert_synthesis", "tool_planning", "llm_inference"),
            contained_modules_classified=("SeedFlowSocket", "SeedFlowOrgan", "SeedFlowKernel", "SeedFlowPhase1", "SeedFlowPhase2", "SeedFlowPhase3"),
            cross_harness_services_classified=(L5_MCO_COMPONENT,),
            input_contracts_defined=("C02", "CognitiveHandoffPackage"),
            output_contracts_defined=("C03", "C05", "EpistemologicalPackage"),
            state_machine_defined=("S1",),
            state_ownership_defined=("SEEDFLOW_WORKING_COGNITION",),
            allowed_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H03_SEEDFLOW_COMPONENT].allowed_targets)),
            prohibited_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H03_SEEDFLOW_COMPONENT].prohibited_targets)),
            loops_defined=("LOOP_SEEDFLOW_REFINEMENT",),
            governance_rules_defined="Must run behind pluggable SeedFlowSocket; never invokes LLM; never selects CSS assets.",
            security_rules_defined="Verifies H02 Ed25519 issuer, constitution version, policy digest, and SIG-0 attribution before running.",
            signature_rules_defined=("SIG-2",),
            artifacts_defined=("EpistemologicalPackage",),
            memory_rules_defined="Produces sealed working cognition; never writes durable S8 memory or CSS.",
            llm_participation_defined="PROHIBITED — Strictly 0% LLM deterministic cognition (Founder U4).",
            regenerative_participation_defined="None — offline regeneration consumes derived post-runtime copies only.",
            failures_defined=("TRANSIENT_ORGAN_FAULT", "CONTRACT_OR_SEAM_VIOLATION"),
            tests_defined=("tests/test_seedflow_kernel_and_p1_stage1.py", "tests/test_seedflow_phase1_complete.py", "tests/test_seedflow_phase2_complete.py", "tests/test_seedflow_phase3_complete.py", "tests/test_module4_system_specifications_and_c01_c33.py"),
            folder_placement_defined=FOLDER_PACKAGE_AUTHORITY[H03_SEEDFLOW_COMPONENT],
            current_code_mapped=("sion_core.runtime.seedflow.SeedFlowOrgan", "sion_core.runtime.contract_registry.SeedFlowSocket"),
        ),
        H04_HANDOFF_COMPONENT: HarnessCompletionProfile(
            harness_id=H04_HANDOFF_COMPONENT,
            canonical_name="Handoff / Package Harness (H04)",
            authority_defined="Independently validates C05 structural & epistemic readiness and freezes C06 SeedLinkHandoffPackage (Founder U8).",
            ownership_defined=("HANDOFF_ACCEPTANCE_AND_CUSTODY", "C06"),
            non_ownership_defined=("cognition_reinterpretation", "css_query", "asset_selection", "tool_dispatch"),
            contained_modules_classified=("HandoffPackageHarness", "SeamValidator"),
            cross_harness_services_classified=(L5_MCO_COMPONENT,),
            input_contracts_defined=("C02", "C05", "C09", "C12", "C15"),
            output_contracts_defined=("C06", "FrozenHandoffReceipt"),
            state_machine_defined=("S0->S1", "S1->S2", "S2->S3", "S3->S4", "S4->S5"),
            state_ownership_defined=("HANDOFF_ACCEPTANCE_AND_CUSTODY",),
            allowed_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H04_HANDOFF_COMPONENT].allowed_targets)),
            prohibited_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H04_HANDOFF_COMPONENT].prohibited_targets)),
            loops_defined=("LOOP_HANDOFF_REJECTION_RETURN",),
            governance_rules_defined="Enforces SeamValidator content integrity, 43 unique SF receipts, and C15 plan digest before freezing.",
            security_rules_defined="Verifies Ed25519 issuer, SIG-0 lineage, and exact constitution/policy digests at every seam.",
            signature_rules_defined=("SIG-TRANSITION",),
            artifacts_defined=("SeedLinkHandoffPackage",),
            memory_rules_defined="Freezes immutable handoff receipts only; never writes durable memory.",
            llm_participation_defined="PROHIBITED — Deterministic handoff verification (Spec 09 / U4).",
            regenerative_participation_defined="None.",
            failures_defined=("CONTRACT_OR_SEAM_VIOLATION",),
            tests_defined=("tests/test_p1_armor_and_real_clock.py", "tests/test_p2_harnesses_contracts_and_execution_graph.py", "tests/test_module4_system_specifications_and_c01_c33.py"),
            folder_placement_defined=FOLDER_PACKAGE_AUTHORITY[H04_HANDOFF_COMPONENT],
            current_code_mapped=("sion_core.runtime.master_harness.HandoffPackageHarness", "sion_core.runtime.contract_registry.SeamValidator"),
        ),
        H05_CSS_REGISTRY_COMPONENT: HarnessCompletionProfile(
            harness_id=H05_CSS_REGISTRY_COMPONENT,
            canonical_name="CSS Registry Harness (H05)",
            authority_defined="Exposes admitted MI/MKH/MIKH competence assets via C08 and inserts only decision-verified C26 candidates.",
            ownership_defined=("CSS_REGISTRY_CATALOG", "C08"),
            non_ownership_defined=("mission_selection", "persona_activation", "self_admission", "tool_dispatch"),
            contained_modules_classified=("CSSRegistryHarness", "MIKHRetrievalMap", "ContextPacketBuilder"),
            cross_harness_services_classified=(L5_MCO_COMPONENT,),
            input_contracts_defined=("C07", "RegistryAccessAuthorization", "C26"),
            output_contracts_defined=("C08", "ModularCompetenceRecord"),
            state_machine_defined=("SERVICE_QUERY", "REVIEW_REQUIRED", "ACTIVE"),
            state_ownership_defined=("CSS_REGISTRY_CATALOG",),
            allowed_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H05_CSS_REGISTRY_COMPONENT].allowed_targets)),
            prohibited_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H05_CSS_REGISTRY_COMPONENT].prohibited_targets)),
            loops_defined=("LOOP_SEEDLINK_GAP_RESELECTION",),
            governance_rules_defined="Requires signed RegistryAccessAuthorization for queries and H01 GovernanceModulePromotionDecision for ACTIVE promotion.",
            security_rules_defined="Anti-alias-bomb YAML SafeLoader, symlink rejection, anti-ACTIVE overwrite guard, and G01-G13 empirical gate.",
            signature_rules_defined=("SIG-TRANSITION",),
            artifacts_defined=("AssetExposure",),
            memory_rules_defined="Enforces C26 separated admission: never self-admits candidates.",
            llm_participation_defined="PROHIBITED — Deterministic BM25/IDF registry service (Spec 09 / U4).",
            regenerative_participation_defined="Receives offline S9 DataCraft candidates strictly into REVIEW_REQUIRED quarantine.",
            failures_defined=("CONTRACT_OR_SEAM_VIOLATION", "AUTHORITY_OR_CALL_VIOLATION"),
            tests_defined=("tests/test_p5_css_mikh_expert_and_interactive_loop.py", "tests/test_module4_system_specifications_and_c01_c33.py"),
            folder_placement_defined=FOLDER_PACKAGE_AUTHORITY[H05_CSS_REGISTRY_COMPONENT],
            current_code_mapped=("sion_core.runtime.seedlink.CSSRegistryHarness",),
        ),
        H06_SEEDLINK_COMPONENT: HarnessCompletionProfile(
            harness_id=H06_SEEDLINK_COMPONENT,
            canonical_name="SeedLink Assembly Harness (H06)",
            authority_defined="Issues C07 queries to H05 CSS and assembles sealed C09 ActiveIntelligenceStack via REUSE->COMPOSE->CONSTRUCT.",
            ownership_defined=("SEEDLINK_SELECTION_STACK", "C07", "C09"),
            non_ownership_defined=("seedflow_replacement", "expert_synthesis", "tool_dispatch", "self_promotion"),
            contained_modules_classified=("SeedLinkOrgan", "AutoMIKHConstructor"),
            cross_harness_services_classified=(H05_CSS_REGISTRY_COMPONENT, L5_MCO_COMPONENT),
            input_contracts_defined=("C06", "C08"),
            output_contracts_defined=("C07", "C09", "SeedLinkExecutionStack"),
            state_machine_defined=("S2",),
            state_ownership_defined=("SEEDLINK_SELECTION_STACK",),
            allowed_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H06_SEEDLINK_COMPONENT].allowed_targets)),
            prohibited_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H06_SEEDLINK_COMPONENT].prohibited_targets)),
            loops_defined=("LOOP_SEEDLINK_GAP_RESELECTION",),
            governance_rules_defined="Requires H01 S2 clearance and signed RegistryAccessAuthorization; constructed candidates land in REVIEW_REQUIRED.",
            security_rules_defined="Verifies 4-organ DNA completeness and SIG-0 lineage before sealing C09 stack.",
            signature_rules_defined=("SIG-3",),
            artifacts_defined=("ActiveIntelligenceStack",),
            memory_rules_defined="Never inserts ACTIVE assets without H01 C26 promotion.",
            llm_participation_defined="PROHIBITED — Deterministic competence selection & coupling (Spec 09 / U4).",
            regenerative_participation_defined="Auto-MIKH constructor creates REVIEW_REQUIRED candidate proposals only.",
            failures_defined=("TRANSIENT_ORGAN_FAULT", "CONTRACT_OR_SEAM_VIOLATION"),
            tests_defined=("tests/test_b10_runtime_harnesses.py", "tests/test_p5_css_mikh_expert_and_interactive_loop.py", "tests/test_module4_system_specifications_and_c01_c33.py"),
            folder_placement_defined=FOLDER_PACKAGE_AUTHORITY[H06_SEEDLINK_COMPONENT],
            current_code_mapped=("sion_core.runtime.seedlink.SeedLinkOrgan",),
        ),
        H07_EXPERT_RUNTIME_COMPONENT: HarnessCompletionProfile(
            harness_id=H07_EXPERT_RUNTIME_COMPONENT,
            canonical_name="Expert Runtime Harness (H07)",
            authority_defined="Realizes C09 competence stack through C10-C13 specialist reasoning, dissent-preserving synthesis, and bounded C18/C19 consultation.",
            ownership_defined=("EXPERT_DELIBERATION_SYNTHESIS", "C10", "C11", "C12", "C13"),
            non_ownership_defined=("c15_execution_graph_ownership", "c14_self_authorization", "c17_tool_dispatch", "intent_lock_mutation"),
            contained_modules_classified=("ExpertRuntimeOrgan", "ExpertConsultationSession", "BionetiksEmploymentAdapter", "LLMInterfaceEngine"),
            cross_harness_services_classified=(LLM_INTERFACE_SERVICE, BIONETIKS_EXTERNAL_SERVICE, S7_SRT1_COMPONENT, L5_MCO_COMPONENT),
            input_contracts_defined=("C09", "SeedLinkExecutionStack"),
            output_contracts_defined=("C10", "C11", "C12", "C13", "UnifiedIntelligencePackage"),
            state_machine_defined=("S3",),
            state_ownership_defined=("EXPERT_DELIBERATION_SYNTHESIS",),
            allowed_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H07_EXPERT_RUNTIME_COMPONENT].allowed_targets)),
            prohibited_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H07_EXPERT_RUNTIME_COMPONENT].prohibited_targets)),
            loops_defined=("LOOP_SEEDLINK_GAP_RESELECTION", "LOOP_TRANSIENT_ORGAN_RECOVERY"),
            governance_rules_defined="Recommendations are non-authorizing; external LLMs pass mandatory CallerAuthorization + 8-Gate Return Filter.",
            security_rules_defined="Native zero-LLM default; OVERLAY external LLMs cannot choose tools, authority, or recommended_steps.",
            signature_rules_defined=("SIG-4",),
            artifacts_defined=("ExpertRuntimeResult",),
            memory_rules_defined="Never writes durable memory or CSS directly.",
            llm_participation_defined="PERMITTED (BOUNDED) — Canonical C19 synthesis & specialist consultation behind 8-Gate Filter (Founder U4).",
            regenerative_participation_defined="None.",
            failures_defined=("TRANSIENT_ORGAN_FAULT", "CONTRACT_OR_SEAM_VIOLATION"),
            tests_defined=("tests/test_scia_llm_interface_7stage_in_spine.py", "tests/test_p5_css_mikh_expert_and_interactive_loop.py", "tests/test_module4_system_specifications_and_c01_c33.py"),
            folder_placement_defined=FOLDER_PACKAGE_AUTHORITY[H07_EXPERT_RUNTIME_COMPONENT],
            current_code_mapped=("sion_core.runtime.expert_runtime.ExpertRuntimeOrgan", "sion_core.runtime.llm_interface.LLMInterfaceEngine"),
        ),
        H08_EXECUTION_COMPONENT: HarnessCompletionProfile(
            harness_id=H08_EXECUTION_COMPONENT,
            canonical_name="Execution / Continuity Harness (H08 — SION Executor)",
            authority_defined="Builds immutable C15 ExecutionGraph, checks C16 eligibility, dispatches C17 tools under C14 lease across 4 modes, verifies C20-C22, and hands off C24/C25.",
            ownership_defined=("EXECUTION_PLAN_GRAPH", "EXECUTION_TRACE_GRAPH", "C15", "C16", "C17", "C20", "C21", "C22", "C24"),
            non_ownership_defined=("c14_lease_issuance", "llm_inference", "c26_self_admission", "post_approval_plan_mutation"),
            contained_modules_classified=("ExecutionGraphOrgan", "SionExecutorOrgan", "ToolRegistry", "SandboxedToolInvoker", "ToolChainManager", "WorldToolSuite", "B11ProductEnforcementBoundary"),
            cross_harness_services_classified=(DEFENSE_COMPLEX_INTERNAL, TOOL_INVOKER_INTERNAL, S7_SRT1_COMPONENT, S8_MEMORY_COMPONENT, L5_MCO_COMPONENT),
            input_contracts_defined=("C13", "C14", "ExecutionLease"),
            output_contracts_defined=("C15", "C16", "C17", "C20", "C21", "C22", "C24", "ExecutionOutcomePackage"),
            state_machine_defined=("S4", "S6", "S7", "S8"),
            state_ownership_defined=("EXECUTION_PLAN_GRAPH", "EXECUTION_TRACE_GRAPH"),
            allowed_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H08_EXECUTION_COMPONENT].allowed_targets)),
            prohibited_calls_defined=tuple(sorted(CALL_AUTHORITY_MATRIX[H08_EXECUTION_COMPONENT].prohibited_targets)),
            loops_defined=("LOOP_ADAPTIVE_EXECUTION_REPLAN", "LOOP_TRANSIENT_ORGAN_RECOVERY"),
            governance_rules_defined="Strictly obeys C13->C15->C14->C16->C17; availability != permission; replanning requires new version + fresh C14 lease.",
            security_rules_defined="Unconditional per-node B06-B09 defense on resolved args, zero shell=True, path jail, atomic rollback, and thread-safe ledger.",
            signature_rules_defined=("SIG-5", "SIG-6", "SIG-7"),
            artifacts_defined=("ExecutionPlanGraph", "ExecutionOutcomeReport"),
            memory_rules_defined="Commits terminal evidence via S8 MemorySystemOrgan under H01 governance & MergeLease.",
            llm_participation_defined="PROHIBITED — Execution/ToolInvoker/ToolChain NEVER invoke external LLMs (Founder U4).",
            regenerative_participation_defined="Hands completed verified lineage to H00 for async S9 PostRuntimeHandoff only.",
            failures_defined=("TOOL_EXECUTION_FAILURE", "ADAPTIVE_REPLAN_EXHAUSTED", "APPROVAL_DENIED_OR_EXPIRED", "PERSISTENCE_OR_INTEGRITY_FAULT"),
            tests_defined=("tests/test_module3_execution_system_modes_and_adaptive_replan.py", "tests/test_p4_world_tools_and_llm_connectors.py", "tests/test_module4_system_specifications_and_c01_c33.py"),
            folder_placement_defined=FOLDER_PACKAGE_AUTHORITY[H08_EXECUTION_COMPONENT],
            current_code_mapped=("sion_core.runtime.execution_continuity.SionExecutorOrgan", "sion_core.runtime.execution_continuity.ExecutionGraphOrgan"),
        ),
    }
)


@dataclass(frozen=True)
class ArchitecturalComplianceReport:
    """Result of running Spec 13 Architectural Compliance Test Standard against a live SION instance."""

    compliant: bool
    specs_verified: tuple[str, ...]
    contract_count: int
    harness_count: int
    per_harness_gates: Mapping[str, Mapping[str, bool]]
    folder_authority_ok: bool
    topology_ok: bool
    llm_boundary_ok: bool
    seedflow_zero_llm_ok: bool
    violations: tuple[str, ...]
    runtime_integrity_ok: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "compliant": self.compliant,
            "specs_verified": list(self.specs_verified),
            "contract_count": self.contract_count,
            "harness_count": self.harness_count,
            "per_harness_gates": {k: dict(v) for k, v in self.per_harness_gates.items()},
            "folder_authority_ok": self.folder_authority_ok,
            "topology_ok": self.topology_ok,
            "llm_boundary_ok": self.llm_boundary_ok,
            "seedflow_zero_llm_ok": self.seedflow_zero_llm_ok,
            "runtime_integrity_ok": self.runtime_integrity_ok,
            "violations": list(self.violations),
        }


def _resolve_dotted_symbol(symbol_path: str) -> bool:
    """Empirically confirm a mapped Python module or attribute symbol actually imports."""
    try:
        importlib.import_module(symbol_path)
        return True
    except ModuleNotFoundError:
        if "." not in symbol_path:
            return False
        mod_path, attr = symbol_path.rsplit(".", 1)
        try:
            mod = importlib.import_module(mod_path)
            return hasattr(mod, attr)
        except Exception:  # noqa: BLE001
            return False
    except Exception:  # noqa: BLE001
        return False


def verify_architectural_compliance(
    organism_or_harness: Any,
    *,
    repo_root: Path | None = None,
) -> ArchitecturalComplianceReport:
    """Run Spec 13 Architectural Compliance Test Standard (all 13 Specs + 23-point gate x 9 harnesses + live integrity)."""
    from sion_core.runtime.contract_registry import C01_TO_C33_REGISTRY
    from sion_core.runtime.llm_interface import LLMInterfaceEngine

    harness = getattr(organism_or_harness, "harness", organism_or_harness)
    core = getattr(organism_or_harness, "core", None) or getattr(harness, "_core", None)
    violations: list[str] = []

    # 1. Nine-harness topology & isolated Ed25519 key check
    topo = harness.verify_nine_harness_topology() if hasattr(harness, "verify_nine_harness_topology") else {"topology_valid": False}
    topology_ok = bool(topo.get("topology_valid"))
    if not topology_ok:
        violations.append(f"Nine-harness topology invalid: {topo}")

    # 1b. Live cryptographic defense complex + runtime spine integrity check (never vacuous!)
    defense_ok = bool(core.verify_defense_complex_integrity()) if (core is not None and hasattr(core, "verify_defense_complex_integrity")) else False
    spine_ok = bool(harness.verify_runtime_spine_integrity()) if hasattr(harness, "verify_runtime_spine_integrity") else False
    runtime_integrity_ok = defense_ok and spine_ok
    if not defense_ok:
        violations.append("Live defense complex integrity check FAILED (ledger or B01-B09 tampered).")
    if not spine_ok:
        violations.append("Live runtime spine integrity check FAILED.")

    # 2. All 33 contracts registered, immutable (MappingProxyType), with reconciled producer/validator/consumer/mutability metadata
    if not isinstance(C01_TO_C33_REGISTRY, MappingProxyType):
        violations.append("Spec 01 C01_TO_C33_REGISTRY must be an immutable MappingProxyType.")
    contract_count = len(C01_TO_C33_REGISTRY)
    if contract_count != 33:
        violations.append(f"Expected 33 contracts (C01-C33), found {contract_count}.")
    for i in range(1, 34):
        cid = f"C{i:02d}"
        cdef = C01_TO_C33_REGISTRY.get(cid)
        if cdef is None:
            violations.append(f"Missing contract {cid} in C01_TO_C33_REGISTRY.")
            continue
        if not cdef.producer or not cdef.consumer or not cdef.validator or not cdef.mutability_class:
            violations.append(f"Contract {cid} missing reconciled producer/validator/consumer/mutability fields.")

    # 3. 23-Point Completion Gate across all 9 canonical harnesses + empirical test-file & symbol resolution!
    resolved_root = Path(repo_root) if repo_root is not None else Path(__file__).resolve().parents[2]
    per_harness_gates_mut: dict[str, Mapping[str, bool]] = {}
    for hid in CANONICAL_NINE_HARNESSES:
        profile = HARNESS_SPECIFICATION_PROFILES.get(hid)
        if profile is None:
            violations.append(f"Missing 23-point HarnessCompletionProfile for {hid}.")
            per_harness_gates_mut[hid] = MappingProxyType({k: False for k in TWENTY_THREE_COMPLETION_GATE_CRITERIA})
            continue
        gstat = dict(profile.gate_status())
        # Empirically verify every mapped test file exists on disk!
        missing_tests = [t for t in profile.tests_defined if not (resolved_root / t).is_file()]
        if missing_tests:
            gstat["tests_defined"] = False
            violations.append(f"Harness {hid} references missing test file(s): {missing_tests}")
        # Empirically verify every mapped Python symbol actually resolves!
        missing_syms = [s for s in profile.current_code_mapped if not _resolve_dotted_symbol(s)]
        if missing_syms:
            gstat["current_code_mapped"] = False
            violations.append(f"Harness {hid} references unresolved code symbol(s): {missing_syms}")
        per_harness_gates_mut[hid] = MappingProxyType(gstat)
        failed_criteria = [k for k, ok in gstat.items() if not ok]
        if failed_criteria:
            violations.append(f"Harness {hid} failed completion gate criteria: {failed_criteria}")

    # 4. Spec 12 Folder & Package Authority on disk
    folder_ok, folder_violations = verify_folder_package_authority(resolved_root)
    violations.extend(folder_violations)

    # 5. Spec 09 LLM Boundary Law (zero decide/choose/plan/execute + U4 caller & H02 purpose enforcement)
    forbidden_llm_methods = [m for m in ("decide", "choose", "plan", "execute") if hasattr(LLMInterfaceEngine, m)]
    u4_h03_blocked = not is_permitted_llm_caller(H03_SEEDFLOW_COMPONENT)[0]
    u4_h08_blocked = not is_permitted_llm_caller(H08_EXECUTION_COMPONENT)[0]
    u4_h07_allowed = is_permitted_llm_caller(H07_EXPERT_RUNTIME_COMPONENT, purpose="synthesize_expert_guidance")[0]
    u4_h02_voice_allowed = is_permitted_llm_caller(H02_INTAKE_COMPONENT, purpose="natural_greeter_welcome_voice")[0]
    u4_h02_cognition_blocked = not is_permitted_llm_caller(H02_INTAKE_COMPONENT, purpose="seedflow_cognition_and_tool_dispatch")[0]
    llm_boundary_ok = (
        (not forbidden_llm_methods)
        and u4_h03_blocked
        and u4_h08_blocked
        and u4_h07_allowed
        and u4_h02_voice_allowed
        and u4_h02_cognition_blocked
    )
    if not llm_boundary_ok:
        violations.append(
            f"Spec 09 LLM boundary check failed (forbidden_methods={forbidden_llm_methods}, "
            f"u4_h03_blocked={u4_h03_blocked}, u4_h08_blocked={u4_h08_blocked}, "
            f"u4_h07_allowed={u4_h07_allowed}, u4_h02_voice_allowed={u4_h02_voice_allowed}, "
            f"u4_h02_cognition_blocked={u4_h02_cognition_blocked})."
        )

    # 6. H03 SeedFlow strictly 0% LLM & Griot Engine strictly passive (SIG-7 Memory + Evolution subsystem)
    seedflow_organ = getattr(harness, "seedflow", None)
    seedflow_zero_llm_ok = seedflow_organ is not None and not bool(getattr(seedflow_organ, "llm_enabled", True))
    if not seedflow_zero_llm_ok:
        violations.append("H03 SeedFlow organ missing or llm_enabled is not False.")

    from sion_core.runtime.griot import GRIOT_CANONICAL_PRIMORDIAL_IDS, GriotEngine

    forbidden_griot_methods = [
        m for m in ("execute", "plan", "decide", "authorize", "approve", "invoke_tool", "invoke_llm")
        if hasattr(GriotEngine, m)
    ]
    mem_organ = getattr(harness, "memory", None)
    griot_obj = getattr(mem_organ, "griot", None) if mem_organ is not None else None
    if forbidden_griot_methods:
        violations.append(f"GriotEngine class violated passivity boundary: forbidden methods {forbidden_griot_methods}.")
    if not isinstance(griot_obj, GriotEngine):
        violations.append("MemorySystemOrgan missing passive SIG-7 GriotEngine instance.")
    else:
        inst_forbidden = [
            m for m in ("execute", "plan", "decide", "authorize", "approve", "invoke_tool", "invoke_llm")
            if hasattr(griot_obj, m)
        ]
        if inst_forbidden:
            violations.append(f"Live GriotEngine instance violated passivity boundary: {inst_forbidden}.")
        if griot_obj.passive_only is not True:
            violations.append("Live GriotEngine instance must preserve passive_only=True.")
        if griot_obj.component_id != S8_MEMORY_COMPONENT:
            violations.append(f"Live GriotEngine component_id drift: {griot_obj.component_id!r}.")
        truths_by_id = {t.truth_id: t for t in griot_obj.primordial_seed_truths}
        missing_pst = sorted(GRIOT_CANONICAL_PRIMORDIAL_IDS - set(truths_by_id.keys()))
        if missing_pst:
            violations.append(f"Live GriotEngine missing canonical PrimordialSeedTruth(s): {missing_pst}.")
        mutable_pst = [t.truth_id for t in griot_obj.primordial_seed_truths if t.immutable is not True]
        if mutable_pst:
            violations.append(f"Live GriotEngine has non-immutable PrimordialSeedTruth(s): {mutable_pst}.")

    # 7. Verify Spec 02..11 registries are populated
    if len(CALL_AUTHORITY_MATRIX) < 9:
        violations.append("Spec 02 Call-Authority Matrix missing canonical harnesses.")
    if len(STATE_OWNERSHIP_REGISTER) < 12:
        violations.append("Spec 03 State Ownership Register incomplete.")
    if len(LOOP_GOVERNANCE_REGISTER) < 6:
        violations.append("Spec 05 Loop Governance Register incomplete.")
    if len(ARTIFACT_REGISTRY) < 13:
        violations.append("Spec 06 Artifact Registry incomplete.")
    if len(SEED_SIGNATURE_SPEC) < 9:
        violations.append("Spec 07 Seed Signature Spec incomplete.")
    if len(MEMORY_BOUNDARY_SPEC) < 5:
        violations.append("Spec 08 Memory Boundary Spec incomplete.")
    if len(FAILURE_ESCALATION_REGISTER) < 9:
        violations.append("Spec 11 Failure & Escalation Register incomplete.")

    return ArchitecturalComplianceReport(
        compliant=len(violations) == 0,
        specs_verified=THIRTEEN_SYSTEMWIDE_SPECIFICATIONS,
        contract_count=contract_count,
        harness_count=len(CANONICAL_NINE_HARNESSES),
        per_harness_gates=MappingProxyType(per_harness_gates_mut),
        folder_authority_ok=folder_ok,
        topology_ok=topology_ok,
        llm_boundary_ok=llm_boundary_ok,
        seedflow_zero_llm_ok=seedflow_zero_llm_ok,
        runtime_integrity_ok=runtime_integrity_ok,
        violations=tuple(violations),
    )


__all__ = [
    "ALLOWED_FORWARD_TRANSITIONS",
    "ARTIFACT_REGISTRY",
    "ArchitecturalComplianceReport",
    "ArtifactRegistryViolationError",
    "ArtifactSpec",
    "BIONETIKS_EXTERNAL_SERVICE",
    "CALL_AUTHORITY_MATRIX",
    "CANONICAL_NINE_HARNESSES",
    "CallAuthorityRule",
    "CallAuthorityViolationError",
    "DEFENSE_COMPLEX_INTERNAL",
    "FAILURE_ESCALATION_REGISTER",
    "FOLDER_PACKAGE_AUTHORITY",
    "FORBIDDEN_NON_BLUEPRINT_FILES",
    "FailureEscalationPolicy",
    "HARNESS_SPECIFICATION_PROFILES",
    "HarnessCompletionProfile",
    "IMMUTABLE_AUTHORITY_ROOTS",
    "LLM_INTERFACE_SERVICE",
    "LLM_PARTICIPATION_AUTHORITY",
    "LLMParticipationRule",
    "LOOP_GOVERNANCE_REGISTER",
    "LoopGovernanceRule",
    "LoopGovernanceViolationError",
    "MEMORY_BOUNDARY_SPEC",
    "MemoryBoundaryViolationError",
    "MemoryLayerPolicy",
    "OFFLINE_S9_METABOLISM_SERVICE",
    "REGENERATIVE_INTELLIGENCE_SPEC",
    "RegenerativeSeparationSpec",
    "RegenerativeSeparationViolationError",
    "SEED_SIGNATURE_SPEC",
    "STATE_OWNERSHIP_REGISTER",
    "SignaturePolicyViolationError",
    "SignatureStageRule",
    "StateDomainOwnership",
    "StateOwnershipViolationError",
    "SystemSpecificationViolationError",
    "THIRTEEN_SYSTEMWIDE_SPECIFICATIONS",
    "TOOL_INVOKER_INTERNAL",
    "TWENTY_THREE_COMPLETION_GATE_CRITERIA",
    "TransitionLawViolationError",
    "VALID_STATE_OPERATIONS",
    "classify_failure_policy",
    "enforce_call_authority",
    "enforce_loop_reentry",
    "enforce_memory_boundary",
    "enforce_regenerative_separation",
    "enforce_runtime_transition",
    "enforce_state_access",
    "is_permitted_llm_caller",
    "validate_artifact_registration",
    "validate_signature_stage_policy",
    "verify_architectural_compliance",
    "verify_folder_package_authority",
]
