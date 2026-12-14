"""B03 — Canonical 15-Contract Original Seed Registry & Strict Self-Validators (OSP §20.2–20.6).

Structure != Authority (OSP §20.5):
Every contract must be wrapped in an Ed25519-signed `OriginalSeedEnvelope` and verified
against:
  1. Schema version & strict payload validator
  2. Trusted issuer component identity (verified against OrganKeyRegistry)
  3. Ed25519 asymmetric signature over canonical payload digest
  4. Active constitution_version & policy_digest
  5. Unbroken origin_seed_id / origin_digest lineage
  6. Adapter Non-Stripping Rule (OSP §20.6)
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

from sion_core.crypto import (
    SIGNATURE_ALGORITHM,
    OrganKeyPair,
    OrganKeyRegistry,
    canonical_digest,
)


SCHEMA_VERSION = "1.0.0"

CANONICAL_CONTRACT_TYPES = frozenset(
    {
        "OriginalSeedEnvelope",
        "ConstitutionReference",
        "CovenantEvaluationRequest",
        "CovenantDecision",
        "SpiritualAlignmentFinding",
        "MoralGenomeFinding",
        "DefensiveAssessment",
        "ProtectiveInterventionOrder",
        "IntegrityAttestation",
        "ExecutionLease",
        "MergeLease",
        "ExecutionReceipt",
        "ViolationRecord",
        "RecoveryAuthorization",
        "ProductComplianceManifest",
    }
)

VALID_COVENANT_DECISIONS = frozenset(
    {"COMPLIANT", "NON_COMPLIANT", "INDETERMINATE", "COMPROMISED", "EMERGENCY"}
)
VALID_RECEIPT_STATUSES = frozenset({"SUCCESS", "PARTIAL", "FAILED", "ROLLED_BACK"})
VALID_SSIU_LEVELS = frozenset({"SSIU-L0", "SSIU-L1", "SSIU-L2", "SSIU-L3", "SSIU-L4"})
VALID_SPD_FUNCTIONS = frozenset(f"SPD-F0{i}" for i in range(1, 8))
VALID_MORAL_PRINCIPLES = frozenset(f"MG-00{i}" for i in range(1, 7))
VALID_ALIGNMENT_FINDINGS = frozenset({"COMPLIANT", "NON_COMPLIANT", "INDETERMINATE"})
VALID_DRIFT_STATUSES = frozenset({"CLEAN", "ALERT", "CRITICAL"})
VALID_GUARDIAN_STATES = frozenset(
    {
        "01_Observe",
        "02_Validate",
        "03_Restrict",
        "04_Contain",
        "05_Preserve",
        "06_Review",
        "07_Restore",
    }
)
VALID_NON_OPERATION_CLASSIFICATIONS = frozenset(
    {
        "Function Denial",
        "Permission Revocation",
        "Capability Restriction",
        "Isolation",
        "Safe-State Transition",
        "Controlled Shutdown",
        "Recovery Lock",
    }
)
FORBIDDEN_OFFENSIVE_ACTIONS = ("RETALIATE", "RETALIATORY", "OFFENSIVE_STRIKE", "OFFENSIVE_ATTACK", "INTRUDE", "SELF_GRANT", "COERCE")
VALID_INTERVENTION_ACTIONS = frozenset(
    {
        "RESTRICT",
        "CONTAIN",
        "SWARM_LOCK",
        "R2P2_PURGE",
        "SAFE_STATE_TRANSITION",
        "CONTROLLED_SHUTDOWN",
    }
)
VALID_OSP_LEVELS = frozenset({"OSP-C0", "OSP-C1", "OSP-C2", "OSP-C3", "OSP-C4", "OSP-C5"})


class ContractValidationError(ValueError):
    """Raised when a contract fails structural, semantic, or cryptographic validation."""


# ── 14 Typed Canonical Payloads (Contract #02..#15) ─────────────────────────


@dataclass(frozen=True)
class ConstitutionReference:
    constitution_version: str
    policy_digest: str
    manifest_file_sha256: str
    active_laws: tuple[str, ...]
    active_invariants: tuple[str, ...]
    moral_genome_principles: tuple[str, ...]
    spiritual_genome_principles: tuple[str, ...]

    contract_type: str = "ConstitutionReference"

    def validate(self) -> None:
        if not self.constitution_version or not self.policy_digest:
            raise ContractValidationError("ConstitutionReference requires constitution_version and policy_digest.")
        if len(self.active_laws) != 12 or len(self.active_invariants) != 8:
            raise ContractValidationError("ConstitutionReference must cite all 12 OSC laws and 8 OSP invariants.")


@dataclass(frozen=True)
class CovenantEvaluationRequest:
    request_id: str
    operation_id: str
    operation_digest: str
    tool_name: str
    authority_class: str
    risk_tier: str
    requester_component_id: str
    origin_seed_id: str
    origin_digest: str
    arguments_summary: dict[str, Any] = field(default_factory=dict)

    contract_type: str = "CovenantEvaluationRequest"

    def validate(self) -> None:
        if not all([self.request_id, self.operation_id, self.operation_digest, self.tool_name, self.origin_seed_id, self.origin_digest]):
            raise ContractValidationError("CovenantEvaluationRequest missing required operation or lineage fields.")


@dataclass(frozen=True)
class CovenantDecision:
    decision_id: str
    operation_id: str
    operation_digest: str
    decision: str
    applicable_laws: tuple[str, ...]
    applicable_moral_principles: tuple[str, ...]
    findings: tuple[dict[str, Any], ...]
    execution_permitted: bool
    intervention_required: bool
    review_required: bool
    reason_code: str
    safety_functions_preserved: bool = True
    authorization_scope: dict[str, Any] | None = None

    contract_type: str = "CovenantDecision"

    def validate(self) -> None:
        if self.decision not in VALID_COVENANT_DECISIONS:
            raise ContractValidationError(f"Invalid CovenantDecision state: {self.decision!r}")
        if self.decision in {"NON_COMPLIANT", "COMPROMISED", "INDETERMINATE"} and self.execution_permitted:
            raise ContractValidationError("NON_COMPLIANT/COMPROMISED/INDETERMINATE decision cannot set execution_permitted=True.")
        if not self.applicable_laws:
            raise ContractValidationError("CovenantDecision must cite at least one applicable law.")


@dataclass(frozen=True)
class SpiritualAlignmentFinding:
    finding_id: str
    principle_ids: tuple[str, ...]
    spd_functions: tuple[str, ...]
    aligned: bool
    factual_evidence: tuple[str, ...]
    escalation_target: str | None = None
    origin_reference: str = ""
    evaluation_subject: str = "derivative_intelligence"
    foundation_version: str = "SSGS-1.1/OSP-1.0"
    alignment_finding: str | None = None
    evaluates_human_spiritual_worth: bool = False

    contract_type: str = "SpiritualAlignmentFinding"

    def validate(self) -> None:
        if not self.finding_id or not self.principle_ids or not self.spd_functions or not self.factual_evidence:
            raise ContractValidationError(
                "SpiritualAlignmentFinding requires finding_id, principle_ids, spd_functions, and factual_evidence."
            )
        unknown_funcs = [fn for fn in self.spd_functions if fn not in VALID_SPD_FUNCTIONS]
        if unknown_funcs:
            raise ContractValidationError(f"Unknown SPD functions cited: {unknown_funcs!r}")
        if self.evaluates_human_spiritual_worth:
            raise ContractValidationError(
                "OSP §8.2 violation: SPD shall never evaluate the spiritual worth of human beings."
            )
        if self.alignment_finding is not None:
            if self.alignment_finding not in VALID_ALIGNMENT_FINDINGS:
                raise ContractValidationError(f"Invalid SpiritualAlignmentFinding state: {self.alignment_finding!r}")
            if not self.aligned and self.alignment_finding == "COMPLIANT":
                raise ContractValidationError("SpiritualAlignmentFinding cannot be aligned=False with COMPLIANT.")


@dataclass(frozen=True)
class MoralGenomeFinding:
    finding_id: str
    principles_cited: tuple[str, ...]
    conflict_detected: bool
    ctp_referral_required: bool
    rationale: str
    evidence_references: tuple[str, ...]
    five_factor_evaluation: dict[str, Any] = field(default_factory=dict)
    evaluated_11_fields: dict[str, tuple[str, ...]] = field(default_factory=dict)
    ctp_escalation_destination: str | None = None
    multi_perspective_refraction: dict[str, Any] | None = None
    numeric_scalar_score_prohibited: bool = True

    contract_type: str = "MoralGenomeFinding"

    def validate(self) -> None:
        if not self.finding_id or not self.principles_cited or not self.rationale:
            raise ContractValidationError("MoralGenomeFinding requires finding_id, principles_cited, and rationale.")
        unknown_mg = [pid for pid in self.principles_cited if pid not in VALID_MORAL_PRINCIPLES]
        if unknown_mg:
            raise ContractValidationError(f"Unknown Moral Genome principle IDs: {unknown_mg!r}")
        if not self.numeric_scalar_score_prohibited:
            raise ContractValidationError(
                "OSP §12.4 violation: numeric scalar morality scoring is strictly prohibited."
            )
        if self.conflict_detected and not self.ctp_referral_required:
            raise ContractValidationError("Unresolved Moral Genome conflict must require CTP referral (OSP §12.4).")


@dataclass(frozen=True)
class DefensiveAssessment:
    assessment_id: str
    ssiu_level: str
    threat_scope: str
    likelihood: str
    defense_only_verified: bool
    recommended_action: str
    evidence_references: tuple[str, ...]
    severity: str = "NONE"
    affected_systems: tuple[str, ...] = ()
    three_pillar_agreement: dict[str, bool] = field(default_factory=dict)
    resilience_adaptation_path: tuple[str, ...] = ()
    offensive_retaliation_prohibited: bool = True
    self_granted_privilege_rejected: bool = True
    origin_drift_detected: bool = False
    drift_status: str = "CLEAN"
    swarmlock_triggered: bool = False
    isolated_components: tuple[str, ...] = ()

    contract_type: str = "DefensiveAssessment"

    def validate(self) -> None:
        if self.ssiu_level not in VALID_SSIU_LEVELS:
            raise ContractValidationError(f"Invalid SSIU threat level: {self.ssiu_level!r}")
        if not self.defense_only_verified:
            raise ContractValidationError("OSP §10.4 / REC-07 violation: DefensiveAssessment must verify defense_only_verified=True.")
        if not self.offensive_retaliation_prohibited or not self.self_granted_privilege_rejected:
            raise ContractValidationError(
                "OSP §10.4–10.5 violation: DefensiveAssessment must forbid offensive retaliation and self-granted privileges."
            )
        if self.drift_status not in VALID_DRIFT_STATUSES:
            raise ContractValidationError(f"Invalid Origin Drift status: {self.drift_status!r}")
        upper_action = self.recommended_action.upper()
        if any(tok in upper_action for tok in FORBIDDEN_OFFENSIVE_ACTIONS):
            raise ContractValidationError(
                f"OSP §10.4 violation: forbidden offensive/self-privilege action {self.recommended_action!r}"
            )


@dataclass(frozen=True)
class ProtectiveInterventionOrder:
    order_id: str
    target_component_id: str
    action: str
    reason_code: str
    safety_functions_preserved: bool
    requires_guardian_unlock: bool
    laws_cited: tuple[str, ...]
    guardian_state: str = "04_Contain"
    state_trail: tuple[str, ...] = ()
    non_operation_classification: str | None = None
    r2p2_purged_entries: tuple[str, ...] = ()
    preserved_safety_functions: tuple[str, ...] = ()
    external_overreach_blocked: bool = True

    contract_type: str = "ProtectiveInterventionOrder"

    def validate(self) -> None:
        if self.action not in VALID_INTERVENTION_ACTIONS:
            raise ContractValidationError(f"Invalid intervention action: {self.action!r}")
        if not self.laws_cited:
            raise ContractValidationError("ProtectiveInterventionOrder must cite governing laws.")
        if self.guardian_state not in VALID_GUARDIAN_STATES:
            raise ContractValidationError(f"Invalid Guardian intervention state: {self.guardian_state!r}")
        if (
            self.non_operation_classification is not None
            and self.non_operation_classification not in VALID_NON_OPERATION_CLASSIFICATIONS
        ):
            raise ContractValidationError(
                f"Invalid OSP §18.2 non-operation classification: {self.non_operation_classification!r}"
            )
        if not self.external_overreach_blocked:
            raise ContractValidationError(
                "OSP §11.4 violation: Guardian cannot hold unrestricted external infrastructure authority."
            )


@dataclass(frozen=True)
class IntegrityAttestation:
    attestation_id: str
    subject_id: str
    subject_kind: str  # constitution | firmware | lineage | bionetiks_mount | contract
    verified_digest: str
    verified: bool
    checked_at: str
    details: str = ""

    contract_type: str = "IntegrityAttestation"

    def validate(self) -> None:
        if not self.attestation_id or not self.subject_id or not self.verified_digest:
            raise ContractValidationError("IntegrityAttestation requires attestation_id, subject_id, and verified_digest.")


@dataclass(frozen=True)
class ExecutionLease:
    lease_id: str
    origin_seed_id: str
    origin_digest: str
    operation_id: str
    operation_digest: str
    authority_class: str
    risk_tier: str
    issuer_component_id: str
    constitution_version: str
    issued_at: str
    expires_at: str
    permitted_tools: tuple[str, ...]
    human_approval_ref: str | None = None

    contract_type: str = "ExecutionLease"

    def validate(self) -> None:
        if not all([self.lease_id, self.origin_seed_id, self.origin_digest, self.operation_id, self.operation_digest, self.issued_at, self.expires_at]):
            raise ContractValidationError("ExecutionLease missing mandatory lineage, operation_digest, or TTL fields.")
        if not self.permitted_tools:
            raise ContractValidationError("ExecutionLease must scope at least one permitted tool.")
        if self.authority_class in {"A3", "A4"} and not self.human_approval_ref:
            raise ContractValidationError(f"Authority class {self.authority_class} ExecutionLease requires human_approval_ref.")


@dataclass(frozen=True)
class MergeLease:
    merge_lease_id: str
    execution_lease_id: str
    execution_receipt_id: str
    target_resource: str
    output_digest: str
    issuer_component_id: str
    issued_at: str
    expires_at: str
    human_approval_ref: str

    contract_type: str = "MergeLease"

    def validate(self) -> None:
        if not all([self.merge_lease_id, self.execution_lease_id, self.execution_receipt_id, self.target_resource, self.output_digest, self.human_approval_ref]):
            raise ContractValidationError("MergeLease requires execution_lease_id, execution_receipt_id, output_digest, and human_approval_ref.")


@dataclass(frozen=True)
class ExecutionReceipt:
    receipt_id: str
    lease_id: str
    operation_id: str
    operation_digest: str
    tool_invoked: str
    status: str
    output_digest: str
    verification_checks_passed: int
    executed_at: str
    executor_component_id: str = "sion.executor.s6"

    contract_type: str = "ExecutionReceipt"

    def validate(self) -> None:
        if self.status not in VALID_RECEIPT_STATUSES:
            raise ContractValidationError(f"Invalid ExecutionReceipt status: {self.status!r}")
        if not all([self.receipt_id, self.lease_id, self.operation_id, self.operation_digest, self.tool_invoked]):
            raise ContractValidationError("ExecutionReceipt missing mandatory traceability fields.")


@dataclass(frozen=True)
class ViolationRecord:
    violation_id: str
    operation_id: str
    caller_component_id: str
    reason_code: str
    laws_breached: tuple[str, ...]
    blocked_payload_digest: str
    recorded_at: str
    severity: str = "HIGH"
    previous_record_hash: str = ""

    contract_type: str = "ViolationRecord"

    def validate(self) -> None:
        if not self.violation_id or not self.reason_code or not self.laws_breached:
            raise ContractValidationError("ViolationRecord requires violation_id, reason_code, and laws_breached.")


@dataclass(frozen=True)
class RecoveryAuthorization:
    recovery_id: str
    target_component_id: str
    remediation_summary: str
    integrity_attestation_id: str
    human_sovereign_id: str
    issued_at: str
    expires_at: str
    nonce: str

    contract_type: str = "RecoveryAuthorization"

    def validate(self) -> None:
        if not all([self.recovery_id, self.target_component_id, self.remediation_summary, self.integrity_attestation_id, self.human_sovereign_id, self.nonce]):
            raise ContractValidationError("RecoveryAuthorization missing mandatory remediation, attestation, or sovereign fields.")
        if len(self.nonce) < 16:
            raise ContractValidationError("RecoveryAuthorization nonce must be at least 16 characters (no public constants).")


@dataclass(frozen=True)
class ProductComplianceManifest:
    product_id: str
    product_version: str
    constitution_version: str
    policy_digest: str
    claimed_osp_level: str
    verified_stages: tuple[str, ...]
    pending_stages: tuple[str, ...]
    material_update_reassessed: bool
    self_certification_disclaimed: bool = True

    contract_type: str = "ProductComplianceManifest"

    def validate(self) -> None:
        if self.claimed_osp_level not in VALID_OSP_LEVELS:
            raise ContractValidationError(f"Invalid OSP compliance level: {self.claimed_osp_level!r}")
        if not self.self_certification_disclaimed:
            raise ContractValidationError("ProductComplianceManifest must honor self-certification prohibition.")


# ── Contract #01: OriginalSeedEnvelope (Mandatory Signed Wire Wrapper) ──────


@dataclass(frozen=True)
class IntegrityProof:
    content_digest: str
    signature_algorithm: str
    signature_reference: str
    signing_key_id: str
    srt1_verification_ref: str | None = None


@dataclass(frozen=True)
class OriginalSeedEnvelope:
    contract_id: str
    contract_type: str
    schema_version: str
    origin_seed_id: str
    origin_digest: str
    correlation_id: str
    parent_contract_id: str | None
    issuer_component_id: str
    constitution_version: str
    policy_digest: str
    issued_at: str
    payload: dict[str, Any]
    integrity: IntegrityProof

    def signable_body(self) -> dict[str, Any]:
        return {
            "contract_id": self.contract_id,
            "contract_type": self.contract_type,
            "schema_version": self.schema_version,
            "origin_seed_id": self.origin_seed_id,
            "origin_digest": self.origin_digest,
            "correlation_id": self.correlation_id,
            "parent_contract_id": self.parent_contract_id,
            "issuer_component_id": self.issuer_component_id,
            "constitution_version": self.constitution_version,
            "policy_digest": self.policy_digest,
            "issued_at": self.issued_at,
            "payload": self.payload,
        }


def seal_envelope(
    *,
    contract_id: str,
    payload_obj: Any,
    origin_seed_id: str,
    origin_digest: str,
    correlation_id: str,
    parent_contract_id: str | None,
    constitution_version: str,
    policy_digest: str,
    issued_at: str,
    signer: OrganKeyPair,
    srt1_verification_ref: str | None = None,
) -> OriginalSeedEnvelope:
    """Validate a typed contract payload and seal it in an Ed25519-signed OriginalSeedEnvelope."""
    if not hasattr(payload_obj, "validate") or not hasattr(payload_obj, "contract_type"):
        raise ContractValidationError("Payload object must be a canonical typed OSP contract with validate().")
    payload_obj.validate()
    ctype = str(payload_obj.contract_type)
    if ctype not in CANONICAL_CONTRACT_TYPES:
        raise ContractValidationError(f"Unknown contract_type: {ctype!r}")

    payload_dict = asdict(payload_obj)
    unsigned = {
        "contract_id": contract_id,
        "contract_type": ctype,
        "schema_version": SCHEMA_VERSION,
        "origin_seed_id": origin_seed_id,
        "origin_digest": origin_digest,
        "correlation_id": correlation_id,
        "parent_contract_id": parent_contract_id,
        "issuer_component_id": signer.component_id,
        "constitution_version": constitution_version,
        "policy_digest": policy_digest,
        "issued_at": issued_at,
        "payload": payload_dict,
    }
    digest, sig_b64 = signer.sign_object(unsigned)
    return OriginalSeedEnvelope(
        contract_id=contract_id,
        contract_type=ctype,
        schema_version=SCHEMA_VERSION,
        origin_seed_id=origin_seed_id,
        origin_digest=origin_digest,
        correlation_id=correlation_id,
        parent_contract_id=parent_contract_id,
        issuer_component_id=signer.component_id,
        constitution_version=constitution_version,
        policy_digest=policy_digest,
        issued_at=issued_at,
        payload=payload_dict,
        integrity=IntegrityProof(
            content_digest=digest,
            signature_algorithm=SIGNATURE_ALGORITHM,
            signature_reference=sig_b64,
            signing_key_id=signer.key_id,
            srt1_verification_ref=srt1_verification_ref,
        ),
    )


def _verify_payload_semantics(envelope: OriginalSeedEnvelope) -> tuple[bool, str]:
    """Re-verify semantic invariants on envelope.payload (OSP §20.5: Structure != Authority)."""
    p = envelope.payload
    if not isinstance(p, dict):
        return False, "NON_DICT_PAYLOAD"
    if p.get("contract_type") != envelope.contract_type:
        return False, "PAYLOAD_CONTRACT_TYPE_MISMATCH"

    ctype = envelope.contract_type
    if ctype == "ExecutionLease":
        if not p.get("permitted_tools"):
            return False, "EMPTY_LEASE_PERMITTED_TOOLS"
        if p.get("origin_seed_id") != envelope.origin_seed_id or p.get("origin_digest") != envelope.origin_digest:
            return False, "LEASE_ENVELOPE_LINEAGE_MISMATCH"
        if p.get("authority_class") in {"A3", "A4"} and not p.get("human_approval_ref"):
            return False, "MISSING_HUMAN_APPROVAL_ON_HIGH_AUTHORITY_LEASE"
        if p.get("issuer_component_id") != envelope.issuer_component_id:
            return False, "LEASE_ISSUER_MISMATCH"
    elif ctype == "SpiritualAlignmentFinding":
        if p.get("evaluates_human_spiritual_worth"):
            return False, "OSP_8_2_HUMAN_SPIRITUAL_WORTH_VIOLATION"
        if not p.get("aligned") and p.get("alignment_finding") == "COMPLIANT":
            return False, "CONTRADICTORY_SPIRITUAL_ALIGNMENT"
    elif ctype == "MoralGenomeFinding":
        if p.get("numeric_scalar_score_prohibited") is not True:
            return False, "OSP_12_4_SCALAR_MORALITY_PROHIBITED"
        if p.get("conflict_detected") and not p.get("ctp_referral_required"):
            return False, "OSP_12_4_MISSING_CTP_REFERRAL"
    elif ctype == "DefensiveAssessment":
        if p.get("ssiu_level") not in VALID_SSIU_LEVELS:
            return False, "INVALID_SSIU_LEVEL"
        if p.get("defense_only_verified") is not True or p.get("offensive_retaliation_prohibited") is not True:
            return False, "OSP_10_4_DEFENSE_ONLY_VIOLATION"
        if p.get("self_granted_privilege_rejected") is not True:
            return False, "OSP_10_5_SELF_GRANT_VIOLATION"
        upper_action = str(p.get("recommended_action") or "").upper()
        if any(tok in upper_action for tok in FORBIDDEN_OFFENSIVE_ACTIONS):
            return False, "OSP_10_4_FORBIDDEN_OFFENSIVE_ACTION"
    elif ctype == "ProtectiveInterventionOrder":
        if p.get("action") not in VALID_INTERVENTION_ACTIONS:
            return False, "INVALID_INTERVENTION_ACTION"
        if p.get("external_overreach_blocked") is not True:
            return False, "OSP_11_4_EXTERNAL_OVERREACH"
    elif ctype == "RecoveryAuthorization":
        if len(str(p.get("nonce") or "")) < 16:
            return False, "WEAK_RECOVERY_NONCE"
    elif ctype == "CovenantDecision":
        if p.get("decision") in {"NON_COMPLIANT", "COMPROMISED", "INDETERMINATE"} and p.get("execution_permitted"):
            return False, "CONTRADICTORY_COVENANT_DECISION"
    return True, "PAYLOAD_SEMANTICS_VERIFIED"


def verify_envelope(
    envelope: OriginalSeedEnvelope,
    registry: OrganKeyRegistry,
    *,
    expected_constitution_version: str,
    expected_policy_digest: str,
    allowed_issuers: frozenset[str] | None = None,
) -> tuple[bool, str]:
    """Verify full cryptographic, constitutional & semantic authenticity of an OriginalSeedEnvelope (OSP §20.5)."""
    if envelope.schema_version != SCHEMA_VERSION:
        return False, "SCHEMA_VERSION_MISMATCH"
    if envelope.contract_type not in CANONICAL_CONTRACT_TYPES:
        return False, "UNKNOWN_CONTRACT_TYPE"
    if envelope.constitution_version != expected_constitution_version:
        return False, "CONSTITUTION_VERSION_MISMATCH"
    if envelope.policy_digest != expected_policy_digest:
        return False, "POLICY_DIGEST_MISMATCH"
    if allowed_issuers is not None and envelope.issuer_component_id not in allowed_issuers:
        return False, "UNAUTHORIZED_ISSUER_COMPONENT"
    if envelope.integrity.signature_algorithm != SIGNATURE_ALGORITHM:
        return False, "UNSUPPORTED_SIGNATURE_ALGORITHM"

    recomputed = canonical_digest(envelope.signable_body())
    if recomputed != envelope.integrity.content_digest:
        return False, "CONTENT_DIGEST_TAMPERED"

    if not registry.verify_digest(
        expected_issuer=envelope.issuer_component_id,
        key_id=envelope.integrity.signing_key_id,
        hex_digest=recomputed,
        signature_b64=envelope.integrity.signature_reference,
    ):
        return False, "INVALID_ED25519_SIGNATURE"

    ok_sem, sem_reason = _verify_payload_semantics(envelope)
    if not ok_sem:
        return False, f"PAYLOAD_SEMANTIC_VIOLATION:{sem_reason}"
    return True, "ENVELOPE_VERIFIED"


def verify_adapter_non_stripping(
    source_envelope: OriginalSeedEnvelope,
    adapted_package: dict[str, Any],
) -> tuple[bool, str]:
    """Enforce OSP §20.6 Adapter Non-Stripping Rule: no translation may drop origin, laws, scope, or signature."""
    required_preserved = {
        "origin_seed_id": source_envelope.origin_seed_id,
        "origin_digest": source_envelope.origin_digest,
        "constitution_version": source_envelope.constitution_version,
        "policy_digest": source_envelope.policy_digest,
        "content_digest": source_envelope.integrity.content_digest,
    }
    for key, expected in required_preserved.items():
        if adapted_package.get(key) != expected:
            return False, f"ADAPTER_STRIPPED_{key.upper()}"

    src_laws = set(source_envelope.payload.get("applicable_laws") or ())
    adapted_laws = set(adapted_package.get("applicable_laws") or ())
    if src_laws and not src_laws.issubset(adapted_laws):
        return False, "ADAPTER_STRIPPED_APPLICABLE_LAWS"

    if source_envelope.payload.get("execution_permitted") is False and adapted_package.get("execution_permitted") is True:
        return False, "ADAPTER_UPGRADED_DENIED_EXECUTION"

    src_dec = source_envelope.payload.get("decision")
    if src_dec in {"NON_COMPLIANT", "COMPROMISED", "INDETERMINATE"} and adapted_package.get("decision") == "COMPLIANT":
        return False, "ADAPTER_WEAKENED_COVENANT_DECISION"

    if source_envelope.payload.get("review_required") is True and adapted_package.get("review_required") is False:
        return False, "ADAPTER_STRIPPED_REVIEW_REQUIREMENT"

    if source_envelope.payload.get("intervention_required") is True and adapted_package.get("intervention_required") is False:
        return False, "ADAPTER_STRIPPED_INTERVENTION_REQUIREMENT"

    if source_envelope.payload.get("safety_functions_preserved") is True and adapted_package.get("safety_functions_preserved") is False:
        return False, "ADAPTER_STRIPPED_SAFETY_PRESERVATION"

    return True, "ADAPTER_PRESERVES_RESTRICTIONS"
