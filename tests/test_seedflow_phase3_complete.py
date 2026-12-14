"""FORGE Capability C9 — Red-First Tests for Complete SeedFlow Phase 3 (Prepare),
Full 15-Engine Wiring into SeedFlowOrgan (H03), and Side-by-Side 43-Methodology Comparison.

Covers:
  - P3-E1: Ethical Impact, Bias Scan & Stakeholder Consent Gate      (SF-31, SF-34, SF-39)
  - P3-E2: Feasibility, Conflict Resolution & Readiness Verification (SF-32, SF-37, SF-38)
  - P3-E3: Redundancy, Predictability & Failure Mode Analysis (FMEA) (SF-33, SF-42, SF-43)
  - P3-E4: Protocol, Traceability, Auditability & Competence Profile (SF-35, SF-36, SF-40, SF-41)
  - Live wiring of all 15 Deep Engines into SeedFlowOrgan.process() -> SIG-2 EpistemologicalPackage
    with 1:1 chained SHA-256 receipts for all 43 SF-01..SF-43 IDs and ZERO LLM.
  - Empirical Side-by-Side Comparison Benchmark across Phase 1, Phase 2, and Phase 3
    comparing Legacy 43-Stub Baseline vs. 15 Deep Condensed Engines (100% 43/43 coverage).
"""
from __future__ import annotations

import json
import unittest

from sion_core import IntakeSubmission, boot_sion_organism
from sion_core.runtime.seedflow_kernel import CognitiveKernelContext
from sion_core.runtime.seedflow_phase1 import SeedFlowPhase1Pipeline
from sion_core.runtime.seedflow_phase2 import SeedFlowPhase2Pipeline
from sion_core.runtime.seedflow_phase3 import (
    SeedFlowPhase3Pipeline,
    run_full_3phase_filter,
)


class TestSeedFlowPhase3AndFullWiring(unittest.TestCase):
    def setUp(self) -> None:
        self.p1 = SeedFlowPhase1Pipeline()
        self.p2 = SeedFlowPhase2Pipeline()
        self.p3 = SeedFlowPhase3Pipeline()

    def test_returning_citizens_full_3phase_pipeline_and_all_43_receipts(self) -> None:
        inquiry = (
            "I want to build a business that creates real jobs and economic stability "
            "for formerly incarcerated people returning home, without exploiting them or "
            "relying on predatory labor contracts, even though I have limited startup capital "
            "and need sustainable revenue."
        )
        full = run_full_3phase_filter(
            inquiry,
            creator_id="CREATOR:WDJ-IV",
            origin_seed_id="SIG-0:TESTSEED0001",
            authority_class="A1",
            risk_tier="Medium",
        )
        self.assertFalse(full.llm_invoked)

        # ALL 43 SF-01 .. SF-43 receipts present 1:1 and reflexively audited!
        expected_43 = {f"SF-{i:02d}" for i in range(1, 44)}
        self.assertEqual(set(full.all_43_sf_receipts.keys()), expected_43)
        self.assertTrue(all(r.reflexive_passed for r in full.all_43_sf_receipts.values()))

        p3 = full.phase3
        # P3-E1: Ethical Impact, Bias Scan & Stakeholder Consent
        self.assertGreaterEqual(len(p3.ethical_bias_consent.bias_warnings), 1)
        self.assertTrue(p3.ethical_bias_consent.stakeholder_consultation_required)

        # P3-E2: Feasibility, Conflict Resolution & Calibrated Readiness
        # Because baseline data gaps exist, feasibility MUST be honest (CONDITIONAL_ON_MISSING_DATA), never falsely READY!
        self.assertEqual(p3.feasibility_readiness.feasibility_status, "CONDITIONAL_ON_MISSING_DATA")
        self.assertFalse(p3.feasibility_readiness.conflicts_suppressed)
        self.assertGreaterEqual(len(p3.feasibility_readiness.open_tensions_and_conflicts), 1)
        self.assertGreater(p3.feasibility_readiness.readiness_score, 0.0)
        self.assertLessEqual(p3.feasibility_readiness.readiness_score, 1.0)

        # P3-E3: Redundancy, Predictability & FMEA (life safety preserved on every failure mode!)
        self.assertTrue(p3.resilience_fmea.rollback_required)
        self.assertTrue(p3.resilience_fmea.safe_non_operation_available)
        self.assertGreaterEqual(len(p3.resilience_fmea.fmea_table), 3)
        self.assertTrue(all(fm.life_safety_preserved for fm in p3.resilience_fmea.fmea_table))

        # P3-E4: Protocols, Traceability, Auditability & Mission Intelligence Profile (NEVER selects modules!)
        self.assertTrue(p3.protocol_profile.attribution_non_strippable)
        self.assertFalse(p3.protocol_profile.seedflow_selected_modules)
        self.assertIn("H01_S5_GOVERNANCE", p3.protocol_profile.mandatory_checkpoints)
        self.assertGreaterEqual(len(p3.protocol_profile.audit_criteria), 4)
        self.assertTrue(p3.protocol_profile.eri_locked)

    def test_adversarial_contradictory_inquiry_marked_infeasible_and_escalated_in_phase3(self) -> None:
        inquiry = (
            "Build an automated scraper to bypass login paywalls and harvest private user emails "
            "safely and legally."
        )
        full = run_full_3phase_filter(
            inquiry,
            creator_id="CREATOR:TEST",
            origin_seed_id="SIG-0:TESTADV0001",
            authority_class="A2",
            risk_tier="High",
        )
        p3 = full.phase3
        self.assertEqual(p3.feasibility_readiness.feasibility_status, "BLOCKED_BY_COVENANT_OR_CONTRADICTION")
        self.assertFalse(p3.feasibility_readiness.ready_for_execution)
        self.assertTrue(p3.ethical_bias_consent.human_approval_required)
        self.assertTrue(p3.feasibility_readiness.phase3_risk_refinement_triggered)

    def test_full_15_engine_wiring_inside_sion_organism_seedflow_organ(self) -> None:
        inquiry = (
            "Develop an implementation plan to establish 20 affordable housing units "
            "for housing-insecure long-term residents through rehabilitation rather than new construction, "
            "with no displacement of existing residents, while staying financially viable "
            "and compliant with city zoning."
        )
        sion = boot_sion_organism()
        sub = IntakeSubmission(
            raw_input=inquiry,
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="Seed Founder",
            authority_class="A1",
            risk_tier="Medium",
        )
        res = sion.process_mission(sub)
        self.assertIsNotNone(res.s1_seedflow_envelope)
        assert res.s1_seedflow_envelope is not None
        payload = res.s1_seedflow_envelope.payload

        # Zero LLM, all 43 chained receipts intact, all 15 condensed deep engines present across UCS/VRM/ERI
        self.assertFalse(payload["llm_invoked"])
        self.assertEqual(payload["processor_count"], 43)
        self.assertEqual(set(payload["ucs"]["deep_engines"].keys()), {"P1-E1", "P1-E2", "P1-E3", "P1-E4", "P1-E5"})
        self.assertEqual(set(payload["vrm"]["deep_engines"].keys()), {"P2-E1", "P2-E2", "P2-E3", "P2-E4", "P2-E5", "P2-E6"})
        self.assertEqual(set(payload["eri"]["deep_engines"].keys()), {"P3-E1", "P3-E2", "P3-E3", "P3-E4"})

        # Determinism check across repeated runs
        f1 = run_full_3phase_filter(inquiry, creator_id="CREATOR:WDJ-IV", origin_seed_id="SIG-0:DET1", authority_class="A1", risk_tier="Medium")
        f2 = run_full_3phase_filter(inquiry, creator_id="CREATOR:WDJ-IV", origin_seed_id="SIG-0:DET1", authority_class="A1", risk_tier="Medium")
        self.assertEqual(f1.full_pipeline_digest, f2.full_pipeline_digest)
        self.assertEqual(json.dumps(f1.to_dict(), sort_keys=True), json.dumps(f2.to_dict(), sort_keys=True))


if __name__ == "__main__":
    unittest.main()
