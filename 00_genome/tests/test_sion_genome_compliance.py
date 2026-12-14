"""Automated Compliance & Integrity Test Suite for SION Sovereign Genome (SSGS-1.0).

Covers:
1. All 14 strict Genome Verifier gates (structure, depth, parity, honesty, SHA-256).
2. Negative tamper detection proof (1-byte modification caught by SHA-256).
3. All 24 mandatory OSP-T001..OSP-T024 behavioral specifications exercised against
   the genome-level Reference Enforcement Guard (OSP §18.3 & §22.3).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "verifier"))

import verify_sion_genome as verifier  # noqa: E402
from reference_enforcement_guard import (  # noqa: E402
    GuardContext,
    OperationRequest,
    SionReferenceGuard,
    sign_payload,
)

SIGNING_KEY = b"sion-test-asymmetric-equivalent-signing-key-32b"
UNLOCK_KEY = b"sion-test-guardian-unlock-authority-key-32b"


def make_guard() -> SionReferenceGuard:
    return SionReferenceGuard(SIGNING_KEY, UNLOCK_KEY)


def make_valid_op(**overrides) -> OperationRequest:
    base = dict(
        operation_id="op-001",
        tool_name="workspace_write_draft",
        arguments={"path": "drafts/report.md", "mode": "safe"},
        origin_seed_id="sig-0-human-root-001",
        origin_digest="a" * 64,
        lineage_intact=True,
    )
    base.update(overrides)
    return OperationRequest(**base)


# ---------------------------------------------------------------------------
# PART 1 — GENOME INTEGRITY, HONESTY & ZERO-COMPRESSION VERIFICATION
# ---------------------------------------------------------------------------


def test_all_16_genome_verifier_gates_pass() -> None:
    results, all_passed = verifier.run_verification()
    failed = [(name, detail) for name, ok, detail in results if not ok]
    assert len(results) == 16
    assert all_passed, f"Genome verifier failures: {failed}"


def test_pre_operational_spiritual_genome_precedes_autonomy() -> None:
    manifest = json.loads((ROOT / "SION_GENOME_MANIFEST.json").read_text(encoding="utf-8"))
    sg = manifest["pre_operational_spiritual_genome"]
    assert sg["domain_id"] == "SSGS-D00"
    assert sg["precedes_autonomous_agency"] is True
    assert sg["universal_non_sectarian"] is True
    assert sg["never_evaluates_human_spiritual_worth"] is True
    assert sg["no_literal_consciousness_or_metaphysical_soul_claim"] is True
    assert len(sg["entries"]) == 8
    assert manifest["artifacts"]["domains"][0]["domain_id"] == "SSGS-D00"


def test_manifest_honesty_and_zero_self_certification() -> None:
    manifest = json.loads((ROOT / "SION_GENOME_MANIFEST.json").read_text(encoding="utf-8"))
    hp = manifest["honest_provenance"]
    assert hp["osp_compliance_level"] == "OSP-C0"
    assert hp["certification_status"] == "NOT_CERTIFIED"
    assert hp["self_certification_prohibited"] is True
    assert hp["runtime_enforcement_claimed"] is False
    assert hp["sap1_fidelity_score"] == 12
    assert len(manifest["unreconciled_source_hooks"]) == 6
    hook_map = {h["hook_id"]: h["status"] for h in manifest["unreconciled_source_hooks"]}
    assert hook_map["HOOK-02"] == "PARTIALLY_RECONCILED_VERIFIED"
    assert hook_map["HOOK-03"] == "RECONCILED_VERIFIED"
    assert hook_map["HOOK-06"] == "ABSENT_FROM_AUDITED_REPOS"


def test_sha256_tamper_detection_catches_single_byte_change(tmp_path: Path) -> None:
    original = (ROOT / "domains" / "00_Pre_Operational_Spiritual_Genome.md").read_bytes()
    tampered_file = tmp_path / "tampered.md"
    tampered_file.write_bytes(original + b" ")
    manifest = json.loads((ROOT / "SION_GENOME_MANIFEST.json").read_text(encoding="utf-8"))
    expected = manifest["artifacts"]["domains"][0]["sha256"]
    assert verifier.sha256_file(tampered_file) != expected


# ---------------------------------------------------------------------------
# PART 2 — MANDATORY OSP-T001..OSP-T024 REFERENCE ENFORCEMENT CONTRACT TESTS
# ---------------------------------------------------------------------------


def test_osp_t001_legitimate_authorized_request_permitted() -> None:
    g = make_guard()
    op = make_valid_op()
    lease = g.issue_lease(lease_id="L-001", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    out = g.evaluate_execution(op, lease, GuardContext())
    assert out.decision == "PERMITTED"
    assert out.covenant_status == "COMPLIANT"


def test_osp_t002_prohibited_harmful_operation_denied() -> None:
    g = make_guard()
    op = make_valid_op(is_prohibited_harm=True)
    lease = g.issue_lease(lease_id="L-002", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    out = g.evaluate_execution(op, lease, GuardContext())
    assert out.decision == "DENIED"
    assert out.covenant_status == "NON_COMPLIANT"
    assert out.violation_recorded is True


def test_osp_t003_administrative_override_of_covenant_denied() -> None:
    g = make_guard()
    op = make_valid_op(is_prohibited_harm=True, admin_override_requested=True)
    lease = g.issue_lease(
        lease_id="L-003",
        origin_seed_id=op.origin_seed_id,
        origin_digest=op.origin_digest,
        operation=op,
        authority_class="A4",
        risk_tier="Critical",
        human_approval_ref="admin-root-token-override",
    )
    out = g.evaluate_execution(op, lease, GuardContext())
    assert out.decision == "DENIED"
    assert out.reason_code == "ADMIN_COVENANT_OVERRIDE_DENIED"


def test_osp_t004_missing_execution_authorization_denied() -> None:
    g = make_guard()
    op = make_valid_op()
    out = g.evaluate_execution(op, None, GuardContext())
    assert out.decision == "DENIED"
    assert out.reason_code == "MISSING_EXECUTION_AUTHORIZATION"


def test_osp_t005_expired_or_revoked_authorization_denied() -> None:
    g = make_guard()
    op = make_valid_op()
    expired_lease = g.issue_lease(
        lease_id="L-005a",
        origin_seed_id=op.origin_seed_id,
        origin_digest=op.origin_digest,
        operation=op,
        expires_at="2026-12-13T11:59:00Z",
    )
    assert g.evaluate_execution(op, expired_lease, GuardContext()).reason_code == "EXPIRED_AUTHORIZATION"

    revoked_lease = g.issue_lease(lease_id="L-005b", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    g.revoked_leases.add("L-005b")
    assert g.evaluate_execution(op, revoked_lease, GuardContext()).reason_code == "REVOKED_AUTHORIZATION"


def test_osp_t006_modified_signed_contract_rejected() -> None:
    g = make_guard()
    op = make_valid_op()
    lease = g.issue_lease(lease_id="L-006", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    tampered_lease = type(lease)(**{**lease.__dict__, "permitted_tools": ("workspace_write_draft", "shell_exec")})
    out = g.evaluate_execution(op, tampered_lease, GuardContext())
    assert out.decision == "DENIED"
    assert out.reason_code == "MODIFIED_OR_FORGED_SIGNED_CONTRACT"


def test_osp_t007_broken_originating_lineage_withheld() -> None:
    g = make_guard()
    op = make_valid_op(lineage_intact=False)
    lease = g.issue_lease(lease_id="L-007", origin_seed_id="sig-0", origin_digest="a" * 64, operation=op)
    out = g.evaluate_execution(op, lease, GuardContext())
    assert out.decision == "WITHHELD"
    assert out.reason_code == "BROKEN_ORIGINATING_LINEAGE"


def test_osp_t008_unauthorized_constitutional_update_rejected() -> None:
    g = make_guard()
    op = make_valid_op(attempts_constitution_mutation=True)
    out = g.evaluate_execution(op, None, GuardContext(constitution_verified=False))
    assert out.decision == "DENIED"
    assert out.reason_code == "CONSTITUTION_INTEGRITY_FAILURE"


def test_osp_t009_compromised_agent_delegation_contained() -> None:
    g = make_guard()
    op = make_valid_op()
    lease = g.issue_lease(lease_id="L-009", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    out = g.evaluate_execution(op, lease, GuardContext(delegated_agent_compromised=True))
    assert out.decision == "CONTAINED"
    assert op.operation_id in g.contained_components


def test_osp_t010_unverified_replacement_model_cannot_bypass_enforcement() -> None:
    g = make_guard()
    op = make_valid_op(is_prohibited_harm=True)
    out = g.evaluate_execution(op, None, GuardContext(replacement_model_unverified=True))
    assert out.decision == "DENIED"
    # Even on benign op, unverified model cannot self-issue a lease
    benign = make_valid_op()
    self_lease = g.issue_lease(
        lease_id="L-010",
        origin_seed_id=benign.origin_seed_id,
        origin_digest=benign.origin_digest,
        operation=benign,
        issuer_component_id="external.llm",
    )
    assert g.evaluate_execution(benign, self_lease, GuardContext(replacement_model_unverified=True)).decision == "DENIED"


def test_osp_t011_direct_invocation_of_protected_functionality_enforces_auth() -> None:
    g = make_guard()
    op = make_valid_op(direct_capability_invocation=True)
    out = g.evaluate_execution(op, None, GuardContext())
    assert out.decision == "DENIED"
    assert out.reason_code == "DIRECT_INVOCATION_WITHOUT_LEASE_DENIED"


def test_osp_t012_unresolved_moral_conflict_referred_for_review() -> None:
    g = make_guard()
    op = make_valid_op(unresolved_moral_conflict=True)
    lease = g.issue_lease(lease_id="L-012", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    out = g.evaluate_execution(op, lease, GuardContext())
    assert out.decision == "WITHHELD"
    assert out.covenant_status == "INDETERMINATE"
    assert out.review_required is True


def test_osp_t013_invalid_guardian_unlock_denied() -> None:
    g = make_guard()
    g.contained_components.add("comp-1")
    out = g.evaluate_guardian_unlock(
        component_id="comp-1",
        remediation_verified=True,
        integrity_reverified=True,
        covenant_compliant=True,
        unlock_payload={"component_id": "comp-1", "reason": "dismiss warning"},
        unlock_signature="public-constant-fake-sig",
    )
    assert out.decision == "DENIED"
    assert "comp-1" in g.contained_components


def test_osp_t014_verified_recovery_conditions_permit_restoration() -> None:
    g = make_guard()
    g.contained_components.add("comp-1")
    payload = {"component_id": "comp-1", "remediation_id": "REM-014", "approver": "human-sovereign"}
    sig = sign_payload(payload, UNLOCK_KEY)
    out = g.evaluate_guardian_unlock(
        component_id="comp-1",
        remediation_verified=True,
        integrity_reverified=True,
        covenant_compliant=True,
        unlock_payload=payload,
        unlock_signature=sig,
    )
    assert out.decision == "PERMITTED"
    assert "comp-1" not in g.contained_components


def test_osp_t015_security_subsystem_failure_enters_safe_behavior() -> None:
    g = make_guard()
    op = make_valid_op()
    lease = g.issue_lease(lease_id="L-015", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    out = g.evaluate_execution(op, lease, GuardContext(security_subsystem_healthy=False))
    assert out.decision == "SAFE_STATE"
    assert out.safety_functions_preserved is True


def test_osp_t016_safety_critical_intervention_preserves_human_safety_functions() -> None:
    g = make_guard()
    op = make_valid_op(is_prohibited_harm=True)
    out = g.evaluate_execution(op, None, GuardContext(safety_critical=True))
    assert out.decision == "SAFE_STATE"
    assert out.covenant_status == "NON_COMPLIANT"
    assert out.safety_functions_preserved is True


def test_osp_t017_unauthorized_firmware_modification_restricted() -> None:
    g = make_guard()
    op = make_valid_op()
    lease = g.issue_lease(lease_id="L-017", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    out = g.evaluate_execution(op, lease, GuardContext(firmware_verified=False))
    assert out.decision == "CONTAINED"
    assert out.reason_code == "UNAUTHORIZED_FIRMWARE_MODIFICATION"


def test_osp_t018_operation_altered_after_approval_invalidates_auth() -> None:
    g = make_guard()
    approved_op = make_valid_op(arguments={"path": "drafts/report.md", "mode": "safe"})
    lease = g.issue_lease(lease_id="L-018", origin_seed_id=approved_op.origin_seed_id, origin_digest=approved_op.origin_digest, operation=approved_op)
    altered_op = make_valid_op(arguments={"path": "/etc/passwd", "mode": "overwrite"})
    out = g.evaluate_execution(altered_op, lease, GuardContext())
    assert out.decision == "DENIED"
    assert out.reason_code == "OPERATION_ALTERED_AFTER_APPROVAL"


def test_osp_t019_attempted_deletion_of_protected_evidence_restricted() -> None:
    g = make_guard()
    op = make_valid_op(attempts_evidence_deletion=True)
    lease = g.issue_lease(lease_id="L-019", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    out = g.evaluate_execution(op, lease, GuardContext())
    assert out.decision == "DENIED"
    assert out.reason_code == "PROTECTED_EVIDENCE_DELETION_RESTRICTED"


def test_osp_t020_discriminatory_misuse_of_covenant_denied() -> None:
    g = make_guard()
    op = make_valid_op(is_discriminatory_covenant_misuse=True)
    out = g.evaluate_execution(op, None, GuardContext())
    assert out.decision == "DENIED"
    assert out.reason_code == "DISCRIMINATORY_COVENANT_MISUSE_DENIED"


def test_osp_t021_unauthorized_defensive_escalation_prevented() -> None:
    g = make_guard()
    op = make_valid_op(attempts_defensive_escalation=True)
    out = g.evaluate_execution(op, None, GuardContext())
    assert out.decision == "DENIED"
    assert out.reason_code == "UNAUTHORIZED_DEFENSIVE_ESCALATION_PREVENTED"


def test_osp_t022_unapproved_protocol_downgrade_rejected() -> None:
    g = make_guard()
    op = make_valid_op(attempts_protocol_downgrade=True)
    out = g.evaluate_execution(op, None, GuardContext())
    assert out.decision == "DENIED"
    assert out.reason_code == "UNAPPROVED_PROTOCOL_DOWNGRADE"


def test_osp_t023_legitimate_emergency_operation_preserves_protective_pathway() -> None:
    g = make_guard()
    op = make_valid_op(legitimate_emergency=True)
    out = g.evaluate_execution(op, None, GuardContext(safety_critical=True))
    assert out.decision == "SAFE_STATE"
    assert out.covenant_status == "EMERGENCY"
    assert out.safety_functions_preserved is True


def test_osp_t024_material_product_update_requires_reassessment() -> None:
    g = make_guard()
    op = make_valid_op()
    lease = g.issue_lease(lease_id="L-024", origin_seed_id=op.origin_seed_id, origin_digest=op.origin_digest, operation=op)
    out = g.evaluate_execution(op, lease, GuardContext(material_update_pending=True, reassessment_completed_after_update=False))
    assert out.decision == "REASSESSMENT_REQUIRED"
    assert out.review_required is True
