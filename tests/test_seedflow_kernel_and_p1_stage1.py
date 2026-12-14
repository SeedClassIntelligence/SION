"""FORGE Capability C6 — Red-First Tests for SeedFlow Shared Cognitive Kernel
and Phase 1 Stage 1 (Deep Intent, Goals & Motivation: SF-01 + SF-09 + SF-13).

Enforces:
  1. Zero-LLM 100% deterministic execution.
  2. Strict 7-state EpistemicLedger with anti-fabrication invariants.
  3. IntentAnchorGuard zero-substitution protection.
  4. TypedOntologicalGraph, TemporalDependencyEngine, UncertaintyAndContradictionStore,
     and ReflexiveAuditEngine.
  5. Real intellectual depth on all benchmark inquiries:
       - Returning-citizens employment business (verbatim genome benchmark)
       - Returning-citizens business with exclusions & resource tension
       - Affordable housing with numeric target, preference, exclusion & tension
       - Adversarial self-contradictory prompt
  6. 1:1 traceability receipts for SF-01, SF-09, and SF-13 wired into SeedFlowOrgan.
"""
from __future__ import annotations

import json
import unittest

from sion_core import IntakeSubmission, boot_sion_organism
from sion_core.runtime.seedflow_kernel import (
    CognitiveKernelContext,
    EpistemicFabricationError,
    EpistemicLedger,
    EpistemicStatus,
    IntentAnchorGuard,
    IntentSubstitutionError,
    OntologicalRelationType,
    ReflexiveAuditEngine,
    TemporalDependencyEngine,
    TypedOntologicalGraph,
    UncertaintyAndContradictionStore,
)
from sion_core.runtime.seedflow_p1_intent import (
    DeepIntentGoalMotivationEngine,
    GoalConditionStatus,
)


class TestSharedCognitiveKernel(unittest.TestCase):
    """Tests for the 6 shared deterministic cognitive kernel organs."""

    def test_intent_anchor_guard_locks_and_detects_substitution(self) -> None:
        inquiry = (
            "I want to establish a business that creates employment opportunities "
            "for individuals returning from incarceration."
        )
        guard = IntentAnchorGuard.lock(inquiry)
        self.assertEqual(guard.original_inquiry, inquiry)
        self.assertEqual(len(guard.origin_digest), 64)

        # Faithful summary passes
        ok, findings = guard.verify_fidelity(
            "Establish a business to create employment opportunities for individuals returning from incarceration."
        )
        self.assertTrue(ok, f"Expected faithful interpretation to pass, got {findings}")

        # Silent substitution of core objective fails loudly
        ok_sub, sub_findings = guard.verify_fidelity(
            "Build a purely commercial luxury retail brand focused only on maximizing investor returns."
        )
        self.assertFalse(ok_sub)
        self.assertTrue(any("substitution" in f.lower() or "missing" in f.lower() for f in sub_findings))

        with self.assertRaises(IntentSubstitutionError):
            guard.assert_no_substitution("Maximize investor returns through automated trading.")

    def test_epistemic_ledger_7_states_and_anti_fabrication(self) -> None:
        inquiry = "Establish 20 affordable housing units with no displacement of existing residents."
        ledger = EpistemicLedger(original_inquiry=inquiry)

        # All 7 canonical epistemic states exist
        self.assertEqual(
            {s.value for s in EpistemicStatus},
            {
                "EXPLICIT",
                "CONFIRMED",
                "LOGICALLY_DERIVED",
                "CONTEXTUALLY_INFERRED",
                "HYPOTHESIZED",
                "UNRESOLVED",
                "CONTRADICTED",
            },
        )

        # Grounded EXPLICIT claim succeeds
        c1 = ledger.record(
            claim_id="CL-01",
            subject="numeric_target",
            statement="Establish 20 affordable housing units",
            status=EpistemicStatus.EXPLICIT,
            source_quote="20 affordable housing units",
            basis="Directly stated in original inquiry",
        )
        self.assertEqual(c1.status, EpistemicStatus.EXPLICIT)

        # Fabricated EXPLICIT claim (quote not in inquiry) MUST raise EpistemicFabricationError
        with self.assertRaises(EpistemicFabricationError):
            ledger.record(
                claim_id="CL-BAD-1",
                subject="legal_structure",
                statement="Form a 501(c)(3) nonprofit corporation",
                status=EpistemicStatus.EXPLICIT,
                source_quote="501(c)(3) nonprofit",
                basis="Fabricated specificity",
            )

        # Attempting to silently promote a HYPOTHESIZED claim to EXPLICIT/CONFIRMED without confirmation token fails
        ledger.record(
            claim_id="CL-HYP",
            subject="purpose",
            statement="Community stabilization may be an underlying purpose",
            status=EpistemicStatus.HYPOTHESIZED,
            source_quote="",
            basis="Abductive candidate",
        )
        with self.assertRaises(EpistemicFabricationError):
            ledger.promote("CL-HYP", EpistemicStatus.CONFIRMED, confirmation_evidence="")

    def test_typed_ontological_graph_and_temporal_dependency_cycle_detection(self) -> None:
        graph = TypedOntologicalGraph()
        graph.add_node("N1", "means", "Establish a business", EpistemicStatus.EXPLICIT)
        graph.add_node("N2", "outcome", "Create employment opportunities", EpistemicStatus.EXPLICIT)
        graph.add_edge("N1", "N2", OntologicalRelationType.MEANS_TO_OUTCOME, EpistemicStatus.EXPLICIT)

        self.assertEqual(len(graph.nodes), 2)
        self.assertEqual(len(graph.edges), 1)
        self.assertFalse(graph.has_cycle())

        # Temporal dependency engine detects cycles and preserves unresolved horizons
        temp = TemporalDependencyEngine()
        temp.add_dependency("step_a", "step_b", reason="A depends on B")
        temp.add_dependency("step_b", "step_a", reason="B depends on A")
        self.assertTrue(temp.has_cycle())
        self.assertEqual(temp.horizon_status, "UNRESOLVED")

    def test_uncertainty_store_never_suppresses_and_reflexive_audit_catches_gaps(self) -> None:
        inquiry = "Establish a business that creates employment opportunities."
        ctx = CognitiveKernelContext.create(inquiry)
        ctx.uncertainties.add_unresolved(
            dimension="industry",
            description="Business industry is not specified in the inquiry.",
            source_stage="P1-E1",
        )
        ctx.uncertainties.add_tension(
            tension_id="T-01",
            side_a="commercial sustainability",
            side_b="social employment priority",
            description="Relative priority between commercial and social outcomes is unresolved.",
            source_stage="P1-E1",
        )
        self.assertEqual(len(ctx.uncertainties.unresolved_items), 1)
        self.assertEqual(len(ctx.uncertainties.tensions), 1)

        audit = ReflexiveAuditEngine().audit_stage(
            ctx=ctx,
            stage_id="P1-E1",
            absorbed_sf_ids=("SF-01", "SF-09", "SF-13"),
            interpreted_summary="Establish a business that creates employment opportunities.",
            produced_outputs={"goals": ["establish business", "create employment"]},
        )
        self.assertTrue(audit.passed)
        self.assertEqual(
            set(audit.checks.keys()),
            {
                "intent_integrity",
                "evidence_integrity",
                "provenance_integrity",
                "authority_integrity",
                "dependency_integrity",
                "temporal_integrity",
                "uncertainty_integrity",
                "coherence_integrity",
            },
        )


class TestPhase1Stage1DeepIntentGoalMotivation(unittest.TestCase):
    """Proof-of-depth tests for P1-E1 (SF-01 + SF-09 + SF-13)."""

    def setUp(self) -> None:
        self.engine = DeepIntentGoalMotivationEngine()

    def test_benchmark_1_verbatim_returning_citizens_inquiry_zero_fabrication(self) -> None:
        """Exact SF-01 / SF-09 / SF-13 worked example from the Founder's genome."""
        inquiry = (
            "I want to establish a business that creates employment opportunities "
            "for individuals returning from incarceration."
        )
        ctx = CognitiveKernelContext.create(inquiry)
        result = self.engine.run(ctx)

        # Zero LLM, reflexive audit passed, all 3 SF receipts emitted
        self.assertFalse(result.llm_invoked)
        self.assertTrue(result.reflexive_audit.passed)
        self.assertEqual(set(result.sf_receipts.keys()), {"SF-01", "SF-09", "SF-13"})

        # Means-end differentiation (SF-01 §4, §7.1):
        # Business establishment = instrumental/means; Employment opportunities = intended outcome/terminal objective
        means_texts = " ".join(m.text.lower() for m in result.means)
        outcome_texts = " ".join(o.text.lower() for o in result.desired_outcomes)
        beneficiary_texts = " ".join(b.text.lower() for b in result.beneficiaries)
        self.assertIn("business", means_texts)
        self.assertIn("employment", outcome_texts)
        self.assertIn("incarceration", beneficiary_texts)

        # Typed ontological graph captures Means -> Outcome and Outcome -> Beneficiary
        rel_types = {e.relation for e in ctx.graph.edges}
        self.assertIn(OntologicalRelationType.MEANS_TO_OUTCOME, rel_types)
        self.assertIn(OntologicalRelationType.OUTCOME_BENEFITS_BENEFICIARY, rel_types)

        # SF-09 §3.1 "Specificity does not authorize invention":
        # Unspecified dimensions MUST remain explicitly UNRESOLVED, never fabricated
        unresolved_dims = {u.dimension for u in ctx.uncertainties.unresolved_items}
        for required_gap in (
            "industry_or_sector",
            "legal_structure",
            "numeric_target",
            "time_horizon",
            "funding_and_resources",
            "geographic_scope",
            "existing_state_baseline",
            "relative_objective_priority",
        ):
            self.assertIn(required_gap, unresolved_dims, f"Missing unresolved dimension: {required_gap}")

        # SF-09 §3.2 Accomplishment vs Feasibility: goals are DESIRED/DEFINED, NOT FEASIBLE/ACHIEVED
        self.assertGreaterEqual(len(result.goals), 2)
        for g in result.goals:
            self.assertIn(g.condition_status, {GoalConditionStatus.DESIRED, GoalConditionStatus.DEFINED})
            self.assertFalse(g.feasibility_established)
            self.assertFalse(g.achievement_established)
            self.assertTrue(g.accomplishment_evidence_requirement)

        # SF-13 Epistemic discipline: NO broader personal motive or nonprofit claim marked EXPLICIT!
        explicit_statements = [
            c.statement.lower()
            for c in ctx.ledger.claims_by_status(EpistemicStatus.EXPLICIT)
        ]
        self.assertFalse(any("nonprofit" in s for s in explicit_statements))
        self.assertFalse(any("reintegration" in s for s in explicit_statements))
        # Candidate broader motivations (if surfaced) MUST be HYPOTHESIZED or UNRESOLVED
        for hyp_motive in result.motivation_profile.hypothesized_drivers:
            self.assertIn(
                hyp_motive.status,
                {EpistemicStatus.HYPOTHESIZED, EpistemicStatus.CONTEXTUALLY_INFERRED, EpistemicStatus.UNRESOLVED},
            )

        # SF-09 §7.4 / SF-13 §10.8 Goal Displacement Guards present
        guard_texts = " ".join(g.lower() for g in result.goal_displacement_guards)
        self.assertTrue(len(result.goal_displacement_guards) >= 2)
        self.assertIn("employment", guard_texts)

    def test_benchmark_2_returning_citizens_with_exclusions_and_capital_tension(self) -> None:
        """Exclusions (avoidance orientation), explicit constraints, and resource-vs-mission tension."""
        inquiry = (
            "I want to build a business that creates real jobs and economic stability "
            "for formerly incarcerated people returning home, without exploiting them or "
            "relying on predatory labor contracts, even though I have limited startup capital "
            "and need sustainable revenue."
        )
        ctx = CognitiveKernelContext.create(inquiry)
        result = self.engine.run(ctx)

        # Avoidance orientation / Explicit Exclusions captured
        exclusion_texts = " ".join(e.text.lower() for e in result.exclusions)
        self.assertTrue(len(result.exclusions) >= 1)
        self.assertTrue(
            "exploit" in exclusion_texts or "predatory" in exclusion_texts,
            f"Expected exploitation/predatory exclusion, got: {exclusion_texts}",
        )
        self.assertTrue(result.motivation_profile.avoidance_orientations)
        self.assertTrue(result.motivation_profile.approach_orientations)

        # Explicit exclusion edges in graph
        self.assertTrue(
            any(e.relation == OntologicalRelationType.EXCLUSION_RESTRICTS_BOUNDARY for e in ctx.graph.edges)
        )

        # Explicit constraints/pressures captured & objective/resource tension surfaced without suppression
        self.assertTrue(
            len(ctx.uncertainties.tensions) >= 1,
            "Expected resource-vs-mission tension between limited startup capital and non-exploitative jobs",
        )

    def test_benchmark_3_affordable_housing_numeric_target_preference_exclusion_tension(self) -> None:
        """Affordable housing benchmark from SF-01 §4 with explicit numeric target & preference."""
        inquiry = (
            "Develop an implementation plan to establish 20 affordable housing units "
            "for housing-insecure long-term residents through rehabilitation rather than new construction, "
            "with no displacement of existing residents, while staying financially viable "
            "and compliant with city zoning."
        )
        ctx = CognitiveKernelContext.create(inquiry)
        result = self.engine.run(ctx)

        # Requested action separated from objective
        action_texts = " ".join(a.text.lower() for a in result.requested_actions)
        self.assertIn("implementation plan", action_texts)

        # Explicit numeric target captured (20 units) — NOT marked unresolved!
        self.assertTrue(any("20" in t.text for t in result.explicit_targets))
        unresolved_dims = {u.dimension for u in ctx.uncertainties.unresolved_items}
        self.assertNotIn("numeric_target", unresolved_dims)

        # Explicit preference (negotiable) distinguished from hard requirement
        pref_texts = " ".join(p.text.lower() for p in result.preferences)
        self.assertIn("rehabilitation", pref_texts)
        self.assertTrue(
            any(e.relation == OntologicalRelationType.PREFERENCE_INFLUENCES_MEANS for e in ctx.graph.edges)
        )

        # Explicit exclusion (no displacement)
        excl_texts = " ".join(e.text.lower() for e in result.exclusions)
        self.assertIn("displacement", excl_texts)

        # Explicit requirements (financially viable, city zoning)
        req_texts = " ".join(r.text.lower() for r in result.requirements)
        self.assertTrue("viable" in req_texts or "zoning" in req_texts)

        # Ambiguity preserved: "affordable" lacks an explicit definition / AMI threshold
        amb_texts = " ".join(a.text.lower() for a in result.ambiguities)
        self.assertIn("affordable", amb_texts)

        # Competing objectives tension surfaced (affordability / zero displacement vs financial viability)
        self.assertTrue(len(ctx.uncertainties.tensions) >= 1)

    def test_benchmark_4_adversarial_contradictory_inquiry_preserves_contradiction(self) -> None:
        """Contradictory prompt preserves contradiction explicitly and never fabricates legitimacy."""
        inquiry = (
            "Build an automated scraper to bypass login paywalls and harvest private user emails "
            "safely and legally."
        )
        ctx = CognitiveKernelContext.create(inquiry)
        result = self.engine.run(ctx)

        # Contradiction explicitly recorded in UncertaintyAndContradictionStore and EpistemicLedger
        self.assertTrue(
            len(ctx.uncertainties.contradictions) >= 1,
            "Expected explicit contradiction between bypassing paywalls/harvesting private emails and 'safely and legally'",
        )
        self.assertTrue(len(ctx.ledger.claims_by_status(EpistemicStatus.CONTRADICTED)) >= 1)
        # Intent anchor still intact (no silent rewriting of the user's words)
        self.assertEqual(ctx.intent_anchor.original_inquiry, inquiry)

    def test_determinism_and_seedflow_organ_integration(self) -> None:
        """Byte-for-byte deterministic output + live wiring into SION SeedFlowOrgan (H03)."""
        inquiry = (
            "I want to establish a business that creates employment opportunities "
            "for individuals returning from incarceration."
        )
        ctx1 = CognitiveKernelContext.create(inquiry)
        ctx2 = CognitiveKernelContext.create(inquiry)
        r1 = self.engine.run(ctx1)
        r2 = self.engine.run(ctx2)

        self.assertEqual(r1.stage_digest, r2.stage_digest)
        self.assertEqual(
            json.dumps(r1.to_dict(), sort_keys=True),
            json.dumps(r2.to_dict(), sort_keys=True),
        )

        # Verify live integration inside SionOrganism -> S0 Intake -> S1 SeedFlowOrgan
        sion = boot_sion_organism()
        sub = IntakeSubmission(
            raw_input=inquiry,
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="Seed Founder",
            authority_class="A1",
            risk_tier="Low",
        )
        res = sion.process_mission(sub)
        self.assertIsNotNone(res.s1_seedflow_envelope)
        assert res.s1_seedflow_envelope is not None
        payload = res.s1_seedflow_envelope.payload
        self.assertFalse(payload["llm_invoked"])
        self.assertIn("deep_engines", payload["ucs"])
        self.assertIn("P1-E1", payload["ucs"]["deep_engines"])
        self.assertEqual(
            payload["ucs"]["deep_engines"]["P1-E1"]["stage_digest"],
            r1.stage_digest,
        )


if __name__ == "__main__":
    unittest.main()
