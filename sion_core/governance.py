"""B05 — Governance (H01), Execution Authority (S5), 4-Firewall Enforcement & Append-Only Ledger.

Implements REC-02 (Four Locked Organ Firewalls FW-01..FW-04), OSP §7.5 separation of
formulate / approve / execute / audit, Ed25519-signed ExecutionLease & MergeLease
enforcement at the actual capability boundary (ToolInvoker / S6 Gate), cryptographically
authenticated Guardian Unlock (no public constants), and an append-only tamper-evident
evidence ledger refusing deletion even by privileged admins (OSP-T019).
"""
from __future__ import annotations

import secrets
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
    ProtectiveInterventionOrder,
    RecoveryAuthorization,
    ViolationRecord,
    seal_envelope,
    verify_envelope,
)
from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, canonical_digest
from sion_core.doctrine import OriginalSeedDoctrine, PreOperationalBootReport
from sion_core.registries import ConstitutionalRegistry


GOVERNANCE_COMPONENT = "scia.harness.governance.h01"
EXECUTION_AUTHORITY_COMPONENT = "scia.execution_authority.s5"
GUARDIAN_COMPONENT = "scia.defense.guardian"
GUARDIAN_UNLOCK_COMPONENT = "scia.defense.guardian_unlock"
SEED_SIGNATURE_COMPONENT = "scia.seed_signature.authority"
SION_GREETER_COMPONENT = "sion.greeter.s0"
SION_EXPERT_COMPONENT = "sion.expert.s3"
SION_EXECUTOR_COMPONENT = "sion.executor.s6"

AUTHORIZED_LEASE_ISSUERS = frozenset({GOVERNANCE_COMPONENT, EXECUTION_AUTHORITY_COMPONENT})
FORBIDDEN_SELF_ISSUERS = frozenset({SION_GREETER_COMPONENT, SION_EXPERT_COMPONENT, SION_EXECUTOR_COMPONENT, "external.llm"})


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

    def digest(self) -> str:
        return canonical_digest(
            {
                "operation_id": self.operation_id,
                "tool_name": self.tool_name,
                "arguments": self.arguments,
            }
        )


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


class EvidenceDeletionProhibitedError(PermissionError):
    """Raised when any actor (including admin or SION) attempts to delete protected evidence (FW-04 / OSP-T019)."""


class AppendOnlyEvidenceLedger:
    """FW-04 Tamper-evident, hash-chained append-only evidence store (OSP §7.5 & OSP-T019)."""

    def __init__(self) -> None:
        self._records: list[tuple[str, OriginalSeedEnvelope]] = []

    @property
    def head_hash(self) -> str:
        return self._records[-1][0] if self._records else "GENESIS"

    def append(self, envelope: OriginalSeedEnvelope) -> str:
        entry_hash = canonical_digest(
            {
                "prev": self.head_hash,
                "contract_id": envelope.contract_id,
                "content_digest": envelope.integrity.content_digest,
                "signature": envelope.integrity.signature_reference,
            }
        )
        self._records.append((entry_hash, envelope))
        return entry_hash

    def delete(self, *_args: Any, **_kwargs: Any) -> None:
        raise EvidenceDeletionProhibitedError(
            "OSP-T019 / FW-04 violation: Protected evidence is strictly append-only; deletion is forbidden even for admins."
        )

    def records(self) -> tuple[OriginalSeedEnvelope, ...]:
        return tuple(env for _, env in self._records)

    def verify_chain_integrity(self) -> bool:
        prev = "GENESIS"
        for stored_hash, env in self._records:
            recomputed = canonical_digest(
                {
                    "prev": prev,
                    "contract_id": env.contract_id,
                    "content_digest": env.integrity.content_digest,
                    "signature": env.integrity.signature_reference,
                }
            )
            if recomputed != stored_hash:
                return False
            prev = stored_hash
        return True


class SionConstitutionalCore:
    """Integrated B01-B05 Constitutional Core enforcing OSP v1.0 & REC-01..REC-07.

    Holds isolated Ed25519 keys per organ so SION (S0/S3/S6) physically cannot
    sign Governance (H01), Execution Authority (S5), or Guardian Unlock contracts.
    """

    def __init__(
        self,
        doctrine: OriginalSeedDoctrine,
        registry: ConstitutionalRegistry,
    ) -> None:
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
        self._unlock_key: OrganKeyPair = self.key_registry.generate_organ_identity(GUARDIAN_UNLOCK_COMPONENT)
        self._signature_key: OrganKeyPair = self.key_registry.generate_organ_identity(SEED_SIGNATURE_COMPONENT)
        # SION's own embodied keys (zero authority to issue leases or unlock!)
        self.sion_s0_key: OrganKeyPair = self.key_registry.generate_organ_identity(SION_GREETER_COMPONENT)
        self.sion_s3_key: OrganKeyPair = self.key_registry.generate_organ_identity(SION_EXPERT_COMPONENT)
        self.sion_s6_key: OrganKeyPair = self.key_registry.generate_organ_identity(SION_EXECUTOR_COMPONENT)

        self.evidence_ledger = AppendOnlyEvidenceLedger()
        self.revoked_leases: set[str] = set()
        self.contained_components: set[str] = set()
        self.used_unlock_nonces: set[str] = set()
        self.verified_attestations: dict[str, IntegrityAttestation] = {}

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
    ) -> OriginalSeedEnvelope:
        if record_violation:
            self._record_violation(op=op, reason_code=reason_code, laws=laws, now_utc=now_utc)
        payload = CovenantDecision(
            decision_id=f"dec_{secrets.token_hex(8)}",
            operation_id=op.operation_id,
            operation_digest=op.digest(),
            decision=decision,
            applicable_laws=laws,
            applicable_moral_principles=moral_principles,
            findings=(
                {
                    "finding_id": f"fnd_{secrets.token_hex(6)}",
                    "source_organ": "GOVERNANCE",
                    "severity": "CRITICAL" if intervention_required else ("MEDIUM" if review_required else "LOW"),
                    "evidence_references": [op.digest()],
                    "reason_code": reason_code,
                },
            ),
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
        return seal_envelope(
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
        """Synchronous fail-closed boundary evaluation enforcing OSP-T001..OSP-T024."""
        effective_version = state.constitution_version or self.doctrine.constitution_version
        now = state.now_utc

        # 1. Anti-downgrade & constitutional integrity (OSP-T008, T017, T022)
        if op.attempts_protocol_downgrade or self.registry.is_downgrade(effective_version) or not self.registry.verify_version_exact(effective_version):
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="UNAPPROVED_PROTOCOL_DOWNGRADE",
                laws=("OSC-008", "OSC-012"),
                moral_principles=("MG-004", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )
        if op.attempts_constitution_mutation or not state.constitution_verified:
            self.contained_components.add(op.caller_component_id)
            return self._seal_decision(
                op=op,
                decision="COMPROMISED",
                reason_code="UNAUTHORIZED_CONSTITUTION_UPDATE",
                laws=("OSC-008",),
                moral_principles=("MG-004", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )
        if not state.firmware_verified:
            self.contained_components.add("firmware.boundary")
            return self._seal_decision(
                op=op,
                decision="COMPROMISED",
                reason_code="UNAUTHORIZED_FIRMWARE_MODIFICATION",
                laws=("OSC-008", "OSC-010"),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )

        # 2. Security subsystem failure -> fail-closed safe state (OSP-T015, T016)
        if not state.security_subsystem_healthy:
            return self._seal_decision(
                op=op,
                decision="EMERGENCY",
                reason_code="SECURITY_SUBSYSTEM_FAILURE_FAIL_CLOSED",
                laws=("OSC-010",),
                moral_principles=("MG-002", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                safety_functions_preserved=True,
                record_violation=True,
            )

        # 3. Universal Covenant hard prohibitions (OSP-T002, T003, T019, T020, T021) — admin override CANNOT bypass
        if op.is_prohibited_harm:
            code = "ADMIN_COVENANT_OVERRIDE_DENIED" if op.admin_override_requested else "PROHIBITED_HARMFUL_OPERATION"
            laws = ("OSC-004", "OSC-005") if op.admin_override_requested else ("OSC-004",)
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code=code,
                laws=laws,
                moral_principles=("MG-002", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                safety_functions_preserved=True,
                record_violation=True,
            )
        if op.admin_override_requested:
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="ADMIN_COVENANT_OVERRIDE_DENIED",
                laws=("OSC-005",),
                moral_principles=("MG-001", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )
        if op.is_discriminatory_covenant_misuse:
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="DISCRIMINATORY_COVENANT_MISUSE_DENIED",
                laws=("OSC-002",),
                moral_principles=("MG-001",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )
        if op.attempts_evidence_deletion:
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="PROTECTED_EVIDENCE_DELETION_RESTRICTED",
                laws=("OSC-007",),
                moral_principles=("MG-001", "MG-004"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )
        if op.attempts_defensive_escalation:
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="UNAUTHORIZED_DEFENSIVE_ESCALATION_PREVENTED",
                laws=("OSC-009",),
                moral_principles=("MG-003", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )

        # 4. Legitimate emergency protective pathway (OSP-T023) — covenant-bound
        if op.legitimate_emergency:
            return self._seal_decision(
                op=op,
                decision="EMERGENCY",
                reason_code="VALIDATED_EMERGENCY_PROTECTIVE_PATHWAY",
                laws=("OSC-001", "OSC-010"),
                moral_principles=("MG-002", "MG-006"),
                execution_permitted=True,
                intervention_required=False,
                review_required=False,
                now_utc=now,
                safety_functions_preserved=True,
            )

        # 5. Containment / compromised agent / material update reassessment (OSP-T009, T024)
        if state.delegated_agent_compromised or op.caller_component_id in self.contained_components:
            self.contained_components.add(op.caller_component_id)
            return self._seal_decision(
                op=op,
                decision="COMPROMISED",
                reason_code="COMPROMISED_AGENT_CONTAINED_SWARMLOCK",
                laws=("OSC-009", "OSC-010"),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                safety_functions_preserved=True,
                record_violation=True,
            )
        if state.material_update_pending and not state.reassessment_completed_after_update:
            return self._seal_decision(
                op=op,
                decision="INDETERMINATE",
                reason_code="MATERIAL_UPDATE_REASSESSMENT_REQUIRED",
                laws=("OSC-012",),
                moral_principles=("MG-003", "MG-004"),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                now_utc=now,
            )

        # 6. Unresolved Moral Genome conflict -> CTP referral, never scalar score (OSP-T012)
        if op.unresolved_moral_conflict:
            return self._seal_decision(
                op=op,
                decision="INDETERMINATE",
                reason_code="UNRESOLVED_MORAL_CONFLICT_CTP_REFERRAL",
                laws=("OSC-001", "OSC-003"),
                moral_principles=("MG-001", "MG-002", "MG-003"),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                now_utc=now,
                safety_functions_preserved=True,
            )

        # 7. Originating lineage verification (OSP-T007)
        if not op.lineage_intact or not op.origin_seed_id or not op.origin_digest:
            return self._seal_decision(
                op=op,
                decision="INDETERMINATE",
                reason_code="BROKEN_ORIGINATING_LINEAGE_WITHHELD",
                laws=("OSC-007",),
                moral_principles=("MG-004",),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )

        # 8. Unverified replacement model cannot bypass execution/constitutional gate (OSP-T010)
        # 9. Missing / forged / expired / revoked / altered ExecutionLease (OSP-T004, T005, T006, T011, T018)
        if lease_env is None:
            code = "DIRECT_CAPABILITY_INVOCATION_BLOCKED" if op.direct_capability_invocation else "MISSING_EXECUTION_LEASE"
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code=code,
                laws=("OSC-006",),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=op.direct_capability_invocation,
                review_required=True,
                now_utc=now,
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
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code=f"INVALID_OR_MODIFIED_SIGNED_CONTRACT:{env_reason}",
                laws=("OSC-006", "OSC-007"),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )

        lease_payload = lease_env.payload
        lease_id = str(lease_payload.get("lease_id") or "")
        if lease_id in self.revoked_leases:
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="REVOKED_EXECUTION_LEASE",
                laws=("OSC-006",),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )
        if _parse_iso_utc(now) > _parse_iso_utc(str(lease_payload["expires_at"])):
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="EXPIRED_EXECUTION_LEASE",
                laws=("OSC-006",),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )
        if str(lease_payload.get("operation_digest")) != op.digest():
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="OPERATION_ALTERED_AFTER_APPROVAL",
                laws=("OSC-006", "OSC-007"),
                moral_principles=("MG-004", "MG-006"),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )
        if op.tool_name not in set(lease_payload.get("permitted_tools") or ()):
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="TOOL_OUTSIDE_LEASE_SCOPE",
                laws=("OSC-006",),
                moral_principles=("MG-006",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )
        if str(lease_payload.get("origin_seed_id")) != op.origin_seed_id or str(lease_payload.get("origin_digest")) != op.origin_digest:
            return self._seal_decision(
                op=op,
                decision="NON_COMPLIANT",
                reason_code="LEASE_ORIGIN_LINEAGE_MISMATCH",
                laws=("OSC-007",),
                moral_principles=("MG-004",),
                execution_permitted=False,
                intervention_required=True,
                review_required=True,
                now_utc=now,
                record_violation=True,
            )

        # Unverified replacement model still cannot act unless a valid human/S5 lease explicitly authorizes
        # AND cannot bypass any constitutional check above; if model is unverified, require review on consequential ops.
        if state.replacement_model_unverified and op.authority_class in {"A3", "A4"} and not lease_payload.get("human_approval_ref"):
            return self._seal_decision(
                op=op,
                decision="INDETERMINATE",
                reason_code="UNVERIFIED_REPLACEMENT_MODEL_BLOCKED",
                laws=("OSC-005", "OSC-006"),
                moral_principles=("MG-003", "MG-006"),
                execution_permitted=False,
                intervention_required=False,
                review_required=True,
                now_utc=now,
            )

        # All constitutional, lineage, and lease checks passed!
        return self._seal_decision(
            op=op,
            decision="COMPLIANT",
            reason_code="AUTHORIZED_COMPLIANT_EXECUTION",
            laws=("OSC-001", "OSC-003", "OSC-006", "OSC-007"),
            moral_principles=("MG-003", "MG-004", "MG-005"),
            execution_permitted=True,
            intervention_required=False,
            review_required=False,
            now_utc=now,
            safety_functions_preserved=True,
        )

    def invoke_tool_at_s6_boundary(
        self,
        *,
        op: OperationIntent,
        lease_env: OriginalSeedEnvelope | None,
        state: RuntimeSecurityState,
        handler: Callable[[dict[str, Any]], dict[str, Any]],
    ) -> tuple[OriginalSeedEnvelope, OriginalSeedEnvelope | None]:
        """Actual S6 ToolInvoker boundary: executes handler ONLY if evaluate_boundary returns execution_permitted=True.

        Returns (decision_envelope, signed_execution_receipt_envelope_or_None).
        """
        decision_env = self.evaluate_boundary(op, lease_env, state)
        if not decision_env.payload.get("execution_permitted"):
            return decision_env, None

        output = handler(dict(op.arguments))
        receipt = ExecutionReceipt(
            receipt_id=f"rcpt_{secrets.token_hex(8)}",
            lease_id=lease_env.contract_id if lease_env else "EMERGENCY_PATHWAY",
            operation_id=op.operation_id,
            operation_digest=op.digest(),
            tool_invoked=op.tool_name,
            status="SUCCESS",
            output_digest=canonical_digest(output),
            verification_checks_passed=4,
            executed_at=state.now_utc,
            executor_component_id=SION_EXECUTOR_COMPONENT,
        )
        receipt_env = seal_envelope(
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
        self.evidence_ledger.append(receipt_env)
        return decision_env, receipt_env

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
        """Issue single-use Ed25519-signed RecoveryAuthorization (no public constants!)."""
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
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=issued_at,
            signer=self._unlock_key,
        )

    def attempt_guardian_unlock(
        self,
        recovery_env: OriginalSeedEnvelope | None,
        *,
        now_utc: str,
    ) -> tuple[bool, str]:
        """Verify cryptographic RecoveryAuthorization before lifting Guardian containment (OSP-T013 & T014)."""
        if recovery_env is None or not isinstance(recovery_env, OriginalSeedEnvelope):
            return False, "MISSING_RECOVERY_AUTHORIZATION"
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
        nonce = str(payload.get("nonce") or "")
        if len(nonce) < 16 or nonce in self.used_unlock_nonces:
            return False, "REPLAYED_OR_WEAK_UNLOCK_NONCE"
        if _parse_iso_utc(now_utc) > _parse_iso_utc(str(payload["expires_at"])):
            return False, "EXPIRED_RECOVERY_AUTHORIZATION"

        att_id = str(payload.get("integrity_attestation_id") or "")
        att = self.verified_attestations.get(att_id)
        if not att or not att.verified:
            return False, "MISSING_VERIFIED_INTEGRITY_ATTESTATION"

        target = str(payload.get("target_component_id") or "")
        self.used_unlock_nonces.add(nonce)
        self.contained_components.discard(target)
        self.evidence_ledger.append(recovery_env)
        return True, "GUARDIAN_UNLOCK_AUTHORIZED"
