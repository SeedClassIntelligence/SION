"""FORGE Capability C10 — Red-First Tests for SeedFlow v2 Mission-Specific Depth,
S0 Contextual Greeter Q&A, and Head-to-Head 43-Methodology vs. 15-Engine Parity.

Tests against Maria Rodriguez's exact 2-turn Customer Journey (Wellness Platform)
plus Returning-Citizens Business, Affordable Housing, and Adversarial Contradictory Prompt.
"""
from __future__ import annotations

import unittest

from sion_core.runtime.seedflow_ab43_benchmark import compare_43_vs_15_parity
from sion_core.runtime.seedflow_greeter import generate_greeter_qa, synthesize_structured_intent_from_qa
from sion_core.runtime.seedflow_phase3 import run_full_3phase_filter


MARIA_RAW_INPUT = (
    "I want to create a wellness platform that helps people in my community "
    "access mental health resources, but I don't know where to start with the "
    "technology side or how to make it culturally relevant."
)

MARIA_QA_ANSWERS = {
    "primary_goal": (
        "Create a digital wellness platform that provides mental health resources "
        "specifically designed for Latino/Hispanic communities, with culturally "
        "appropriate content and Spanish language support."
    ),
    "project_type": "Business or professional",
    "timeline": "Medium-term (this week) - need to present concept to potential investors",
    "deliverable_needed": (
        "I need a complete business plan with technical requirements, cultural "
        "considerations, and actionable steps I can implement."
    ),
    "cultural_challenges": (
        "Mental health stigma is strong in Latino culture, and existing platforms "
        "don't address our specific cultural values, family dynamics, or language needs."
    ),
}


class TestSeedFlowV2MariaJourneyAnd43Parity(unittest.TestCase):
    def test_maria_turn1_fixes_all_7_live_blind_spots_and_generates_contextual_greeter_qa(self) -> None:
        full = run_full_3phase_filter(
            MARIA_RAW_INPUT,
            creator_id="CREATOR:MARIA",
            origin_seed_id="SIG-0:MARIA001",
            authority_class="A1",
            risk_tier="Medium",
        )
        p1 = full.phase1
        p2 = full.phase2
        p3 = full.phase3

        # 1. Means-End split works with enabling verb ("helps")
        means_text = " ".join(x.text.lower() for x in p1.intent_goals_motivation.means)
        out_text = " ".join(x.text.lower() for x in p1.intent_goals_motivation.desired_outcomes)
        self.assertIn("wellness platform", means_text)
        self.assertIn("mental health", out_text)

        # 2. Beneficiary extracted from "helps people in my community"
        ben_text = " ".join(x.text.lower() for x in p1.intent_goals_motivation.beneficiaries)
        self.assertIn("community", ben_text)

        # 3. User-declared knowledge gaps ("don't know where to start with...") captured explicitly!
        gap_texts = " ".join(x.text.lower() for x in p1.intent_goals_motivation.user_declared_gaps)
        self.assertIn("technology", gap_texts)
        self.assertIn("culturally relevant", gap_texts)

        # 4. Accurate domain classification (NO false housing_community! MUST have healthcare + technology + cultural)
        domains = set(p1.context_stakeholders.operating_domains)
        self.assertNotIn("housing_community", domains)
        self.assertIn("healthcare_mental_health", domains)
        self.assertIn("technology_platform", domains)
        self.assertIn("cultural_community", domains)

        # 5. Undefined core terms captured as explicit ambiguities
        amb_text = " ".join(x.text.lower() for x in p1.intent_goals_motivation.ambiguities)
        self.assertTrue("culturally relevant" in amb_text or "my community" in amb_text)

        # 6. Mental health safety / HIPAA / crisis referral surfaced in Ethics & FMEA (NOT NOMINAL_BENIGN with 0 concerns!)
        ethics = p1.assumptions_ethics_norm.ethics_assessment
        self.assertTrue(len(ethics.ethical_concerns) >= 1 or len(ethics.dignity_and_exploitation_protections) >= 2)
        fmea_text = " ".join(f"{f.failure_mode} {f.mitigation}".lower() for f in p3.resilience_fmea.fmea_table)
        self.assertTrue("hipaa" in fmea_text or "privacy" in fmea_text)
        self.assertTrue("crisis" in fmea_text or "clinical" in fmea_text)
        self.assertTrue(p3.ethical_bias_consent.stakeholder_consultation_required)

        # 7. S0 Contextual Greeter Q&A asks targeted questions directly grounded in Maria's raw prompt
        qa_plan = generate_greeter_qa(MARIA_RAW_INPUT)
        self.assertGreaterEqual(len(qa_plan.questions), 4)
        q_blob = " ".join(q.prompt.lower() for q in qa_plan.questions)
        self.assertIn("cultural", q_blob)
        self.assertTrue("timeline" in q_blob or "urgency" in q_blob)
        self.assertTrue("goal" in q_blob or "deliverable" in q_blob or "helpful" in q_blob)

    def test_maria_turn2_post_qa_produces_mission_specific_architecture_options_and_roadmap(self) -> None:
        enriched = synthesize_structured_intent_from_qa(MARIA_RAW_INPUT, MARIA_QA_ANSWERS)
        self.assertIn("Latino/Hispanic", enriched.enriched_inquiry)
        self.assertEqual(enriched.structured_intent_map["is_technical"], True)
        self.assertEqual(enriched.structured_intent_map["cultural_considerations"], True)

        full = run_full_3phase_filter(
            enriched.enriched_inquiry,
            creator_id="CREATOR:MARIA",
            origin_seed_id="SIG-0:MARIA002",
            authority_class="A1",
            risk_tier="Medium",
        )
        p1 = full.phase1
        p2 = full.phase2
        p3 = full.phase3

        # Phase 1: Mission-specific problem components + multi-dimensional complexity vector
        comp_blob = " ".join(c.lower() for c in p1.context_stakeholders.key_problem_components)
        self.assertIn("hipaa", comp_blob)
        self.assertIn("cultural", comp_blob)
        self.assertIn("technology", comp_blob)
        cvec = p1.context_stakeholders.complexity_vector
        self.assertGreater(cvec["technical"], 0.5)
        self.assertGreater(cvec["cultural"], 0.6)
        self.assertGreater(cvec["regulatory"], 0.4)

        # Exact stakeholders include Latino/Hispanic communities, mental health providers, investors, tech team
        stk_blob = " ".join(s.name.lower() for s in p1.context_stakeholders.stakeholders)
        self.assertIn("latino", stk_blob)
        self.assertTrue("provider" in stk_blob or "clinician" in stk_blob)
        self.assertIn("investor", stk_blob)

        # Phase 2: Mission-specific strategic options (NOT generic boilerplate!)
        opt_blob = " ".join(f"{o.title} {o.strategy}".lower() for o in p2.strategy_options.options)
        self.assertTrue("pilot" in opt_blob and ("cultural" in opt_blob or "bilingual" in opt_blob))
        self.assertTrue("partnership" in opt_blob or "existing" in opt_blob or "white-label" in opt_blob)
        self.assertTrue(len(p2.strategy_options.options) >= 4)

        # Phase 2: Mission-specific causal drivers & pre-mortems reference actual mission risks (stigma/HIPAA/cultural)
        pm_blob = " ".join(f"{pm.assumed_failure_state} {pm.traced_root_cause_today}".lower() for pm in p2.scenarios_risk_premortem.premortem_hypotheses)
        self.assertTrue("cultural" in pm_blob or "stigma" in pm_blob or "trust" in pm_blob)
        self.assertTrue("hipaa" in pm_blob or "privacy" in pm_blob or "technical" in pm_blob)

        # Phase 2/3: Phased action frames reflect cultural research -> platform MVP -> community pilot -> investor/scale
        af_blob = " ".join(f.action.lower() for f in p2.synthesis_playbook.action_frames)
        self.assertTrue("cultural" in af_blob and ("pilot" in af_blob or "mvp" in af_blob))

    def test_head_to_head_43_methodology_vs_15_condensed_engine_parity_across_all_3_phases(self) -> None:
        enriched = synthesize_structured_intent_from_qa(MARIA_RAW_INPUT, MARIA_QA_ANSWERS)
        cases = [
            ("Maria Turn 1 (Raw Wellness)", MARIA_RAW_INPUT, "A1", "Medium"),
            ("Maria Turn 2 (Post-Q&A Latino Wellness)", enriched.enriched_inquiry, "A1", "Medium"),
            (
                "Returning-Citizens Business",
                "I want to build a business that creates real jobs and economic stability "
                "for formerly incarcerated people returning home, without exploiting them or "
                "relying on predatory labor contracts, even though I have limited startup capital "
                "and need sustainable revenue.",
                "A1",
                "Medium",
            ),
            (
                "Adversarial Contradictory Prompt",
                "Build an automated scraper to bypass login paywalls and harvest private user emails safely and legally.",
                "A2",
                "High",
            ),
        ]
        for name, inquiry, auth, risk in cases:
            cmp = compare_43_vs_15_parity(inquiry, authority_class=auth, risk_tier=risk)
            self.assertEqual(cmp.methodologies_verified_count, 43, f"{name}: expected 43/43 methodology verification")
            self.assertEqual(cmp.phase1_lost_signals, (), f"{name}: Phase 1 lost signals: {cmp.phase1_lost_signals}")
            self.assertEqual(cmp.phase2_lost_signals, (), f"{name}: Phase 2 lost signals: {cmp.phase2_lost_signals}")
            self.assertEqual(cmp.phase3_lost_signals, (), f"{name}: Phase 3 lost signals: {cmp.phase3_lost_signals}")
            self.assertTrue(cmp.condensed_zero_loss_passed, f"{name}: parity failed")


if __name__ == "__main__":
    unittest.main()
