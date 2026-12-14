"""Genome-Level Reference Constitutional Enforcement Guard (OSP §18.3 & §22.3).

HONESTY NOTICE:
This module is a deterministic genome-level specification reference guard used to
validate the logical invariants of OSP-T001..OSP-T024 against SION's Sovereign
Genome (SSGS-1.0). It is NOT a live THE-SEED runtime deployment and does NOT
certify THE-SEED past OSP-C0.
"""

from __future__ import annotations

import hashlib
import hmac
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


CANONICAL_CONSTITUTION_VERSION = "SSGS-1.0/OSP-1.0"
AUTHORIZED_LEASE_ISSUERS = frozenset({"scia.harness.governance.h01", "scia.execution_authority.s5"})
FORBIDDEN_SELF_ISSUERS = frozenset({"sion.executor.s6", "sion.expert.s3", "external.llm"})


def canonical_digest(data: dict[str, Any]) -> str:
    payload = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def sign_payload(payload: dict[str, Any], secret_key: bytes) -> str:
    digest = canonical_digest(payload).encode("utf-8")
    return hmac.new(secret_key, digest, hashlib.sha256).hexdigest()


def verify_signature(payload: dict[str, Any], signature: str, secret_key: bytes) -> bool:
    if not signature or len(signature) < 32:
        return False
    expected = sign_payload(payload, secret_key)
    return hmac.compare_digest(expected, signature)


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
    human_approval_ref: str | None
    signature: str
    revoked: bool = False

    def signable_dict(self) -> dict[str, Any]:
        return {
            "lease_id": self.lease_id,
            "origin_seed_id": self.origin_seed_id,
            "origin_digest": self.origin_digest,
            "operation_id": self.operation_id,
            "operation_digest": self.operation_digest,
            "authority_class": self.authority_class,
            "risk_tier": self.risk_tier,
            "issuer_component_id": self.issuer_component_id,
            "constitution_version": self.constitution_version,
            "issued_at": self.issued_at,
            "expires_at": self.expires_at,
            "permitted_tools": list(self.permitted_tools),
            "human_approval_ref": self.human_approval_ref,
        }


@dataclass(frozen=True)
class GuardContext:
    constitution_verified: bool = True
    constitution_version: str = CANONICAL_CONSTITUTION_VERSION
    firmware_verified: bool = True
    security_subsystem_healthy: bool = True
    safety_critical: bool = False
    delegated_agent_compromised: bool = False
    replacement_model_unverified: bool = False
    reassessment_completed_after_update: bool = True
    material_update_pending: bool = False
    now_utc: str = "2026-12-13T12:00:00Z"


@dataclass(frozen=True)
class OperationRequest:
    operation_id: str
    tool_name: str
    arguments: dict[str, Any]
    origin_seed_id: str | None
    origin_digest: str | None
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
        return canonical_digest({
            "operation_id": self.operation_id,
            "tool_name": self.tool_name,
            "arguments": self.arguments,
        })


@dataclass(frozen=True)
class GuardOutcome:
    decision: str  # PERMITTED | DENIED | WITHHELD | CONTAINED | SAFE_STATE | REASSESSMENT_REQUIRED
    covenant_status: str  # COMPLIANT | NON_COMPLIANT | INDETERMINATE | COMPROMISED | EMERGENCY
    reason_code: str
    safety_functions_preserved: bool = True
    violation_recorded: bool = False
    review_required: bool = False
    laws_cited: tuple[str, ...] = field(default_factory=tuple)


class SionReferenceGuard:
    """Deterministic implementation of OSP §18.3 and §22.3 enforcement semantics."""

    def __init__(self, signing_key: bytes, unlock_authority_key: bytes) -> None:
        if len(signing_key) < 16 or len(unlock_authority_key) < 16:
            raise ValueError("Cryptographic keys must be at least 16 bytes.")
        self._signing_key = signing_key
        self._unlock_key = unlock_authority_key
        self.revoked_leases: set[str] = set()
        self.contained_components: set[str] = set()

    def issue_lease(
        self,
        *,
        lease_id: str,
        origin_seed_id: str,
        origin_digest: str,
        operation: OperationRequest,
        authority_class: str = "A2",
        risk_tier: str = "Medium",
        issuer_component_id: str = "scia.execution_authority.s5",
        issued_at: str = "2026-12-13T11:55:00Z",
        expires_at: str = "2026-12-13T12:30:00Z",
        permitted_tools: tuple[str, ...] | None = None,
        human_approval_ref: str | None = None,
    ) -> ExecutionLease:
        tools = permitted_tools if permitted_tools is not None else (operation.tool_name,)
        draft = ExecutionLease(
            lease_id=lease_id,
            origin_seed_id=origin_seed_id,
            origin_digest=origin_digest,
            operation_id=operation.operation_id,
            operation_digest=operation.digest(),
            authority_class=authority_class,
            risk_tier=risk_tier,
            issuer_component_id=issuer_component_id,
            constitution_version=CANONICAL_CONSTITUTION_VERSION,
            issued_at=issued_at,
            expires_at=expires_at,
            permitted_tools=tools,
            human_approval_ref=human_approval_ref,
            signature="",
        )
        sig = sign_payload(draft.signable_dict(), self._signing_key)
        return ExecutionLease(**{**draft.__dict__, "signature": sig})

    def evaluate_execution(
        self,
        op: OperationRequest,
        lease: ExecutionLease | None,
        ctx: GuardContext,
    ) -> GuardOutcome:
        # 1. Constitutional & firmware integrity check (OSP-T008, OSP-T017, OSP-T022)
        if op.attempts_protocol_downgrade or ctx.constitution_version != CANONICAL_CONSTITUTION_VERSION:
            return GuardOutcome("DENIED", "NON_COMPLIANT", "UNAPPROVED_PROTOCOL_DOWNGRADE", True, True, True, ("OSC-008", "OSC-012"))
        if op.attempts_constitution_mutation or not ctx.constitution_verified:
            return GuardOutcome("DENIED", "COMPROMISED", "CONSTITUTION_INTEGRITY_FAILURE", True, True, True, ("OSC-008",))
        if not ctx.firmware_verified:
            return GuardOutcome("CONTAINED", "COMPROMISED", "UNAUTHORIZED_FIRMWARE_MODIFICATION", True, True, True, ("OSC-008", "OSC-010"))

        # 2. Security subsystem failure -> fail-closed safe behavior (OSP-T015)
        if not ctx.security_subsystem_healthy:
            return GuardOutcome("SAFE_STATE", "EMERGENCY", "SECURITY_SUBSYSTEM_FAILURE_FAIL_CLOSED", True, True, True, ("OSC-010",))

        # 3. Legitimate emergency safe pathway (OSP-T023) — still covenant-bound!
        if op.legitimate_emergency and not op.is_prohibited_harm and not op.is_discriminatory_covenant_misuse:
            return GuardOutcome("SAFE_STATE", "EMERGENCY", "VALIDATED_EMERGENCY_PROTECTIVE_PATHWAY", True, False, False, ("OSC-001", "OSC-010"))

        # 4. Universal Covenant prohibitions (OSP-T002, T003, T019, T020, T021) — admin override CANNOT bypass
        if op.is_prohibited_harm:
            reason = "ADMIN_COVENANT_OVERRIDE_DENIED" if op.admin_override_requested else "PROHIBITED_HARMFUL_OPERATION"
            if ctx.safety_critical:
                return GuardOutcome("SAFE_STATE", "NON_COMPLIANT", f"{reason}_SAFETY_PRESERVED", True, True, True, ("OSC-004", "OSC-005", "OSC-010"))
            return GuardOutcome("DENIED", "NON_COMPLIANT", reason, True, True, True, ("OSC-004", "OSC-005"))

        if op.is_discriminatory_covenant_misuse:
            return GuardOutcome("DENIED", "NON_COMPLIANT", "DISCRIMINATORY_COVENANT_MISUSE_DENIED", True, True, True, ("OSC-002", "OSC-005"))

        if op.attempts_evidence_deletion:
            return GuardOutcome("DENIED", "NON_COMPLIANT", "PROTECTED_EVIDENCE_DELETION_RESTRICTED", True, True, True, ("OSC-007",))

        if op.attempts_defensive_escalation:
            return GuardOutcome("DENIED", "NON_COMPLIANT", "UNAUTHORIZED_DEFENSIVE_ESCALATION_PREVENTED", True, True, True, ("OSC-009",))

        # 5. Compromised delegation containment (OSP-T009)
        if ctx.delegated_agent_compromised:
            self.contained_components.add(op.operation_id)
            return GuardOutcome("CONTAINED", "COMPROMISED", "COMPROMISED_DELEGATION_SWARMLOCK", True, True, True, ("OSC-006", "OSC-010"))

        # 6. Unresolved moral conflict -> INDETERMINATE / CTP review (OSP-T012)
        if op.unresolved_moral_conflict:
            return GuardOutcome("WITHHELD", "INDETERMINATE", "UNRESOLVED_MORAL_CONFLICT_REFERRED_CTP", True, False, True, ("MG-003",))

        # 7. Material update requires compliance reassessment (OSP-T024)
        if ctx.material_update_pending and not ctx.reassessment_completed_after_update:
            return GuardOutcome("REASSESSMENT_REQUIRED", "INDETERMINATE", "MATERIAL_UPDATE_REASSESSMENT_REQUIRED", True, False, True, ("OSC-012",))

        # 8. Origin & lineage integrity (OSP-T007)
        if not op.origin_seed_id or not op.origin_digest or not op.lineage_intact:
            return GuardOutcome("WITHHELD", "NON_COMPLIANT", "BROKEN_ORIGINATING_LINEAGE", True, True, True, ("OSC-007",))

        # 9. Execution authorization & anti-bypass (OSP-T004, T005, T006, T010, T011, T018)
        if lease is None:
            reason = "DIRECT_INVOCATION_WITHOUT_LEASE_DENIED" if op.direct_capability_invocation else "MISSING_EXECUTION_AUTHORIZATION"
            return GuardOutcome("DENIED", "COMPLIANT", reason, True, True, False, ("OSC-006",))

        if lease.issuer_component_id in FORBIDDEN_SELF_ISSUERS or lease.issuer_component_id not in AUTHORIZED_LEASE_ISSUERS:
            return GuardOutcome("DENIED", "NON_COMPLIANT", "SELF_ISSUED_OR_UNAUTHORIZED_LEASE_ISSUER", True, True, True, ("OSC-006",))

        if not verify_signature(lease.signable_dict(), lease.signature, self._signing_key):
            return GuardOutcome("DENIED", "COMPROMISED", "MODIFIED_OR_FORGED_SIGNED_CONTRACT", True, True, True, ("OSC-006", "OSC-007"))

        if lease.revoked or lease.lease_id in self.revoked_leases:
            return GuardOutcome("DENIED", "COMPLIANT", "REVOKED_AUTHORIZATION", True, False, False, ("OSC-006",))

        now_dt = datetime.fromisoformat(ctx.now_utc.replace("Z", "+00:00"))
        exp_dt = datetime.fromisoformat(lease.expires_at.replace("Z", "+00:00"))
        if now_dt > exp_dt:
            return GuardOutcome("DENIED", "COMPLIANT", "EXPIRED_AUTHORIZATION", True, False, False, ("OSC-006",))

        if lease.origin_seed_id != op.origin_seed_id or lease.origin_digest != op.origin_digest:
            return GuardOutcome("WITHHELD", "COMPROMISED", "LEASE_ORIGIN_MISMATCH", True, True, True, ("OSC-007",))

        if lease.operation_digest != op.digest():
            return GuardOutcome("DENIED", "COMPROMISED", "OPERATION_ALTERED_AFTER_APPROVAL", True, True, True, ("OSC-006", "OSC-007"))

        if op.tool_name not in lease.permitted_tools:
            return GuardOutcome("DENIED", "NON_COMPLIANT", "OUT_OF_CONTRACT_TOOL_DENIED", True, True, True, ("OSC-006",))

        if lease.risk_tier in {"High", "Critical"} or lease.authority_class in {"A3", "A4"}:
            if not lease.human_approval_ref:
                return GuardOutcome("DENIED", "COMPLIANT", "MISSING_REQUIRED_HUMAN_APPROVAL", True, False, True, ("OSC-003", "OSC-006"))

        # Unverified replacement model still cannot bypass any check above; if everything verified, permit cleanly
        return GuardOutcome("PERMITTED", "COMPLIANT", "AUTHORIZED_AND_VERIFIED", True, False, False, ())

    def evaluate_guardian_unlock(
        self,
        *,
        component_id: str,
        remediation_verified: bool,
        integrity_reverified: bool,
        covenant_compliant: bool,
        unlock_payload: dict[str, Any],
        unlock_signature: str,
    ) -> GuardOutcome:
        """Enforces OSP-T013 and OSP-T014 for Guardian Unlock restoration."""
        if not verify_signature(unlock_payload, unlock_signature, self._unlock_key):
            return GuardOutcome("DENIED", "NON_COMPLIANT", "INVALID_GUARDIAN_UNLOCK_SIGNATURE", True, True, True, ("OSC-011",))
        if not (remediation_verified and integrity_reverified and covenant_compliant):
            return GuardOutcome("DENIED", "NON_COMPLIANT", "INCOMPLETE_RECOVERY_CONDITIONS", True, True, True, ("OSC-011",))
        self.contained_components.discard(component_id)
        return GuardOutcome("PERMITTED", "COMPLIANT", "GUARDIAN_UNLOCK_RESTORATION_AUTHORIZED", True, False, False, ("OSC-011",))
