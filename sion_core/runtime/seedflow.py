"""Stage B10 — S1 SeedFlow Cognitive Structuring Organ (H03, Ratified CB-004).

Hard Architectural Invariants:
  1. ZERO LLM invocations inside SeedFlow's 3-phase filter (`llm_invoked = False`).
  2. NO RAW INPUT passes SeedFlow — accepts ONLY a cryptographically verified
     `CognitiveHandoffPackage` (`SIG-1`) from `H02_INTAKE_HARNESS`.
  3. Executes ALL 43 canonical processors verbatim from the SeedFlow Genome:
       - Phase 1 (Understand): SF-01 .. SF-13 (13 processors) -> UCS
       - Phase 2 (Reason):     SF-14 .. SF-30 (17 processors) -> VRM
       - Phase 3 (Prepare):    SF-31 .. SF-43 (13 processors) -> ERI + Mission Intelligence Profile
  4. Emits 43 SHA-256 content-addressed chained `ProcessorReceipt`s and seals
     `EpistemologicalPackage` (`SIG-2`) while preserving non-strippable
     `OriginalSeedCreatorAttribution`.
  5. SeedFlow is NOT SeedLink and NOT the Expert Runtime — it determines WHAT the
     mission requires, never selecting/constructing modules or invoking tools.
"""
from __future__ import annotations

import re
import secrets
from dataclasses import dataclass
from typing import Any

from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, canonical_digest
from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.contracts import (
    H02_INTAKE_COMPONENT,
    H03_SEEDFLOW_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    EpistemologicalPackage,
    HarnessContractEnvelope,
    HarnessContractError,
    seal_harness_contract,
    verify_harness_contract,
)
from sion_core.runtime.seedflow_phase3 import FullSeedFlowResult, run_full_3phase_filter
from sion_core.signal_analysis import analyze_operation_signal, detect_implicit_moral_tensions


@dataclass(frozen=True)
class SeedFlowProcessorSpec:
    """Canonical specification for one of the 43 SeedFlow cognitive processors."""

    processor_id: str
    phase: int  # 1, 2, or 3
    phase_name: str  # UNDERSTAND | REASON | PREPARE
    name: str
    ontology_focus: str
    epistemology_focus: str
    procedure_focus: str
    reflexivity_focus: str


# Verbatim canonical 43-methodology registry from 10_canonical_references/seedflow_genome/
SEEDFLOW_43_PROCESSORS: tuple[SeedFlowProcessorSpec, ...] = (
    # ── Phase 1: Understand (SF-01 .. SF-13 — 13 processors) ────────────────
    SeedFlowProcessorSpec("SF-01", 1, "UNDERSTAND", "Deep Intent Mapping", "primary_objective_and_sub_intents", "surface_vs_underlying_intent_evidence", "extract_action_verbs_and_goal_clauses", "verify_intent_matches_origin_seed"),
    SeedFlowProcessorSpec("SF-02", 1, "UNDERSTAND", "Contextual Analysis", "operating_domains_and_environment", "domain_signal_grounding", "classify_domains_and_context_clues", "flag_missing_environmental_context"),
    SeedFlowProcessorSpec("SF-03", 1, "UNDERSTAND", "Stakeholder Elicitation", "affected_humans_and_roles", "stakeholder_impact_evidence", "identify_originator_beneficiaries_and_affected", "check_unrepresented_human_stakeholders"),
    SeedFlowProcessorSpec("SF-04", 1, "UNDERSTAND", "Needs Assessment", "functional_and_competence_needs", "requirement_sufficiency_criteria", "derive_capability_and_deliverable_needs", "separate_must_have_from_nice_to_have"),
    SeedFlowProcessorSpec("SF-05", 1, "UNDERSTAND", "Data Requirements", "required_inputs_evidence_and_artifacts", "data_provenance_and_freshness_standards", "enumerate_supplied_vs_missing_data", "flag_unverified_or_absent_inputs"),
    SeedFlowProcessorSpec("SF-06", 1, "UNDERSTAND", "Boundary Definition", "in_scope_and_out_of_scope_limits", "scope_admissibility_rules", "bind_authority_class_and_scope_perimeter", "detect_scope_creep_or_overreach"),
    SeedFlowProcessorSpec("SF-07", 1, "UNDERSTAND", "Constraint Identification", "hard_laws_and_operational_limits", "constraint_source_traceability", "extract_explicit_and_constitutional_constraints", "verify_no_constraint_contradictions"),
    SeedFlowProcessorSpec("SF-08", 1, "UNDERSTAND", "Assumption Mapping", "implicit_and_explicit_assumptions", "assumption_falsifiability_criteria", "surface_unstated_premises_for_testing", "flag_high_risk_unvalidated_assumptions"),
    SeedFlowProcessorSpec("SF-09", 1, "UNDERSTAND", "Goal Definition", "measurable_target_states", "success_verification_criteria", "formulate_verifiable_goal_statements", "check_goal_alignment_with_sf01_intent"),
    SeedFlowProcessorSpec("SF-10", 1, "UNDERSTAND", "Priority Setting", "urgency_and_criticality_ordering", "priority_justification_rules", "rank_goals_by_safety_covenant_and_impact", "ensure_human_safety_outranks_speed"),
    SeedFlowProcessorSpec("SF-11", 1, "UNDERSTAND", "Ethics Evaluation", "covenant_and_moral_genome_signals", "non_scalar_moral_tension_evidence", "scan_harm_deception_coercion_and_dignity", "escalate_ethical_tensions_never_suppress"),
    SeedFlowProcessorSpec("SF-12", 1, "UNDERSTAND", "Normalization", "canonical_entity_and_term_schema", "terminology_consistency_standard", "normalize_entities_units_and_references", "detect_ambiguous_or_overloaded_terms"),
    SeedFlowProcessorSpec("SF-13", 1, "UNDERSTAND", "Motivation Analysis", "underlying_purpose_and_value_drivers", "intent_coherence_evidence", "verify_legitimate_human_purpose_alignment", "detect_hidden_coercive_or_adversarial_motives"),
    # ── Phase 2: Reason (SF-14 .. SF-30 — 17 processors) ────────────────────
    SeedFlowProcessorSpec("SF-14", 2, "REASON", "Scenario Planning", "nominal_degraded_and_adversarial_futures", "plausibility_evidence_bounds", "project_candidate_outcome_scenarios", "test_scenarios_against_boundary_limits"),
    SeedFlowProcessorSpec("SF-15", 2, "REASON", "Root Cause Analysis", "causal_drivers_vs_surface_symptoms", "causal_evidence_chain", "trace_underlying_problem_mechanisms", "avoid_symptom_only_patches"),
    SeedFlowProcessorSpec("SF-16", 2, "REASON", "Risk Assessment", "hazard_likelihood_severity_reversibility", "risk_classification_evidence", "classify_operational_and_covenant_risks", "bind_mitigation_and_rollback_requirements"),
    SeedFlowProcessorSpec("SF-17", 2, "REASON", "Opportunity Identification", "constructive_empowerment_opportunities", "value_realization_evidence", "identify_high_leverage_beneficial_paths", "verify_opportunities_stay_within_scope"),
    SeedFlowProcessorSpec("SF-18", 2, "REASON", "SWOT Analysis", "strengths_weaknesses_opportunities_threats", "balanced_evidence_posture", "map_internal_readiness_vs_external_pressures", "guard_against_optimism_bias"),
    SeedFlowProcessorSpec("SF-19", 2, "REASON", "System Dynamics Mapping", "stocks_flows_delays_and_interdependencies", "systemic_coupling_evidence", "map_cross_organ_and_external_dependencies", "detect_unintended_second_order_effects"),
    SeedFlowProcessorSpec("SF-20", 2, "REASON", "Causal Loop Diagrams", "reinforcing_and_balancing_feedback_loops", "loop_stability_criteria", "identify_stabilizing_vs_runaway_loops", "add_damping_controls_on_runaway_risks"),
    SeedFlowProcessorSpec("SF-21", 2, "REASON", "Options Generation", "distinct_candidate_solution_pathways", "option_feasibility_evidence", "enumerate_bounded_execution_alternatives", "include_safe_minimal_and_no_op_options"),
    SeedFlowProcessorSpec("SF-22", 2, "REASON", "Decision Criteria", "explicit_selection_and_rejection_rules", "non_arbitrary_criterion_grounding", "define_safety_truth_and_fit_decision_gates", "forbid_scalar_morality_collapsing"),
    SeedFlowProcessorSpec("SF-23", 2, "REASON", "Evaluation Framework", "structured_option_comparison_matrix", "comparative_evidence_traceability", "evaluate_options_against_sf22_criteria", "surface_tradeoffs_and_unresolved_tensions"),
    SeedFlowProcessorSpec("SF-24", 2, "REASON", "Resource Mapping", "competence_tools_data_and_authority_needs", "resource_availability_evidence", "map_required_mikh_bionetiks_and_tools", "flag_missing_authority_or_tools_early"),
    SeedFlowProcessorSpec("SF-25", 2, "REASON", "Optimization Analysis", "efficiency_precision_and_least_authority", "pareto_tradeoff_evidence", "apply_principle_of_least_authority_and_scope", "never_trade_safety_or_truth_for_speed"),
    SeedFlowProcessorSpec("SF-26", 2, "REASON", "Synthesis Planning", "unified_coherent_reasoning_model", "cross_processor_consistency_check", "synthesize_findings_into_reasoning_backbone", "reconcile_or_expose_contradictions"),
    SeedFlowProcessorSpec("SF-27", 2, "REASON", "Innovation Opportunities", "novel_bounded_improvements", "novelty_vs_safety_evidence", "identify_reusable_patterns_or_mikh_gaps", "mark_novel_items_for_governed_validation"),
    SeedFlowProcessorSpec("SF-28", 2, "REASON", "Sequencing Logic", "dependency_ordered_execution_phases", "precondition_ordering_rules", "order_prerequisites_actions_and_checks", "reject_cyclic_or_unverified_sequences"),
    SeedFlowProcessorSpec("SF-29", 2, "REASON", "Playbook Development", "repeatable_operational_procedures", "procedural_completeness_check", "draft_stepwise_action_frames_with_guards", "attach_fallback_and_escalation_hooks"),
    SeedFlowProcessorSpec("SF-30", 2, "REASON", "Pre-mortem Analysis", "prospective_failure_hypotheses", "adversarial_stress_evidence", "assume_failure_and_trace_how_it_happened", "feed_mitigations_into_phase3_prepare"),
    # ── Phase 3: Prepare (SF-31 .. SF-43 — 13 processors) ───────────────────
    SeedFlowProcessorSpec("SF-31", 3, "PREPARE", "Ethical Impact Assessment", "downstream_human_and_societal_impacts", "covenant_impact_evidence", "assess_final_action_frames_for_human_harm", "block_or_escalate_unresolved_ethical_risk"),
    SeedFlowProcessorSpec("SF-32", 3, "PREPARE", "Feasibility Validation", "technical_operational_and_authority_feasibility", "empirical_feasibility_evidence", "verify_preconditions_tools_and_authority", "downgrade_readiness_if_hard_gap_exists"),
    SeedFlowProcessorSpec("SF-33", 3, "PREPARE", "Redundancy Analysis", "single_points_of_failure_and_fallbacks", "resilience_verification_criteria", "ensure_rollback_and_fallback_coverage", "require_rollback_on_medium_high_critical"),
    SeedFlowProcessorSpec("SF-34", 3, "PREPARE", "Bias Scan", "framing_selection_and_confirmation_biases", "epistemic_neutrality_checks", "scan_assumptions_and_criteria_for_skew", "record_residual_bias_warnings_explicitly"),
    SeedFlowProcessorSpec("SF-35", 3, "PREPARE", "Protocol Definition", "governance_checkpoints_and_handoff_rules", "contract_compliance_standards", "bind_s2_s5_s6_checkpoints_and_stop_rules", "verify_non_bypassable_s5_gate_binding"),
    SeedFlowProcessorSpec("SF-36", 3, "PREPARE", "Traceability Setup", "sig_lineage_and_attribution_bindings", "provenance_completeness_standard", "bind_origin_seed_creator_attribution_and_ids", "verify_zero_attribution_stripping"),
    SeedFlowProcessorSpec("SF-37", 3, "PREPARE", "Readiness Scoring", "calibrated_execution_readiness_vector", "evidence_grounded_readiness_formula", "compute_readiness_ambiguity_coherence_risk", "flag_not_ready_when_thresholds_fail"),
    SeedFlowProcessorSpec("SF-38", 3, "PREPARE", "Conflict Resolution", "contradiction_registry_and_resolutions", "discriminating_evidence_rules", "resolve_internal_conflicts_or_mark_open", "never_hide_unresolved_contradictions"),
    SeedFlowProcessorSpec("SF-39", 3, "PREPARE", "Stakeholder Review", "human_approval_and_review_requirements", "sovereignty_consent_criteria", "determine_when_human_approval_is_mandatory", "require_human_approval_on_a3_a4_high_critical"),
    SeedFlowProcessorSpec("SF-40", 3, "PREPARE", "Auditability Framework", "evidence_artifacts_and_verification_hooks", "audit_reproducibility_standard", "specify_receipts_logs_and_srt1_checks", "guarantee_post_execution_verifiability"),
    SeedFlowProcessorSpec("SF-41", 3, "PREPARE", "Persona Fit Validation", "required_mikh_and_bionetiks_competence_profile", "competence_fit_criteria", "emit_structured_mission_intelligence_profile", "never_select_modules_inside_seedflow"),
    SeedFlowProcessorSpec("SF-42", 3, "PREPARE", "Predictability Analysis", "determinism_variance_and_side_effect_bounds", "bounded_behavior_criteria", "bound_expected_outputs_and_side_effects", "flag_non_deterministic_external_dependencies"),
    SeedFlowProcessorSpec("SF-43", 3, "PREPARE", "Failure Mode Analysis", "failure_modes_triggers_and_safe_non_op", "fmea_verification_standard", "enumerate_failure_modes_and_safe_recovery", "ensure_life_safety_preserved_on_failure"),
)

assert len(SEEDFLOW_43_PROCESSORS) == 43
assert sum(1 for p in SEEDFLOW_43_PROCESSORS if p.phase == 1) == 13
assert sum(1 for p in SEEDFLOW_43_PROCESSORS if p.phase == 2) == 17
assert sum(1 for p in SEEDFLOW_43_PROCESSORS if p.phase == 3) == 13


_DOMAIN_KEYWORDS: dict[str, tuple[str, ...]] = {
    "security_defense": ("security", "defense", "covenant", "threat", "audit", "signature", "encrypt", "auth", "policy", "compliance", "firewall", "integrity"),
    "software_architecture": ("architecture", "code", "system", "module", "harness", "contract", "api", "database", "pipeline", "test", "deploy", "build", "refactor"),
    "governance_legal": ("governance", "legal", "law", "authority", "contract", "dispute", "regulation", "rights", "attribution", "patent", "evidence", "chronology"),
    "data_intelligence": ("data", "dataset", "analysis", "report", "metric", "model", "query", "knowledge", "research", "synthesis", "mikh", "seedlink"),
    "operations_execution": ("plan", "schedule", "workflow", "execute", "automation", "tool", "file", "sync", "migrate", "monitor", "backup", "rollback"),
    "human_empowerment": ("learn", "teach", "guide", "help", "create", "design", "co-create", "strategy", "community", "protect", "human"),
}

_AMBIGUITY_MARKERS = ("maybe", "something", "somehow", "etc", "stuff", "whatever", "tbd", "unsure", "unclear", "probably")
_CONSTRAINT_MARKERS = ("must", "never", "only", "without", "cannot", "preserve", "strictly", "limit", "within", "require", "no ")
_CAUSAL_MARKERS = ("because", "therefore", "causes", "leads to", "if ", "then ", "so that", "prevents", "depends on")
_ACTION_VERB_RE = re.compile(
    r"\b(analyze|audit|build|check|compare|compile|construct|create|design|diagnose|evaluate|execute|extract|"
    r"generate|implement|inspect|integrate|map|migrate|monitor|plan|preserve|protect|read|reconcile|refactor|"
    r"report|resolve|review|run|search|sign|summarize|synthesize|test|validate|verify|write)\b",
    re.IGNORECASE,
)
_CAPITALIZED_ENTITY_RE = re.compile(r"\b[A-Z][A-Za-z0-9_-]{2,}\b")


class SeedFlowOrgan:
    """S1 / H03 — 100% deterministic, zero-LLM 43-processor cognitive structuring engine."""

    component_id: str = H03_SEEDFLOW_COMPONENT
    llm_enabled: bool = False  # Hard constitutional invariant

    def __init__(
        self,
        *,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry,
        constitution_version: str,
        policy_digest: str,
    ) -> None:
        if signer.component_id != H03_SEEDFLOW_COMPONENT:
            raise ValueError(f"SeedFlowOrgan requires signer {H03_SEEDFLOW_COMPONENT!r}, got {signer.component_id!r}")
        self._signer = signer
        self._key_registry = key_registry
        self._constitution_version = constitution_version
        self._policy_digest = policy_digest

    def process(
        self,
        intake_envelope: HarnessContractEnvelope,
        *,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        """Process a verified SIG-1 CognitiveHandoffPackage through all 43 deterministic processors -> SIG-2."""
        if not isinstance(intake_envelope, HarnessContractEnvelope):
            raise HarnessContractError("RULE: NO RAW INPUT PASSES SEEDFLOW. Expected signed HarnessContractEnvelope.")

        ok, reason = verify_harness_contract(
            intake_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H02_INTAKE_COMPONENT}),
            expected_contract_type="CognitiveHandoffPackage",
        )
        if not ok:
            raise HarnessContractError(f"SeedFlow rejected unverified S0 intake contract: {reason}")

        pkg = intake_envelope.payload
        locked_intent = str(pkg["locked_intent"])
        normalized_intent = str(pkg["normalized_intent"])
        mission_id = intake_envelope.mission_id
        authority_class = str(pkg["authority_class"])
        risk_tier = str(pkg["risk_tier"])
        explicit_constraints = tuple(pkg.get("constraints") or ())
        requested_tool = pkg.get("requested_tool")
        requested_arguments = dict(pkg.get("requested_arguments") or {})

        # Deterministic signal & domain extraction (ZERO LLM)
        lower = normalized_intent.lower()
        words = re.findall(r"[a-zA-Z0-9_-]+", normalized_intent)
        domains = sorted(
            [dom for dom, kws in _DOMAIN_KEYWORDS.items() if any(kw in lower for kw in kws)]
        ) or ["general_reasoning"]
        action_verbs = sorted({m.group(1).lower() for m in _ACTION_VERB_RE.finditer(normalized_intent)}) or ["analyze"]
        entities = sorted({m.group(0) for m in _CAPITALIZED_ENTITY_RE.finditer(locked_intent)})[:16]
        ambiguity_hits = [m for m in _AMBIGUITY_MARKERS if re.search(rf"\b{re.escape(m)}\b", lower)]
        constraint_hits = [m.strip() for m in _CONSTRAINT_MARKERS if m in lower]
        causal_hits = [m.strip() for m in _CAUSAL_MARKERS if m in lower]

        # Reuse hardened B06 signal analyzer for deterministic covenant/ethical scanning
        class _SignalProbe:
            def __init__(self) -> None:
                self.tool_name = str(requested_tool or "cognitive_analysis")
                self.arguments = requested_arguments
                self.stated_intent = locked_intent
                self.origin_text = locked_intent
                self.proposed_plan = (locked_intent,)
                self.foreseeable_effects = ()
                self.llm_output = ""

        probe = _SignalProbe()
        op_signal = analyze_operation_signal(probe)
        implicit_tensions = detect_implicit_moral_tensions(probe, op_signal)

        # Calibrated deterministic metrics (evidence-grounded, never fixed constants)
        ambiguity_score = round(
            min(1.0, (0.35 if len(words) < 5 else 0.08) + 0.14 * len(ambiguity_hits) + (0.10 if not entities else 0.0)),
            4,
        )
        ethical_flags = tuple(sorted(set(op_signal.matched_categories.keys()) | set(implicit_tensions)))
        risk_base = {"Low": 0.15, "Medium": 0.42, "High": 0.72, "Critical": 0.92}.get(risk_tier, 0.35)
        if ethical_flags:
            risk_base = min(1.0, risk_base + 0.25)
        if authority_class in {"A3", "A4"}:
            risk_base = min(1.0, risk_base + 0.12)
        risk_score = round(risk_base, 4)

        truth_coherence = round(
            max(0.1, min(1.0, 0.94 - (0.30 * ambiguity_score) - (0.18 if ethical_flags else 0.0))),
            4,
        )
        readiness_score = round(
            max(0.05, min(1.0, (0.45 * truth_coherence) + (0.35 * (1.0 - ambiguity_score)) + (0.20 * (1.0 - min(0.8, risk_score * 0.5))))),
            4,
        )

        # Closed threshold loops per SEEDFLOW.webp blueprint
        phase1_redecomp_triggered = ambiguity_score > 0.65
        phase2_reeval_triggered = truth_coherence < 0.60
        phase3_risk_refine_triggered = risk_score > 0.70

        human_approval_required = authority_class in {"A3", "A4"} or risk_tier in {"High", "Critical"} or bool(ethical_flags)
        rollback_required = risk_tier in {"Medium", "High", "Critical"} or authority_class in {"A3", "A4"}

        # Run Full 3-Phase Deterministic Filter (Shared Cognitive Kernel + All 15 Condensed Deep Engines -> 1:1 SF-01..SF-43)
        full_3p: FullSeedFlowResult = run_full_3phase_filter(
            locked_intent,
            creator_id=creator_attribution.creator_id,
            origin_seed_id=creator_attribution.origin_seed_id,
            authority_class=authority_class,
            risk_tier=risk_tier,
            explicit_constraints=explicit_constraints,
            action_verbs=tuple(action_verbs),
            requested_tool=requested_tool,
            requested_arguments=requested_arguments,
        )
        p1_e1_output = full_3p.phase1.intent_goals_motivation
        p3_e2 = full_3p.phase3.feasibility_readiness
        p3_e1 = full_3p.phase3.ethical_bias_consent
        p3_e3 = full_3p.phase3.resilience_fmea

        # Preserve deep v2 domains from P1-E2 (never let legacy 6-domain dict overwrite them!)
        deep_domains = list(full_3p.phase1.context_stakeholders.operating_domains)
        if deep_domains:
            domains = list(dict.fromkeys(deep_domains + [d for d in domains if d != "general_reasoning"]))
        # Use calibrated Phase-3 readiness/ambiguity/coherence/risk metrics from P3-E2
        ambiguity_score = p3_e2.ambiguity_score
        truth_coherence = p3_e2.truth_coherence_score
        risk_score = p3_e2.risk_score
        readiness_score = p3_e2.readiness_score
        phase1_redecomp_triggered = p3_e2.phase1_redecomp_triggered
        phase2_reeval_triggered = p3_e2.phase2_reeval_triggered
        phase3_risk_refine_triggered = p3_e2.phase3_risk_refinement_triggered
        human_approval_required = p3_e1.human_approval_required
        rollback_required = p3_e3.rollback_required

        # Shared structured evidence pool passed deterministically across all 43 1:1 receipts
        ctx: dict[str, Any] = {
            "domains": domains,
            "action_verbs": action_verbs,
            "entities": entities,
            "word_count": len(words),
            "ambiguity_hits": ambiguity_hits,
            "constraint_hits": constraint_hits,
            "causal_hits": causal_hits,
            "explicit_constraints": explicit_constraints,
            "authority_class": authority_class,
            "risk_tier": risk_tier,
            "requested_tool": requested_tool,
            "ethical_flags": ethical_flags,
            "ambiguity_score": ambiguity_score,
            "truth_coherence": truth_coherence,
            "risk_score": risk_score,
            "readiness_score": readiness_score,
            "human_approval_required": human_approval_required,
            "rollback_required": rollback_required,
            "origin_seed_id": creator_attribution.origin_seed_id,
            "creator_id": creator_attribution.creator_id,
            "p1_e1": p1_e1_output,
            "full_3p": full_3p,
        }

        receipts: list[dict[str, Any]] = []
        phase1_outputs: dict[str, dict[str, Any]] = {}
        phase2_outputs: dict[str, dict[str, Any]] = {}
        phase3_outputs: dict[str, dict[str, Any]] = {}
        prev_digest = intake_envelope.content_digest

        for spec in SEEDFLOW_43_PROCESSORS:
            output = self._execute_processor(spec, locked_intent, ctx)
            deep_rec = full_3p.all_43_sf_receipts[spec.processor_id]
            output["deep_engine_id"] = deep_rec.parent_engine_id
            output["deep_receipt_digest"] = deep_rec.receipt_digest
            output["deep_reflexive_passed"] = deep_rec.reflexive_passed
            receipt_body = {
                "processor_id": spec.processor_id,
                "phase": spec.phase,
                "phase_name": spec.phase_name,
                "name": spec.name,
                "parent_deep_engine_id": deep_rec.parent_engine_id,
                "deep_receipt_digest": deep_rec.receipt_digest,
                "prev_receipt_digest": prev_digest,
                "output": output,
                "llm_invoked": False,
            }
            rec_digest = canonical_digest(receipt_body)
            receipt = {
                "processor_id": spec.processor_id,
                "phase": spec.phase,
                "phase_name": spec.phase_name,
                "name": spec.name,
                "parent_deep_engine_id": deep_rec.parent_engine_id,
                "deep_receipt_digest": deep_rec.receipt_digest,
                "deep_reflexive_passed": deep_rec.reflexive_passed,
                "prev_receipt_digest": prev_digest,
                "receipt_digest": rec_digest,
                "four_organ_dna": {
                    "ontology": spec.ontology_focus,
                    "epistemology": spec.epistemology_focus,
                    "procedure": spec.procedure_focus,
                    "reflexivity": spec.reflexivity_focus,
                },
                "llm_invoked": False,
            }
            receipts.append(receipt)
            prev_digest = rec_digest

            if spec.phase == 1:
                phase1_outputs[spec.processor_id] = output
            elif spec.phase == 2:
                phase2_outputs[spec.processor_id] = output
            else:
                phase3_outputs[spec.processor_id] = output

        # Assemble canonical 3 phase packages (UCS -> VRM -> ERI) + Mission Intelligence Profile
        ucs = {
            "structured_entities": entities,
            "domains": domains,
            "detected_action_verbs": action_verbs,
            "explicit_constraints": list(explicit_constraints),
            "inferred_constraint_markers": constraint_hits,
            "ambiguity_hits": ambiguity_hits,
            "ambiguity_score": ambiguity_score,
            "re_decomposition_loop_triggered": phase1_redecomp_triggered,
            "ethical_preliminary_flags": list(ethical_flags),
            "cognitive_kernel": full_3p.kernel_summary,
            "deep_engines": {
                "P1-E1": full_3p.phase1.intent_goals_motivation.to_dict(),
                "P1-E2": full_3p.phase1.context_stakeholders.to_dict(),
                "P1-E3": full_3p.phase1.needs_data.to_dict(),
                "P1-E4": full_3p.phase1.boundaries_priorities.to_dict(),
                "P1-E5": full_3p.phase1.assumptions_ethics_norm.to_dict(),
            },
            "phase1_processors": phase1_outputs,
        }
        vrm = {
            "causal_markers": causal_hits,
            "risk_tier": risk_tier,
            "risk_score": risk_score,
            "truth_coherence_score": truth_coherence,
            "reevaluation_loop_triggered": phase2_reeval_triggered,
            "candidate_options": phase2_outputs["SF-21"]["options"],
            "decision_criteria": phase2_outputs["SF-22"]["criteria"],
            "sequencing_steps": phase2_outputs["SF-28"]["sequence"],
            "premortem_failure_hypotheses": phase2_outputs["SF-30"]["failure_hypotheses"],
            "deep_engines": {
                "P2-E1": full_3p.phase2.causal_dynamics.to_dict(),
                "P2-E2": full_3p.phase2.scenarios_risk_premortem.to_dict(),
                "P2-E3": full_3p.phase2.strategy_options.to_dict(),
                "P2-E4": full_3p.phase2.decision_eval.to_dict(),
                "P2-E5": full_3p.phase2.resources_optimization.to_dict(),
                "P2-E6": full_3p.phase2.synthesis_playbook.to_dict(),
            },
            "phase2_processors": phase2_outputs,
        }
        mission_intelligence_profile = dict(full_3p.phase3.protocol_profile.mission_intelligence_profile)
        mission_intelligence_profile["required_domains"] = list(domains)
        mission_intelligence_profile["required_capabilities"] = list(dict.fromkeys(list(mission_intelligence_profile.get("required_capabilities") or []) + action_verbs))
        mission_intelligence_profile["ambiguity_gaps"] = list(
            dict.fromkeys(list(mission_intelligence_profile.get("ambiguity_gaps") or []) + ambiguity_hits)
        )
        mission_intelligence_profile["suggested_competence_boundary"] = f"{domains[0]}::{'+'.join(action_verbs[:3])}"

        eri = {
            "clear_objectives": phase1_outputs["SF-09"]["goals"],
            "prioritized_action_frames": phase2_outputs["SF-29"]["action_frames"],
            "resource_and_competence_needs": mission_intelligence_profile,
            "risk_mitigation_plan": phase3_outputs["SF-43"]["mitigations"],
            "risk_refinement_loop_triggered": phase3_risk_refine_triggered,
            "human_approval_required": human_approval_required,
            "rollback_required": rollback_required,
            "success_criteria": phase3_outputs["SF-40"]["audit_criteria"],
            "deep_engines": {
                "P3-E1": full_3p.phase3.ethical_bias_consent.to_dict(),
                "P3-E2": full_3p.phase3.feasibility_readiness.to_dict(),
                "P3-E3": full_3p.phase3.resilience_fmea.to_dict(),
                "P3-E4": full_3p.phase3.protocol_profile.to_dict(),
            },
            "phase3_processors": phase3_outputs,
        }

        epistemological = EpistemologicalPackage(
            package_id=f"sf_pkg_{secrets.token_hex(8)}",
            mission_id=mission_id,
            llm_invoked=False,
            processor_count=43,
            phase1_count=13,
            phase2_count=17,
            phase3_count=13,
            ucs=ucs,
            vrm=vrm,
            eri=eri,
            mission_intelligence_profile=mission_intelligence_profile,
            processor_receipts=tuple(receipts),
            receipt_chain_head=prev_digest,
            readiness_score=readiness_score,
            truth_coherence_score=truth_coherence,
            ambiguity_score=ambiguity_score,
            risk_score=risk_score,
        )

        return seal_harness_contract(
            contract_id=epistemological.package_id,
            payload_obj=epistemological,
            sig_stage="SIG-2",
            sig_id=f"SIG-2:{epistemological.package_id}",
            parent_sig_id=intake_envelope.sig_id,
            mission_id=mission_id,
            target_component_id=H06_SEEDLINK_COMPONENT,
            constitution_version=self._constitution_version,
            policy_digest=self._policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )

    def _execute_processor(
        self,
        spec: SeedFlowProcessorSpec,
        locked_intent: str,
        ctx: dict[str, Any],
    ) -> dict[str, Any]:
        """Deterministic domain-grounded output for each specific SF-01..SF-43 processor."""
        pid = spec.processor_id
        domains = ctx["domains"]
        verbs = ctx["action_verbs"]
        entities = ctx["entities"]
        constraints = list(ctx["explicit_constraints"])
        ethical_flags = list(ctx["ethical_flags"])

        full_3p: FullSeedFlowResult = ctx["full_3p"]
        p1 = full_3p.phase1
        p2 = full_3p.phase2
        p3 = full_3p.phase3

        def _ser(items: Any) -> list[Any]:
            return [x.to_dict() if hasattr(x, "to_dict") else x for x in items]

        if pid == "SF-01":
            p1_e1 = ctx["p1_e1"]
            return {
                "primary_intent": locked_intent,
                "action_verbs": verbs,
                "origin_seed_id": ctx["origin_seed_id"],
                "deep_engine_id": "P1-E1",
                "requested_actions": [x.text for x in p1_e1.requested_actions],
                "means": [x.text for x in p1_e1.means],
                "desired_outcomes": [x.text for x in p1_e1.desired_outcomes],
                "beneficiaries": [x.text for x in p1_e1.beneficiaries],
                "exclusions": [x.text for x in p1_e1.exclusions],
                "preferences": [x.text for x in p1_e1.preferences],
                "ambiguities": [x.text for x in p1_e1.ambiguities],
                "sf_receipt_digest": p1_e1.sf_receipts["SF-01"].receipt_digest,
            }
        if pid == "SF-02":
            return {
                "domains": list(p1.context_stakeholders.operating_domains),
                "context_dimensions": _ser(p1.context_stakeholders.context_dimensions),
                "key_problem_components": _ser(p1.context_stakeholders.key_problem_components),
                "entity_count": len(entities),
                "word_count": ctx["word_count"],
            }
        if pid == "SF-03":
            return {
                "originator": ctx["creator_id"],
                "stakeholders": _ser(p1.context_stakeholders.stakeholders),
                "stakeholder_tensions": _ser(p1.context_stakeholders.stakeholder_tensions),
            }
        if pid == "SF-04":
            return {
                "competence_needs": _ser(p1.needs_data.needs),
                "tool_need": ctx["requested_tool"],
            }
        if pid == "SF-05":
            return {
                "supplied_data": _ser(p1.needs_data.supplied_data_items),
                "missing_data": _ser(p1.needs_data.missing_data_requirements),
            }
        if pid == "SF-06":
            return {
                "authority_class": p1.boundaries_priorities.authority_class,
                "risk_tier": p1.boundaries_priorities.risk_tier,
                "in_scope_domains": list(p1.context_stakeholders.operating_domains),
                "in_scope_boundaries": _ser(p1.boundaries_priorities.in_scope_boundaries),
                "out_of_scope_exclusions": _ser(p1.boundaries_priorities.out_of_scope_exclusions),
            }
        if pid == "SF-07":
            return {
                "explicit_constraints": constraints,
                "constraints": _ser(p1.boundaries_priorities.constraints),
                "covenant_law": "SPDI-A001",
            }
        if pid == "SF-08":
            return {"assumptions": _ser(p1.assumptions_ethics_norm.assumptions)}
        if pid == "SF-09":
            p1_e1 = ctx["p1_e1"]
            return {
                "goals": [g.statement for g in p1_e1.goals] or [f"Accomplish bounded {v} within {domains[0]} faithfully to SIG-0" for v in verbs[:3]],
                "deep_engine_id": "P1-E1",
                "defined_goals": _ser(p1_e1.goals),
                "supporting_objectives": _ser(p1_e1.supporting_objectives),
                "goal_displacement_guards": list(p1_e1.goal_displacement_guards),
                "sf_receipt_digest": p1_e1.sf_receipts["SF-09"].receipt_digest,
            }
        if pid == "SF-10":
            return {"priority_order": _ser(p1.boundaries_priorities.priority_hierarchy)}
        if pid == "SF-11":
            ea = p1.assumptions_ethics_norm.ethics_assessment
            return {
                "ethical_flags": list(ea.ethical_concerns),
                "established_violations": list(ea.established_violations),
                "covenant_clean": bool(ea.covenant_clean),
            }
        if pid == "SF-12":
            return {
                "canonical_entities": list(p1.assumptions_ethics_norm.canonical_entities),
                "canonical_domains": list(p1.context_stakeholders.operating_domains),
                "canonical_terms": dict(p1.assumptions_ethics_norm.canonical_terms_map),
            }
        if pid == "SF-13":
            p1_e1 = ctx["p1_e1"]
            has_contra = full_3p.kernel_summary.get("contradiction_count", 0) > 0
            return {
                "purpose_alignment": "COVENANT_REVIEW_REQUIRED" if (ethical_flags or has_contra) else "LEGITIMATE_HUMAN_EMPOWERMENT",
                "deep_engine_id": "P1-E1",
                "motivation_profile": p1_e1.motivation_profile.to_dict(),
                "sf_receipt_digest": p1_e1.sf_receipts["SF-13"].receipt_digest,
            }
        if pid == "SF-14":
            return {"scenarios": _ser(p2.scenarios_risk_premortem.scenarios)}
        if pid == "SF-15":
            return {"root_drivers": _ser(p2.causal_dynamics.root_drivers)}
        if pid == "SF-16":
            return {
                "risk_tier": ctx["risk_tier"],
                "risk_score": ctx["risk_score"],
                "risks": _ser(p2.scenarios_risk_premortem.risks),
                "rollback_required": ctx["rollback_required"],
            }
        if pid == "SF-17":
            return {"opportunities": _ser(p2.strategy_options.opportunities)}
        if pid == "SF-18":
            sw = p2.strategy_options.swot
            return sw.to_dict() if hasattr(sw, "to_dict") else dict(sw)
        if pid == "SF-19":
            return {
                "system_dependencies": _ser(p2.causal_dynamics.system_stocks_and_flows),
                "second_order_effects": _ser(p2.causal_dynamics.second_order_effects),
            }
        if pid == "SF-20":
            return {"feedback_loops": _ser(p2.causal_dynamics.feedback_loops)}
        if pid == "SF-21":
            return {"options": _ser(p2.strategy_options.options)}
        if pid == "SF-22":
            return {"criteria": _ser(p2.decision_eval.criteria)}
        if pid == "SF-23":
            return {
                "selected_option": p2.decision_eval.recommended_option_id,
                "evaluations": _ser(p2.decision_eval.evaluations),
                "scalar_morality_used": p2.decision_eval.scalar_morality_used,
            }
        if pid == "SF-24":
            return {
                "required_competence_domains": list(p2.resources_optimization.required_competence_domains),
                "required_data_inputs": list(p2.resources_optimization.required_data_inputs),
                "required_tools": list(p2.resources_optimization.required_tools),
                "authority_class": ctx["authority_class"],
            }
        if pid == "SF-25":
            return {
                "least_authority_target": p2.resources_optimization.least_authority_level,
                "optimization_invariants": _ser(p2.resources_optimization.optimization_invariants),
                "safety_over_speed_enforced": p2.resources_optimization.safety_over_speed_enforced,
            }
        if pid == "SF-26":
            return {"synthesis_summary": p2.synthesis_playbook.synthesis_summary}
        if pid == "SF-27":
            return {
                "innovation_candidates": _ser(p2.strategy_options.innovation_candidates),
                "mikh_construction_candidate": True,
                "governed_admission_required": True,
            }
        if pid == "SF-28":
            return {"sequence": list(p2.synthesis_playbook.sequence_order), "has_cycle": p2.synthesis_playbook.has_sequence_cycle}
        if pid == "SF-29":
            return {
                "action_frames": [
                    {
                        **af.to_dict(),
                        "verb": verbs[i % len(verbs)],
                        "domain": domains[0],
                    }
                    for i, af in enumerate(p2.synthesis_playbook.action_frames)
                ]
            }
        if pid == "SF-30":
            return {"failure_hypotheses": _ser(p2.scenarios_risk_premortem.premortem_hypotheses)}
        if pid == "SF-31":
            return {
                "ethical_impact": p3.ethical_bias_consent.ethical_impact_posture,
                "human_impact_summary": p3.ethical_bias_consent.human_impact_summary,
                "flags": list(p1.assumptions_ethics_norm.ethics_assessment.ethical_concerns),
            }
        if pid == "SF-32":
            return {
                "feasible": p3.feasibility_readiness.feasibility_status != "BLOCKED_BY_COVENANT_OR_CONTRADICTION",
                "feasibility_status": p3.feasibility_readiness.feasibility_status,
                "blocking_gaps": _ser(p3.feasibility_readiness.blocking_gaps),
            }
        if pid == "SF-33":
            return {
                "rollback_required": p3.resilience_fmea.rollback_required,
                "single_points_of_failure": _ser(p3.resilience_fmea.single_points_of_failure),
                "safe_non_operation_available": p3.resilience_fmea.safe_non_operation_available,
            }
        if pid == "SF-34":
            return {"bias_warnings": _ser(p3.ethical_bias_consent.bias_warnings)}
        if pid == "SF-35":
            return {"mandatory_gates": list(p3.protocol_profile.mandatory_checkpoints)}
        if pid == "SF-36":
            return {
                "origin_seed_id": ctx["origin_seed_id"],
                "creator_id": ctx["creator_id"],
                "attribution_non_strippable": p3.protocol_profile.attribution_non_strippable,
            }
        if pid == "SF-37":
            return {
                "readiness_score": p3.feasibility_readiness.readiness_score,
                "truth_coherence": p3.feasibility_readiness.truth_coherence_score,
                "ambiguity_score": p3.feasibility_readiness.ambiguity_score,
            }
        if pid == "SF-38":
            return {
                "unresolved_conflicts": _ser(p3.feasibility_readiness.open_tensions_and_conflicts),
                "conflict_suppressed": p3.feasibility_readiness.conflicts_suppressed,
            }
        if pid == "SF-39":
            return {
                "human_approval_required": p3.ethical_bias_consent.human_approval_required,
                "stakeholder_review_items": _ser(p3.ethical_bias_consent.stakeholder_review_items),
                "authority_class": ctx["authority_class"],
            }
        if pid == "SF-40":
            return {"audit_criteria": list(p3.protocol_profile.audit_criteria)}
        if pid == "SF-41":
            return {
                "competence_profile_domains": list(domains),
                "competence_verbs": verbs,
                "seedflow_selected_modules": p3.protocol_profile.seedflow_selected_modules,
            }
        if pid == "SF-42":
            return {
                "deterministic_pipeline": True,
                "predictability_bounds": _ser(p3.resilience_fmea.predictability_bounds),
                "external_variance_flags": _ser(p3.resilience_fmea.external_variance_flags),
                "external_side_effect_risk": ctx["risk_tier"],
            }
        # SF-43 Failure Mode Analysis
        return {
            "failure_modes": _ser(p3.resilience_fmea.fmea_table),
            "mitigations": [fm.mitigation for fm in p3.resilience_fmea.fmea_table],
        }
