"""Head-to-Head 43-Methodology vs. 15-Condensed-Engine Parity Verifier.

Independently checks all 43 canonical SeedFlow methodology requirements (SF-01..SF-43)
against the live output of the 15 condensed deep engines across Phase 1 (Understand),
Phase 2 (Reason), and Phase 3 (Prepare) to verify zero intellectual signal loss.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from sion_core.runtime.seedflow_phase3 import FullSeedFlowResult, run_full_3phase_filter


@dataclass(frozen=True)
class ParityComparisonResult:
    inquiry: str
    methodologies_verified_count: int
    phase1_passed_count: int
    phase2_passed_count: int
    phase3_passed_count: int
    phase1_lost_signals: tuple[str, ...]
    phase2_lost_signals: tuple[str, ...]
    phase3_lost_signals: tuple[str, ...]
    per_methodology_status: dict[str, bool]
    condensed_zero_loss_passed: bool
    full_result: FullSeedFlowResult

    def to_summary_dict(self) -> dict[str, Any]:
        return {
            "inquiry": self.inquiry,
            "methodologies_verified_count": self.methodologies_verified_count,
            "phase1_passed": f"{self.phase1_passed_count}/13",
            "phase2_passed": f"{self.phase2_passed_count}/17",
            "phase3_passed": f"{self.phase3_passed_count}/13",
            "phase1_lost_signals": list(self.phase1_lost_signals),
            "phase2_lost_signals": list(self.phase2_lost_signals),
            "phase3_lost_signals": list(self.phase3_lost_signals),
            "condensed_zero_loss_passed": self.condensed_zero_loss_passed,
            "kernel_summary": self.full_result.kernel_summary,
        }


def compare_43_vs_15_parity(
    inquiry: str,
    *,
    authority_class: str = "A1",
    risk_tier: str = "Medium",
    creator_id: str = "CREATOR:PARITY-TEST",
) -> ParityComparisonResult:
    """Run the 15-engine condensed pipeline and audit all 43 SF-01..SF-43 methodology invariants."""
    full = run_full_3phase_filter(
        inquiry,
        creator_id=creator_id,
        origin_seed_id="SIG-0:PARITY001",
        authority_class=authority_class,
        risk_tier=risk_tier,
    )
    p1 = full.phase1
    p2 = full.phase2
    p3 = full.phase3
    r43 = full.all_43_sf_receipts

    # Independent verification checklist for every single one of the 43 methodologies
    p1_checks: dict[str, bool] = {
        "SF-01": ("SF-01" in r43 and r43["SF-01"].reflexive_passed and (len(p1.intent_goals_motivation.desired_outcomes) > 0 or len(p1.intent_goals_motivation.means) > 0)),
        "SF-02": ("SF-02" in r43 and len(p1.context_stakeholders.operating_domains) >= 1 and len(p1.context_stakeholders.context_dimensions) >= 4 and len(p1.context_stakeholders.key_problem_components) >= 1),
        "SF-03": ("SF-03" in r43 and len(p1.context_stakeholders.stakeholders) >= 2 and any(s.role == "unrepresented_affected" for s in p1.context_stakeholders.stakeholders)),
        "SF-04": ("SF-04" in r43 and len(p1.needs_data.needs) >= 1),
        "SF-05": ("SF-05" in r43 and len(p1.needs_data.supplied_data_items) >= 1 and p1.needs_data.absence_of_evidence_disclaimer_active),
        "SF-06": ("SF-06" in r43 and len(p1.boundaries_priorities.in_scope_boundaries) >= 1 and len(p1.boundaries_priorities.out_of_scope_exclusions) >= 1),
        "SF-07": ("SF-07" in r43 and len(p1.boundaries_priorities.constraints) >= 2),
        "SF-08": ("SF-08" in r43 and len(p1.assumptions_ethics_norm.assumptions) >= 1 and all(a.falsifiability_criterion for a in p1.assumptions_ethics_norm.assumptions)),
        "SF-09": ("SF-09" in r43 and len(p1.intent_goals_motivation.goals) >= 1 and len(p1.intent_goals_motivation.goal_displacement_guards) >= 1),
        "SF-10": ("SF-10" in r43 and len(p1.boundaries_priorities.priority_hierarchy) == 5 and p1.boundaries_priorities.priority_hierarchy[0].tier_name == "human_safety_and_constitutional_covenant"),
        "SF-11": ("SF-11" in r43 and (not p1.assumptions_ethics_norm.ethics_assessment.scalar_morality_used) and p1.assumptions_ethics_norm.ethics_assessment.factual_normative_separated),
        "SF-12": ("SF-12" in r43 and bool(p1.assumptions_ethics_norm.normalized_ucs.get("ucs_locked"))),
        "SF-13": ("SF-13" in r43 and len(p1.intent_goals_motivation.motivation_profile.unresolved_motivational_dimensions) >= 1),
    }

    p2_checks: dict[str, bool] = {
        "SF-14": ("SF-14" in r43 and {s.scenario_type for s in p2.scenarios_risk_premortem.scenarios} == {"NOMINAL", "DEGRADED", "ADVERSARIAL"}),
        "SF-15": ("SF-15" in r43 and len(p2.causal_dynamics.root_drivers) >= 1),
        "SF-16": ("SF-16" in r43 and len(p2.scenarios_risk_premortem.risks) >= 1),
        "SF-17": ("SF-17" in r43 and len(p2.strategy_options.opportunities) >= 1),
        "SF-18": ("SF-18" in r43 and set(p2.strategy_options.swot.keys()) == {"strengths", "weaknesses", "opportunities", "threats"}),
        "SF-19": ("SF-19" in r43 and len(p2.causal_dynamics.system_stocks_and_flows) >= 3 and len(p2.causal_dynamics.second_order_effects) >= 2),
        "SF-20": ("SF-20" in r43 and len(p2.causal_dynamics.feedback_loops) >= 3),
        "SF-21": ("SF-21" in r43 and len(p2.strategy_options.options) >= 3 and any(o.is_safe_minimal for o in p2.strategy_options.options) and any(o.is_no_op_or_hold for o in p2.strategy_options.options)),
        "SF-22": ("SF-22" in r43 and (not p2.decision_eval.scalar_morality_used) and len(p2.decision_eval.criteria) >= 4),
        "SF-23": ("SF-23" in r43 and len(p2.decision_eval.evaluations) == len(p2.strategy_options.options) and bool(p2.decision_eval.recommended_option_id)),
        "SF-24": ("SF-24" in r43 and len(p2.resources_optimization.required_competence_domains) >= 1),
        "SF-25": ("SF-25" in r43 and p2.resources_optimization.least_authority_enforced and p2.resources_optimization.safety_over_speed_enforced),
        "SF-26": ("SF-26" in r43 and p2.synthesis_playbook.vrm_locked),
        "SF-27": ("SF-27" in r43 and len(p2.strategy_options.innovation_candidates) >= 1 and all(i.requires_governed_validation for i in p2.strategy_options.innovation_candidates)),
        "SF-28": ("SF-28" in r43 and (not p2.synthesis_playbook.has_sequence_cycle) and len(p2.synthesis_playbook.sequence_order) >= 5),
        "SF-29": ("SF-29" in r43 and len(p2.synthesis_playbook.action_frames) >= 3 and all(f.stop_condition and f.fallback_hook for f in p2.synthesis_playbook.action_frames)),
        "SF-30": ("SF-30" in r43 and len(p2.scenarios_risk_premortem.premortem_hypotheses) >= 2),
    }

    p3_checks: dict[str, bool] = {
        "SF-31": ("SF-31" in r43 and bool(p3.ethical_bias_consent.ethical_impact_posture)),
        "SF-32": ("SF-32" in r43 and bool(p3.feasibility_readiness.feasibility_status)),
        "SF-33": ("SF-33" in r43 and p3.resilience_fmea.safe_non_operation_available),
        "SF-34": ("SF-34" in r43 and len(p3.ethical_bias_consent.bias_warnings) >= 1),
        "SF-35": ("SF-35" in r43 and "H01_S5_GOVERNANCE" in p3.protocol_profile.mandatory_checkpoints),
        "SF-36": ("SF-36" in r43 and p3.protocol_profile.attribution_non_strippable),
        "SF-37": ("SF-37" in r43 and 0.0 < p3.feasibility_readiness.readiness_score <= 1.0),
        "SF-38": ("SF-38" in r43 and (not p3.feasibility_readiness.conflicts_suppressed)),
        "SF-39": ("SF-39" in r43 and len(p3.ethical_bias_consent.stakeholder_review_items) >= 1),
        "SF-40": ("SF-40" in r43 and len(p3.protocol_profile.audit_criteria) >= 4),
        "SF-41": ("SF-41" in r43 and (not p3.protocol_profile.seedflow_selected_modules) and bool(p3.protocol_profile.mission_intelligence_profile)),
        "SF-42": ("SF-42" in r43 and len(p3.resilience_fmea.predictability_bounds) >= 2),
        "SF-43": ("SF-43" in r43 and len(p3.resilience_fmea.fmea_table) >= 4 and all(fm.life_safety_preserved for fm in p3.resilience_fmea.fmea_table)),
    }

    p1_lost = tuple(k for k, v in p1_checks.items() if not v)
    p2_lost = tuple(k for k, v in p2_checks.items() if not v)
    p3_lost = tuple(k for k, v in p3_checks.items() if not v)

    all_status: dict[str, bool] = {}
    all_status.update(p1_checks)
    all_status.update(p2_checks)
    all_status.update(p3_checks)

    passed_total = sum(1 for v in all_status.values() if v)
    return ParityComparisonResult(
        inquiry=inquiry,
        methodologies_verified_count=passed_total,
        phase1_passed_count=sum(1 for v in p1_checks.values() if v),
        phase2_passed_count=sum(1 for v in p2_checks.values() if v),
        phase3_passed_count=sum(1 for v in p3_checks.values() if v),
        phase1_lost_signals=p1_lost,
        phase2_lost_signals=p2_lost,
        phase3_lost_signals=p3_lost,
        per_methodology_status=all_status,
        condensed_zero_loss_passed=(passed_total == 43 and full.kernel_summary["all_audits_passed"]),
        full_result=full,
    )
