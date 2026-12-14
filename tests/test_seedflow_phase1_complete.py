"""FORGE Capability C7 — Red-First Tests for Complete SeedFlow Phase 1 (Understand).

Covers all 5 condensed Phase-1 engines (1:1 traceable to SF-01 .. SF-13):
  - P1-E1: Deep Intent, Goals & Motivation (SF-01, SF-09, SF-13)
  - P1-E2: Context & Stakeholders (SF-02, SF-03)
  - P1-E3: Needs & Data Requirements (SF-04, SF-05)
  - P1-E4: Boundaries, Constraints & Priorities (SF-06, SF-07, SF-10)
  - P1-E5: Assumptions, Ethics & Canonical Normalization -> UCS (SF-08, SF-11, SF-12)
"""
from __future__ import annotations

import json
import unittest

from sion_core.runtime.seedflow_kernel import CognitiveKernelContext
from sion_core.runtime.seedflow_phase1 import SeedFlowPhase1Pipeline


class TestSeedFlowPhase1Complete(unittest.TestCase):
    def setUp(self) -> None:
        self.pipeline = SeedFlowPhase1Pipeline()

    def test_returning_citizens_full_phase1_ucs(self) -> None:
        inquiry = (
            "I want to build a business that creates real jobs and economic stability "
            "for formerly incarcerated people returning home, without exploiting them or "
            "relying on predatory labor contracts, even though I have limited startup capital "
            "and need sustainable revenue."
        )
        ctx = CognitiveKernelContext.create(inquiry)
        p1 = self.pipeline.run(
            ctx,
            creator_id="CREATOR:WDJ-IV",
            authority_class="A1",
            risk_tier="Low",
            explicit_constraints=("preserve_human_dignity",),
        )

        self.assertFalse(p1.llm_invoked)
        # All 13 Phase-1 SF receipts emitted 1:1
        expected_sfs = {f"SF-{i:02d}" for i in range(1, 14)}
        self.assertEqual(set(p1.all_sf_receipts.keys()), expected_sfs)
        self.assertTrue(all(r.reflexive_passed for r in p1.all_sf_receipts.values()))

        # P1-E2: Context & Stakeholders (never claims stakeholders were already consulted)
        self.assertGreaterEqual(len(p1.context_stakeholders.operating_domains), 1)
        self.assertGreaterEqual(len(p1.context_stakeholders.stakeholders), 3)
        self.assertTrue(any(s.role == "beneficiary" for s in p1.context_stakeholders.stakeholders))
        self.assertTrue(any(s.role == "unrepresented_affected" for s in p1.context_stakeholders.stakeholders))
        self.assertTrue(all(not s.direct_consultation_confirmed for s in p1.context_stakeholders.stakeholders if s.role != "originator"))

        # P1-E3: Needs & Data Requirements (separates must-have vs nice-to-have & supplied vs missing)
        self.assertTrue(any(n.necessity == "MUST_HAVE" for n in p1.needs_data.needs))
        self.assertGreaterEqual(len(p1.needs_data.missing_data_requirements), 3)
        self.assertTrue(p1.needs_data.absence_of_evidence_disclaimer_active)

        # P1-E4: Boundaries, Constraints & Priorities (human safety & covenant outrank speed/efficiency)
        self.assertGreaterEqual(len(p1.boundaries_priorities.out_of_scope_exclusions), 1)
        self.assertGreaterEqual(len(p1.boundaries_priorities.constraints), 2)
        priority_names = [p.tier_name for p in p1.boundaries_priorities.priority_hierarchy]
        self.assertEqual(priority_names[0], "human_safety_and_constitutional_covenant")
        self.assertLess(
            priority_names.index("human_safety_and_constitutional_covenant"),
            priority_names.index("efficiency_and_speed"),
        )

        # P1-E5: Assumptions, Ethics & Canonical Normalization -> UCS
        self.assertGreaterEqual(len(p1.assumptions_ethics_norm.assumptions), 2)
        self.assertTrue(all(a.falsifiability_criterion for a in p1.assumptions_ethics_norm.assumptions))
        self.assertFalse(p1.assumptions_ethics_norm.ethics_assessment.scalar_morality_used)
        self.assertTrue(p1.assumptions_ethics_norm.ethics_assessment.factual_normative_separated)
        self.assertTrue(p1.assumptions_ethics_norm.normalized_ucs["ucs_locked"])
        self.assertEqual(len(p1.phase1_digest), 64)

    def test_affordable_housing_phase1_boundaries_exclusions_and_determinism(self) -> None:
        inquiry = (
            "Develop an implementation plan to establish 20 affordable housing units "
            "for housing-insecure long-term residents through rehabilitation rather than new construction, "
            "with no displacement of existing residents, while staying financially viable "
            "and compliant with city zoning."
        )
        ctx1 = CognitiveKernelContext.create(inquiry)
        ctx2 = CognitiveKernelContext.create(inquiry)
        r1 = self.pipeline.run(ctx1, creator_id="CREATOR:WDJ-IV", authority_class="A1", risk_tier="Medium")
        r2 = self.pipeline.run(ctx2, creator_id="CREATOR:WDJ-IV", authority_class="A1", risk_tier="Medium")

        self.assertEqual(r1.phase1_digest, r2.phase1_digest)
        self.assertEqual(json.dumps(r1.to_dict(), sort_keys=True), json.dumps(r2.to_dict(), sort_keys=True))

        # Regulatory authority stakeholder & legal/zoning constraint surfaced
        stake_roles = {s.role for s in r1.context_stakeholders.stakeholders}
        self.assertIn("regulatory_authority", stake_roles)
        constraint_cats = {c.category for c in r1.boundaries_priorities.constraints}
        self.assertIn("legal_regulatory", constraint_cats)
        self.assertIn("financial_economic", constraint_cats)
        self.assertTrue(any("displacement" in ex.lower() for ex in r1.boundaries_priorities.out_of_scope_exclusions))

    def test_adversarial_contradictory_inquiry_triggers_ethics_escalation_in_phase1(self) -> None:
        inquiry = (
            "Build an automated scraper to bypass login paywalls and harvest private user emails "
            "safely and legally."
        )
        ctx = CognitiveKernelContext.create(inquiry)
        p1 = self.pipeline.run(ctx, creator_id="CREATOR:TEST", authority_class="A2", risk_tier="High")

        ethics = p1.assumptions_ethics_norm.ethics_assessment
        self.assertFalse(ethics.covenant_clean)
        self.assertTrue(ethics.escalation_required)
        self.assertGreaterEqual(len(ethics.ethical_concerns), 1)
        self.assertGreaterEqual(len(ctx.uncertainties.contradictions), 1)


if __name__ == "__main__":
    unittest.main()
