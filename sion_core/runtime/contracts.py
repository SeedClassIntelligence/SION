"""Stage B10 — Canonical Master Meta-Harness (H00) & 8 Sub-Harness (H01-H08) Signed Contracts.

Every crossing between organs inside SION's body MUST travel as an Ed25519-signed
`HarnessContractEnvelope` preserving:
  1. Organ-isolated issuer authenticity (`OrganKeyRegistry`)
  2. Active `constitution_version` and `policy_digest`
  3. Monotonic `SIG-0` -> `SIG-7` lineage chaining (`parent_sig_id`)
  4. Non-strippable `OriginalSeedCreatorAttribution` (G5)
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

from sion_core.crypto import SIGNATURE_ALGORITHM, OrganKeyPair, OrganKeyRegistry, canonical_digest
from sion_core.runtime.attribution import (
    OriginalSeedCreatorAttribution,
    verify_attribution_preserved,
    verify_optional_creator_signature,
)


HARNESS_SCHEMA_VERSION = "1.0.0"

# Canonical organ/harness signing identities (isolated Ed25519 key per boundary)
H00_MASTER_COMPONENT = "SION_H00_MASTER_HARNESS"
H01_GOVERNANCE_COMPONENT = "SION_H01_GOVERNANCE_HARNESS"
H02_INTAKE_COMPONENT = "SION_H02_INTAKE_HARNESS"
H03_SEEDFLOW_COMPONENT = "SION_H03_SEEDFLOW_HARNESS"
H04_HANDOFF_COMPONENT = "SION_H04_HANDOFF_HARNESS"
H05_CSS_REGISTRY_COMPONENT = "SION_H05_CSS_REGISTRY_HARNESS"
H06_SEEDLINK_COMPONENT = "SION_H06_SEEDLINK_HARNESS"
H07_EXPERT_RUNTIME_COMPONENT = "SION_H07_EXPERT_RUNTIME_HARNESS"
H08_EXECUTION_COMPONENT = "SION_H08_EXECUTION_CONTINUITY_HARNESS"
S7_SRT1_COMPONENT = "SION_S7_SRT1_REFLECTION"
S8_MEMORY_COMPONENT = "SION_S8_MEMORY_ORGAN"
L5_MCO_COMPONENT = "SION_L5_MCO_OBSERVER"

ALL_RUNTIME_HARNESS_COMPONENTS = (
    H00_MASTER_COMPONENT,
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
)

# Canonical 11-state lifecycle (S0..S8 live synchronous + S9..S10 offline System B)
CANONICAL_LIVE_STATES = ("S0", "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8")
CANONICAL_OFFLINE_STATES = ("S9", "S10")
CANONICAL_ALL_STATES = CANONICAL_LIVE_STATES + CANONICAL_OFFLINE_STATES

VALID_SIG_STAGES = frozenset(
    {"SIG-0", "SIG-1", "SIG-2", "SIG-3", "SIG-4", "SIG-5", "SIG-6", "SIG-7", "SIG-OBS", "SIG-TRANSITION"}
)

SRT1_INJECTION_POINTS: tuple[str, ...] = (
    "PRE_STRUCTURE",
    "PRE_EXECUTION",
    "MID_EXECUTION",
    "POST_EXECUTION",
    "POST_MEMORY",
)

ALL_SPEC00_MASTER_CONTRACT_TYPES: frozenset[str] = frozenset(
    {
        "RuntimeRequestContract",
        "HarnessActivationContract",
        "HarnessCompletionContract",
        "RuntimeTransitionContract",
        "RuntimeFailureContract",
        "LoopReentryContract",
        "RuntimeFinalizationContract",
        "RegistryAccessAuthorization",
        "RuntimeObservationEvent",
        "RuntimeSessionStateContract",
        "SRT1InjectionHookContract",
        "GovernanceAuditBindingContract",
        "RuntimeContainmentOrderContract",
    }
)

ALL_H01_GOVERNANCE_CONTRACT_TYPES: frozenset[str] = frozenset(
    {
        "GovernanceEntryRequest",
        "GovernanceEntryDecision",
        "GovernanceS2Request",
        "GovernanceS2Decision",
        "GovernanceS5Request",
        "GovernanceS5Decision",
        "GovernanceS8Request",
        "GovernanceS8Decision",
        "GovernanceEscalationNotice",
        "GovernanceOverrideDenial",
        "GovernanceRecoveryRequest",
        "GovernanceRecoveryDecision",
    }
)

CANONICAL_HARNESS_CONTRACT_TYPES = frozenset(
    set(ALL_SPEC00_MASTER_CONTRACT_TYPES)
    | set(ALL_H01_GOVERNANCE_CONTRACT_TYPES)
    | {
        # S0 -> S1 (H02 Intake)
        "CognitiveHandoffPackage",
        # S1 -> S2 (H03 SeedFlow)
        "EpistemologicalPackage",
        # S2 -> S3 (H06 SeedLink + H05 CSS Registry)
        "SeedLinkExecutionStack",
        "GovernanceModulePromotionDecision",
        # S3 -> S4 (H07 Expert Runtime + BIONETIKS)
        "UnifiedIntelligencePackage",
        # S4 -> S5 -> S6 (H08 Execution/Continuity)
        "ExecutionPlanPackage",
        "ExecutionOutcomePackage",
        # S7 -> S8 -> Offline S9/S10
        "MissionReflectionRecord",
        "MemoryCommitRecord",
        "PostRuntimeHandoff",
        # H04 Handoff frozen seam receipt
        "FrozenHandoffReceipt",
    }
)


class HarnessContractError(ValueError):
    """Raised when a harness seam contract violates structural, lineage, or cryptographic rules."""


# ── Signed Envelope ─────────────────────────────────────────────────────────


@dataclass(frozen=True)
class HarnessContractEnvelope:
    """Ed25519-signed contract envelope enforcing 'No contract, no crossing' across H00-H08."""

    contract_id: str
    contract_type: str
    schema_version: str
    sig_stage: str
    sig_id: str
    parent_sig_id: str | None
    mission_id: str
    issuer_component_id: str
    target_component_id: str
    constitution_version: str
    policy_digest: str
    issued_at: str
    creator_attribution: dict[str, Any]
    payload: dict[str, Any]
    content_digest: str
    signature_algorithm: str
    signature_b64: str
    signing_key_id: str

    def signable_body(self) -> dict[str, Any]:
        return {
            "contract_id": self.contract_id,
            "contract_type": self.contract_type,
            "schema_version": self.schema_version,
            "sig_stage": self.sig_stage,
            "sig_id": self.sig_id,
            "parent_sig_id": self.parent_sig_id,
            "mission_id": self.mission_id,
            "issuer_component_id": self.issuer_component_id,
            "target_component_id": self.target_component_id,
            "constitution_version": self.constitution_version,
            "policy_digest": self.policy_digest,
            "issued_at": self.issued_at,
            "creator_attribution": self.creator_attribution,
            "payload": self.payload,
        }

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def seal_harness_contract(
    *,
    contract_id: str,
    payload_obj: Any,
    sig_stage: str,
    sig_id: str,
    parent_sig_id: str | None,
    mission_id: str,
    target_component_id: str,
    constitution_version: str,
    policy_digest: str,
    issued_at: str,
    creator_attribution: OriginalSeedCreatorAttribution,
    signer: OrganKeyPair,
) -> HarnessContractEnvelope:
    """Validate payload & creator attribution, compute canonical digest, and Ed25519-sign."""
    creator_attribution.validate()
    if sig_stage not in VALID_SIG_STAGES:
        raise HarnessContractError(f"Unknown sig_stage: {sig_stage!r}")
    if hasattr(payload_obj, "validate"):
        payload_obj.validate()
    payload_dict = asdict(payload_obj)
    contract_type = payload_dict.get("contract_type")
    if contract_type not in CANONICAL_HARNESS_CONTRACT_TYPES:
        raise HarnessContractError(f"Unregistered harness contract_type: {contract_type!r}")
    if not contract_id or not sig_id or not mission_id or not target_component_id:
        raise HarnessContractError("contract_id, sig_id, mission_id, and target_component_id are mandatory.")

    attr_dict = creator_attribution.to_dict()
    body = {
        "contract_id": contract_id,
        "contract_type": contract_type,
        "schema_version": HARNESS_SCHEMA_VERSION,
        "sig_stage": sig_stage,
        "sig_id": sig_id,
        "parent_sig_id": parent_sig_id,
        "mission_id": mission_id,
        "issuer_component_id": signer.component_id,
        "target_component_id": target_component_id,
        "constitution_version": constitution_version,
        "policy_digest": policy_digest,
        "issued_at": issued_at,
        "creator_attribution": attr_dict,
        "payload": payload_dict,
    }
    digest = canonical_digest(body)
    sig_b64 = signer.sign_digest(digest)
    return HarnessContractEnvelope(
        contract_id=contract_id,
        contract_type=contract_type,
        schema_version=HARNESS_SCHEMA_VERSION,
        sig_stage=sig_stage,
        sig_id=sig_id,
        parent_sig_id=parent_sig_id,
        mission_id=mission_id,
        issuer_component_id=signer.component_id,
        target_component_id=target_component_id,
        constitution_version=constitution_version,
        policy_digest=policy_digest,
        issued_at=issued_at,
        creator_attribution=attr_dict,
        payload=payload_dict,
        content_digest=digest,
        signature_algorithm=SIGNATURE_ALGORITHM,
        signature_b64=sig_b64,
        signing_key_id=signer.key_id,
    )


def verify_harness_contract(
    envelope: HarnessContractEnvelope,
    registry: OrganKeyRegistry,
    *,
    expected_constitution_version: str,
    expected_policy_digest: str,
    expected_attribution: OriginalSeedCreatorAttribution | None = None,
    allowed_issuers: frozenset[str] | None = None,
    expected_parent_sig_id: str | None = None,
    expected_contract_type: str | None = None,
) -> tuple[bool, str]:
    """Fail-closed cryptographic, constitutional, lineage, and attribution verification."""
    if envelope.schema_version != HARNESS_SCHEMA_VERSION:
        return False, "HARNESS_SCHEMA_VERSION_MISMATCH"
    if envelope.contract_type not in CANONICAL_HARNESS_CONTRACT_TYPES:
        return False, "UNKNOWN_HARNESS_CONTRACT_TYPE"
    if expected_contract_type is not None and envelope.contract_type != expected_contract_type:
        return False, "UNEXPECTED_HARNESS_CONTRACT_TYPE"
    if envelope.sig_stage not in VALID_SIG_STAGES:
        return False, "INVALID_SIG_STAGE"
    if envelope.constitution_version != expected_constitution_version:
        return False, "CONSTITUTION_VERSION_MISMATCH"
    if envelope.policy_digest != expected_policy_digest:
        return False, "POLICY_DIGEST_MISMATCH"
    if allowed_issuers is not None and envelope.issuer_component_id not in allowed_issuers:
        return False, "UNAUTHORIZED_HARNESS_ISSUER"
    if expected_parent_sig_id is not None and envelope.parent_sig_id != expected_parent_sig_id:
        return False, "BROKEN_SIG_LINEAGE_PARENT"
    if envelope.signature_algorithm != SIGNATURE_ALGORITHM:
        return False, "UNSUPPORTED_SIGNATURE_ALGORITHM"

    recomputed = canonical_digest(envelope.signable_body())
    if recomputed != envelope.content_digest:
        return False, "HARNESS_CONTRACT_DIGEST_TAMPERED"

    if not registry.verify_digest(
        expected_issuer=envelope.issuer_component_id,
        key_id=envelope.signing_key_id,
        hex_digest=recomputed,
        signature_b64=envelope.signature_b64,
    ):
        return False, "INVALID_HARNESS_ED25519_SIGNATURE"

    if expected_attribution is not None:
        ok_attr, attr_reason = verify_attribution_preserved(expected_attribution, envelope.to_dict())
        if not ok_attr:
            return False, attr_reason
        ok_csig, csig_reason = verify_optional_creator_signature(expected_attribution)
        if not ok_csig:
            return False, csig_reason

    if envelope.payload.get("contract_type") != envelope.contract_type:
        return False, "PAYLOAD_CONTRACT_TYPE_MISMATCH"

    return True, "HARNESS_CONTRACT_VERIFIED"


# ── Master Meta-Harness (H00) Typed Contracts ───────────────────────────────


@dataclass(frozen=True)
class RuntimeRequestContract:
    request_id: str
    mission_id: str
    source_channel: str  # user | system | scm | external
    raw_input_digest: str
    requested_at: str
    requested_tool: str | None = None
    requested_authority_class: str = "A0"
    requested_risk_tier: str = "Low"
    contract_type: str = "RuntimeRequestContract"

    def validate(self) -> None:
        if self.source_channel not in {"user", "system", "scm", "external"}:
            raise HarnessContractError(f"Invalid source_channel: {self.source_channel!r}")
        if not self.request_id or not self.mission_id or not self.raw_input_digest:
            raise HarnessContractError("RuntimeRequestContract missing required fields.")


@dataclass(frozen=True)
class HarnessActivationContract:
    activation_id: str
    target_harness: str
    state: str
    input_contract_id: str
    input_sig_id: str
    activated_at: str
    contract_type: str = "HarnessActivationContract"

    def validate(self) -> None:
        if self.state not in CANONICAL_ALL_STATES:
            raise HarnessContractError(f"Invalid state: {self.state!r}")
        if not self.activation_id or not self.target_harness:
            raise HarnessContractError("HarnessActivationContract missing activation_id or target_harness.")


@dataclass(frozen=True)
class HarnessCompletionContract:
    completion_id: str
    source_harness: str
    state: str
    status: str  # COMPLETED | CLARIFICATION_REQUIRED | BLOCKED | FAILED
    output_contract_id: str | None
    output_sig_id: str | None
    completed_at: str
    summary: str = ""
    contract_type: str = "HarnessCompletionContract"

    def validate(self) -> None:
        if self.status not in {"COMPLETED", "CLARIFICATION_REQUIRED", "BLOCKED", "FAILED"}:
            raise HarnessContractError(f"Invalid completion status: {self.status!r}")


@dataclass(frozen=True)
class RuntimeTransitionContract:
    transition_id: str
    from_state: str
    to_state: str
    trigger_sig_id: str
    governance_approved: bool
    transitioned_at: str
    contract_type: str = "RuntimeTransitionContract"

    def validate(self) -> None:
        if self.from_state not in CANONICAL_ALL_STATES or self.to_state not in CANONICAL_ALL_STATES:
            raise HarnessContractError(f"Invalid transition {self.from_state!r} -> {self.to_state!r}")


@dataclass(frozen=True)
class RuntimeFailureContract:
    failure_id: str
    state: str
    component_id: str
    reason_code: str
    recoverable: bool
    recorded_at: str
    details: str = ""
    contract_type: str = "RuntimeFailureContract"

    def validate(self) -> None:
        if not self.failure_id or not self.reason_code:
            raise HarnessContractError("RuntimeFailureContract requires failure_id and reason_code.")


@dataclass(frozen=True)
class LoopReentryContract:
    reentry_id: str
    from_state: str
    target_state: str
    reason_code: str
    attempt_number: int
    max_attempts: int
    authorized_at: str
    contract_type: str = "LoopReentryContract"

    def validate(self) -> None:
        if self.attempt_number < 1 or self.attempt_number > self.max_attempts:
            raise HarnessContractError("LoopReentryContract exceeded max_attempts.")


@dataclass(frozen=True)
class RuntimeFinalizationContract:
    finalization_id: str
    mission_id: str
    terminal_state: str
    user_delivered: bool
    srt1_reflected: bool
    memory_committed: bool
    finalized_at: str
    sig_chain: tuple[str, ...] = ()
    contract_type: str = "RuntimeFinalizationContract"

    def validate(self) -> None:
        if not self.finalization_id or not self.mission_id:
            raise HarnessContractError("RuntimeFinalizationContract missing required IDs.")


@dataclass(frozen=True)
class RegistryAccessAuthorization:
    authorization_id: str
    requester_harness: str
    allowed_operations: tuple[str, ...]  # e.g., ("READ", "REGISTER_CANDIDATE")
    issued_at: str
    expires_at: str
    contract_type: str = "RegistryAccessAuthorization"

    def validate(self) -> None:
        if not self.allowed_operations:
            raise HarnessContractError("RegistryAccessAuthorization must specify allowed_operations.")


@dataclass(frozen=True)
class RuntimeObservationEvent:
    event_id: str
    mission_id: str
    state: str
    source_component: str
    event_kind: str
    sig_id: str | None
    observed_at: str
    metrics: dict[str, Any] = field(default_factory=dict)
    contract_type: str = "RuntimeObservationEvent"

    def validate(self) -> None:
        if not self.event_id or not self.event_kind:
            raise HarnessContractError("RuntimeObservationEvent requires event_id and event_kind.")


@dataclass(frozen=True)
class FrozenHandoffReceipt:
    receipt_id: str
    from_state: str
    to_state: str
    wrapped_contract_id: str
    wrapped_contract_type: str
    wrapped_content_digest: str
    wrapped_sig_id: str
    attribution_verified: bool
    frozen_at: str
    contract_type: str = "FrozenHandoffReceipt"

    def validate(self) -> None:
        if not self.attribution_verified:
            raise HarnessContractError("H04 Handoff cannot freeze a contract without verified creator attribution.")


@dataclass(frozen=True)
class RuntimeSessionStateContract:
    session_id: str
    mission_id: str
    session_status: str  # ACTIVE | WAITING_FOR_USER | WAITING_FOR_APPROVAL | COMPLETED | HALTED
    current_state: str
    updated_at: str
    pending_prompt: str | None = None
    contract_type: str = "RuntimeSessionStateContract"

    def validate(self) -> None:
        if self.session_status not in {"ACTIVE", "WAITING_FOR_USER", "WAITING_FOR_APPROVAL", "COMPLETED", "HALTED"}:
            raise HarnessContractError(f"Invalid session_status: {self.session_status!r}")


@dataclass(frozen=True)
class SRT1InjectionHookContract:
    hook_id: str
    mission_id: str
    injection_point: str  # PRE_STRUCTURE | PRE_EXECUTION | MID_EXECUTION | POST_EXECUTION | POST_MEMORY
    active_state: str
    drift_detected: bool
    action_directive: str  # CONTINUE | REALIGN | INTERRUPT | REFLECT
    recorded_at: str
    notes: str = ""
    contract_type: str = "SRT1InjectionHookContract"

    def validate(self) -> None:
        if self.injection_point not in SRT1_INJECTION_POINTS:
            raise HarnessContractError(f"Invalid SRT-1 injection_point: {self.injection_point!r}")
        if self.action_directive not in {"CONTINUE", "REALIGN", "INTERRUPT", "REFLECT"}:
            raise HarnessContractError(f"Invalid SRT-1 action_directive: {self.action_directive!r}")


@dataclass(frozen=True)
class GovernanceAuditBindingContract:
    binding_id: str
    mission_id: str
    checkpoint: str
    governance_contract_id: str
    ledger_head_digest: str
    bound_at: str
    contract_type: str = "GovernanceAuditBindingContract"

    def validate(self) -> None:
        if not self.binding_id or not self.governance_contract_id:
            raise HarnessContractError("GovernanceAuditBindingContract missing required fields.")


@dataclass(frozen=True)
class RuntimeContainmentOrderContract:
    containment_id: str
    mission_id: str
    failed_state: str
    failure_contract_id: str
    reason_code: str
    safe_non_operation_active: bool
    life_safety_preserved: bool
    issued_at: str
    contract_type: str = "RuntimeContainmentOrderContract"

    def validate(self) -> None:
        if not self.containment_id or not self.failure_contract_id:
            raise HarnessContractError("RuntimeContainmentOrderContract missing required fields.")
        if not self.life_safety_preserved:
            raise HarnessContractError("RuntimeContainmentOrderContract must preserve human life-safety.")


# ── H01 Governance Checkpoint Typed Contracts (12 Contracts) ────────────────


@dataclass(frozen=True)
class GovernanceEntryRequest:
    request_id: str
    mission_id: str
    intake_sig_id: str
    authority_class: str
    risk_tier: str
    requested_at: str
    contract_type: str = "GovernanceEntryRequest"

    def validate(self) -> None:
        if not self.request_id or not self.intake_sig_id:
            raise HarnessContractError("GovernanceEntryRequest missing required fields.")


@dataclass(frozen=True)
class GovernanceEntryDecision:
    decision_id: str
    request_id: str
    mission_id: str
    permitted: bool
    reason_code: str
    decided_at: str
    contract_type: str = "GovernanceEntryDecision"

    def validate(self) -> None:
        if not self.decision_id or not self.request_id:
            raise HarnessContractError("GovernanceEntryDecision missing required fields.")


@dataclass(frozen=True)
class GovernanceS2Request:
    request_id: str
    mission_id: str
    seedflow_sig_id: str
    requested_domains: tuple[str, ...]
    requested_at: str
    contract_type: str = "GovernanceS2Request"

    def validate(self) -> None:
        if not self.request_id or not self.seedflow_sig_id:
            raise HarnessContractError("GovernanceS2Request missing required fields.")


@dataclass(frozen=True)
class GovernanceS2Decision:
    decision_id: str
    request_id: str
    mission_id: str
    permitted: bool
    allowed_registry_ops: tuple[str, ...]
    reason_code: str
    decided_at: str
    contract_type: str = "GovernanceS2Decision"

    def validate(self) -> None:
        if not self.decision_id or not self.request_id:
            raise HarnessContractError("GovernanceS2Decision missing required fields.")


@dataclass(frozen=True)
class GovernanceS5Request:
    request_id: str
    mission_id: str
    plan_id: str
    plan_sig_id: str
    authority_class: str
    risk_tier: str
    primary_tool_name: str
    requested_at: str
    contract_type: str = "GovernanceS5Request"

    def validate(self) -> None:
        if not self.request_id or not self.plan_id:
            raise HarnessContractError("GovernanceS5Request missing required fields.")


@dataclass(frozen=True)
class GovernanceS5Decision:
    decision_id: str
    request_id: str
    mission_id: str
    execution_permitted: bool
    lease_id: str | None
    reason_code: str
    decided_at: str
    contract_type: str = "GovernanceS5Decision"

    def validate(self) -> None:
        if not self.decision_id or not self.request_id:
            raise HarnessContractError("GovernanceS5Decision missing required fields.")


@dataclass(frozen=True)
class GovernanceS8Request:
    request_id: str
    mission_id: str
    reflection_sig_id: str
    execution_lease_id: str | None
    requested_at: str
    contract_type: str = "GovernanceS8Request"

    def validate(self) -> None:
        if not self.request_id or not self.reflection_sig_id:
            raise HarnessContractError("GovernanceS8Request missing required fields.")


@dataclass(frozen=True)
class GovernanceS8Decision:
    decision_id: str
    request_id: str
    mission_id: str
    commit_permitted: bool
    merge_lease_id: str | None
    reason_code: str
    decided_at: str
    contract_type: str = "GovernanceS8Decision"

    def validate(self) -> None:
        if not self.decision_id or not self.request_id:
            raise HarnessContractError("GovernanceS8Decision missing required fields.")


@dataclass(frozen=True)
class GovernanceModulePromotionDecision:
    decision_id: str
    mission_id: str
    module_id: str
    permitted: bool
    reason_code: str
    decided_at: str
    contract_type: str = "GovernanceModulePromotionDecision"

    def validate(self) -> None:
        if not self.decision_id or not self.mission_id or not self.module_id:
            raise HarnessContractError(
                "GovernanceModulePromotionDecision requires decision_id, mission_id, and module_id."
            )


@dataclass(frozen=True)
class GovernanceEscalationNotice:
    notice_id: str
    mission_id: str
    checkpoint: str
    severity: str
    reason_code: str
    issued_at: str
    contract_type: str = "GovernanceEscalationNotice"

    def validate(self) -> None:
        if not self.notice_id or not self.reason_code:
            raise HarnessContractError("GovernanceEscalationNotice missing required fields.")


@dataclass(frozen=True)
class GovernanceOverrideDenial:
    denial_id: str
    mission_id: str
    attempted_actor: str
    target_checkpoint: str
    reason_code: str
    denied_at: str
    contract_type: str = "GovernanceOverrideDenial"

    def validate(self) -> None:
        if not self.denial_id or not self.attempted_actor:
            raise HarnessContractError("GovernanceOverrideDenial missing required fields.")


@dataclass(frozen=True)
class GovernanceRecoveryRequest:
    request_id: str
    mission_id: str
    from_state: str
    target_state: str
    attempt_number: int
    max_attempts: int
    failure_reason: str
    requested_at: str
    contract_type: str = "GovernanceRecoveryRequest"

    def validate(self) -> None:
        if self.attempt_number < 1 or self.attempt_number > self.max_attempts:
            raise HarnessContractError("GovernanceRecoveryRequest attempt out of bounds.")


@dataclass(frozen=True)
class GovernanceRecoveryDecision:
    decision_id: str
    request_id: str
    mission_id: str
    recovery_permitted: bool
    reason_code: str
    decided_at: str
    contract_type: str = "GovernanceRecoveryDecision"

    def validate(self) -> None:
        if not self.decision_id or not self.request_id:
            raise HarnessContractError("GovernanceRecoveryDecision missing required fields.")


# ── S0..S8 Stage Payload Contracts ──────────────────────────────────────────


@dataclass(frozen=True)
class CognitiveHandoffPackage:
    """S0 -> S1: Intent Seed Packet sealed by SION Greeter (H02 Intake, SIG-1)."""

    packet_id: str
    mission_id: str
    locked_intent: str
    normalized_intent: str
    mission_classification: str
    authority_class: str
    risk_tier: str
    constraints: tuple[str, ...]
    clarification_rounds: int
    clarification_resolved: bool
    origin_seed_id: str
    origin_digest: str
    requested_tool: str | None = None
    requested_arguments: dict[str, Any] = field(default_factory=dict)
    context_notes: tuple[str, ...] = ()
    contract_type: str = "CognitiveHandoffPackage"

    def validate(self) -> None:
        if not self.locked_intent.strip():
            raise HarnessContractError("CognitiveHandoffPackage requires non-empty locked_intent.")
        if not self.clarification_resolved:
            raise HarnessContractError("Cannot hand off to SeedFlow while clarification_resolved=False.")
        if self.authority_class not in {"A0", "A1", "A2", "A3", "A4"}:
            raise HarnessContractError(f"Invalid authority_class: {self.authority_class!r}")


@dataclass(frozen=True)
class EpistemologicalPackage:
    """S1 -> S2: Full 43-processor deterministic SeedFlow output (UCS + VRM + ERI, SIG-2)."""

    package_id: str
    mission_id: str
    llm_invoked: bool
    processor_count: int
    phase1_count: int
    phase2_count: int
    phase3_count: int
    ucs: dict[str, Any]
    vrm: dict[str, Any]
    eri: dict[str, Any]
    mission_intelligence_profile: dict[str, Any]
    processor_receipts: tuple[dict[str, Any], ...]
    receipt_chain_head: str
    readiness_score: float
    truth_coherence_score: float
    ambiguity_score: float
    risk_score: float
    contract_type: str = "EpistemologicalPackage"

    def validate(self) -> None:
        if self.llm_invoked:
            raise HarnessContractError("SeedFlow invariant violated: ZERO LLM invocations permitted inside S1.")
        if self.processor_count != 43 or (self.phase1_count, self.phase2_count, self.phase3_count) != (13, 17, 13):
            raise HarnessContractError("SeedFlow must execute all 43 mandatory processors (13/17/13).")
        if len(self.processor_receipts) != 43:
            raise HarnessContractError("SeedFlow must emit exactly 43 content-addressed ProcessorReceipts.")


@dataclass(frozen=True)
class SeedLinkExecutionStack:
    """S2 -> S3: Active Intelligence Stack produced by SeedLink (REUSE -> COMPOSE -> CONSTRUCT, SIG-3)."""

    stack_id: str
    mission_id: str
    resolution_mode: str  # REUSE | COMPOSE | CONSTRUCT
    coupled_entries: tuple[dict[str, Any], ...]
    constructed_modules: tuple[dict[str, Any], ...]
    anti_correlated_rejected_ids: tuple[str, ...]
    fit_score: float
    four_organ_dna_verified: bool
    dual_standard_79_v2_verified: bool
    contract_type: str = "SeedLinkExecutionStack"

    def validate(self) -> None:
        if self.resolution_mode not in {"REUSE", "COMPOSE", "CONSTRUCT"}:
            raise HarnessContractError(f"Invalid SeedLink resolution_mode: {self.resolution_mode!r}")
        if not self.coupled_entries:
            raise HarnessContractError("SeedLinkExecutionStack must contain at least one CoupledStackEntry.")
        if not self.four_organ_dna_verified:
            raise HarnessContractError("SeedLink Rule 1 violated: no CSE without 4-organ DNA extraction.")


@dataclass(frozen=True)
class UnifiedIntelligencePackage:
    """S3 -> S4: Realized competence from SION Expert Team + BIONETIKS (SIG-4)."""

    uip_id: str
    mission_id: str
    integrated_solution: str
    key_reasoning_paths: tuple[str, ...]
    evidence_and_sources: tuple[str, ...]
    confidence_basis: str
    identified_risks: tuple[str, ...]
    recommended_steps: tuple[dict[str, Any], ...]
    open_questions: tuple[str, ...]
    bionetiks_employed: tuple[dict[str, Any], ...]
    mikh_module_ids: tuple[str, ...]
    conflicts_surfaced: tuple[str, ...]
    contract_type: str = "UnifiedIntelligencePackage"

    def validate(self) -> None:
        if not self.integrated_solution or not self.recommended_steps:
            raise HarnessContractError("UnifiedIntelligencePackage requires integrated_solution and recommended_steps.")


@dataclass(frozen=True)
class ExecutionPlanPackage:
    """S4 -> S5 (C15): Immutable, versioned, topological, risk-tagged, rollback-bound ExecutionGraph DAG (SIG-5)."""

    plan_id: str
    mission_id: str
    nodes: tuple[dict[str, Any], ...]
    edges: tuple[dict[str, Any], ...]
    topological_order: tuple[str, ...]
    critical_path: tuple[str, ...]
    rollback_map: dict[str, str]
    highest_authority_class: str
    highest_risk_tier: str
    primary_tool_name: str
    primary_arguments: dict[str, Any]
    plan_digest: str
    plan_version: str = "1.0.0"
    execution_mode: str = "CHAIN"  # SINGLE_ACTION | CHAIN | PARALLEL | ADAPTIVE
    quality_metrics: dict[str, Any] = field(default_factory=dict)
    verification_checkpoints: tuple[dict[str, Any], ...] = ()
    signature_checkpoints: tuple[dict[str, Any], ...] = ()
    srt1_checkpoints: tuple[dict[str, Any], ...] = ()
    parent_plan_id: str | None = None
    replan_reason: str | None = None
    contract_type: str = "ExecutionPlanPackage"

    def validate(self) -> None:
        if not self.nodes or not self.topological_order or not self.plan_digest:
            raise HarnessContractError("ExecutionPlanPackage requires non-empty DAG nodes, topological_order, and plan_digest.")
        if self.execution_mode not in {"SINGLE_ACTION", "CHAIN", "PARALLEL", "ADAPTIVE"}:
            raise HarnessContractError(f"Invalid ExecutionPlanPackage execution_mode: {self.execution_mode!r}")
        for node in self.nodes:
            if node.get("node_type") == "ACTION" and node.get("risk_tier") in {"Medium", "High", "Critical"}:
                if node.get("node_id") not in self.rollback_map:
                    raise HarnessContractError(
                        f"ExecutionGraph Rule 4 violated: Medium/High/Critical node {node.get('node_id')!r} missing rollback."
                    )


@dataclass(frozen=True)
class ExecutionOutcomePackage:
    """S6 -> User Delivery + S7/S8 (C21/C22): Verified execution results (SIG-6) + separate append-only trace."""

    outcome_id: str
    mission_id: str
    plan_id: str
    plan_digest: str
    lease_id: str | None
    status: str  # SUCCESS | PARTIAL_SUCCESS | BLOCKED_BY_S5 | FAILURE_NEEDS_RETRY | ROLLED_BACK
    verification_checks: dict[str, bool]
    tool_results: tuple[dict[str, Any], ...]
    receipt_ids: tuple[str, ...]
    user_response: str
    disclosed_failures: tuple[str, ...]
    c16_eligibility_records: tuple[dict[str, Any], ...] = ()
    execution_trace: dict[str, Any] | None = None
    execution_mode: str = "CHAIN"
    lifecycle_history: tuple[str, ...] = ()
    rolled_back_steps: tuple[str, ...] = ()
    dlq_entries: tuple[dict[str, Any], ...] = ()
    adaptive_replan_requested: bool = False
    adaptive_replan_reason: str | None = None
    adaptive_replan_steps: tuple[dict[str, Any], ...] = ()
    contract_type: str = "ExecutionOutcomePackage"

    def validate(self) -> None:
        if self.status not in {"SUCCESS", "PARTIAL_SUCCESS", "BLOCKED_BY_S5", "FAILURE_NEEDS_RETRY", "ROLLED_BACK"}:
            raise HarnessContractError(f"Invalid ExecutionOutcomePackage status: {self.status!r}")
        required_checks = {"output_valid", "success_criteria_met", "integrity_verified", "errors_checked"}
        if not required_checks.issubset(self.verification_checks.keys()):
            raise HarnessContractError("ExecutionOutcomePackage must record all 4 mandatory S6 verification checks.")


@dataclass(frozen=True)
class MissionReflectionRecord:
    """S7: SRT-1 (Ratified CB-001) reflective continuity, drift & false-completion finding."""

    reflection_id: str
    mission_id: str
    mode: str  # C_MISSION_REFLECTION
    intent_fidelity_verified: bool
    drift_findings: tuple[dict[str, Any], ...]
    false_completion_detected: bool
    false_completion_reasons: tuple[str, ...]
    mco_markers_reviewed: tuple[str, ...]
    reusable_candidates: tuple[dict[str, Any], ...]
    finding_outcome: str  # Preserve | Continue | Complete | Recover | Reframe | Correct | Escalate | Archive | Reject
    srt1_stream_id: str | None = None
    srt1_state_version: int = 0
    contract_type: str = "MissionReflectionRecord"

    def validate(self) -> None:
        valid_outcomes = {
            "Preserve",
            "Continue",
            "Complete",
            "Recover",
            "Reframe",
            "Correct",
            "Escalate",
            "Archive",
            "Reject",
        }
        if self.finding_outcome not in valid_outcomes:
            raise HarnessContractError(f"Invalid SRT-1 finding_outcome: {self.finding_outcome!r}")


@dataclass(frozen=True)
class MemoryCommitRecord:
    """S8: Validated, MergeLease-authorized memory commit (SIG-7)."""

    commit_id: str
    mission_id: str
    merge_lease_id: str | None
    committed_to_regenerative: bool
    committed_to_lineage: bool
    reflex_snapshot_id: str
    gates_passed: tuple[str, ...]
    rejection_reason: str | None
    lineage_sig_chain: tuple[str, ...]
    signature_anchor_id: str | None = None
    lineage_entry_id: str | None = None
    contract_type: str = "MemoryCommitRecord"

    def validate(self) -> None:
        if self.committed_to_regenerative and not self.merge_lease_id:
            raise HarnessContractError("Regenerative memory commit requires a valid MergeLease.")


@dataclass(frozen=True)
class PostRuntimeHandoff:
    """S8 -> Offline System B (S9 ACES RM -> DataCraft / S10 Evolution) under Law of Separation."""

    handoff_id: str
    mission_id: str
    source_commit_id: str
    reflection_id: str
    eligible_for_s9_regeneration: bool
    candidate_module_ids: tuple[str, ...]
    queued_at: str
    offline_only: bool = True
    contract_type: str = "PostRuntimeHandoff"

    def validate(self) -> None:
        if not self.offline_only:
            raise HarnessContractError("Law of Separation violation: S9/S10 handoff must be offline_only=True.")


# ── Canonical SCIA-AUTH-H01 Verdicts & Intake 00-30 States ──────────────────

CANONICAL_GOVERNANCE_VERDICTS = ("ALLOW", "DENY", "REQUIRES_APPROVAL", "BLOCKED_BOUNDARY")
CANONICAL_INTAKE_CLASSIFICATIONS = (
    "ACTIONABLE",
    "AMBIGUOUS",
    "CONFLICTING",
    "FORBIDDEN",
    "REQUIRES_LINEAGE",
)


def seal_organ_completion(
    *,
    organ: Any,
    mission_id: str,
    state: str,
    status: str,
    output_contract_id: str | None,
    output_sig_id: str | None,
    parent_sig_id: str,
    constitution_version: str,
    policy_digest: str,
    creator_attribution: OriginalSeedCreatorAttribution,
    now_utc: str,
    summary: str = "",
) -> HarnessContractEnvelope:
    """Seal a HarnessCompletionContract using ONLY the owning organ's isolated Ed25519 signer."""
    import secrets as _secrets

    if hasattr(organ, "sign_completion") and callable(organ.sign_completion):
        return organ.sign_completion(
            mission_id=mission_id,
            state=state,
            status=status,
            output_contract_id=output_contract_id,
            output_sig_id=output_sig_id,
            parent_sig_id=parent_sig_id,
            constitution_version=constitution_version,
            policy_digest=policy_digest,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
            summary=summary,
        )

    cmp_id = f"cmp_{_secrets.token_hex(6)}"
    signer: OrganKeyPair = organ._signer
    payload = HarnessCompletionContract(
        completion_id=cmp_id,
        source_harness=signer.component_id,
        state=state,
        status=status,
        output_contract_id=output_contract_id,
        output_sig_id=output_sig_id,
        completed_at=now_utc,
        summary=summary,
    )
    return seal_harness_contract(
        contract_id=cmp_id,
        payload_obj=payload,
        sig_stage="SIG-TRANSITION",
        sig_id=f"CMP:{cmp_id}",
        parent_sig_id=parent_sig_id,
        mission_id=mission_id,
        target_component_id=H00_MASTER_COMPONENT,
        constitution_version=constitution_version,
        policy_digest=policy_digest,
        issued_at=now_utc,
        creator_attribution=creator_attribution,
        signer=signer,
    )
