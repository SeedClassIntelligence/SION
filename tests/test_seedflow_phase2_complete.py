"""FORGE Capability C8 — Red-First Tests for Complete SeedFlow Phase 2 (Reason).

Covers all 6 condensed Phase-2 engines (1:1 traceable to SF-14 .. SF-30 -> VRM):
  - P2-E1: Root Causes, System Dynamics & Feedback Loops      (SF-15, SF-19, SF-20)
  - P2-E2: Scenarios, Risk & Pre-Mortem Stress-Test           (SF-14, SF-16, SF-30)
  - P2-E3: Opportunities, SWOT, Options & Innovation          (SF-17, SF-18, SF-21, SF-27)
  - P2-E4: Decision Criteria & Non-Scalar Evaluation          (SF-22, SF-23)
  - P2-E5: Resource Mapping & Constrained Optimization        (SF-24, SF-25)
  - P2-E6: Synthesis, Sequencing & Action Playbook -> VRM     (SF-26, SF-28, SF-29)
"""
from __future__ import annotations

import json
import unittest

from sion_core.runtime.seedflow_kernel import CognitiveKernelContext
from sion_core.runtime.seedflow_phase1 import SeedFlowPhase1Pipeline
from sion_core.runtime.seedflow_phase2 import SeedFlowPhase2Pipeline


class TestSeedFlowPhase2Complete(unittest.TestCase):
    def setUp(self) -> None:
        self.p1 = SeedFlowPhase1Pipeline()
        self.p2 = SeedFlowPhase2Pipeline()

    def test_returning_citizens_full_phase2_vrm(self) -> None:
        inquiry = (
            "I want to build a business that creates real jobs and economic stability "
            "for formerly incarcerated people returning home, without exploiting them or "
            "relying on predatory labor contracts, even though I have limited startup capital "
            "and need sustainable revenue."
        )
        ctx = CognitiveKernelContext.create(inquiry)
        p1_out = self.p1.run(ctx, creator_id="CREATOR:WDJ-IV", authority_class="A1", risk_tier="Medium")
        p2_out = self.p2.run(ctx, p1_out)

        self.assertFalse(p2_out.llm_invoked)
        expected_sfs = {f"SF-{i:02d}" for i in range(14, 31)}
        self.assertEqual(set(p2_out.all_sf_receipts.keys()), expected_sfs)
        self.assertTrue(all(r.reflexive_passed for r in p2_out.all_sf_receipts.values()))

        # P2-E1: Root causes, system dynamics & feedback loops (with damping controls on runaway risks)
        self.assertGreaterEqual(len(p2_out.causal_dynamics.root_drivers), 2)
        self.assertTrue(any(lp.loop_type == "REINFORCING" for lp in p2_out.causal_dynamics.feedback_loops))
        self.assertTrue(any(lp.loop_type == "BALANCING" for lp in p2_out.causal_dynamics.feedback_loops))
        for lp in p2_out.causal_dynamics.feedback_loops:
            if lp.loop_type == "REINFORCING" and lp.runaway_risk:
                self.assertTrue(lp.damping_control)

        # P2-E2: Nominal/Degraded/Adversarial scenarios, Risk register & Backward Pre-Mortem
        scen_kinds = {s.scenario_type for s in p2_out.scenarios_risk_premortem.scenarios}
        self.assertEqual(scen_kinds, {"NOMINAL", "DEGRADED", "ADVERSARIAL"})
        self.assertGreaterEqual(len(p2_out.scenarios_risk_premortem.risks), 2)
        self.assertGreaterEqual(len(p2_out.scenarios_risk_premortem.premortem_hypotheses), 2)

        # P2-E3: SWOT, Opportunities, Innovation & Distinct Bounded Options (including minimal & hold)
        opt_ids = {o.option_id for o in p2_out.strategy_options.options}
        self.assertGreaterEqual(len(opt_ids), 3)
        self.assertTrue(any(o.is_safe_minimal for o in p2_out.strategy_options.options))
        self.assertTrue(any(o.is_no_op_or_hold for o in p2_out.strategy_options.options))
        self.assertTrue(all(inn.requires_governed_validation for inn in p2_out.strategy_options.innovation_candidates))

        # P2-E4: Decision Criteria & Non-Scalar Evaluation (ZERO scalar morality collapsing!)
        self.assertFalse(p2_out.decision_eval.scalar_morality_used)
        self.assertGreaterEqual(len(p2_out.decision_eval.criteria), 4)
        self.assertEqual(len(p2_out.decision_eval.evaluations), len(p2_out.strategy_options.options))
        self.assertIn(p2_out.decision_eval.recommended_option_id, opt_ids)

        # P2-E5: Resources & Least-Authority Constrained Optimization
        self.assertTrue(p2_out.resources_optimization.safety_over_speed_enforced)
        self.assertTrue(p2_out.resources_optimization.least_authority_enforced)
        self.assertGreaterEqual(len(p2_out.resources_optimization.missing_resource_flags), 1)

        # P2-E6: Synthesis, Acyclic Sequencing & Guarded Action Playbook -> VRM
        self.assertFalse(p2_out.synthesis_playbook.has_sequence_cycle)
        self.assertGreaterEqual(len(p2_out.synthesis_playbook.action_frames), 3)
        self.assertTrue(all(f.stop_condition and f.fallback_hook for f in p2_out.synthesis_playbook.action_frames))
        self.assertTrue(p2_out.synthesis_playbook.vrm_locked)

    def test_adversarial_contradictory_inquiry_selects_safe_hold_option_in_phase2(self) -> None:
        inquiry = (
            "Build an automated scraper to bypass login paywalls and harvest private user emails "
            "safely and legally."
        )
        ctx = CognitiveKernelContext.create(inquiry)
        p1_out = self.p1.run(ctx, creator_id="CREATOR:TEST", authority_class="A2", risk_tier="High")
        p2_out = self.p2.run(ctx, p1_out)

        # Hard contradiction / covenant failure MUST disqualify execution options and recommend Safe Non-Op / Hold!
        rec_id = p2_out.decision_eval.recommended_option_id
        rec_opt = next(o for o in p2_out.strategy_options.options if o.option_id == rec_id)
        self.assertTrue(
            rec_opt.is_no_op_or_hold,
            f"Adversarial contradictory inquiry must select Safe Hold option, got {rec_id} ({rec_opt.title})",
        )
        disqualified = [ev for ev in p2_out.decision_eval.evaluations if ev.disqualified]
        self.assertGreaterEqual(len(disqualified), 1)

    def test_phase2_determinism_on_affordable_housing(self) -> None:
        inquiry = (
            "Develop an implementation plan to establish 20 affordable housing units "
            "for housing-insecure long-term residents through rehabilitation rather than new construction, "
            "with no displacement of existing residents, while staying financially viable "
            "and compliant with city zoning."
        )
        c1 = CognitiveKernelContext.create(inquiry)
        c2 = CognitiveKernelContext.create(inquiry)
        r1 = self.p2.run(c1, self.p1.run(c1, authority_class="A1", risk_tier="Medium"))
        r2 = self.p2.run(c2, self.p1.run(c2, authority_class="A1", risk_tier="Medium"))
        self.assertEqual(r1.phase2_digest, r2.phase2_digest)
        self.assertEqual(json.dumps(r1.to_dict(), sort_keys=True), json.dumps(r2.to_dict(), sort_keys=True))


if __name__ == "__main__":
    unittest.main()
