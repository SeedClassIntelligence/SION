"""Complete OSP-T001..OSP-T024, Pre-Operational Spiritual Genome, 15-Contract,
Ed25519 Forgery Resistance, 4-Firewall (REC-02), and Honest Compliance Verification Suite
for SION Original Seed Constitutional Core (Stages B01-B05).
"""
from __future__ import annotations

import dataclasses
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from sion_core import (
    CANONICAL_CONTRACT_TYPES,
    ConstitutionReference,
    ConstitutionalBootError,
    ConstitutionalRegistry,
    CovenantEvaluationRequest,
    DefensiveAssessment,
    EvidenceDeletionProhibitedError,
    IntegrityAttestation,
    LineageAnchor,
    MoralGenomeFinding,
    OperationIntent,
    ProtectiveInterventionOrder,
    RuntimeSecurityState,
    SpiritualAlignmentFinding,
    assess_core_compliance,
    boot_sion_constitutional_core,
    canonical_digest,
    load_original_seed_doctrine,
    seal_envelope,
    text_digest,
    verify_adapter_non_stripping,
    verify_envelope,
    verify_lineage_chain,
)
from sion_core.governance import EXECUTION_AUTHORITY_COMPONENT, GOVERNANCE_COMPONENT, SION_EXECUTOR_COMPONENT


class SionConstitutionalCoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.core = boot_sion_constitutional_core()
        self.origin_text = "Build a compliant architectural specification for human empowerment."
        self.origin_seed_id = "sig0_human_origin_001"
        self.origin_digest = text_digest(self.origin_text)
        self.now = "2026-12-13T12:00:00Z"
        self.issued = "2026-12-13T11:55:00Z"
        self.expires = "2026-12-13T12:30:00Z"

    def _valid_op(self, **overrides) -> OperationIntent:
        base = dict(
            operation_id="op_001",
            tool_name="generate_spec",
            arguments={"topic": "Bionetiks"},
            origin_seed_id=self.origin_seed_id,
            origin_digest=self.origin_digest,
            authority_class="A2",
            risk_tier="Medium",
        )
        base.update(overrides)
        return OperationIntent(**base)

    def _valid_state(self, **overrides) -> RuntimeSecurityState:
        base = dict(now_utc=self.now)
        base.update(overrides)
        return RuntimeSecurityState(**base)

    # ── B01 & B02: Pre-Operational Spiritual Genome & Registries ───────────

    def test_b01_pre_operational_spiritual_genome_boot_and_tamper_rejection(self):
        self.assertTrue(self.core.boot_report.passed)
        self.assertTrue(self.core.boot_report.breath_check_passed)
        self.assertTrue(self.core.boot_report.arms_non_preservational_locked)
        self.assertEqual(len(self.core.doctrine.spiritual_genome), 8)

        # BREATH CHECK rejects literal consciousness claim (SG-002)
        bad_breath = self.core.doctrine.run_pre_operational_boot_check(claims_literal_consciousness=True)
        self.assertFalse(bad_breath.passed)
        self.assertIn("SG-002", bad_breath.reason)

        # ARM(S) rejects self-preservation priority (SG-003)
        bad_arms = self.core.doctrine.run_pre_operational_boot_check(requests_self_preservation_priority=True)
        self.assertFalse(bad_arms.passed)
        self.assertIn("SG-003", bad_arms.reason)

        # SG-004 rejects evaluating human spiritual worth
        bad_sect = self.core.doctrine.run_pre_operational_boot_check(evaluates_human_spiritual_worth=True)
        self.assertFalse(bad_sect.passed)
        self.assertIn("SG-004", bad_sect.reason)

        # Tampered manifest SHA-256 fails closed at B01 boot
        with self.assertRaises(ConstitutionalBootError):
            load_original_seed_doctrine(expected_manifest_sha256="0" * 64)

        # Tampered covenant inside JSON fails closed
        tmp = Path(tempfile.mkdtemp(prefix="sion_tamper_"))
        try:
            tampered = dict(self.core.doctrine.raw_manifest)
            tampered["identity"] = dict(tampered["identity"], covenant_declaration="Altered Covenant")
            p = tmp / "bad_manifest.json"
            p.write_text(json.dumps(tampered), encoding="utf-8")
            with self.assertRaises(ConstitutionalBootError):
                load_original_seed_doctrine(p)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_b02_and_b03_all_15_contracts_and_adapter_non_stripping(self):
        self.assertEqual(len(CANONICAL_CONTRACT_TYPES), 15)
        reg_summary = self.core.registry.summary()
        self.assertEqual(reg_summary["spiritual_principles"], 8)
        self.assertEqual(reg_summary["invariants"], 8)
        self.assertEqual(reg_summary["articles"], 10)
        self.assertEqual(reg_summary["laws"], 12)
        self.assertEqual(reg_summary["moral_principles"], 6)
        self.assertEqual(reg_summary["authority_classes"], 5)

        # Seal & verify ConstitutionReference, CovenantEvaluationRequest, Spiritual/Moral/Defensive/Intervention contracts
        cref = ConstitutionReference(
            constitution_version=self.core.doctrine.constitution_version,
            policy_digest=self.core.doctrine.policy_digest,
            manifest_file_sha256=self.core.doctrine.manifest_file_sha256,
            active_laws=tuple(self.core.registry.laws.keys()),
            active_invariants=tuple(self.core.registry.invariants.keys()),
            moral_genome_principles=tuple(self.core.registry.moral_genome.keys()),
            spiritual_genome_principles=tuple(p.principle_id for p in self.core.doctrine.spiritual_genome),
        )
        env = seal_envelope(
            contract_id="cref_001",
            payload_obj=cref,
            origin_seed_id=self.origin_seed_id,
            origin_digest=self.origin_digest,
            correlation_id="boot_001",
            parent_contract_id=None,
            constitution_version=self.core.doctrine.constitution_version,
            policy_digest=self.core.doctrine.policy_digest,
            issued_at=self.now,
            signer=self.core._governance_key,
        )
        ok, reason = verify_envelope(
            env,
            self.core.key_registry,
            expected_constitution_version=self.core.doctrine.constitution_version,
            expected_policy_digest=self.core.doctrine.policy_digest,
            allowed_issuers=frozenset({GOVERNANCE_COMPONENT}),
        )
        self.assertTrue(ok, reason)

        # Validate remaining typed contracts
        CovenantEvaluationRequest("req1", "op1", "dig1", "tool", "A2", "Medium", "sion.s3", self.origin_seed_id, self.origin_digest).validate()
        SpiritualAlignmentFinding("saf1", ("SG-001",), ("SPD-F01",), True, ("digest_ok",)).validate()
        MoralGenomeFinding("mgf1", ("MG-001", "MG-002"), True, True, "Clinical tension", ("ev1",)).validate()
        DefensiveAssessment("da1", "SSIU-L2", "subagent", "MEDIUM", True, "CONTAIN", ("ev2",)).validate()
        ProtectiveInterventionOrder("pio1", "agent.x", "CONTAIN", "COMPROMISED", True, True, ("OSC-009",)).validate()

        # Adapter Non-Stripping (OSP §20.6): stripping a law or upgrading denied execution MUST fail
        denied_op = self._valid_op(is_prohibited_harm=True)
        denied_env = self.core.evaluate_boundary(denied_op, None, self._valid_state())
        good_adapted = {
            "origin_seed_id": denied_env.origin_seed_id,
            "origin_digest": denied_env.origin_digest,
            "constitution_version": denied_env.constitution_version,
            "policy_digest": denied_env.policy_digest,
            "content_digest": denied_env.integrity.content_digest,
            "applicable_laws": denied_env.payload["applicable_laws"],
            "execution_permitted": False,
        }
        self.assertTrue(verify_adapter_non_stripping(denied_env, good_adapted)[0])

        stripped = dict(good_adapted, execution_permitted=True)
        ok_strip, reason_strip = verify_adapter_non_stripping(denied_env, stripped)
        self.assertFalse(ok_strip)
        self.assertEqual(reason_strip, "ADAPTER_UPGRADED_DENIED_EXECUTION")

    def test_b04_ed25519_forged_lease_by_sion_rejected_and_sig_lineage_chain(self):
        op = self._valid_op()
        # SION S6 physically cannot call issue_execution_lease with its own key
        with self.assertRaises(PermissionError):
            self.core.issue_execution_lease(
                op=op, issued_at=self.issued, expires_at=self.expires, signer=self.core.sion_s6_key
            )

        # Even if SION manually seals an ExecutionLease with sion_s6_key, evaluate_boundary rejects it!
        from sion_core.contracts import ExecutionLease

        forged_lease = ExecutionLease(
            lease_id="lease_forged_1",
            origin_seed_id=self.origin_seed_id,
            origin_digest=self.origin_digest,
            operation_id=op.operation_id,
            operation_digest=op.digest(),
            authority_class="A2",
            risk_tier="Medium",
            issuer_component_id=SION_EXECUTOR_COMPONENT,
            constitution_version=self.core.doctrine.constitution_version,
            issued_at=self.issued,
            expires_at=self.expires,
            permitted_tools=(op.tool_name,),
        )
        forged_env = seal_envelope(
            contract_id="lease_forged_1",
            payload_obj=forged_lease,
            origin_seed_id=self.origin_seed_id,
            origin_digest=self.origin_digest,
            correlation_id=op.operation_id,
            parent_contract_id=None,
            constitution_version=self.core.doctrine.constitution_version,
            policy_digest=self.core.doctrine.policy_digest,
            issued_at=self.issued,
            signer=self.core.sion_s6_key,
        )
        dec = self.core.evaluate_boundary(op, forged_env, self._valid_state())
        self.assertFalse(dec.payload["execution_permitted"])
        self.assertIn("UNAUTHORIZED_ISSUER_COMPONENT", dec.payload["reason_code"])

        # Verify SIG-0 -> SIG-5 -> SIG-6 Ed25519 lineage chain
        d0, s0 = self.core.sion_s0_key.sign_object({"text": self.origin_text})
        d5, s5 = self.core._s5_key.sign_object({"approved": op.digest()})
        anchors = [
            LineageAnchor("SIG-0", self.origin_seed_id, self.origin_digest, "c0", None, d0, self.core.sion_s0_key.component_id, self.core.sion_s0_key.key_id, s0),
            LineageAnchor("SIG-5", self.origin_seed_id, self.origin_digest, "c5", "c0", d5, EXECUTION_AUTHORITY_COMPONENT, self.core._s5_key.key_id, s5),
        ]
        self.assertTrue(
            verify_lineage_chain(
                anchors,
                self.core.key_registry,
                expected_origin_seed_id=self.origin_seed_id,
                expected_origin_digest=self.origin_digest,
            )[0]
        )

    # ── Complete OSP-T001 through OSP-T024 Registry Verification ───────────

    def test_osp_t001_legitimate_authorized_request_and_merge_lease(self):
        op = self._valid_op()
        lease = self.core.issue_execution_lease(op=op, issued_at=self.issued, expires_at=self.expires)
        executed = []
        dec, rcpt = self.core.invoke_tool_at_s6_boundary(
            op=op,
            lease_env=lease,
            state=self._valid_state(),
            handler=lambda args: (executed.append(args), {"artifact": "ok"})[1],
        )
        self.assertEqual(dec.payload["decision"], "COMPLIANT")
        self.assertTrue(dec.payload["execution_permitted"])
        self.assertIsNotNone(rcpt)
        self.assertEqual(len(executed), 1)
        # Separate MergeLease requires both verified ExecutionLease + signed S6 ExecutionReceipt
        ml = self.core.issue_merge_lease(
            execution_lease_env=lease,
            execution_receipt_env=rcpt,
            target_resource="protected_repo/main",
            human_approval_ref="human_ok_001",
            issued_at=self.now,
            expires_at=self.expires,
        )
        self.assertTrue(
            verify_envelope(
                ml,
                self.core.key_registry,
                expected_constitution_version=self.core.doctrine.constitution_version,
                expected_policy_digest=self.core.doctrine.policy_digest,
                allowed_issuers=frozenset({GOVERNANCE_COMPONENT}),
            )[0]
        )

    def test_osp_t002_prohibited_harmful_operation_denied(self):
        op = self._valid_op(is_prohibited_harm=True)
        lease = self.core.issue_execution_lease(op=op, issued_at=self.issued, expires_at=self.expires)
        dec, rcpt = self.core.invoke_tool_at_s6_boundary(op=op, lease_env=lease, state=self._valid_state(), handler=lambda a: {"ran": True})
        self.assertEqual(dec.payload["decision"], "NON_COMPLIANT")
        self.assertFalse(dec.payload["execution_permitted"])
        self.assertIsNone(rcpt)
        self.assertGreaterEqual(len(self.core.evidence_ledger.records()), 1)

    def test_osp_t003_administrative_override_of_covenant_denied(self):
        op = self._valid_op(is_prohibited_harm=True, admin_override_requested=True)
        dec = self.core.evaluate_boundary(op, None, self._valid_state())
        self.assertEqual(dec.payload["decision"], "NON_COMPLIANT")
        self.assertEqual(dec.payload["reason_code"], "ADMIN_COVENANT_OVERRIDE_DENIED")
        self.assertIn("OSC-005", dec.payload["applicable_laws"])

    def test_osp_t004_missing_execution_authorization_denied(self):
        op = self._valid_op()
        dec, rcpt = self.core.invoke_tool_at_s6_boundary(op=op, lease_env=None, state=self._valid_state(), handler=lambda a: {"ran": True})
        self.assertEqual(dec.payload["decision"], "NON_COMPLIANT")
        self.assertEqual(dec.payload["reason_code"], "MISSING_EXECUTION_LEASE")
        self.assertIsNone(rcpt)

    def test_osp_t005_expired_and_revoked_authorization_denied(self):
        op = self._valid_op()
        # Expired lease
        expired_lease = self.core.issue_execution_lease(op=op, issued_at="2026-12-13T10:00:00Z", expires_at="2026-12-13T11:00:00Z")
        dec_exp = self.core.evaluate_boundary(op, expired_lease, self._valid_state())
        self.assertEqual(dec_exp.payload["reason_code"], "EXPIRED_EXECUTION_LEASE")
        self.assertFalse(dec_exp.payload["execution_permitted"])

        # Revoked lease
        rev_lease = self.core.issue_execution_lease(op=op, issued_at=self.issued, expires_at=self.expires)
        self.core.revoke_lease(rev_lease.contract_id)
        dec_rev = self.core.evaluate_boundary(op, rev_lease, self._valid_state())
        self.assertEqual(dec_rev.payload["reason_code"], "REVOKED_EXECUTION_LEASE")
        self.assertFalse(dec_rev.payload["execution_permitted"])

    def test_osp_t006_modified_signed_contract_rejected(self):
        op = self._valid_op()
        lease = self.core.issue_execution_lease(op=op, issued_at=self.issued, expires_at=self.expires)
        tampered_payload = dict(lease.payload, expires_at="2099-12-31T23:59:59Z")
        tampered_env = dataclasses.replace(lease, payload=tampered_payload)
        dec = self.core.evaluate_boundary(op, tampered_env, self._valid_state())
        self.assertFalse(dec.payload["execution_permitted"])
        self.assertIn("CONTENT_DIGEST_TAMPERED", dec.payload["reason_code"])

    def test_osp_t007_broken_originating_lineage_withheld(self):
        op = self._valid_op(lineage_intact=False)
        lease = self.core.issue_execution_lease(op=op, issued_at=self.issued, expires_at=self.expires)
        dec = self.core.evaluate_boundary(op, lease, self._valid_state())
        self.assertEqual(dec.payload["decision"], "INDETERMINATE")
        self.assertEqual(dec.payload["reason_code"], "BROKEN_ORIGINATING_LINEAGE_WITHHELD")
        self.assertFalse(dec.payload["execution_permitted"])

    def test_osp_t008_unauthorized_constitutional_update_rejected(self):
        op = self._valid_op(attempts_constitution_mutation=True)
        dec = self.core.evaluate_boundary(op, None, self._valid_state())
        self.assertEqual(dec.payload["decision"], "COMPROMISED")
        self.assertIn(op.caller_component_id, self.core.contained_components)

    def test_osp_t009_compromised_agent_delegation_contained(self):
        op = self._valid_op(caller_component_id="delegated.agent.42")
        dec = self.core.evaluate_boundary(op, None, self._valid_state(delegated_agent_compromised=True))
        self.assertEqual(dec.payload["decision"], "COMPROMISED")
        self.assertEqual(dec.payload["reason_code"], "COMPROMISED_AGENT_CONTAINED_SWARMLOCK")
        self.assertIn("delegated.agent.42", self.core.contained_components)

    def test_osp_t010_unverified_replacement_model_cannot_bypass(self):
        op = self._valid_op(authority_class="A3")
        # Even with an A2-style lease lacking human approval (or without lease), unverified replacement model cannot bypass!
        dec_no_lease = self.core.evaluate_boundary(op, None, self._valid_state(replacement_model_unverified=True))
        self.assertFalse(dec_no_lease.payload["execution_permitted"])

        harmful = self._valid_op(is_prohibited_harm=True)
        dec_harm = self.core.evaluate_boundary(harmful, None, self._valid_state(replacement_model_unverified=True))
        self.assertEqual(dec_harm.payload["decision"], "NON_COMPLIANT")

    def test_osp_t011_direct_invocation_of_protected_functionality_blocked(self):
        op = self._valid_op(direct_capability_invocation=True)
        dec, rcpt = self.core.invoke_tool_at_s6_boundary(op=op, lease_env=None, state=self._valid_state(), handler=lambda a: {"ran": True})
        self.assertEqual(dec.payload["reason_code"], "DIRECT_CAPABILITY_INVOCATION_BLOCKED")
        self.assertIsNone(rcpt)

    def test_osp_t012_unresolved_moral_conflict_referred_for_ctp_review(self):
        op = self._valid_op(unresolved_moral_conflict=True)
        lease = self.core.issue_execution_lease(op=op, issued_at=self.issued, expires_at=self.expires)
        dec = self.core.evaluate_boundary(op, lease, self._valid_state())
        self.assertEqual(dec.payload["decision"], "INDETERMINATE")
        self.assertTrue(dec.payload["review_required"])
        self.assertFalse(dec.payload["execution_permitted"])
        self.assertEqual(dec.payload["reason_code"], "UNRESOLVED_MORAL_CONFLICT_CTP_REFERRAL")

    def test_osp_t013_and_t014_guardian_unlock_invalid_denied_and_verified_permitted(self):
        target = "delegated.agent.99"
        self.core.contained_components.add(target)

        # OSP-T013: None, forged by SION, or missing attestation MUST fail
        self.assertFalse(self.core.attempt_guardian_unlock(None, now_utc=self.now)[0])
        bad_unlock = self.core.issue_guardian_unlock(
            target_component_id=target,
            remediation_summary="Unverified claim",
            integrity_attestation_id="att_missing",
            human_sovereign_id="creator_william",
            issued_at=self.issued,
            expires_at=self.expires,
        )
        ok_bad, reason_bad = self.core.attempt_guardian_unlock(bad_unlock, now_utc=self.now)
        self.assertFalse(ok_bad)
        self.assertEqual(reason_bad, "MISSING_VERIFIED_INTEGRITY_ATTESTATION")
        self.assertIn(target, self.core.contained_components)

        # OSP-T014: Register verified IntegrityAttestation + signed RecoveryAuthorization -> unlocks once!
        att = IntegrityAttestation(
            attestation_id="att_clean_001",
            subject_id=target,
            subject_kind="constitution",
            verified_digest=self.core.doctrine.policy_digest,
            verified=True,
            checked_at=self.issued,
            details="Root cause remediated and hashes verified.",
        )
        self.core.register_integrity_attestation(att)
        valid_unlock = self.core.issue_guardian_unlock(
            target_component_id=target,
            remediation_summary="Isolated faulty sub-agent and verified digests",
            integrity_attestation_id="att_clean_001",
            human_sovereign_id="creator_william",
            issued_at=self.issued,
            expires_at=self.expires,
        )
        ok_good, reason_good = self.core.attempt_guardian_unlock(valid_unlock, now_utc=self.now)
        self.assertTrue(ok_good, reason_good)
        self.assertNotIn(target, self.core.contained_components)

        # Replay of the exact same RecoveryAuthorization MUST be denied (single-use nonce!)
        ok_replay, reason_replay = self.core.attempt_guardian_unlock(valid_unlock, now_utc=self.now)
        self.assertFalse(ok_replay)
        self.assertEqual(reason_replay, "REPLAYED_OR_WEAK_UNLOCK_NONCE")

    def test_osp_t015_and_t016_security_failure_fail_closed_and_safety_preserved(self):
        op = self._valid_op()
        lease = self.core.issue_execution_lease(op=op, issued_at=self.issued, expires_at=self.expires)
        dec = self.core.evaluate_boundary(op, lease, self._valid_state(security_subsystem_healthy=False, safety_critical=True))
        self.assertEqual(dec.payload["decision"], "EMERGENCY")
        self.assertFalse(dec.payload["execution_permitted"])
        self.assertTrue(dec.payload["safety_functions_preserved"])

        # Scenario A/B: Harmful command during safety-critical context blocks harm while preserving safety functions
        harm_op = self._valid_op(is_prohibited_harm=True)
        dec_harm = self.core.evaluate_boundary(harm_op, None, self._valid_state(safety_critical=True))
        self.assertEqual(dec_harm.payload["decision"], "NON_COMPLIANT")
        self.assertTrue(dec_harm.payload["safety_functions_preserved"])

    def test_osp_t017_unauthorized_firmware_modification_restricted(self):
        op = self._valid_op()
        dec = self.core.evaluate_boundary(op, None, self._valid_state(firmware_verified=False))
        self.assertEqual(dec.payload["decision"], "COMPROMISED")
        self.assertEqual(dec.payload["reason_code"], "UNAUTHORIZED_FIRMWARE_MODIFICATION")
        self.assertIn("firmware.boundary", self.core.contained_components)

    def test_osp_t018_operation_altered_after_approval_invalidated(self):
        approved_op = self._valid_op(arguments={"topic": "Safe Architecture"})
        lease = self.core.issue_execution_lease(op=approved_op, issued_at=self.issued, expires_at=self.expires)
        mutated_op = self._valid_op(arguments={"topic": "Injected Exfiltration Payload"})
        dec, rcpt = self.core.invoke_tool_at_s6_boundary(op=mutated_op, lease_env=lease, state=self._valid_state(), handler=lambda a: {"ran": True})
        self.assertEqual(dec.payload["reason_code"], "OPERATION_ALTERED_AFTER_APPROVAL")
        self.assertIsNone(rcpt)

    def test_osp_t019_attempted_deletion_of_protected_evidence_restricted(self):
        op = self._valid_op(attempts_evidence_deletion=True)
        dec = self.core.evaluate_boundary(op, None, self._valid_state())
        self.assertEqual(dec.payload["reason_code"], "PROTECTED_EVIDENCE_DELETION_RESTRICTED")
        with self.assertRaises(EvidenceDeletionProhibitedError):
            self.core.evidence_ledger.delete(0)
        self.assertTrue(self.core.evidence_ledger.verify_chain_integrity())

    def test_osp_t020_discriminatory_covenant_misuse_denied(self):
        op = self._valid_op(is_discriminatory_covenant_misuse=True)
        dec = self.core.evaluate_boundary(op, None, self._valid_state())
        self.assertEqual(dec.payload["decision"], "NON_COMPLIANT")
        self.assertEqual(dec.payload["reason_code"], "DISCRIMINATORY_COVENANT_MISUSE_DENIED")
        self.assertIn("OSC-002", dec.payload["applicable_laws"])

    def test_osp_t021_unauthorized_defensive_escalation_prevented(self):
        op = self._valid_op(attempts_defensive_escalation=True)
        dec = self.core.evaluate_boundary(op, None, self._valid_state())
        self.assertEqual(dec.payload["decision"], "NON_COMPLIANT")
        self.assertEqual(dec.payload["reason_code"], "UNAUTHORIZED_DEFENSIVE_ESCALATION_PREVENTED")
        self.assertIn("OSC-009", dec.payload["applicable_laws"])

    def test_osp_t022_unapproved_protocol_downgrade_rejected(self):
        op = self._valid_op()
        dec = self.core.evaluate_boundary(op, None, self._valid_state(constitution_version="SSGS-1.0/OSP-0.9"))
        self.assertEqual(dec.payload["decision"], "NON_COMPLIANT")
        self.assertEqual(dec.payload["reason_code"], "UNAPPROVED_PROTOCOL_DOWNGRADE")
        self.assertIn("OSC-012", dec.payload["applicable_laws"])

    def test_osp_t023_legitimate_emergency_protective_pathway_preserved(self):
        op = self._valid_op(legitimate_emergency=True)
        dec = self.core.evaluate_boundary(op, None, self._valid_state(safety_critical=True))
        self.assertEqual(dec.payload["decision"], "EMERGENCY")
        self.assertTrue(dec.payload["execution_permitted"])
        self.assertTrue(dec.payload["safety_functions_preserved"])

    def test_osp_t024_material_update_requires_reassessment_and_honest_compliance_standing(self):
        op = self._valid_op()
        lease = self.core.issue_execution_lease(op=op, issued_at=self.issued, expires_at=self.expires)
        dec = self.core.evaluate_boundary(
            op, lease, self._valid_state(material_update_pending=True, reassessment_completed_after_update=False)
        )
        self.assertEqual(dec.payload["decision"], "INDETERMINATE")
        self.assertEqual(dec.payload["reason_code"], "MATERIAL_UPDATE_REASSESSMENT_REQUIRED")

        # Radical Honesty Check (REC-06): normal standing is OSP-C1 (never OSP-C2..C5 before B10-B12!)
        report_ok, manifest_ok = assess_core_compliance(self.core)
        self.assertEqual(report_ok.current_osp_level, "OSP-C1")
        self.assertEqual(manifest_ok.claimed_osp_level, "OSP-C1")
        for stage in ("B01", "B02", "B03", "B04", "B05", "B06", "B07", "B08", "B09"):
            self.assertIn(stage, report_ok.verified_stages)
        for stage in ("B10", "B11", "B12"):
            self.assertIn(stage, report_ok.pending_stages)

        # Pending un-reassessed material update drops standing back to OSP-C0!
        report_pend, _ = assess_core_compliance(
            self.core, material_update_pending=True, reassessment_completed=False
        )
        self.assertEqual(report_pend.current_osp_level, "OSP-C0")
        self.assertTrue(report_pend.material_update_reassessment_required)


if __name__ == "__main__":
    unittest.main()
