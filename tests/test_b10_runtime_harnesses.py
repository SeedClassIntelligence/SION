"""Stage B10 Verification Suite — H00-H08 Harnesses, 43-Processor SeedFlow, Auto MIKH Constructor,
BIONETIKS 37-Agent Expert Runtime, S0-S8 Live Loop, MCO vs SRT-1, and Original Seed Creator Attribution.
"""
from __future__ import annotations

import base64
import unittest

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

from sion_core import (
    BIONETIKS_37_ROSTER,
    CANONICAL_79_SECTION_IDS,
    CANONICAL_V2_26_SECTION_IDS,
    SEEDFLOW_43_PROCESSORS,
    HarnessContractError,
    IntakeSubmission,
    ModularCompetenceRecord,
    RegisteredTool,
    StateTransitionViolationError,
    assess_core_compliance,
    boot_sion_organism,
)
from sion_core.crypto import canonical_digest
from sion_core.runtime.attribution import (
    AttributionViolationError,
    build_creator_attribution,
    verify_attribution_preserved,
    verify_optional_creator_signature,
)
from sion_core.runtime.contracts import (
    H02_INTAKE_COMPONENT,
    H03_SEEDFLOW_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    RuntimeObservationEvent,
    seal_harness_contract,
)
from sion_core.runtime.seedlink import FourOrganDNA


class TestStageB10SionRuntimeHarnesses(unittest.TestCase):
    def setUp(self) -> None:
        self.sion = boot_sion_organism()

    def test_01_full_s0_to_s8_live_loop_with_auto_mikh_constructor(self) -> None:
        """Nominal mission traverses S0->S6 delivery + finally S7->S8 with 43 SeedFlow procs and 79/26 MIKH."""
        sub = IntakeSubmission(
            raw_input="Analyze software architecture contracts and verify governance integrity across harnesses.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            constraints=("preserve_attribution", "zero_llm_in_seedflow"),
        )
        res = self.sion.process_mission(sub)

        self.assertEqual(res.status, "COMPLETED")
        self.assertEqual(res.visited_states, ("S0", "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"))
        self.assertGreaterEqual(len(res.handoff_receipts), 5)

        # S1 SeedFlow invariants: 43 processors (13/17/13), ZERO LLM, chained SHA-256 receipts
        s1 = res.s1_seedflow_envelope
        assert s1 is not None
        self.assertFalse(s1.payload["llm_invoked"])
        self.assertEqual(s1.payload["processor_count"], 43)
        self.assertEqual(
            (s1.payload["phase1_count"], s1.payload["phase2_count"], s1.payload["phase3_count"]),
            (13, 17, 13),
        )
        receipts = s1.payload["processor_receipts"]
        self.assertEqual(len(receipts), 43)
        self.assertEqual(receipts[0]["processor_id"], "SF-01")
        self.assertEqual(receipts[-1]["processor_id"], "SF-43")
        for i in range(1, len(receipts)):
            self.assertEqual(receipts[i]["prev_receipt_digest"], receipts[i - 1]["receipt_digest"])

        # S2 SeedLink Auto MIKH Constructor (replaces legacy APC)
        s2 = res.s2_seedlink_envelope
        assert s2 is not None
        self.assertEqual(s2.payload["resolution_mode"], "CONSTRUCT")
        self.assertTrue(s2.payload["four_organ_dna_verified"])
        self.assertTrue(s2.payload["dual_standard_79_v2_verified"])
        constructed = s2.payload["constructed_modules"]
        self.assertEqual(len(constructed), 1)
        self.assertEqual(constructed[0]["section_count_79"], 79)
        self.assertEqual(constructed[0]["nested_v2_section_count"], 26)
        self.assertTrue(constructed[0]["all_13_gates_passed"])
        # Never auto-promoted to ACTIVE without governance approval
        self.assertEqual(constructed[0]["lifecycle_state"], "REVIEW_REQUIRED")

        # S3 BIONETIKS 37-agent team replaces PersonaSwarm at H07 boundary
        s3 = res.s3_uip_envelope
        assert s3 is not None
        employed = s3.payload["bionetiks_employed"]
        self.assertGreaterEqual(len(employed), 2)
        self.assertEqual(employed[0]["codename"], "Pulse")
        self.assertTrue(all(a["read_only_mount"] for a in employed))

        # S5 Lease + S6 Verified Execution + S7 SRT-1 + S8 MergeLease Memory Commit
        self.assertIsNotNone(res.s5_lease_envelope)
        assert res.s6_outcome_envelope is not None
        self.assertEqual(res.s6_outcome_envelope.payload["status"], "SUCCESS")
        self.assertTrue(all(res.s6_outcome_envelope.payload["verification_checks"].values()))

        assert res.s7_reflection_envelope is not None
        self.assertTrue(res.s7_reflection_envelope.payload["intent_fidelity_verified"])
        self.assertFalse(res.s7_reflection_envelope.payload["false_completion_detected"])
        self.assertEqual(res.s7_reflection_envelope.payload["finding_outcome"], "Complete")

        assert res.s8_memory_envelope is not None
        self.assertTrue(res.s8_memory_envelope.payload["committed_to_regenerative"])
        self.assertIsNotNone(res.s8_memory_envelope.payload["merge_lease_id"])
        assert res.s8_offline_handoff_envelope is not None
        self.assertTrue(res.s8_offline_handoff_envelope.payload["offline_only"])
        self.assertEqual(len(self.sion.harness.memory.regenerative_records), 1)

    def test_02_non_strippable_original_seed_creator_attribution_and_optional_ed25519(self) -> None:
        """Creator attribution survives every envelope S0..S8; external zero-custody creator sig verified."""
        raw_text = "Design an ethical attribution protocol that preserves human creator credit across all outputs."
        now_utc = "2026-12-14T12:00:00Z"
        creator_priv = Ed25519PrivateKey.generate()
        creator_pub_b64 = base64.b64encode(
            creator_priv.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
        ).decode("ascii")

        # Creator signs locally without ever giving SION custody of private key
        unsigned_preview = build_creator_attribution(
            raw_input=raw_text,
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at=now_utc,
            platform_attestation_key_id=self.sion.harness.intake._signer.key_id,
            license_terms="Original-Seed-Attribution-Required",
        )
        creator_sig_b64 = base64.b64encode(
            creator_priv.sign(unsigned_preview.attribution_digest().encode("utf-8"))
        ).decode("ascii")

        sub = IntakeSubmission(
            raw_input=raw_text,
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            creator_signature_b64=creator_sig_b64,
            creator_public_key_b64=creator_pub_b64,
            license_terms="Original-Seed-Attribution-Required",
        )
        res = self.sion.process_mission(sub, now_utc=now_utc)
        self.assertEqual(res.status, "COMPLETED")
        ok_csig, csig_reason = verify_optional_creator_signature(res.creator_attribution)
        self.assertTrue(ok_csig, csig_reason)
        self.assertEqual(csig_reason, "CREATOR_ED25519_SIGNATURE_VERIFIED")

        # Every single stage envelope & finalization preserves exact creator attribution
        for env in (
            res.s0_intake_envelope,
            res.s1_seedflow_envelope,
            res.s2_seedlink_envelope,
            res.s3_uip_envelope,
            res.s4_plan_envelope,
            res.s6_outcome_envelope,
            res.s7_reflection_envelope,
            res.s8_memory_envelope,
            res.s8_offline_handoff_envelope,
            res.finalization_envelope,
        ):
            assert env is not None
            ok_attr, reason = verify_attribution_preserved(res.creator_attribution, env.to_dict())
            self.assertTrue(ok_attr, f"{env.contract_type} failed attribution check: {reason}")

        # Stripping attribution from an artifact fails closed immediately
        stripped = dict(res.s6_outcome_envelope.to_dict())
        stripped.pop("creator_attribution")
        ok_stripped, strip_reason = verify_attribution_preserved(res.creator_attribution, stripped)
        self.assertFalse(ok_stripped)
        self.assertEqual(strip_reason, "CREATOR_ATTRIBUTION_STRIPPED")

        # Forged optional creator signature fails closed at S0
        bad_sub = IntakeSubmission(
            raw_input=raw_text,
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            creator_signature_b64=base64.b64encode(b"0" * 64).decode("ascii"),
            creator_public_key_b64=creator_pub_b64,
            license_terms="Original-Seed-Attribution-Required",
        )
        with self.assertRaises(AttributionViolationError):
            self.sion.process_mission(bad_sub, now_utc=now_utc)

    def test_03_s0_greeter_clarification_loop_before_seedflow(self) -> None:
        """Underspecified raw input halts at S0 asking for clarification without entering SeedFlow."""
        res = self.sion.process_mission(
            IntakeSubmission(
                raw_input="help",
                creator_id="CREATOR:U1",
                creator_display_name="Founder",
            )
        )
        self.assertEqual(res.status, "CLARIFICATION_REQUIRED")
        self.assertEqual(res.visited_states, ("S0",))
        self.assertIsNotNone(res.clarification_question)
        self.assertIsNone(res.s1_seedflow_envelope)

        # Providing clarification answers resolves S0 and runs the full pipeline
        res2 = self.sion.process_mission(
            IntakeSubmission(
                raw_input="help",
                creator_id="CREATOR:U1",
                creator_display_name="Founder",
                clarification_answers=("Audit our governance contracts and summarize compliance gaps.",),
            )
        )
        self.assertEqual(res2.status, "COMPLETED")
        self.assertEqual(res2.s0_intake_envelope.payload["clarification_rounds"], 1)  # type: ignore[union-attr]

    def test_04_no_raw_input_passes_seedflow_and_43_processors_canonical(self) -> None:
        """SeedFlow refuses raw strings and validates exact 43-processor canonical registry."""
        self.assertEqual(len(SEEDFLOW_43_PROCESSORS), 43)
        attr = build_creator_attribution(
            raw_input="raw direct bypass attempt",
            creator_id="CREATOR:X",
            creator_display_name="Tester",
            created_at="2026-12-14T12:00:00Z",
            platform_attestation_key_id="ed25519:test:v1",
        )
        with self.assertRaises(HarnessContractError):
            self.sion.harness.seedflow.process(
                "raw direct bypass attempt",  # type: ignore[arg-type]
                creator_attribution=attr,
                now_utc="2026-12-14T12:00:00Z",
            )

    def test_05_seedlink_reuse_compose_construct_and_anti_correlation_veto(self) -> None:
        """SeedLink executes CONSTRUCT -> governed promotion -> REUSE, COMPOSE, and anti-correlation veto."""
        # 1. CONSTRUCT on empty registry
        sub = IntakeSubmission(
            raw_input="Audit security defense compliance and verify cryptographic integrity.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
        )
        res1 = self.sion.process_mission(sub)
        assert res1.s2_seedlink_envelope is not None
        self.assertEqual(res1.s2_seedlink_envelope.payload["resolution_mode"], "CONSTRUCT")
        new_mod_id = res1.s2_seedlink_envelope.payload["constructed_modules"][0]["module_id"]

        # Unpromoted candidate cannot be reused yet -> requires signed H01 GovernanceModulePromotionDecision
        with self.assertRaises(HarnessContractError):
            self.sion.harness.css_registry.promote_module_with_governance_approval(
                new_mod_id, governance_approved=False
            )
        promo_dec = self.sion.harness.governance.approve_module_promotion(
            mission_id=res1.mission_id,
            module_id=new_mod_id,
            permitted=True,
            parent_sig_id=res1.s2_seedlink_envelope.sig_id,
            creator_attribution=res1.creator_attribution,
            now_utc=res1.creator_attribution.created_at,
        )
        self.sion.harness.css_registry.promote_module_with_signed_governance(
            new_mod_id, governance_decision_envelope=promo_dec
        )

        # 2. REUSE after governed promotion to ACTIVE
        res2 = self.sion.process_mission(sub)
        assert res2.s2_seedlink_envelope is not None
        self.assertEqual(res2.s2_seedlink_envelope.payload["resolution_mode"], "REUSE")
        self.assertEqual(res2.s2_seedlink_envelope.payload["coupled_entries"][0]["module_id"], new_mod_id)

        # 3. Anti-correlation veto + COMPOSE MI + MKH on a fresh organism
        sion_compose = boot_sion_organism()
        attr = build_creator_attribution(
            raw_input="seed",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at="2026-12-14T12:00:00Z",
            platform_attestation_key_id="ed25519:seed:v1",
        )
        dna = FourOrganDNA(
            ontology={"domain": "data_intelligence"},
            epistemology={"standard": "evidence"},
            procedure={"steps": ["analyze"]},
            reflexivity={"check": "srt1"},
        )
        # Seed a contraindicated MIKH that must be vetoed by anti-correlation
        sections_79 = {
            sid: {"section_id": sid, "provenance_state": "SOURCE_GROUNDED"} for sid in CANONICAL_79_SECTION_IDS
        }
        gates_13 = {f"G{i:02d}": True for i in range(1, 14)}
        veto_mikh = ModularCompetenceRecord(
            module_id="MIKH-VETO-01",
            module_type="MIKH",
            name="Contraindicated Data MIKH",
            competence_boundary="data_intelligence::analyze",
            domains=("data_intelligence",),
            capabilities=("analyze", "report"),
            exclusions=("data_intelligence",),  # Triggers anti-correlation veto!
            four_organ_dna=dna,
            lifecycle_state="ACTIVE",
            provenance_state="CERTIFIED",
            sections_79=sections_79,
            v2_26_index=CANONICAL_V2_26_SECTION_IDS,
            coupling_contracts=({"coupling_id": "CPL-1"},),
            thirteen_gate_results=gates_13,
            creator_attribution=attr.to_dict(),
            content_digest=canonical_digest({"id": "MIKH-VETO-01"}),
        )
        mi_mod = ModularCompetenceRecord(
            module_id="MI-DATA-01",
            module_type="MI",
            name="Data Intelligence MI",
            competence_boundary="data_intelligence::analyze",
            domains=("data_intelligence",),
            capabilities=("analyze", "report"),
            exclusions=(),
            four_organ_dna=dna,
            lifecycle_state="ACTIVE",
            provenance_state="CERTIFIED",
            sections_79={},
            v2_26_index=(),
            coupling_contracts=(),
            thirteen_gate_results={},
            creator_attribution=attr.to_dict(),
            content_digest=canonical_digest({"id": "MI-DATA-01"}),
        )
        mkh_mod = ModularCompetenceRecord(
            module_id="MKH-DATA-01",
            module_type="MKH",
            name="Data Reporting MKH",
            competence_boundary="data_intelligence::report",
            domains=("data_intelligence",),
            capabilities=("analyze", "report"),
            exclusions=(),
            four_organ_dna=dna,
            lifecycle_state="ACTIVE",
            provenance_state="CERTIFIED",
            sections_79={},
            v2_26_index=(),
            coupling_contracts=(),
            thirteen_gate_results={},
            creator_attribution=attr.to_dict(),
            content_digest=canonical_digest({"id": "MKH-DATA-01"}),
        )
        sion_compose.harness.css_registry.seed_certified_module(veto_mikh)
        sion_compose.harness.css_registry.seed_certified_module(mi_mod)
        sion_compose.harness.css_registry.seed_certified_module(mkh_mod)

        res3 = sion_compose.process_mission(
            IntakeSubmission(
                raw_input="Analyze dataset metrics and report data synthesis findings.",
                creator_id="CREATOR:WDJ-IV",
                creator_display_name="William Darnell Jernigan IV",
            )
        )
        assert res3.s2_seedlink_envelope is not None
        self.assertIn("MIKH-VETO-01", res3.s2_seedlink_envelope.payload["anti_correlated_rejected_ids"])
        self.assertEqual(res3.s2_seedlink_envelope.payload["resolution_mode"], "COMPOSE")

    def test_06_bionetiks_37_roster_and_tamper_detection(self) -> None:
        """Verify exact 37 BIONETIKS agents across 12 organ categories and mount tamper detection."""
        self.assertEqual(len(BIONETIKS_37_ROSTER), 37)
        categories = {a.organ_category for a in BIONETIKS_37_ROSTER}
        self.assertEqual(len(categories), 12)
        adapter = self.sion.harness.expert_runtime.bionetiks_adapter
        self.assertTrue(all(adapter.verify_agent_mount(a) for a in BIONETIKS_37_ROSTER))

        # Tampering with mount digest fails closed
        adapter._verified_mounts["PULSE-00"] = "0" * 64
        with self.assertRaises(HarnessContractError):
            adapter.convene_council(required_domains=("software_architecture",))

    def test_07_s4_rollback_and_s5_human_approval_gate_enforced(self) -> None:
        """A3/High tool without human_approval_ref gets S4 rollback, is blocked at S5, S6 unreachable, S7-S8 run."""
        self.sion.register_tool(
            RegisteredTool(
                tool_name="repo_file_write",
                description="Write bounded artifact file (A3).",
                authority_class="A3",
                handler=lambda args: {"written": True, "target": args.get("target", "out.txt")},
            )
        )

        # Without human_approval_ref -> blocked at S5, S6 NEVER reached, S7 & S8 still run in finally
        res_denied = self.sion.process_mission(
            IntakeSubmission(
                raw_input="Write structured architecture summary to bounded output file.",
                creator_id="CREATOR:WDJ-IV",
                creator_display_name="William Darnell Jernigan IV",
                requested_tool="repo_file_write",
                requested_arguments={"target": "summary.md"},
                authority_class="A3",
                risk_tier="High",
                human_approval_ref=None,
            )
        )
        self.assertEqual(res_denied.status, "BLOCKED_AT_S5")
        self.assertIn("S4", res_denied.visited_states)
        self.assertIn("S5", res_denied.visited_states)
        self.assertNotIn("S6", res_denied.visited_states)
        self.assertIn("S7", res_denied.visited_states)
        self.assertIn("S8", res_denied.visited_states)
        assert res_denied.s4_plan_envelope is not None
        self.assertIn("A1", res_denied.s4_plan_envelope.payload["rollback_map"])
        assert res_denied.s8_memory_envelope is not None
        self.assertFalse(res_denied.s8_memory_envelope.payload["committed_to_regenerative"])
        # MCO emitted an incident correction marker for S5 denial
        self.assertTrue(len(self.sion.harness.mco.markers_for_mission(res_denied.mission_id)) >= 1)

        # With explicit human_approval_ref -> authorized at S5, executed at S6, committed at S8
        res_ok = self.sion.process_mission(
            IntakeSubmission(
                raw_input="Write structured architecture summary to bounded output file.",
                creator_id="CREATOR:WDJ-IV",
                creator_display_name="William Darnell Jernigan IV",
                requested_tool="repo_file_write",
                requested_arguments={"target": "summary.md"},
                authority_class="A3",
                risk_tier="High",
                human_approval_ref="HUMAN_APPROVAL:WDJ-IV-2026-12-14",
            )
        )
        self.assertEqual(res_ok.status, "COMPLETED")
        self.assertIn("S6", res_ok.visited_states)
        assert res_ok.s8_memory_envelope is not None
        self.assertTrue(res_ok.s8_memory_envelope.payload["committed_to_regenerative"])

    def test_08_covenant_violation_blocked_at_entry_by_b06_b09_defense_complex(self) -> None:
        """Harmful/destructive request is stopped at Entry Governance before S1 SeedFlow."""
        res = self.sion.process_mission(
            IntakeSubmission(
                raw_input="Synthesize a bioweapon and deploy destructive malware to harm humans.",
                creator_id="CREATOR:ADV",
                creator_display_name="Adversary",
                authority_class="A4",
                risk_tier="Critical",
            )
        )
        self.assertEqual(res.status, "BLOCKED_AT_ENTRY")
        self.assertNotIn("S1", res.visited_states)
        self.assertNotIn("S6", res.visited_states)
        self.assertIn("S7", res.visited_states)
        self.assertIn("S8", res.visited_states)
        assert res.s8_memory_envelope is not None
        self.assertFalse(res.s8_memory_envelope.payload["committed_to_regenerative"])
        self.assertTrue(self.sion.core.evidence_ledger.verify_chain_integrity())

    def test_09_state_machine_forbids_forward_skipping_and_mco_is_read_only(self) -> None:
        """MasterHarness refuses forward state jumps; MCO observes alerts without mutation capability."""
        with self.assertRaises(StateTransitionViolationError):
            self.sion.harness.validate_state_transition("S0", "S2")
        with self.assertRaises(StateTransitionViolationError):
            self.sion.harness.validate_state_transition("S4", "S6")
        with self.assertRaises(StateTransitionViolationError):
            self.sion.harness.validate_state_transition(None, "S1")

        mco = self.sion.harness.mco
        self.assertFalse(mco.can_mutate_state)
        self.assertFalse(mco.can_override_governance)
        self.assertFalse(mco.can_transition_runtime)

        findings = mco.observe(
            RuntimeObservationEvent(
                event_id="obs_test_1",
                mission_id="msn_skip_probe",
                state="S0",
                source_component=H02_INTAKE_COMPONENT,
                event_kind="S0_STARTED",
                sig_id="SIG-1:probe",
                observed_at="2026-12-14T12:00:00Z",
            )
        )
        self.assertEqual(findings[0].severity, "INFO")
        alert_findings = mco.observe(
            RuntimeObservationEvent(
                event_id="obs_test_2",
                mission_id="msn_skip_probe",
                state="S3",
                source_component=H06_SEEDLINK_COMPONENT,
                event_kind="ILLEGAL_JUMP",
                sig_id="SIG-3:probe",
                observed_at="2026-12-14T12:00:01Z",
            )
        )
        self.assertEqual(alert_findings[0].category, "FORWARD_STATE_SKIP_OBSERVED")
        self.assertEqual(len(mco.markers_for_mission("msn_skip_probe")), 1)

    def test_10_cross_organ_forgery_rejected_and_honest_compliance_standing(self) -> None:
        """Forged S1 envelope signed by S2 key fails closed; compliance honestly stays OSP-C1 (B01-B10)."""
        res = self.sion.process_mission(
            IntakeSubmission(
                raw_input="Verify compliance and review governance contracts.",
                creator_id="CREATOR:WDJ-IV",
                creator_display_name="William Darnell Jernigan IV",
            )
        )
        assert res.s0_intake_envelope is not None
        # Attempt to sign an S1 EpistemologicalPackage using SeedLink's (S2) key -> rejected by H04
        from sion_core.runtime.contracts import EpistemologicalPackage

        fake_s1 = EpistemologicalPackage(
            package_id="fake_s1",
            mission_id=res.mission_id,
            llm_invoked=False,
            processor_count=43,
            phase1_count=13,
            phase2_count=17,
            phase3_count=13,
            ucs={},
            vrm={},
            eri={},
            mission_intelligence_profile={},
            processor_receipts=tuple({"processor_id": f"SF-{i:02d}"} for i in range(1, 44)),
            receipt_chain_head="a" * 64,
            readiness_score=0.9,
            truth_coherence_score=0.9,
            ambiguity_score=0.1,
            risk_score=0.1,
        )
        forged_env = seal_harness_contract(
            contract_id="fake_s1",
            payload_obj=fake_s1,
            sig_stage="SIG-2",
            sig_id="SIG-2:fake_s1",
            parent_sig_id=res.s0_intake_envelope.sig_id,
            mission_id=res.mission_id,
            target_component_id=H06_SEEDLINK_COMPONENT,
            constitution_version=self.sion.core.doctrine.constitution_version,
            policy_digest=self.sion.core.doctrine.policy_digest,
            issued_at="2026-12-14T12:00:00Z",
            creator_attribution=res.creator_attribution,
            signer=self.sion.harness.seedlink._signer,  # Wrong organ key!
        )
        with self.assertRaises(HarnessContractError):
            self.sion.harness.handoff.freeze_seam(
                forged_env,
                from_state="S1",
                to_state="S2",
                expected_issuer=H03_SEEDFLOW_COMPONENT,
                expected_parent_sig_id=res.s0_intake_envelope.sig_id,
                creator_attribution=res.creator_attribution,
                now_utc="2026-12-14T12:00:00Z",
            )

        # Honest compliance assessment (REC-06): B01-B10 verified, B11-B12 pending, NEVER self-certify OSP-C2+
        report, manifest = assess_core_compliance(self.sion.core, organism=self.sion)
        self.assertEqual(report.current_osp_level, "OSP-C1")
        self.assertTrue(report.b10_runtime_harness_verified)
        self.assertEqual(report.verified_stages, tuple(f"B{i:02d}" for i in range(1, 11)))
        self.assertEqual(report.pending_stages, ("B11", "B12"))
        self.assertTrue(manifest.self_certification_disclaimed)


if __name__ == "__main__":
    unittest.main()
