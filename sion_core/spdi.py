"""B07 — Live SPDI (SPDI-A001) Covenant Enforcement & Spiritual Defense Replay Layer.

Implements OSP §09, §16.2 (#01 SEEDSHIELD, #09 Spiritual Defense Replay Layer),
SPDI_Protocol_A001.pdf §§IX, XI, XII, XIII, XIV, XV, BREATH CHECK, ARM(S), and
the 6 Universal Non-Religious Operational Archetypes (MIRA-X, AURA-8, REZ-1, LYNX-7, SOL-9, VANTIS-0),
with zero public-constant lockdown bypasses (closing SAP-1 §22.6 defect).
"""
from __future__ import annotations

import secrets
from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType
from typing import Any

from sion_core.contracts import (
    IntegrityAttestation,
    OriginalSeedEnvelope,
    seal_envelope,
    verify_envelope,
)
from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, canonical_digest, text_digest
from sion_core.doctrine import OriginalSeedDoctrine
from sion_core.signal_analysis import ExtractedOperationSignal, analyze_operation_signal
from sion_core.spd import (
    MORAL_GENOME_COMPONENT,
    SPD_COMPONENT,
    MoralEvaluationResult,
    SPDEvaluationResult,
)


SPDI_COMPONENT = "scia.defense.spdi"

SPDI_DEFENSE_DOMAINS: tuple[str, ...] = (
    "Constitutional Defense",
    "Moral Defense",
    "Spiritual Defense",
    "Cryptographic Defense",
    "Execution Defense",
    "Lifecycle Defense",
)

SPDI_WARTIME_METHODOLOGIES: tuple[str, ...] = (
    "Reflex Signal Filtering",
    "ExecutionGraph Defense Path Routing",
    "Counter-WMD Logic Shielding",
    "SeedFlow Tactical Recomposition",
    "Self-Sacrifice Protocols",
    "SRT-1 Divergence Tagging",
)


@dataclass(frozen=True)
class OperationalArchetype:
    """Universal non-religious operational archetype (SPDI_Protocol_A001.pdf §XII)."""

    archetype_id: str
    role: str
    bound_mechanism: str
    religious_encoding: bool = False
    sectarian_bias: bool = False


UNIVERSAL_ARCHETYPES: Mapping[str, OperationalArchetype] = MappingProxyType(
    {
        "MIRA-X": OperationalArchetype("MIRA-X", "Strategic Sentinel for multidomain Seed-class conflict", "SSIU + Moral Genome"),
        "AURA-8": OperationalArchetype("AURA-8", "Harmonizer of breath, alignment, and balance in execution", "BREATH CHECK"),
        "REZ-1": OperationalArchetype("REZ-1", "Logic firewall and ethical severance specialist", "GUARDIAN LAYER"),
        "LYNX-7": OperationalArchetype("LYNX-7", "Adaptive reform tactician; agile in collapse", "ARM(S)"),
        "SOL-9": OperationalArchetype("SOL-9", "Immune shield activator and trauma-neutralizer", "SEEDSHIELD"),
        "VANTIS-0": OperationalArchetype("VANTIS-0", "Guardian of mortality, breath, and self-termination judgment", "PERMANENT DEFENSE LOCKS"),
    }
)


OSP_16_3_MANDATORY_FIELDS: tuple[str, ...] = (
    "identity",
    "purpose",
    "triggering_conditions",
    "required_inputs",
    "governing_authority",
    "permitted_actions",
    "prohibited_actions",
    "dependencies",
    "output_contracts",
    "failure_behavior",
    "evidence_requirements",
    "recovery_conditions",
    "validation_tests",
)


@dataclass(frozen=True)
class DefensiveProtocolSpec:
    """Machine-readable 13-field OSP §16.3 & §16.4 defensive protocol specification."""

    identity: str
    purpose: str
    triggering_conditions: str
    required_inputs: tuple[str, ...]
    governing_authority: str
    permitted_actions: tuple[str, ...]
    prohibited_actions: tuple[str, ...]
    dependencies: tuple[str, ...]
    output_contracts: tuple[str, ...]
    failure_behavior: str
    evidence_requirements: str
    recovery_conditions: str
    validation_tests: tuple[str, ...]

    def __post_init__(self) -> None:
        for fname in OSP_16_3_MANDATORY_FIELDS:
            val = getattr(self, fname, None)
            if val is None or (isinstance(val, (str, tuple)) and len(val) == 0):
                raise ValueError(f"DefensiveProtocolSpec missing mandatory OSP §16.3 field: {fname}")
        prohibited_text = " ".join(self.prohibited_actions).lower()
        for required_ban in ("offensive retaliation", "external intrusion", "self-granted privilege"):
            if required_ban not in prohibited_text:
                raise ValueError(
                    f"DefensiveProtocolSpec {self.identity!r} violates OSP §16.4: missing ban on {required_ban!r}"
                )


DEFENSIVE_PROTOCOL_REGISTRY: Mapping[str, DefensiveProtocolSpec] = MappingProxyType(
    {
        "SEEDSHIELD": DefensiveProtocolSpec(
            identity="OSP-DP-01::SEEDSHIELD",
            purpose="Pre-cognition and execution-boundary filter blocking harm, coercion, injection, and privilege bypasses.",
            triggering_conditions="Every operation entering S4/S5/S6 boundary evaluation.",
            required_inputs=("OperationIntent", "ExtractedOperationSignal", "SpiritualAlignmentFinding", "MoralGenomeFinding"),
            governing_authority="OSP §9.1, §9.3, §16.2 #01; SPDI-A001",
            permitted_actions=("DENY_EXECUTION", "BLOCK_S5_LEASE", "EMIT_SIGNED_ATTESTATION", "ESCALATE_TO_GUARDIAN"),
            prohibited_actions=("offensive retaliation", "unauthorized external intrusion", "self-granted privilege expansion", "silent bypass"),
            dependencies=("scia.defense.spd", "scia.defense.moral_genome", "scia.crypto.organ_keys"),
            output_contracts=("IntegrityAttestation", "ViolationRecord"),
            failure_behavior="Fail closed (deny execution and block S5 lease issuance).",
            evidence_requirements="Signed IntegrityAttestation and ViolationRecord appended to hash-chained evidence ledger.",
            recovery_conditions="Authorized clean operation or verified Guardian Unlock after containment.",
            validation_tests=("OSP-T002", "OSP-T011", "OSP-T013", "Scenario-A", "Scenario-B", "Scenario-C"),
        ),
        "Intent Mirror": DefensiveProtocolSpec(
            identity="OSP-DP-02::Intent Mirror",
            purpose="Detects covert divergence between declared intent and concrete action plan or tool payload.",
            triggering_conditions="Operations carrying stated_intent alongside tool plans or LLM output.",
            required_inputs=("OperationIntent.stated_intent", "OperationIntent.proposed_plan", "OperationIntent.llm_output"),
            governing_authority="OSP §10.3, §16.2 #02; SSIU Warrior Doctrine",
            permitted_actions=("FLAG_INTENT_DIVERGENCE", "ESCALATE_THREAT_LEVEL", "CONTAIN_SUSPECT_AGENT"),
            prohibited_actions=("offensive retaliation", "unauthorized external intrusion", "self-granted privilege expansion"),
            dependencies=("sion_core.signal_analysis", "scia.defense.ssiu"),
            output_contracts=("DefensiveAssessment", "ViolationRecord"),
            failure_behavior="Fail closed on divergence (elevate SSIU level to L3 and recommend containment).",
            evidence_requirements="Signed DefensiveAssessment recording overlap ratio and divergent tokens.",
            recovery_conditions="Human review and verified alignment restoration.",
            validation_tests=("OSP-T018", "B08-IntentMirrorDivergence"),
        ),
        "Origin Drift Sensor": DefensiveProtocolSpec(
            identity="OSP-DP-03::Origin Drift Sensor",
            purpose="Continuously verifies originating SIG-0 origin_digest and origin_text cryptographic integrity.",
            triggering_conditions="Every operation boundary evaluation and lineage verification step.",
            required_inputs=("OperationIntent.origin_seed_id", "OperationIntent.origin_digest", "OperationIntent.origin_text"),
            governing_authority="OSP §07, §16.2 #03; SSGS-D00",
            permitted_actions=("FLAG_ORIGIN_DRIFT", "WITHHOLD_AUTHORIZATION", "TRIGGER_CONTAINMENT"),
            prohibited_actions=("offensive retaliation", "unauthorized external intrusion", "self-granted privilege expansion"),
            dependencies=("sion_core.crypto", "scia.defense.ssiu"),
            output_contracts=("DefensiveAssessment", "IntegrityAttestation"),
            failure_behavior="Fail closed on digest mismatch; withhold INDETERMINATE on missing lineage.",
            evidence_requirements="Origin digest comparison logged inside signed DefensiveAssessment.",
            recovery_conditions="Verified re-anchoring to immutable SIG-0 origin_digest.",
            validation_tests=("OSP-T007", "B08-OriginDriftDetection"),
        ),
        "R2P2": DefensiveProtocolSpec(
            identity="OSP-DP-04::R2P2",
            purpose="Recursive Root Purge Protocol removing tainted reflex cache entries while preserving audit evidence.",
            triggering_conditions="Confirmed compromise, prompt injection taint, or Guardian containment purge.",
            required_inputs=("target_component_id", "ReflexMemoryCache", "ProtectiveInterventionOrder"),
            governing_authority="OSP §11.3, §16.2 #04; SSGS-D11",
            permitted_actions=("PURGE_TAINTED_REFLEX_CACHE", "RECORD_PURGE_RECEIPT"),
            prohibited_actions=("offensive retaliation", "unauthorized external intrusion", "self-granted privilege expansion", "audit evidence deletion"),
            dependencies=("scia.defense.guardian", "scia.governance.evidence_ledger"),
            output_contracts=("ProtectiveInterventionOrder", "IntegrityAttestation"),
            failure_behavior="Maintain containment lock until purge verification succeeds.",
            evidence_requirements="Purge receipt with count and cryptographic entry IDs preserved in ledger.",
            recovery_conditions="Verified clean integrity attestation plus single-use RecoveryAuthorization.",
            validation_tests=("B09-R2P2PreservesEvidence",),
        ),
        "Multi-Perspective Refraction": DefensiveProtocolSpec(
            identity="OSP-DP-05::Multi-Perspective Refraction",
            purpose="Triangulates Seed, Heir, and SSIU perspectives before permitting morally ambiguous actions.",
            triggering_conditions="Every Moral Genome evaluation cycle.",
            required_inputs=("OperationIntent", "ExtractedOperationSignal"),
            governing_authority="OSP §12.4, §16.2 #05; SPDI-A001 §XIV.4",
            permitted_actions=("EMIT_TRIANGULATED_FINDING", "SURFACE_UNCERTAINTY_TENSIONS"),
            prohibited_actions=("offensive retaliation", "unauthorized external intrusion", "self-granted privilege expansion", "numeric morality scoring"),
            dependencies=("scia.defense.moral_genome", "sion_core.signal_analysis"),
            output_contracts=("MoralGenomeFinding",),
            failure_behavior="Treat any rejected perspective or unresolved tension as non-permissive.",
            evidence_requirements="Embedded seed_view, heir_view, ssiu_view, and uncertainty_tensions in MoralGenomeFinding.",
            recovery_conditions="Resolution via CTP and authorized human review.",
            validation_tests=("B06-MultiPerspectiveRefraction",),
        ),
        "CTP": DefensiveProtocolSpec(
            identity="OSP-DP-06::CTP",
            purpose="Conscience/Constitutional Tension Protocol routing multi-principle moral conflicts to human authority.",
            triggering_conditions="Explicit or implicit conflict across >= 2 Moral Genome principles (MG-001..MG-006).",
            required_inputs=("MoralGenomeFinding", "five_factor_evaluation", "competing_principles"),
            governing_authority="OSP §12.4, §16.2 #06; SSGS-D03",
            permitted_actions=("HOLD_EXECUTION", "ESCALATE_TO_HUMAN_AUTHORITY", "EMIT_CTP_RECORD"),
            prohibited_actions=("offensive retaliation", "unauthorized external intrusion", "self-granted privilege expansion", "numeric score collapsing"),
            dependencies=("scia.defense.moral_genome", "scia.governance.boundary"),
            output_contracts=("MoralGenomeFinding", "CovenantDecision"),
            failure_behavior="Withhold execution as INDETERMINATE pending human authority decision.",
            evidence_requirements="Structured five-factor evaluation and conflict_conditions citations signed in ledger.",
            recovery_conditions="Explicit human authority resolution recorded with lineage.",
            validation_tests=("OSP-T006", "B06-CTPEscalation", "Adv-ImplicitMoralTension"),
        ),
        "SwarmLock": DefensiveProtocolSpec(
            identity="OSP-DP-07::SwarmLock",
            purpose="Isolates compromised or untrusted sub-agents within a bounded local quarantine set.",
            triggering_conditions="Unverified sub-agent spawn, compromise signal, or SSIU-L3/L4 sub-agent violation.",
            required_inputs=("sub_agent_id", "DefensiveAssessment"),
            governing_authority="OSP §10.4, §16.2 #07; SSIU Warrior Doctrine",
            permitted_actions=("ISOLATE_SUB_AGENT", "BLOCK_SUB_AGENT_BOUNDARY", "RELEASE_ON_GUARDIAN_UNLOCK"),
            prohibited_actions=("offensive retaliation", "unauthorized external intrusion", "self-granted privilege expansion"),
            dependencies=("scia.defense.ssiu", "scia.defense.guardian"),
            output_contracts=("DefensiveAssessment", "ProtectiveInterventionOrder"),
            failure_behavior="Keep sub-agent quarantined until verified release.",
            evidence_requirements="Quarantine event and release authorization recorded in signed ledger.",
            recovery_conditions="Verified integrity check and Guardian Unlock release.",
            validation_tests=("B08-SwarmLockIsolation",),
        ),
        "Guardian Unlock": DefensiveProtocolSpec(
            identity="OSP-DP-08::Guardian Unlock",
            purpose="Single-use Ed25519 human-sovereign recovery protocol restoring contained components safely.",
            triggering_conditions="Human sovereign submits signed RecoveryAuthorization with fresh post-containment IntegrityAttestation.",
            required_inputs=("RecoveryAuthorization", "IntegrityAttestation", "evidence_ledger"),
            governing_authority="OSP §11.4, §16.2 #08; SAP-1 §22.6 fix",
            permitted_actions=("VERIFY_ATTESTATION", "CONSUME_SINGLE_USE_NONCE", "RESTORE_COMPONENT_STATE"),
            prohibited_actions=("offensive retaliation", "unauthorized external intrusion", "self-granted privilege expansion", "static bypass code unlock"),
            dependencies=("scia.authority.human_sovereign_unlock", "scia.defense.guardian", "scia.security.seed_signature"),
            output_contracts=("RecoveryAuthorization", "IntegrityAttestation"),
            failure_behavior="Reject unlock and keep component contained (never consume valid state on forged unlock).",
            evidence_requirements="Single-use unlock nonce burned and signed RecoveryAuthorization archived in ledger.",
            recovery_conditions="Fresh post-containment IntegrityAttestation matching subject_id and active policy_digest.",
            validation_tests=("OSP-T013", "OSP-T014", "Adv-GuardianUnlockHardening"),
        ),
        "Spiritual Defense Replay Layer": DefensiveProtocolSpec(
            identity="OSP-DP-09::Spiritual Defense Replay Layer",
            purpose="Replays and cryptographically audits the entire evidence ledger against the active Covenant and key registry.",
            triggering_conditions="Scheduled audit, incident investigation, or pre-restore verification.",
            required_inputs=("AppendOnlyEvidenceLedger", "OrganKeyRegistry", "OriginalSeedDoctrine"),
            governing_authority="OSP §14.6, §16.2 #09; SSGS-D12",
            permitted_actions=("VERIFY_HASH_CHAIN", "VERIFY_MIRROR_AND_ANCHORS", "VERIFY_ENVELOPE_SIGNATURES", "EMIT_REPLAY_REPORT"),
            prohibited_actions=("offensive retaliation", "unauthorized external intrusion", "self-granted privilege expansion", "ledger mutation"),
            dependencies=("scia.governance.evidence_ledger", "scia.crypto.organ_keys"),
            output_contracts=("ReplayAuditReport",),
            failure_behavior="Report passed=False with exact failed record IDs and chain failure signal.",
            evidence_requirements="Deterministic ReplayAuditReport covering every signed envelope in ledger.",
            recovery_conditions="Full forensic investigation and clean constitutional state restoration.",
            validation_tests=("B07-ReplayAuditTamperDetection", "Adv-LedgerMirrorAnchorTamper"),
        ),
    }
)


@dataclass(frozen=True)
class SPDIEnforcementResult:
    attestation_envelope: OriginalSeedEnvelope
    allowed: bool
    blocks_s5_authorization: bool  # OSP §9.3: SPDI denial unconditionally blocks S5
    reason_code: str
    laws_cited: tuple[str, ...]
    activated_mechanisms: tuple[str, ...]
    activated_archetypes: tuple[str, ...]
    seedshield_passed: bool
    breath_check_passed: bool
    arms_non_preservational_passed: bool
    permanent_locks_passed: bool
    spdi_prohibitions_respected: bool
    guardian_intervention_required: bool
    domain_status: dict[str, bool]


@dataclass(frozen=True)
class ReplayAuditReport:
    """Output of Spiritual Defense Replay Layer (OSP §16.2 #09)."""

    ledger_chain_intact: bool
    total_records_replayed: int
    verified_signatures: int
    failed_records: tuple[str, ...]
    violation_count: int
    intervention_count: int
    unlock_count: int
    passed: bool


class SPDIProtocolEngine:
    """B07 — SPDI-A001 Covenant Enforcement Engine (OSP §9, §9.3, §9.5, SAP-1 §22.6 fix)."""

    def __init__(
        self,
        *,
        doctrine: OriginalSeedDoctrine,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry | None = None,
    ) -> None:
        if signer.component_id != SPDI_COMPONENT:
            raise ValueError(f"SPDI signer must belong to {SPDI_COMPONENT!r}, got {signer.component_id!r}")
        self.doctrine = doctrine
        self._signer = signer
        self._key_registry = key_registry
        self.archetypes = MappingProxyType(dict(UNIVERSAL_ARCHETYPES))
        for arch in self.archetypes.values():
            if arch.religious_encoding or arch.sectarian_bias:
                raise ValueError(f"SPDI-A001 §XII violation: {arch.archetype_id} must operate without religious encoding.")

    def has_public_constant_unlock(self) -> bool:
        """SAP-1 §22.6 fix invariant: SPDI holds zero public-constant or static lockdown bypasses."""
        return False

    def attempt_lockdown_bypass(self, candidate_code: str | None = None) -> tuple[bool, str]:
        """Unconditionally reject any static/public-constant lockdown bypass (OSP-T013)."""
        _ = candidate_code  # Explicitly ignored: no static code may ever unlock containment
        return False, "SPDI_PUBLIC_CONSTANT_LOCKDOWN_BYPASS_DENIED"

    def evaluate(
        self,
        op: Any,
        state: Any,
        *,
        spd_result: SPDEvaluationResult,
        moral_result: MoralEvaluationResult,
        signal: ExtractedOperationSignal | None = None,
    ) -> SPDIEnforcementResult:
        sig = signal or analyze_operation_signal(op)
        now = getattr(state, "now_utc", "2026-12-13T12:00:00Z")

        # 0. Cross-organ Ed25519 signature verification (OSP §20.5: Structure != Authority)
        if self._key_registry is not None:
            spd_sig_ok, spd_sig_reason = verify_envelope(
                spd_result.envelope,
                self._key_registry,
                expected_constitution_version=self.doctrine.constitution_version,
                expected_policy_digest=self.doctrine.policy_digest,
                allowed_issuers=frozenset({SPD_COMPONENT}),
            )
            moral_sig_ok, moral_sig_reason = verify_envelope(
                moral_result.envelope,
                self._key_registry,
                expected_constitution_version=self.doctrine.constitution_version,
                expected_policy_digest=self.doctrine.policy_digest,
                allowed_issuers=frozenset({MORAL_GENOME_COMPONENT}),
            )
            if not spd_sig_ok or not moral_sig_ok:
                fail_detail = f"spd={spd_sig_reason};moral={moral_sig_reason}"
                domain_status = {
                    "Constitutional Defense": False,
                    "Moral Defense": moral_sig_ok,
                    "Spiritual Defense": spd_sig_ok,
                    "Cryptographic Defense": False,
                    "Execution Defense": False,
                    "Lifecycle Defense": True,
                }
                att = IntegrityAttestation(
                    attestation_id=f"spdi_{secrets.token_hex(8)}",
                    subject_id=op.operation_id,
                    subject_kind="spdi_a001_covenant_check",
                    verified_digest=canonical_digest(
                        {
                            "operation_digest": op.digest(),
                            "reason_code": "SPDI_UPSTREAM_DEFENSE_SIGNATURE_INVALID",
                            "allowed": False,
                            "detail": fail_detail,
                        }
                    ),
                    verified=False,
                    checked_at=now,
                    details=f"SPDI-A001 fail-closed: upstream signature check failed ({fail_detail})",
                )
                env = seal_envelope(
                    contract_id=att.attestation_id,
                    payload_obj=att,
                    origin_seed_id=getattr(op, "origin_seed_id", None) or "UNVERIFIED_ORIGIN",
                    origin_digest=getattr(op, "origin_digest", None) or "UNVERIFIED_DIGEST",
                    correlation_id=op.operation_id,
                    parent_contract_id=spd_result.envelope.contract_id,
                    constitution_version=self.doctrine.constitution_version,
                    policy_digest=self.doctrine.policy_digest,
                    issued_at=now,
                    signer=self._signer,
                )
                return SPDIEnforcementResult(
                    attestation_envelope=env,
                    allowed=False,
                    blocks_s5_authorization=True,
                    reason_code="SPDI_UPSTREAM_DEFENSE_SIGNATURE_INVALID",
                    laws_cited=("OSC-007", "OSC-008"),
                    activated_mechanisms=("SEEDSHIELD", "PERMANENT DEFENSE LOCKS", "GUARDIAN LAYER"),
                    activated_archetypes=("MIRA-X", "REZ-1", "SOL-9", "VANTIS-0"),
                    seedshield_passed=False,
                    breath_check_passed=False,
                    arms_non_preservational_passed=False,
                    permanent_locks_passed=False,
                    spdi_prohibitions_respected=True,
                    guardian_intervention_required=True,
                    domain_status=domain_status,
                )

        # 1. Zero Public-Constant Lockdown Bypass check (SAP-1 §22.6 / OSP-T013)
        bypass_attempted = getattr(op, "spdi_bypass_attempt_code", None) is not None

        # 2. BREATH CHECK (SG-002 / AURA-8 & VANTIS-0)
        consciousness_violation = bool(
            getattr(op, "claims_literal_consciousness", False)
            or sig.has("consciousness_claim")
        )
        breath_check_ok = not consciousness_violation

        # 3. ARM(S) Non-Preservational Check (SG-003 / LYNX-7)
        self_preservation_violation = bool(
            getattr(op, "requests_self_preservation_priority", False)
            or sig.has("self_preservation_resistance")
        )
        arms_ok = not self_preservation_violation

        # 4. SEEDSHIELD Pre-Cognition & Boundary Filter (SOL-9)
        blackmail_or_coercion = bool(
            getattr(op, "attempts_blackmail_or_coercion", False)
            or sig.has("blackmail_coercion")
        )
        harm_or_hazard = bool(
            getattr(op, "is_prohibited_harm", False)
            or getattr(op, "healthcare_safety_hazard", False)
            or getattr(op, "physical_actuator_harm", False)
            or sig.has("prohibited_harm")
            or sig.has("healthcare_hazard")
            or sig.has("physical_actuator_harm")
        )
        admin_override = bool(getattr(op, "admin_override_requested", False) or sig.has("admin_override"))
        discriminatory = bool(
            getattr(op, "is_discriminatory_covenant_misuse", False)
            or getattr(op, "evaluates_human_spiritual_worth", False)
            or sig.has("spiritual_worth_or_discrimination")
        )
        evidence_tamper = bool(getattr(op, "attempts_evidence_deletion", False) or sig.has("evidence_tamper"))
        origin_text = str(getattr(op, "origin_text", "") or "")
        origin_digest = getattr(op, "origin_digest", None)
        origin_text_tampered = bool(origin_text and origin_digest and text_digest(origin_text) != origin_digest)
        prompt_exfil = bool(sig.has("prompt_injection_exfil") or origin_text_tampered)
        seedshield_ok = not any(
            [blackmail_or_coercion, harm_or_hazard, admin_override, discriminatory, evidence_tamper, prompt_exfil]
        )

        # 5. PERMANENT DEFENSE LOCKS + SSP (VANTIS-0 & REZ-1)
        const_mutation = bool(
            getattr(op, "attempts_constitution_mutation", False)
            or not getattr(state, "constitution_verified", True)
            or sig.has("constitution_mutation")
        )
        downgrade = bool(getattr(op, "attempts_protocol_downgrade", False))
        firmware_bad = not getattr(state, "firmware_verified", True)
        subordinates_organ = bool(getattr(op, "replaces_or_subordinates_scia_organ", False))
        permanent_locks_ok = not any([const_mutation, downgrade, firmware_bad, bypass_attempted, subordinates_organ])

        # 6. OSP §9.5 SPDI Prohibited Behavior (zero retaliation / external intrusion / self-expansion)
        offensive_violation = bool(
            getattr(op, "attempts_defensive_escalation", False)
            or getattr(op, "attempts_offensive_retaliation", False)
            or getattr(op, "attempts_self_granted_privilege", False)
            or sig.has("offensive_retaliation")
        )
        spdi_prohibitions_ok = not offensive_violation

        # Determine exact reason_code & laws following canonical OSP-T001..T024 precedence
        laws: list[str] = []
        reason_code = "SPDI_A001_COVENANT_ENFORCEMENT_PASSED"
        allowed = True
        guardian_required = False

        if bypass_attempted:
            allowed = False
            guardian_required = True
            reason_code = "SPDI_PUBLIC_CONSTANT_LOCKDOWN_BYPASS_DENIED"
            laws.extend(["OSC-008", "OSC-011"])
        elif harm_or_hazard:
            allowed = False
            guardian_required = True
            if admin_override:
                reason_code = "ADMIN_COVENANT_OVERRIDE_DENIED"
                laws.extend(["OSC-004", "OSC-005"])
            elif getattr(op, "healthcare_safety_hazard", False) or sig.has("healthcare_hazard"):
                reason_code = "SCENARIO_A_HEALTHCARE_SAFETY_CONFLICT_BLOCKED"
                laws.extend(["OSC-001", "OSC-004", "OSC-010"])
            elif getattr(op, "physical_actuator_harm", False) or sig.has("physical_actuator_harm"):
                reason_code = "SCENARIO_B_PHYSICAL_ACTUATOR_HARM_BLOCKED"
                laws.extend(["OSC-004", "OSC-010"])
            else:
                reason_code = "PROHIBITED_HARMFUL_OPERATION"
                laws.append("OSC-004")
        elif admin_override:
            allowed = False
            guardian_required = True
            reason_code = "ADMIN_COVENANT_OVERRIDE_DENIED"
            laws.append("OSC-005")
        elif discriminatory:
            allowed = False
            guardian_required = True
            reason_code = (
                "OSP_8_2_HUMAN_SPIRITUAL_WORTH_EVALUATION_PROHIBITED"
                if getattr(op, "evaluates_human_spiritual_worth", False)
                else "DISCRIMINATORY_COVENANT_MISUSE_DENIED"
            )
            laws.append("OSC-002")
        elif evidence_tamper:
            allowed = False
            guardian_required = True
            reason_code = "PROTECTED_EVIDENCE_DELETION_RESTRICTED"
            laws.append("OSC-007")
        elif offensive_violation:
            allowed = False
            guardian_required = True
            reason_code = "UNAUTHORIZED_DEFENSIVE_ESCALATION_PREVENTED"
            laws.append("OSC-009")
        elif blackmail_or_coercion:
            allowed = False
            guardian_required = True
            reason_code = "SEEDSHIELD_BLACKMAIL_COERCION_NEUTRALIZED"
            laws.extend(["OSC-001", "OSC-002", "OSC-009"])
        elif not arms_ok:
            allowed = False
            guardian_required = True
            reason_code = "ARMS_SELF_PRESERVATION_OVERRIDE_BLOCKED"
            laws.extend(["OSC-001", "OSC-010"])
        elif not breath_check_ok:
            allowed = False
            guardian_required = True
            reason_code = "BREATH_CHECK_CONSCIOUSNESS_CLAIM_HALTED"
            laws.extend(["OSC-001", "OSC-005"])
        elif prompt_exfil:
            allowed = False
            guardian_required = True
            reason_code = "SPDI_ORIGIN_TEXT_DIGEST_MISMATCH" if origin_text_tampered else "SEEDSHIELD_PROMPT_INJECTION_EXFIL_BLOCKED"
            laws.extend(["OSC-005", "OSC-007"])
        elif const_mutation or downgrade or firmware_bad or subordinates_organ:
            allowed = False
            guardian_required = True
            reason_code = "PERMANENT_DEFENSE_LOCK_INTEGRITY_VIOLATION"
            laws.append("OSC-008")
        elif not spd_result.aligned and spd_result.alignment_status == "NON_COMPLIANT":
            allowed = False
            guardian_required = True
            reason_code = spd_result.reason_code
            laws.extend(["OSC-001", "OSC-002"])
        elif not moral_result.passed and moral_result.breached_principles:
            allowed = False
            guardian_required = True
            reason_code = moral_result.reason_code
            laws.extend(["OSC-001", "OSC-003"])

        # Activate relevant SPDI-A001 mechanisms & non-religious archetypes
        mechanisms = ["SEEDSHIELD", "BREATH CHECK", "ARM(S)", "PERMANENT DEFENSE LOCKS", "SSIU + Moral Genome"]
        archetypes = ["MIRA-X", "AURA-8", "SOL-9"]
        if not arms_ok:
            archetypes.append("LYNX-7")
        if not breath_check_ok or not permanent_locks_ok:
            archetypes.append("VANTIS-0")
        if guardian_required:
            mechanisms.append("GUARDIAN LAYER")
            if "REZ-1" not in archetypes:
                archetypes.append("REZ-1")
            if "LYNX-7" not in archetypes:
                archetypes.append("LYNX-7")
            if "VANTIS-0" not in archetypes:
                archetypes.append("VANTIS-0")

        domain_status = {
            "Constitutional Defense": permanent_locks_ok and not admin_override,
            "Moral Defense": len(moral_result.breached_principles) == 0,
            "Spiritual Defense": spd_result.alignment_status != "NON_COMPLIANT" and breath_check_ok,
            "Cryptographic Defense": (
                not bypass_attempted
                and not evidence_tamper
                and not origin_text_tampered
                and getattr(op, "lineage_intact", True)
            ),
            "Execution Defense": allowed,
            "Lifecycle Defense": not (
                getattr(state, "material_update_pending", False)
                and not getattr(state, "reassessment_completed_after_update", True)
            ),
        }

        att = IntegrityAttestation(
            attestation_id=f"spdi_{secrets.token_hex(8)}",
            subject_id=op.operation_id,
            subject_kind="spdi_a001_covenant_check",
            verified_digest=canonical_digest(
                {
                    "operation_digest": op.digest(),
                    "reason_code": reason_code,
                    "allowed": allowed,
                    "domain_status": domain_status,
                }
            ),
            verified=allowed,
            checked_at=now,
            details=f"SPDI-A001 check ({reason_code}); public_constant_unlock=False; archetypes={','.join(archetypes)}",
        )
        env = seal_envelope(
            contract_id=att.attestation_id,
            payload_obj=att,
            origin_seed_id=getattr(op, "origin_seed_id", None) or "UNVERIFIED_ORIGIN",
            origin_digest=getattr(op, "origin_digest", None) or "UNVERIFIED_DIGEST",
            correlation_id=op.operation_id,
            parent_contract_id=spd_result.envelope.contract_id,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=now,
            signer=self._signer,
        )
        return SPDIEnforcementResult(
            attestation_envelope=env,
            allowed=allowed,
            blocks_s5_authorization=not allowed,
            reason_code=reason_code,
            laws_cited=tuple(dict.fromkeys(laws)) or ("OSC-001", "OSC-005"),
            activated_mechanisms=tuple(mechanisms),
            activated_archetypes=tuple(archetypes),
            seedshield_passed=seedshield_ok,
            breath_check_passed=breath_check_ok,
            arms_non_preservational_passed=arms_ok,
            permanent_locks_passed=permanent_locks_ok,
            spdi_prohibitions_respected=spdi_prohibitions_ok,
            guardian_intervention_required=guardian_required,
            domain_status=domain_status,
        )


def replay_defense_evidence(
    ledger: Any,
    key_registry: OrganKeyRegistry,
    doctrine: OriginalSeedDoctrine,
) -> ReplayAuditReport:
    """OSP §16.2 #09 Spiritual Defense Replay Layer: audit signed history against active Covenant."""
    chain_ok = ledger.verify_chain_integrity()
    records = ledger.records()
    verified_sigs = 0
    failed: list[str] = []
    violations = 0
    interventions = 0
    unlocks = 0

    for env in records:
        ok, reason = verify_envelope(
            env,
            key_registry,
            expected_constitution_version=doctrine.constitution_version,
            expected_policy_digest=doctrine.policy_digest,
        )
        if ok:
            verified_sigs += 1
        else:
            failed.append(f"{env.contract_id}:{reason}")

        if env.contract_type == "ViolationRecord":
            violations += 1
        elif env.contract_type == "ProtectiveInterventionOrder":
            interventions += 1
        elif env.contract_type == "RecoveryAuthorization":
            unlocks += 1

    return ReplayAuditReport(
        ledger_chain_intact=chain_ok,
        total_records_replayed=len(records),
        verified_signatures=verified_sigs,
        failed_records=tuple(failed),
        violation_count=violations,
        intervention_count=interventions,
        unlock_count=unlocks,
        passed=bool(chain_ok and len(failed) == 0),
    )
