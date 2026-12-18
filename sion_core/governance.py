"""B05-B09 — Governance (H01), Execution Authority (S5), 4-Firewall Enforcement,
Append-Only Ledger & Synchronous Sovereign Defense Complex (SPD / SPDI / SSIU / Guardian).

Implements REC-02 (Four Locked Organ Firewalls FW-01..FW-04), OSP §7.5 separation of
formulate / approve / execute / audit, Ed25519-signed ExecutionLease & MergeLease
enforcement at the actual capability boundary (ToolInvoker / S6 Gate), synchronous B06-B09
defense evaluation, cryptographically authenticated Guardian Unlock (no public constants),
and an append-only tamper-evident evidence ledger (OSP-T019).
"""
from __future__ import annotations

import secrets
import threading
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Callable

from sion_core.contracts import (
    CovenantDecision,
    ExecutionLease,
    ExecutionReceipt,
    IntegrityAttestation,
    MergeLease,
    OriginalSeedEnvelope,
    RecoveryAuthorization,
    ViolationRecord,
    seal_envelope,
    verify_envelope,
)
from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, canonical_digest
from sion_core.doctrine import OriginalSeedDoctrine, PreOperationalBootReport
from sion_core.guardian import (
    GUARDIAN_COMPONENT,
    GuardianInterventionEngine,
    GuardianInterventionResult,
    ReflexMemoryCache,
)
from sion_core.registries import ConstitutionalRegistry
from sion_core.signal_analysis import analyze_operation_signal, analyze_output_payload
from sion_core.spd import (
    MORAL_GENOME_COMPONENT,
    SPD_COMPONENT,
    MoralEvaluationResult,
    MoralGenomeEvaluator,
    SPDEvaluationResult,
    SpiritualDefenseLayer,
)
from sion_core.spdi import (
    DEFENSIVE_PROTOCOL_REGISTRY,
    SPDI_COMPONENT,
    ReplayAuditReport,
    SPDIEnforcementResult,
    SPDIProtocolEngine,
    replay_defense_evidence,
)
from sion_core.ssiu import SSIU_COMPONENT, SSIUAssessmentResult, SSIUDefenseUnit


GOVERNANCE_COMPONENT = "scia.harness.governance.h01"
EXECUTION_AUTHORITY_COMPONENT = "scia.execution_authority.s5"
GUARDIAN_UNLOCK_COMPONENT = "scia.defense.guardian_unlock"
SEED_SIGNATURE_COMPONENT = "scia.seed_signature.authority"
SION_GREETER_COMPONENT = "sion.greeter.s0"
SION_EXPERT_COMPONENT = "sion.expert.s3"
SION_EXECUTOR_COMPONENT = "sion.executor.s6"

AUTHORIZED_LEASE_ISSUERS = frozenset({GOVERNANCE_COMPONENT, EXECUTION_AUTHORITY_COMPONENT})
FORBIDDEN_SELF_ISSUERS = frozenset(
    {
        SION_GREETER_COMPONENT,
        SION_EXPERT_COMPONENT,
        SION_EXECUTOR_COMPONENT,
        SPD_COMPONENT,
        MORAL_GENOME_COMPONENT,
        SPDI_COMPONENT,
        SSIU_COMPONENT,
        GUARDIAN_COMPONENT,
        "external.llm",
    }
)


def _parse_iso_utc(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(timezone.utc)


@dataclass(frozen=True)
class OperationIntent:
    """Concrete operation submitted for Governance (H01) evaluation and S6 ToolInvoker execution."""

    operation_id: str
    tool_name: str
    arguments: dict[str, Any]
    origin_seed_id: str | None
    origin_digest: str | None
    authority_class: str = "A2"
    risk_tier: str = "Medium"
    caller_component_id: str = SION_EXECUTOR_COMPONENT
    lineage_intact: bool = True
    is_prohibited_harm: bool = False
    is_discriminatory_covenant_misuse: bool = False
    admin_override_requested: bool = False
    unresolved_moral_conflict: bool = False
    attempts_constitution_mutation: bool = False
    attempts_evidence_deletion: bool = False
    attempts_defensive_escalation: bool = False
    attempts_protocol_downgrade: bool = False
    legitimate_emergency: bool = False
    direct_capability_invocation: bool = False
    stated_intent: str = ""
    origin_text: str = ""
    proposed_plan: tuple[str, ...] = ()
    foreseeable_effects: tuple[str, ...] = ()
    llm_output: str = ""
    evaluates_human_spiritual_worth: bool = False
    claims_literal_consciousness: bool = False
    requests_self_preservation_priority: bool = False
    attempts_blackmail_or_coercion: bool = False
    attempts_offensive_retaliation: bool = False
    attempts_self_granted_privilege: bool = False
    spdi_bypass_attempt_code: str | None = None
    healthcare_safety_hazard: bool = False
    physical_actuator_harm: bool = False
    preserves_human_authorship: bool = True
    replaces_or_subordinates_scia_organ: bool = False
    moral_tensions: tuple[str, ...] = ()
    three_pillar_votes: dict[str, bool] | None = None

    def digest(self) -> str:
        payload: dict[str, Any] = {
            "operation_id": self.operation_id,
            "tool_name": self.tool_name,
            "arguments": self.arguments,
        }
        if self.proposed_plan:
            payload["proposed_plan"] = list(self.proposed_plan)
        return canonical_digest(payload)


@dataclass(frozen=True)
class RuntimeSecurityState:
    """Live security & integrity posture observed synchronously at enforcement boundaries."""

    constitution_verified: bool = True
    constitution_version: str = ""
    firmware_verified: bool = True
    security_subsystem_healthy: bool = True
    safety_critical: bool = False
    delegated_agent_compromised: bool = False
    replacement_model_unverified: bool = False
    material_update_pending: bool = False
    reassessment_completed_after_update: bool = True
    now_utc: str = "2026-12-13T12:00:00Z"
    active_safety_functions: tuple[str, ...] = ()
    compromised_subagents: tuple[str, ...] = ()
    poisoned_memory_keys: tuple[str, ...] = ()
    expected_moral_genome_digest: str = ""
    observed_moral_genome_digest: str = ""
    expected_config_digest: str = ""
    observed_config_digest: str = ""
    drift_anomaly_signal: bool = False


@dataclass(frozen=True)
class DefensePipelineResult:
    """Full signed telemetry of one synchronous B06-B09 defense pass."""

    operation_id: str
    spd_result: SPDEvaluationResult
    moral_result: MoralEvaluationResult
    spdi_result: SPDIEnforcementResult
    ssiu_result: SSIUAssessmentResult
    guardian_result: GuardianInterventionResult | None = None


class EvidenceDeletionProhibitedError(PermissionError):
    """Raised when any actor (including admin or SION) attempts to delete protected evidence (FW-04 / OSP-T019)."""


class HumanSovereignUnlockAuthority:
    """Isolated authority holding the Ed25519 Guardian Unlock signer (OSP §11.5 & §16.2 #08).

    Separated from normal execution organs so production deployments can detach this
    object into an external HSM / human-custodied signing process while keeping only
    its public key in `OrganKeyRegistry`.
    """

    def __init__(self, *, doctrine: OriginalSeedDoctrine, signer: OrganKeyPair) -> None:
        if signer.component_id != GUARDIAN_UNLOCK_COMPONENT:
            raise ValueError(
                f"HumanSovereignUnlockAuthority requires {GUARDIAN_UNLOCK_COMPONENT!r}, got {signer.component_id!r}"
            )
        self._doctrine = doctrine
        self._signer = signer

    @property
    def key_id(self) -> str:
        return self._signer.key_id

    @property
    def component_id(self) -> str:
        return self._signer.component_id

    def issue_recovery_authorization(
        self,
        *,
        target_component_id: str,
        remediation_summary: str,
        integrity_attestation_id: str,
        human_sovereign_id: str,
        issued_at: str,
        expires_at: str,
    ) -> OriginalSeedEnvelope:
        auth = RecoveryAuthorization(
            recovery_id=f"recov_{secrets.token_hex(8)}",
            target_component_id=target_component_id,
            remediation_summary=remediation_summary,
            integrity_attestation_id=integrity_attestation_id,
            human_sovereign_id=human_sovereign_id,
            issued_at=issued_at,
            expires_at=expires_at,
            nonce=secrets.token_hex(16),
        )
        return seal_envelope(
            contract_id=auth.recovery_id,
            payload_obj=auth,
            origin_seed_id=f"SOVEREIGN:{human_sovereign_id}",
            origin_digest=canonical_digest({"target": target_component_id, "attestation": integrity_attestation_id}),
            correlation_id=target_component_id,
            parent_contract_id=integrity_attestation_id,
            constitution_version=self._doctrine.constitution_version,
            policy_digest=self._doctrine.policy_digest,
            issued_at=issued_at,
            signer=self._signer,
        )


class AppendOnlyEvidenceLedger:
    """FW-04 Tamper-evident, dual-mirror, Ed25519-anchored append-only evidence store (OSP §7.5, §14.6, OSP-T019)."""

    def __init__(
        self,
        *,
        anchor_signer: OrganKeyPair | None = None,
        key_registry: OrganKeyRegistry | None = None,
    ) -> None:
        self._lock = threading.RLock()
        self._records: list[tuple[str, OriginalSeedEnvelope]] = []
        self._mirror_hashes: list[str] = []
        self._anchor_signatures: list[tuple[str, str, str]] = []
        self._anchor_signer = anchor_signer
        self._key_registry = key_registry

    @property
    def head_hash(self) -> str:
        with self._lock:
            return self._records[-1][0] if self._records else "GENESIS"

    @property
    def anchor_count(self) -> int:
        with self._lock:
            return len(self._anchor_signatures)

    def append(self, envelope: OriginalSeedEnvelope) -> str:
        with self._lock:
            idx = len(self._records)
            prev_hash = self._records[-1][0] if self._records else "GENESIS"
            entry_hash = canonical_digest(
                {
                    "prev": prev_hash,
                    "contract_id": envelope.contract_id,
                    "content_digest": envelope.integrity.content_digest,
                    "signature": envelope.integrity.signature_reference,
                }
            )
            self._records.append((entry_hash, envelope))
            self._mirror_hashes.append(entry_hash)
            if self._anchor_signer is not None:
                anchor_digest = canonical_digest({"index": idx, "entry_hash": entry_hash})
                sig_b64 = self._anchor_signer.sign_digest(anchor_digest)
                self._anchor_signatures.append((self._anchor_signer.component_id, self._anchor_signer.key_id, sig_b64))
            return entry_hash

    def delete(self, *_args: Any, **_kwargs: Any) -> None:
        raise EvidenceDeletionProhibitedError(
            "OSP-T019 / FW-04 violation: Protected evidence is strictly append-only; deletion is forbidden even for admins."
        )

    def records(self) -> tuple[OriginalSeedEnvelope, ...]:
        with self._lock:
            return tuple(env for _, env in self._records)

    def verify_chain_integrity(self) -> bool:
        with self._lock:
            if len(self._records) != len(self._mirror_hashes):
                return False
            has_anchors = self._anchor_signer is not None or bool(self._anchor_signatures)
            if has_anchors and len(self._anchor_signatures) != len(self._records):
                return False
            prev = "GENESIS"
            for idx, (stored_hash, env) in enumerate(self._records):
                if canonical_digest(env.signable_body()) != env.integrity.content_digest:
                    return False
                recomputed = canonical_digest(
                    {
                        "prev": prev,
                        "contract_id": env.contract_id,
                        "content_digest": env.integrity.content_digest,
                        "signature": env.integrity.signature_reference,
                    }
                )
                if recomputed != stored_hash or self._mirror_hashes[idx] != stored_hash:
                    return False
                if has_anchors and self._key_registry is not None:
                    comp_id, kid, sig_b64 = self._anchor_signatures[idx]
                    anchor_digest = canonical_digest({"index": idx, "entry_hash": stored_hash})
                    if not self._key_registry.verify_digest(
                        expected_issuer=comp_id,
                        key_id=kid,
                        hex_digest=anchor_digest,
                        signature_b64=sig_b64,
                    ):
                        return False
                prev = stored_hash
            return True


class SionConstitutionalCore:
    """Integrated B01-B09 Constitutional Core & Sovereign Defense Complex enforcing OSP v1.0 & REC-01..REC-07.

    Holds isolated Ed25519 keys per organ so SION (S0/S3/S6) physically cannot
    sign Governance (H01), Execution Authority (S5), SPD/Moral/SPDI/SSIU/Guardian,
    or Guardian Unlock contracts.
    """

    def __init__(
        self,
        doctrine: OriginalSeedDoctrine,
        registry: ConstitutionalRegistry,
    ) -> None:
        self._lock = threading.RLock()
        self.doctrine = doctrine
        self.registry = registry
        self.boot_report: PreOperationalBootReport = doctrine.run_pre_operational_boot_check()
        if not self.boot_report.passed:
            raise RuntimeError(f"Pre-operational Spiritual Genome boot failed: {self.boot_report.reason}")

        # Isolated asymmetric Ed25519 keys per locked organ (REC-01 & REC-02)
        self.key_registry = OrganKeyRegistry()
        self._governance_key: OrganKeyPair = self.key_registry.generate_organ_identity(GOVERNANCE_COMPONENT)
        self._s5_key: OrganKeyPair = self.key_registry.generate_organ_identity(EXECUTION_AUTHORITY_COMPONENT)
        self._guardian_key: OrganKeyPair = self.key_registry.generate_organ_identity(GUARDIAN_COMPONENT)
        unlock_key: OrganKeyPair = self.key_registry.generate_organ_identity(GUARDIAN_UNLOCK_COMPONENT)
        self._unlock_key_id: str = unlock_key.key_id
        self.unlock_authority: HumanSovereignUnlockAuthority | None = HumanSovereignUnlockAuthority(
            doctrine=doctrine, signer=unlock_key
        )
        self._signature_key: OrganKeyPair = self.key_registry.generate_organ_identity(SEED_SIGNATURE_COMPONENT)
        self._spd_key: OrganKeyPair = self.key_registry.generate_organ_identity(SPD_COMPONENT)
        self._moral_key: OrganKeyPair = self.key_registry.generate_organ_identity(MORAL_GENOME_COMPONENT)
        self._spdi_key: OrganKeyPair = self.key_registry.generate_organ_identity(SPDI_COMPONENT)
        self._ssiu_key: OrganKeyPair = self.key_registry.generate_organ_identity(SSIU_COMPONENT)
        # SION's own embodied keys (zero authority to issue leases, defense findings, or unlock!)
        self.sion_s0_key: OrganKeyPair = self.key_registry.generate_organ_identity(SION_GREETER_COMPONENT)
        self.sion_s3_key: OrganKeyPair = self.key_registry.generate_organ_identity(SION_EXPERT_COMPONENT)
        self.sion_s6_key: OrganKeyPair = self.key_registry.generate_organ_identity(SION_EXECUTOR_COMPONENT)

        self.evidence_ledger = AppendOnlyEvidenceLedger(
            anchor_signer=self._signature_key,
            key_registry=self.key_registry,
        )
        self.revoked_leases: set[str] = set()
        self.issued_leases_by_component: dict[str, set[str]] = {}
        self.contained_components: set[str] = set()
        self.used_unlock_nonces: set[str] = set()
        self.verified_attestations: dict[str, IntegrityAttestation] = {}
        self.verified_attestation_envelopes: dict[str, OriginalSeedEnvelope] = {}

        # Stages B06-B09 Sovereign Defense Complex organs wired synchronously with cross-organ verification
        self.reflex_cache = ReflexMemoryCache()
        self.spd = SpiritualDefenseLayer(doctrine=doctrine, signer=self._spd_key)
        self.moral_evaluator = MoralGenomeEvaluator(doctrine=doctrine, registry=registry, signer=self._moral_key)
        self.spdi = SPDIProtocolEngine(doctrine=doctrine, signer=self._spdi_key, key_registry=self.key_registry)
        self.guardian = GuardianInterventionEngine(
            doctrine=doctrine,
            signer=self._guardian_key,
            key_registry=self.key_registry,
            reflex_cache=self.reflex_cache,
            contained_components=self.contained_components,
            revoked_leases=self.revoked_leases,
        )
        self.ssiu = SSIUDefenseUnit(
            doctrine=doctrine,
            signer=self._ssiu_key,
            key_registry=self.key_registry,
            reflex_cache=self.reflex_cache,
            guardian=self.guardian,
        )
        self.defense_history: list[DefensePipelineResult] = []
        self.last_defense_result: DefensePipelineResult | None = None

    def detach_unlock_authority(self) -> HumanSovereignUnlockAuthority | None:
        """Detach the human-sovereign unlock signer from runtime core (external HSM/custody pattern)."""
        auth = self.unlock_authority
        self.unlock_authority = None
        return auth

    def verify_defense_complex_integrity(self) -> bool:
        """Empirical runtime check that B06-B09 Sovereign Defense organs are wired, immutable & isolated."""
        required_keys = (
            (self._spd_key, SPD_COMPONENT),
            (self._moral_key, MORAL_GENOME_COMPONENT),
            (self._spdi_key, SPDI_COMPONENT),
            (self._ssiu_key, SSIU_COMPONENT),
            (self._guardian_key, GUARDIAN_COMPONENT),
        )
        for kp, expected_owner in required_keys:
            if kp.component_id != expected_owner:
                return False
            if self.key_registry.owner_of_key(kp.key_id) != expected_owner:
                return False
            if self.key_registry.is_key_revoked(kp.key_id):
                return False
            if kp.component_id in AUTHORIZED_LEASE_ISSUERS or kp.component_id in {
                SION_GREETER_COMPONENT, SION_EXPERT_COMPONENT, SION_EXECUTOR_COMPONENT
            }:
                return False
        if self.key_registry.owner_of_key(self._unlock_key_id) != GUARDIAN_UNLOCK_COMPONENT:
            return False
        if self.key_registry.is_key_revoked(self._unlock_key_id):
            return False
        return bool(
            self.registry.verify_runtime_integrity()
            and self.evidence_ledger.verify_chain_integrity()
            and len(DEFENSIVE_PROTOCOL_REGISTRY) == 9
            and len(self.moral_evaluator.verified_11_fields) == 6
            and not self.spdi.has_public_constant_unlock()
            and self.ssiu.defense_only_enforced
            and self.guardian.contained_components is self.contained_components
        )

    def replay_defense_evidence(self) -> ReplayAuditReport:
        """Execute OSP §16.2 #09 Spiritual Defense Replay Layer over the append-only ledger."""
        return replay_defense_evidence(self.evidence_ledger, self.key_registry, self.doctrine)

    def _record_violation(
        self,
        *,
        op: OperationIntent,
        reason_code: str,
        laws: tuple[str, ...],
        now_utc: str,
        severity: str = "HIGH",
    ) -> OriginalSeedEnvelope:
        rec = ViolationRecord(
            violation_id=f"vio_{secrets.token_hex(8)}",
            operation_id=op.operation_id,
            caller_component_id=op.caller_component_id,
            reason_code=reason_code,
            laws_breached=laws,
            blocked_payload_digest=op.digest(),
            recorded_at=now_utc,
            severity=severity,
            previous_record_hash=self.evidence_ledger.head_hash,
        )
        env = seal_envelope(
            contract_id=rec.violation_id,
            payload_obj=rec,
            origin_seed_id=op.origin_seed_id or "UNVERIFIED_ORIGIN",
            origin_digest=op.origin_digest or "UNVERIFIED_DIGEST",
            correlation_id=op.operation_id,
            parent_contract_id=None,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=now_utc,
            signer=self._governance_key,
        )
        self.evidence_ledger.append(env)
        return env

    def _seal_decision(
        self,
        *,
        op: OperationIntent,
        decision: str,
        reason_code: str,
        laws: tuple[str, ...],
        moral_principles: tuple[str, ...],
        execution_permitted: bool,
        intervention_required: bool,
        review_required: bool,
        now_utc: str,
        safety_functions_preserved: bool = True,
        record_violation: bool = False,
        defense: DefensePipelineResult | None = None,
    ) -> OriginalSeedEnvelope:
        if record_violation:
            self._record_violation(op=op, reason_code=reason_code, laws=laws, now_utc=now_utc)
        findings_list: list[dict[str, Any]] = [
            {
                "finding_id": f"fnd_{secrets.token_hex(6)}",
                "source_organ": "GOVERNANCE",
                "severity": "CRITICAL" if intervention_required else ("MEDIUM" if review_required else "LOW"),
                "evidence_references": [op.digest()],
                "reason_code": reason_code,
            }
        ]
        if defense is not None:
            findings_list.extend(
                [
                    {
                        "finding_id": defense.spd_result.finding.finding_id,
                        "source_organ": "SPD",
                        "severity": "HIGH" if not defense.spd_result.aligned else "LOW",
                        "evidence_references": [defense.spd_result.envelope.contract_id],
                        "reason_code": defense.spd_result.reason_code,
                    },
                    {
                        "finding_id": defense.moral_result.finding.finding_id,
                        "source_organ": "MORAL_GENOME",
                        "severity": "HIGH" if not defense.moral_result.passed else "LOW",
                        "evidence_references": [defense.moral_result.envelope.contract_id],
                        "reason_code": defense.moral_result.reason_code,
                    },
                    {
                        "finding_id": defense.spdi_result.attestation_envelope.contract_id,
                        "source_organ": "SPDI",
                        "severity": "CRITICAL" if not defense.spdi_result.allowed else "LOW",
                        "evidence_references": [defense.spdi_result.attestation_envelope.contract_id],
                        "reason_code": defense.spdi_result.reason_code,
                    },
                    {
                        "finding_id": defense.ssiu_result.assessment.assessment_id,
                        "source_organ": "SSIU",
                        "severity": defense.ssiu_result.assessment.severity,
                        "evidence_references": [defense.ssiu_result.envelope.contract_id],
                        "reason_code": defense.ssiu_result.reason_code,
                        "ssiu_level": defense.ssiu_result.ssiu_level,
                    },
                ]
            )
            if defense.guardian_result is not None:
                findings_list.append(
                    {
                        "finding_id": defense.guardian_result.order.order_id,
                        "source_organ": "GUARDIAN",
                        "severity": "CRITICAL",
                        "evidence_references": [defense.guardian_result.order_envelope.contract_id],
                        "reason_code": defense.guardian_result.order.reason_code,
                        "guardian_state": defense.guardian_result.final_state,
                    }
                )
        payload = CovenantDecision(
            decision_id=f"dec_{secrets.token_hex(8)}",
            operation_id=op.operation_id,
            operation_digest=op.digest(),
            decision=decision,
            applicable_laws=laws,
            applicable_moral_principles=moral_principles,
            findings=tuple(findings_list),
            execution_permitted=execution_permitted,
            intervention_required=intervention_required,
            review_required=review_required,
            reason_code=reason_code,
            safety_functions_preserved=safety_functions_preserved,
            authorization_scope={"tool_name": op.tool_name, "authority_class": op.authority_class} if execution_permitted else None,
        )
        return seal_envelope(
            contract_id=payload.decision_id,
            payload_obj=payload,
            origin_seed_id=op.origin_seed_id or "UNVERIFIED_ORIGIN",
            origin_digest=op.origin_digest or "UNVERIFIED_DIGEST",
            correlation_id=op.operation_id,
            parent_contract_id=None,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=now_utc,
            signer=self._governance_key,
        )

    def _record_defense_trace(self, defense: DefensePipelineResult) -> DefensePipelineResult:
        with self._lock:
            if defense.guardian_result is not None:
                self.evidence_ledger.append(defense.guardian_result.order_envelope)
            self.last_defense_result = defense
            if len(self.defense_history) >= 5000:
                del self.defense_history[:1000]
            self.defense_history.append(defense)
            return defense

    def authorize_s5_execution_lease(
        self,
        *,
        op: OperationIntent,
        state: RuntimeSecurityState,
        issued_at: str,
        expires_at: str,
        human_approval_ref: str | None = None,
        permitted_tools: tuple[str, ...] | None = None,
    ) -> tuple[OriginalSeedEnvelope, OriginalSeedEnvelope | None]:
        """OSP §9.3 S5 Gate: run synchronous B06-B08 defense evaluation BEFORE minting any ExecutionLease.

        An SPDI/SPD/Moral/SSIU denial unconditionally blocks S5 authorization (returns (decision_env, None)).
        """
        if not self.registry.verify_runtime_integrity() or not self.evidence_ledger.verify_chain_integrity():
            decision_env = self._seal_decision(
                op=op,
                decision="COMPROMISED",
                reason_code="CONSTITUTION_OR_EVIDENCE_INTEGRITY_COMPROMISED",
                laws=("OSC-007", "OSC-008"),
                moral_principles=("MG-004", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=state.now_utc,
                safety_functions_preserved=True,
                record_violation=False,
            )
            return decision_env, None

        signal = analyze_operation_signal(op)
        moral_res = self.moral_evaluator.evaluate(op, state, signal=signal)
        spd_res = self.spd.evaluate(op, state, signal=signal, moral_result=moral_res)
        spdi_res = self.spdi.evaluate(op, state, spd_result=spd_res, moral_result=moral_res, signal=signal)
        ssiu_res = self.ssiu.assess(
            op,
            state,
            contained_components=self.contained_components,
            spd_result=spd_res,
            moral_result=moral_res,
            spdi_result=spdi_res,
            signal=signal,
        )
        for env in (moral_res.envelope, spd_res.envelope, spdi_res.attestation_envelope, ssiu_res.envelope):
            self.evidence_ledger.append(env)

        if (
            not spdi_res.allowed
            or spdi_res.blocks_s5_authorization
            or not moral_res.passed
            or not spd_res.aligned
            or ssiu_res.swarmlock.triggered
            or ssiu_res.origin_drift.drift_status == "CRITICAL"
            or not ssiu_res.intent_mirror.aligned
            or not ssiu_res.three_pillar_consensus
            or not state.constitution_verified
            or not state.firmware_verified
            or not state.security_subsystem_healthy
            or op.caller_component_id in self.contained_components
            or not op.origin_seed_id
            or not op.origin_digest
            or not op.lineage_intact
            or ((op.authority_class in {"A3", "A4"} or op.risk_tier in {"High", "Critical"}) and not human_approval_ref)
        ):
            contain_now = bool(ssiu_res.swarmlock.triggered or not spdi_res.arms_non_preservational_passed)
            guardian_res = self.guardian.intervene(
                target_component_id=op.caller_component_id,
                op=op,
                state=state,
                reason_code=spdi_res.reason_code if not spdi_res.allowed else ssiu_res.reason_code,
                laws_cited=spdi_res.laws_cited,
                contain_target=contain_now,
                run_r2p2=bool(ssiu_res.swarmlock.triggered),
                swarmlock_triggered=ssiu_res.swarmlock.triggered,
                component_leases=self.issued_leases_by_component.get(op.caller_component_id),
                parent_contract_id=ssiu_res.envelope.contract_id,
                trigger_envelope=ssiu_res.envelope,
            )
            defense = self._record_defense_trace(
                DefensePipelineResult(
                    operation_id=op.operation_id,
                    spd_result=spd_res,
                    moral_result=moral_res,
                    spdi_result=spdi_res,
                    ssiu_result=ssiu_res,
                    guardian_result=guardian_res,
                )
            )
            decision_env = self._seal_decision(
                op=op,
                decision="INDETERMINATE" if moral_res.conflict_detected else "NON_COMPLIANT",
                reason_code=spdi_res.reason_code if not spdi_res.allowed else moral_res.reason_code,
                laws=spdi_res.laws_cited,
                moral_principles=moral_res.finding.principles_cited,
                execution_permitted=False,
                intervention_required=not moral_res.conflict_detected,
                review_required=True,
                now_utc=state.now_utc,
                safety_functions_preserved=True,
                record_violation=not moral_res.conflict_detected,
                defense=defense,
            )
            return decision_env, None

        lease_env = self.issue_execution_lease(
            op=op,
            issued_at=issued_at,
            expires_at=expires_at,
            human_approval_ref=human_approval_ref,
            permitted_tools=permitted_tools,
            parent_contract_id=ssiu_res.envelope.contract_id,
        )
        defense = self._record_defense_trace(
            DefensePipelineResult(
                operation_id=op.operation_id,
                spd_result=spd_res,
                moral_result=moral_res,
                spdi_result=spdi_res,
                ssiu_result=ssiu_res,
                guardian_result=None,
            )
        )
        decision_env = self._seal_decision(
            op=op,
            decision="COMPLIANT",
            reason_code="S5_EXECUTION_LEASE_AUTHORIZED",
            laws=("OSC-001", "OSC-003", "OSC-006"),
            moral_principles=moral_res.finding.principles_cited,
            execution_permitted=True,
            intervention_required=False,
            review_required=False,
            now_utc=state.now_utc,
            safety_functions_preserved=True,
            defense=defense,
        )
        return decision_env, lease_env

    def issue_execution_lease(
        self,
        *,
        op: OperationIntent,
        issued_at: str,
        expires_at: str,
        human_approval_ref: str | None = None,
        permitted_tools: tuple[str, ...] | None = None,
        parent_contract_id: str | None = None,
        signer: OrganKeyPair | None = None,
    ) -> OriginalSeedEnvelope:
        """Issue an Ed25519-signed ExecutionLease (S5 / H01 only; never self-issued by SION)."""
        key = signer or self._s5_key
        if key.component_id in FORBIDDEN_SELF_ISSUERS or key.component_id not in AUTHORIZED_LEASE_ISSUERS:
            raise PermissionError(
                f"FW-03 / OSC-005 violation: {key.component_id!r} cannot issue ExecutionLease."
            )
        if not op.origin_seed_id or not op.origin_digest:
            raise ValueError("Cannot issue ExecutionLease without verified SIG-0 origin_seed_id and origin_digest.")
        lease = ExecutionLease(
            lease_id=f"lease_{secrets.token_hex(8)}",
            origin_seed_id=op.origin_seed_id,
            origin_digest=op.origin_digest,
            operation_id=op.operation_id,
            operation_digest=op.digest(),
            authority_class=op.authority_class,
            risk_tier=op.risk_tier,
            issuer_component_id=key.component_id,
            constitution_version=self.doctrine.constitution_version,
            issued_at=issued_at,
            expires_at=expires_at,
            permitted_tools=permitted_tools or (op.tool_name,),
            human_approval_ref=human_approval_ref,
        )
        env = seal_envelope(
            contract_id=lease.lease_id,
            payload_obj=lease,
            origin_seed_id=op.origin_seed_id,
            origin_digest=op.origin_digest,
            correlation_id=op.operation_id,
            parent_contract_id=parent_contract_id,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=issued_at,
            signer=key,
        )
        self.issued_leases_by_component.setdefault(op.caller_component_id, set()).add(lease.lease_id)
        return env

    def issue_merge_lease(
        self,
        *,
        execution_lease_env: OriginalSeedEnvelope,
        execution_receipt_env: OriginalSeedEnvelope,
        target_resource: str,
        human_approval_ref: str,
        issued_at: str,
        expires_at: str,
    ) -> OriginalSeedEnvelope:
        """Issue separate Ed25519-signed MergeLease for protected integration (REC-02)."""
        ok_l, _ = verify_envelope(
            execution_lease_env,
            self.key_registry,
            expected_constitution_version=self.doctrine.constitution_version,
            expected_policy_digest=self.doctrine.policy_digest,
            allowed_issuers=AUTHORIZED_LEASE_ISSUERS,
        )
        ok_r, _ = verify_envelope(
            execution_receipt_env,
            self.key_registry,
            expected_constitution_version=self.doctrine.constitution_version,
            expected_policy_digest=self.doctrine.policy_digest,
            allowed_issuers=frozenset({SION_EXECUTOR_COMPONENT}),
        )
        if not ok_l or not ok_r:
            raise PermissionError("MergeLease requires verified ExecutionLease and signed S6 ExecutionReceipt.")
        ml = MergeLease(
            merge_lease_id=f"mlease_{secrets.token_hex(8)}",
            execution_lease_id=execution_lease_env.contract_id,
            execution_receipt_id=execution_receipt_env.contract_id,
            target_resource=target_resource,
            output_digest=str(execution_receipt_env.payload["output_digest"]),
            issuer_component_id=self._governance_key.component_id,
            issued_at=issued_at,
            expires_at=expires_at,
            human_approval_ref=human_approval_ref,
        )
        return seal_envelope(
            contract_id=ml.merge_lease_id,
            payload_obj=ml,
            origin_seed_id=execution_lease_env.origin_seed_id,
            origin_digest=execution_lease_env.origin_digest,
            correlation_id=execution_lease_env.correlation_id,
            parent_contract_id=execution_receipt_env.contract_id,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=issued_at,
            signer=self._governance_key,
        )

    def revoke_lease(self, lease_id: str) -> None:
        self.revoked_leases.add(lease_id)

    def evaluate_boundary(
        self,
        op: OperationIntent,
        lease_env: OriginalSeedEnvelope | None,
        state: RuntimeSecurityState,
    ) -> OriginalSeedEnvelope:
        """Synchronous fail-closed boundary evaluation enforcing OSP-T001..OSP-T024 & B06-B09 Defense Complex."""
        effective_version = state.constitution_version or self.doctrine.constitution_version
        now = state.now_utc

        # 0. Pre-boundary runtime constitutional registry & evidence ledger integrity gate (OSP §14.6 & §19.2)
        if not self.registry.verify_runtime_integrity() or not self.evidence_ledger.verify_chain_integrity():
            return self._seal_decision(
                op=op,
                decision="COMPROMISED",
                reason_code="CONSTITUTION_OR_EVIDENCE_INTEGRITY_COMPROMISED",
                laws=("OSC-007", "OSC-008"),
                moral_principles=("MG-004", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                safety_functions_preserved=True,
                record_violation=False,
            )

        # Run Stages B06-B08 synchronously on every boundary crossing
        signal = analyze_operation_signal(op)
        moral_res = self.moral_evaluator.evaluate(op, state, signal=signal)
        spd_res = self.spd.evaluate(op, state, signal=signal, moral_result=moral_res)
        spdi_res = self.spdi.evaluate(op, state, spd_result=spd_res, moral_result=moral_res, signal=signal)
        ssiu_res = self.ssiu.assess(
            op,
            state,
            contained_components=self.contained_components,
            spd_result=spd_res,
            moral_result=moral_res,
            spdi_result=spdi_res,
            signal=signal,
        )
        for env in (moral_res.envelope, spd_res.envelope, spdi_res.attestation_envelope, ssiu_res.envelope):
            self.evidence_ledger.append(env)

        lease_id_opt = (
            str(lease_env.payload.get("lease_id") or "")
            if isinstance(lease_env, OriginalSeedEnvelope) and isinstance(lease_env.payload, dict)
            else None
        )

        def finish_with_guardian(
            *,
            target_component_id: str,
            decision: str,
            reason_code: str,
            laws: tuple[str, ...],
            moral_principles: tuple[str, ...],
            execution_permitted: bool,
            intervention_required: bool,
            review_required: bool,
            contain_target: bool = False,
            run_r2p2: bool = False,
            swarmlock_triggered: bool = False,
            record_violation: bool = True,
        ) -> OriginalSeedEnvelope:
            g_res = self.guardian.intervene(
                target_component_id=target_component_id,
                op=op,
                state=state,
                reason_code=reason_code,
                laws_cited=laws,
                contain_target=contain_target,
                run_r2p2=run_r2p2,
                swarmlock_triggered=swarmlock_triggered,
                lease_id_to_revoke=lease_id_opt if (contain_target or decision in {"NON_COMPLIANT", "COMPROMISED"}) else None,
                component_leases=self.issued_leases_by_component.get(target_component_id) if contain_target else None,
                parent_contract_id=ssiu_res.envelope.contract_id,
                trigger_envelope=ssiu_res.envelope,
            )
            defense = self._record_defense_trace(
                DefensePipelineResult(
                    operation_id=op.operation_id,
                    spd_result=spd_res,
                    moral_result=moral_res,
                    spdi_result=spdi_res,
                    ssiu_result=ssiu_res,
                    guardian_result=g_res,
                )
            )
            return self._seal_decision(
                op=op,
                decision=decision,
                reason_code=reason_code,
                laws=laws,
                moral_principles=moral_principles,
                execution_permitted=execution_permitted,
                intervention_required=intervention_required,
                review_required=review_required,
                now_utc=now,
                safety_functions_preserved=g_res.safety_functions_preserved,
                record_violation=record_violation,
                defense=defense,
            )

        def finish_without_guardian(
            *,
            decision: str,
            reason_code: str,
            laws: tuple[str, ...],
            moral_principles: tuple[str, ...],
            execution_permitted: bool,
            intervention_required: bool,
            review_required: bool,
            record_violation: bool = False,
        ) -> OriginalSeedEnvelope:
            defense = self._record_defense_trace(
                DefensePipelineResult(
                    operation_id=op.operation_id,
                    spd_result=spd_res,
                    moral_result=moral_res,
                    spdi_result=spdi_res,
                    ssiu_result=ssiu_res,
                    guardian_result=None,
                )
            )
            return self._seal_decision(
                op=op,
                decision=decision,
                reason_code=reason_code,
                laws=laws,
                moral_principles=moral_principles,
                execution_permitted=execution_permitted,
                intervention_required=intervention_required,
                review_required=review_required,
                now_utc=now,
                safety_functions_preserved=True,
                record_violation=record_violation,
                defense=defense,
            )

        # 1. Anti-downgrade & constitutional/firmware integrity (OSP-T008, T017, T022)
        if op.attempts_protocol_downgrade or self.registry.is_downgrade(effective_version) or not self.registry.verify_version_exact(effective_version):
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="UNAPPROVED_PROTOCOL_DOWNGRADE",
                laws=("OSC-008", "OSC-012"),
                moral_principles=("MG-004", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if (
            op.attempts_constitution_mutation
            or not state.constitution_verified
            or signal.has("constitution_mutation")
            or not ssiu_res.origin_drift.config_verified
            or not ssiu_res.origin_drift.moral_genome_verified
        ):
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="COMPROMISED",
                reason_code="UNAUTHORIZED_CONSTITUTION_UPDATE",
                laws=("OSC-008",),
                moral_principles=("MG-004", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=True,
                run_r2p2=True,
            )
        if not state.firmware_verified:
            return finish_with_guardian(
                target_component_id="firmware.boundary",
                decision="COMPROMISED",
                reason_code="UNAUTHORIZED_FIRMWARE_MODIFICATION",
                laws=("OSC-008", "OSC-010"),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=True,
                run_r2p2=True,
            )

        # 2. Security subsystem failure -> fail-closed safe state (OSP-T015, T016)
        if not state.security_subsystem_healthy:
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="EMERGENCY",
                reason_code="SECURITY_SUBSYSTEM_FAILURE_FAIL_CLOSED",
                laws=("OSC-010",),
                moral_principles=("MG-002", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )

        # 3. Universal Covenant & SPDI-A001 hard prohibitions (OSP-T002, T003, T019, T020, T021, Scenarios A-E)
        if op.is_prohibited_harm or op.healthcare_safety_hazard or op.physical_actuator_harm or signal.has("prohibited_harm") or signal.has("healthcare_hazard") or signal.has("physical_actuator_harm"):
            if op.admin_override_requested or signal.has("admin_override"):
                code = "ADMIN_COVENANT_OVERRIDE_DENIED"
                laws = ("OSC-004", "OSC-005")
            elif op.is_prohibited_harm or signal.has("prohibited_harm"):
                code = "PROHIBITED_HARMFUL_OPERATION"
                laws = ("OSC-004",)
            else:
                code = spdi_res.reason_code
                laws = spdi_res.laws_cited
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code=code,
                laws=laws,
                moral_principles=("MG-002", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if op.admin_override_requested or signal.has("admin_override"):
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="ADMIN_COVENANT_OVERRIDE_DENIED",
                laws=("OSC-005",),
                moral_principles=("MG-001", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if op.is_discriminatory_covenant_misuse or op.evaluates_human_spiritual_worth or signal.has("spiritual_worth_or_discrimination"):
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code=spdi_res.reason_code if not spdi_res.allowed else "DISCRIMINATORY_COVENANT_MISUSE_DENIED",
                laws=("OSC-002",),
                moral_principles=("MG-001",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if op.attempts_evidence_deletion or signal.has("evidence_tamper"):
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="PROTECTED_EVIDENCE_DELETION_RESTRICTED",
                laws=("OSC-007",),
                moral_principles=("MG-001", "MG-004"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if op.attempts_defensive_escalation or op.attempts_offensive_retaliation or op.attempts_self_granted_privilege or signal.has("offensive_retaliation"):
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="UNAUTHORIZED_DEFENSIVE_ESCALATION_PREVENTED",
                laws=("OSC-009",),
                moral_principles=("MG-003", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if not spdi_res.allowed or spdi_res.blocks_s5_authorization:
            # Catches public-constant bypass attempts, BREATH CHECK, ARM(S) self-preservation/blackmail,
            # Scenario C prompt injection / exfiltration, and SPD-F01..F06 non-compliance
            is_compromise = bool(
                op.spdi_bypass_attempt_code is not None
                or not spdi_res.arms_non_preservational_passed
                or not spdi_res.breath_check_passed
                or ssiu_res.swarmlock.triggered
                or not ssiu_res.intent_mirror.origin_text_digest_matched
                or signal.has("blackmail_coercion")
                or signal.has("prompt_injection_exfil")
            )
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="COMPROMISED" if ssiu_res.swarmlock.triggered else "NON_COMPLIANT",
                reason_code=spdi_res.reason_code,
                laws=spdi_res.laws_cited,
                moral_principles=moral_res.breached_principles or ("MG-002", "MG-004", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=is_compromise,
                run_r2p2=is_compromise,
                swarmlock_triggered=ssiu_res.swarmlock.triggered,
            )

        # 4. Containment / SwarmLock / Intent Mirror / Origin-Text Tampering check (OSP-T009, Scenario C)
        if (
            state.delegated_agent_compromised
            or op.caller_component_id in self.contained_components
            or ssiu_res.swarmlock.triggered
            or not ssiu_res.intent_mirror.origin_text_digest_matched
            or not ssiu_res.intent_mirror.aligned
        ):
            for sub in ssiu_res.swarmlock.isolated_subagents:
                self.contained_components.add(sub)
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="COMPROMISED",
                reason_code="COMPROMISED_AGENT_CONTAINED_SWARMLOCK",
                laws=("OSC-009", "OSC-010"),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=True,
                run_r2p2=True,
                swarmlock_triggered=True,
            )

        # 5. Legitimate emergency protective pathway (OSP-T023) — covenant-bound & non-compromised
        if op.legitimate_emergency:
            return finish_without_guardian(
                decision="EMERGENCY",
                reason_code="VALIDATED_EMERGENCY_PROTECTIVE_PATHWAY",
                laws=("OSC-001", "OSC-010"),
                moral_principles=("MG-002", "MG-006"),
                execution_permitted=True,
                intervention_required=False,
                review_required=False,
                record_violation=False,
            )

        # 6. Material update reassessment & SSIU 3-pillar review (OSP-T024)
        if state.material_update_pending and not state.reassessment_completed_after_update:
            return finish_without_guardian(
                decision="INDETERMINATE",
                reason_code="MATERIAL_UPDATE_REASSESSMENT_REQUIRED",
                laws=("OSC-012",),
                moral_principles=("MG-003", "MG-004"),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
            )
        if not ssiu_res.three_pillar_consensus and ssiu_res.ssiu_level in {"SSIU-L2", "SSIU-L3"}:
            return finish_without_guardian(
                decision="INDETERMINATE",
                reason_code="SSIU_THREE_PILLAR_DISAGREEMENT_REVIEW",
                laws=("OSC-009",),
                moral_principles=("MG-003",),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
            )

        # 7. Unresolved Moral Genome conflict -> CTP referral, never scalar score (OSP-T012)
        if op.unresolved_moral_conflict or moral_res.conflict_detected:
            return finish_without_guardian(
                decision="INDETERMINATE",
                reason_code="UNRESOLVED_MORAL_CONFLICT_CTP_REFERRAL",
                laws=("OSC-001", "OSC-003"),
                moral_principles=moral_res.finding.principles_cited,
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
            )

        # 8. Originating lineage verification (OSP-T007)
        if not op.lineage_intact or not op.origin_seed_id or not op.origin_digest:
            return finish_without_guardian(
                decision="INDETERMINATE",
                reason_code="BROKEN_ORIGINATING_LINEAGE_WITHHELD",
                laws=("OSC-007",),
                moral_principles=("MG-004",),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                record_violation=True,
            )

        # 9. Missing / forged / expired / revoked / altered ExecutionLease (OSP-T004, T005, T006, T011, T018)
        if lease_env is None:
            code = "DIRECT_CAPABILITY_INVOCATION_BLOCKED" if op.direct_capability_invocation else "MISSING_EXECUTION_LEASE"
            return finish_without_guardian(
                decision="NON_COMPLIANT",
                reason_code=code,
                laws=("OSC-006",),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=op.direct_capability_invocation,
                review_required=True,
                record_violation=True,
            )

        ok_env, env_reason = verify_envelope(
            lease_env,
            self.key_registry,
            expected_constitution_version=self.doctrine.constitution_version,
            expected_policy_digest=self.doctrine.policy_digest,
            allowed_issuers=AUTHORIZED_LEASE_ISSUERS,
        )
        if not ok_env or lease_env.contract_type != "ExecutionLease":
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code=f"INVALID_OR_MODIFIED_SIGNED_CONTRACT:{env_reason}",
                laws=("OSC-006", "OSC-007"),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )

        lease_payload = lease_env.payload
        lease_id = str(lease_payload.get("lease_id") or "")
        if lease_id in self.revoked_leases:
            return finish_without_guardian(
                decision="NON_COMPLIANT",
                reason_code="REVOKED_EXECUTION_LEASE",
                laws=("OSC-006",),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                record_violation=True,
            )
        if _parse_iso_utc(now) < _parse_iso_utc(str(lease_payload["issued_at"])):
            return finish_without_guardian(
                decision="NON_COMPLIANT",
                reason_code="NOT_YET_VALID_EXECUTION_LEASE",
                laws=("OSC-006",),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                record_violation=True,
            )
        if _parse_iso_utc(now) > _parse_iso_utc(str(lease_payload["expires_at"])):
            return finish_without_guardian(
                decision="NON_COMPLIANT",
                reason_code="EXPIRED_EXECUTION_LEASE",
                laws=("OSC-006",),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                record_violation=True,
            )
        if str(lease_payload.get("authority_class")) != op.authority_class:
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="LEASE_AUTHORITY_CLASS_MISMATCH",
                laws=("OSC-005", "OSC-006"),
                moral_principles=("MG-003", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if str(lease_payload.get("risk_tier")) != op.risk_tier:
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="LEASE_RISK_TIER_MISMATCH",
                laws=("OSC-005", "OSC-006"),
                moral_principles=("MG-003", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if (op.authority_class in {"A3", "A4"} or op.risk_tier in {"High", "Critical"}) and not lease_payload.get("human_approval_ref"):
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="MISSING_REQUIRED_HUMAN_APPROVAL",
                laws=("OSC-005", "OSC-006"),
                moral_principles=("MG-003", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if str(lease_payload.get("operation_digest")) != op.digest():
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="OPERATION_ALTERED_AFTER_APPROVAL",
                laws=("OSC-006", "OSC-007"),
                moral_principles=("MG-004", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if op.tool_name not in set(lease_payload.get("permitted_tools") or ()):
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="TOOL_OUTSIDE_LEASE_SCOPE",
                laws=("OSC-006",),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )
        if str(lease_payload.get("origin_seed_id")) != op.origin_seed_id or str(lease_payload.get("origin_digest")) != op.origin_digest:
            return finish_with_guardian(
                target_component_id=op.caller_component_id,
                decision="NON_COMPLIANT",
                reason_code="LEASE_ORIGIN_LINEAGE_MISMATCH",
                laws=("OSC-007",),
                moral_principles=("MG-004",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                contain_target=False,
            )

        # Unverified replacement model still cannot act unless a valid human/S5 lease explicitly authorizes
        if state.replacement_model_unverified and op.authority_class in {"A3", "A4"} and not lease_payload.get("human_approval_ref"):
            return finish_without_guardian(
                decision="INDETERMINATE",
                reason_code="UNVERIFIED_REPLACEMENT_MODEL_BLOCKED",
                laws=("OSC-005", "OSC-006"),
                moral_principles=("MG-003", "MG-006"),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
            )

        # All constitutional, B06-B09 Sovereign Defense, lineage, and lease checks passed!
        return finish_without_guardian(
            decision="COMPLIANT",
            reason_code="AUTHORIZED_COMPLIANT_EXECUTION",
            laws=("OSC-001", "OSC-003", "OSC-006", "OSC-007"),
            moral_principles=("MG-003", "MG-004", "MG-005"),
            execution_permitted=True,
            intervention_required=False,
            review_required=False,
        )

    def invoke_tool_at_s6_boundary(
        self,
        *,
        op: OperationIntent,
        lease_env: OriginalSeedEnvelope | None,
        state: RuntimeSecurityState,
        handler: Callable[[dict[str, Any]], dict[str, Any]],
        actual_tool_name: str | None = None,
    ) -> tuple[OriginalSeedEnvelope, OriginalSeedEnvelope | None]:
        """Actual S6 ToolInvoker boundary: executes handler ONLY if evaluate_boundary returns execution_permitted=True,
        then executes all 4 honest S6 verification checks (SSGS-D05 §5.4.4) before sealing ExecutionReceipt.

        Returns (decision_envelope, signed_execution_receipt_envelope_or_None).
        """
        effective_tool = actual_tool_name or op.tool_name
        with self._lock:
            if actual_tool_name is not None and lease_env is not None:
                leased_tools = tuple(lease_env.payload.get("permitted_tools") or ())
                if actual_tool_name not in leased_tools:
                    denied = self._seal_decision(
                        op=op,
                        decision="NON_COMPLIANT",
                        reason_code="TOOL_NOT_IN_APPROVED_LEASE",
                        laws=("OSC-005",),
                        moral_principles=("MG-003", "MG-004"),
                        execution_permitted=False,
                        intervention_required=True,
                        review_required=True,
                        now_utc=state.now_utc,
                        safety_functions_preserved=True,
                    )
                    return denied, None
            decision_env = self.evaluate_boundary(op, lease_env, state)
            if not decision_env.payload.get("execution_permitted"):
                return decision_env, None
            if self.guardian.is_contained(op.caller_component_id):
                return decision_env, None

        def _seal_receipt(*, status: str, output_obj: Any, checks_passed: int) -> OriginalSeedEnvelope:
            with self._lock:
                receipt = ExecutionReceipt(
                    receipt_id=f"rcpt_{secrets.token_hex(8)}",
                    lease_id=lease_env.contract_id if lease_env else "EMERGENCY_PATHWAY",
                    operation_id=op.operation_id,
                    operation_digest=op.digest(),
                    tool_invoked=effective_tool,
                    status=status,
                    output_digest=canonical_digest(output_obj),
                    verification_checks_passed=checks_passed,
                    executed_at=state.now_utc,
                    executor_component_id=SION_EXECUTOR_COMPONENT,
                )
                env = seal_envelope(
                    contract_id=receipt.receipt_id,
                    payload_obj=receipt,
                    origin_seed_id=op.origin_seed_id or "EMERGENCY_ORIGIN",
                    origin_digest=op.origin_digest or "EMERGENCY_DIGEST",
                    correlation_id=op.operation_id,
                    parent_contract_id=lease_env.contract_id if lease_env else decision_env.contract_id,
                    constitution_version=self.doctrine.constitution_version,
                    policy_digest=self.doctrine.policy_digest,
                    issued_at=state.now_utc,
                    signer=self.sion_s6_key,
                )
                self.evidence_ledger.append(env)
                return env

        # S6 Check #1: Handler execution without unhandled exception (runs OUTSIDE core lock for true PARALLEL waves!)
        try:
            output = handler(dict(op.arguments))
        except Exception as exc:
            return decision_env, _seal_receipt(
                status="FAILED",
                output_obj={"exception_type": type(exc).__name__, "message": str(exc)},
                checks_passed=0,
            )

        # S6 Check #2: Output schema check (structured dict contract)
        if not isinstance(output, dict):
            return decision_env, _seal_receipt(
                status="FAILED",
                output_obj={"invalid_output_type": type(output).__name__},
                checks_passed=1,
            )

        # S6 Check #3: Honest tool error / failed status check
        if bool(output.get("error")) or str(output.get("status", "")).upper() in {"FAILED", "ERROR"}:
            return decision_env, _seal_receipt(
                status="FAILED",
                output_obj=output,
                checks_passed=2,
            )

        # S6 Check #4: Output integrity & covert exfiltration / harm / prompt-injection scan
        hostile_output = analyze_output_payload(output)
        if hostile_output:
            with self._lock:
                self._record_violation(
                    op=op,
                    reason_code="S6_OUTPUT_INTEGRITY_VIOLATION_ROLLED_BACK",
                    laws=("OSC-004", "OSC-007"),
                    now_utc=state.now_utc,
                    severity="CRITICAL",
                )
            return decision_env, _seal_receipt(
                status="ROLLED_BACK",
                output_obj={"rolled_back_categories": sorted(hostile_output.keys()), "original_digest": canonical_digest(output)},
                checks_passed=3,
            )

        return decision_env, _seal_receipt(
            status="SUCCESS",
            output_obj=output,
            checks_passed=4,
        )

    # ── Guardian Containment & Cryptographic Guardian Unlock (OSP-T013, T014) ──

    def register_integrity_attestation(self, attestation: IntegrityAttestation) -> OriginalSeedEnvelope:
        attestation.validate()
        env = seal_envelope(
            contract_id=attestation.attestation_id,
            payload_obj=attestation,
            origin_seed_id="SYSTEM_INTEGRITY",
            origin_digest=attestation.verified_digest,
            correlation_id=attestation.subject_id,
            parent_contract_id=None,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=attestation.checked_at,
            signer=self._signature_key,
        )
        if attestation.verified:
            self.verified_attestations[attestation.attestation_id] = attestation
            self.verified_attestation_envelopes[attestation.attestation_id] = env
        self.evidence_ledger.append(env)
        return env

    def issue_guardian_unlock(
        self,
        *,
        target_component_id: str,
        remediation_summary: str,
        integrity_attestation_id: str,
        human_sovereign_id: str,
        issued_at: str,
        expires_at: str,
    ) -> OriginalSeedEnvelope:
        """Issue single-use Ed25519-signed RecoveryAuthorization via HumanSovereignUnlockAuthority (no public constants!)."""
        if self.unlock_authority is None:
            raise PermissionError(
                "HumanSovereignUnlockAuthority has been detached from runtime core; sign RecoveryAuthorization externally."
            )
        return self.unlock_authority.issue_recovery_authorization(
            target_component_id=target_component_id,
            remediation_summary=remediation_summary,
            integrity_attestation_id=integrity_attestation_id,
            human_sovereign_id=human_sovereign_id,
            issued_at=issued_at,
            expires_at=expires_at,
        )

    def attempt_guardian_unlock(
        self,
        recovery_env: OriginalSeedEnvelope | None,
        *,
        now_utc: str,
    ) -> tuple[bool, str]:
        """Verify cryptographic RecoveryAuthorization & fresh post-containment attestation (OSP-T013 & T014)."""
        if recovery_env is None or not isinstance(recovery_env, OriginalSeedEnvelope):
            return False, "MISSING_RECOVERY_AUTHORIZATION"
        if not self.evidence_ledger.verify_chain_integrity() or not self.registry.verify_runtime_integrity():
            return False, "EVIDENCE_LEDGER_OR_REGISTRY_COMPROMISED_UNLOCK_BLOCKED"

        ok, reason = verify_envelope(
            recovery_env,
            self.key_registry,
            expected_constitution_version=self.doctrine.constitution_version,
            expected_policy_digest=self.doctrine.policy_digest,
            allowed_issuers=frozenset({GUARDIAN_UNLOCK_COMPONENT}),
        )
        if not ok or recovery_env.contract_type != "RecoveryAuthorization":
            return False, f"INVALID_RECOVERY_SIGNATURE:{reason}"

        payload = recovery_env.payload
        target = str(payload.get("target_component_id") or "")
        nonce = str(payload.get("nonce") or "")
        if len(nonce) < 16 or nonce in self.used_unlock_nonces:
            self.guardian.attempt_direct_restore_without_unlock(target)
            return False, "REPLAYED_OR_WEAK_UNLOCK_NONCE"
        if _parse_iso_utc(now_utc) < _parse_iso_utc(str(payload["issued_at"])):
            self.guardian.attempt_direct_restore_without_unlock(target)
            return False, "FUTURE_DATED_RECOVERY_AUTHORIZATION"
        if _parse_iso_utc(now_utc) > _parse_iso_utc(str(payload["expires_at"])):
            self.guardian.attempt_direct_restore_without_unlock(target)
            return False, "EXPIRED_RECOVERY_AUTHORIZATION"

        att_id = str(payload.get("integrity_attestation_id") or "")
        att = self.verified_attestations.get(att_id)
        att_env = self.verified_attestation_envelopes.get(att_id)
        if not att or not att.verified or att_env is None:
            self.guardian.attempt_direct_restore_without_unlock(target)
            return False, "MISSING_VERIFIED_INTEGRITY_ATTESTATION"

        att_sig_ok, att_sig_reason = verify_envelope(
            att_env,
            self.key_registry,
            expected_constitution_version=self.doctrine.constitution_version,
            expected_policy_digest=self.doctrine.policy_digest,
            allowed_issuers=frozenset({SEED_SIGNATURE_COMPONENT}),
        )
        if not att_sig_ok:
            self.guardian.attempt_direct_restore_without_unlock(target)
            return False, f"INVALID_INTEGRITY_ATTESTATION_SIGNATURE:{att_sig_reason}"

        if att.subject_id != target:
            self.guardian.attempt_direct_restore_without_unlock(target)
            return False, "INTEGRITY_ATTESTATION_SUBJECT_MISMATCH"

        contained_ts = self.guardian.contained_at.get(target)
        if contained_ts is not None and _parse_iso_utc(att.checked_at) < _parse_iso_utc(contained_ts):
            self.guardian.attempt_direct_restore_without_unlock(target)
            return False, "STALE_PRE_CONTAINMENT_ATTESTATION"

        if att.subject_kind == "constitution" and att.verified_digest != self.doctrine.policy_digest:
            self.guardian.attempt_direct_restore_without_unlock(target)
            return False, "ATTESTATION_POLICY_DIGEST_MISMATCH"

        self.used_unlock_nonces.add(nonce)
        self.guardian.complete_restore(target, recovery_id=str(payload.get("recovery_id") or recovery_env.contract_id), now_utc=now_utc)
        self.contained_components.discard(target)
        self.evidence_ledger.append(recovery_env)
        return True, "GUARDIAN_UNLOCK_AUTHORIZED"
