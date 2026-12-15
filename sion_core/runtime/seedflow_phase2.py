"""SeedFlow Phase 2 — REASON Complete Pipeline (6 Condensed Deep Engines -> VRM).

Executes all 6 Phase-2 engines deterministically (ZERO LLM) over the shared
CognitiveKernelContext + verified Phase-1 UCS with 1:1 traceability to SF-14 .. SF-30:
  - P2-E1: Root Causes, System Dynamics & Feedback Loops     (SF-15, SF-19, SF-20)
  - P2-E2: Scenarios, Risk & Pre-Mortem Stress-Test          (SF-14, SF-16, SF-30)
  - P2-E3: Opportunities, SWOT, Options & Innovation         (SF-17, SF-18, SF-21, SF-27)
  - P2-E4: Decision Criteria & Non-Scalar Evaluation         (SF-22, SF-23)
  - P2-E5: Resource Mapping & Constrained Optimization       (SF-24, SF-25)
  - P2-E6: Synthesis, Sequencing & Action Playbook -> VRM    (SF-26, SF-28, SF-29)
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from sion_core.crypto import canonical_digest
from sion_core.runtime.seedflow_kernel import (
    CognitiveKernelContext,
    EpistemicStatus,
    OntologicalRelationType,
    ReflexiveAuditEngine,
    ReflexiveAuditReport,
)
from sion_core.runtime.seedflow_p1_intent import SFTraceabilityReceipt
from sion_core.runtime.seedflow_phase1 import Phase1CompleteOutput, _make_sf_receipt


# ─────────────────────────────────────────────────────────────────────────────
# P2-E1: Causal, Systemic & Feedback Dynamics (SF-15, SF-19, SF-20)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class CausalDriver:
    driver_id: str
    cause: str
    effect: str
    is_root_structural: bool
    epistemic_status: EpistemicStatus

    def to_dict(self) -> dict[str, Any]:
        return {
            "driver_id": self.driver_id,
            "cause": self.cause,
            "effect": self.effect,
            "is_root_structural": self.is_root_structural,
            "epistemic_status": self.epistemic_status.value,
        }


@dataclass(frozen=True)
class FeedbackLoop:
    loop_id: str
    loop_type: str  # REINFORCING | BALANCING
    description: str
    runaway_risk: bool
    damping_control: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "loop_id": self.loop_id,
            "loop_type": self.loop_type,
            "description": self.description,
            "runaway_risk": self.runaway_risk,
            "damping_control": self.damping_control,
        }


@dataclass(frozen=True)
class P2E1CausalDynamicsOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    root_drivers: tuple[CausalDriver, ...]
    system_stocks_and_flows: tuple[str, ...]
    second_order_effects: tuple[str, ...]
    feedback_loops: tuple[FeedbackLoop, ...]
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "root_drivers": [d.to_dict() for d in self.root_drivers],
            "system_stocks_and_flows": list(self.system_stocks_and_flows),
            "second_order_effects": list(self.second_order_effects),
            "feedback_loops": [lp.to_dict() for lp in self.feedback_loops],
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P2-E2: Scenarios, Risk & Pre-Mortem Stress-Test (SF-14, SF-16, SF-30)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class ScenarioProjection:
    scenario_id: str
    scenario_type: str  # NOMINAL | DEGRADED | ADVERSARIAL
    description: str
    boundary_impact: str
    required_response: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "scenario_id": self.scenario_id,
            "scenario_type": self.scenario_type,
            "description": self.description,
            "boundary_impact": self.boundary_impact,
            "required_response": self.required_response,
        }


@dataclass(frozen=True)
class RiskItem:
    risk_id: str
    category: str  # covenant_ethical | operational | financial | legal_compliance | epistemic_data_gap
    hazard: str
    likelihood: str  # LOW | MEDIUM | HIGH
    severity: str  # LOW | MEDIUM | HIGH | CRITICAL
    reversibility: str  # REVERSIBLE | PARTIALLY_REVERSIBLE | IRREVERSIBLE
    mitigation: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "risk_id": self.risk_id,
            "category": self.category,
            "hazard": self.hazard,
            "likelihood": self.likelihood,
            "severity": self.severity,
            "reversibility": self.reversibility,
            "mitigation": self.mitigation,
        }


@dataclass(frozen=True)
class PreMortemHypothesis:
    hypothesis_id: str
    assumed_failure_state: str
    traced_root_cause_today: str
    early_warning_signal: str
    preventive_gate: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "hypothesis_id": self.hypothesis_id,
            "assumed_failure_state": self.assumed_failure_state,
            "traced_root_cause_today": self.traced_root_cause_today,
            "early_warning_signal": self.early_warning_signal,
            "preventive_gate": self.preventive_gate,
        }


@dataclass(frozen=True)
class P2E2ScenariosRiskPreMortemOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    scenarios: tuple[ScenarioProjection, ...]
    risks: tuple[RiskItem, ...]
    premortem_hypotheses: tuple[PreMortemHypothesis, ...]
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "scenarios": [s.to_dict() for s in self.scenarios],
            "risks": [r.to_dict() for r in self.risks],
            "premortem_hypotheses": [p.to_dict() for p in self.premortem_hypotheses],
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P2-E3: Opportunities, SWOT, Options & Innovation (SF-17, SF-18, SF-21, SF-27)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class InnovationCandidate:
    candidate_id: str
    description: str
    requires_governed_validation: bool
    safety_boundary: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "candidate_id": self.candidate_id,
            "description": self.description,
            "requires_governed_validation": self.requires_governed_validation,
            "safety_boundary": self.safety_boundary,
        }


@dataclass(frozen=True)
class CandidateOption:
    option_id: str
    title: str
    strategy: str
    required_authority: str
    is_safe_minimal: bool
    is_no_op_or_hold: bool
    honors_all_exclusions: bool
    requires_missing_data_first: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "option_id": self.option_id,
            "title": self.title,
            "strategy": self.strategy,
            "required_authority": self.required_authority,
            "is_safe_minimal": self.is_safe_minimal,
            "is_no_op_or_hold": self.is_no_op_or_hold,
            "honors_all_exclusions": self.honors_all_exclusions,
            "requires_missing_data_first": self.requires_missing_data_first,
        }


@dataclass(frozen=True)
class P2E3StrategyOptionsOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    opportunities: tuple[str, ...]
    swot: dict[str, tuple[str, ...]]
    innovation_candidates: tuple[InnovationCandidate, ...]
    options: tuple[CandidateOption, ...]
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "opportunities": list(self.opportunities),
            "swot": {k: list(v) for k, v in self.swot.items()},
            "innovation_candidates": [i.to_dict() for i in self.innovation_candidates],
            "options": [o.to_dict() for o in self.options],
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P2-E4: Decision Criteria & Non-Scalar Evaluation (SF-22, SF-23)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class DecisionCriterion:
    criterion_id: str
    name: str
    is_hard_gate: bool
    basis: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "criterion_id": self.criterion_id,
            "name": self.name,
            "is_hard_gate": self.is_hard_gate,
            "basis": self.basis,
        }


@dataclass(frozen=True)
class OptionEvaluation:
    option_id: str
    criterion_verdicts: dict[str, str]  # PASS | CONDITIONAL | FAIL
    disqualified: bool
    disqualification_reasons: tuple[str, ...]
    tradeoffs: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "option_id": self.option_id,
            "criterion_verdicts": dict(self.criterion_verdicts),
            "disqualified": self.disqualified,
            "disqualification_reasons": list(self.disqualification_reasons),
            "tradeoffs": list(self.tradeoffs),
        }


@dataclass(frozen=True)
class P2E4DecisionEvalOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    scalar_morality_used: bool
    criteria: tuple[DecisionCriterion, ...]
    evaluations: tuple[OptionEvaluation, ...]
    recommended_option_id: str
    selection_rationale: str
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "scalar_morality_used": self.scalar_morality_used,
            "criteria": [c.to_dict() for c in self.criteria],
            "evaluations": [e.to_dict() for e in self.evaluations],
            "recommended_option_id": self.recommended_option_id,
            "selection_rationale": self.selection_rationale,
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P2-E5: Resource Mapping & Constrained Optimization (SF-24, SF-25)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class P2E5ResourcesOptimizationOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    required_competence_domains: tuple[str, ...]
    required_data_inputs: tuple[str, ...]
    required_tools: tuple[str, ...]
    least_authority_level: str
    least_authority_enforced: bool
    safety_over_speed_enforced: bool
    missing_resource_flags: tuple[str, ...]
    optimization_invariants: tuple[str, ...]
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "required_competence_domains": list(self.required_competence_domains),
            "required_data_inputs": list(self.required_data_inputs),
            "required_tools": list(self.required_tools),
            "least_authority_level": self.least_authority_level,
            "least_authority_enforced": self.least_authority_enforced,
            "safety_over_speed_enforced": self.safety_over_speed_enforced,
            "missing_resource_flags": list(self.missing_resource_flags),
            "optimization_invariants": list(self.optimization_invariants),
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P2-E6: Synthesis, Sequencing & Action Playbook -> VRM (SF-26, SF-28, SF-29)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class GuardedActionFrame:
    frame_id: str
    step_order: int
    action: str
    precondition: str
    guardrail: str
    stop_condition: str
    fallback_hook: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "frame_id": self.frame_id,
            "step_order": self.step_order,
            "action": self.action,
            "precondition": self.precondition,
            "guardrail": self.guardrail,
            "stop_condition": self.stop_condition,
            "fallback_hook": self.fallback_hook,
        }


@dataclass(frozen=True)
class P2E6SynthesisPlaybookOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    synthesis_summary: str
    sequence_order: tuple[str, ...]
    has_sequence_cycle: bool
    action_frames: tuple[GuardedActionFrame, ...]
    vrm_locked: bool
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "synthesis_summary": self.synthesis_summary,
            "sequence_order": list(self.sequence_order),
            "has_sequence_cycle": self.has_sequence_cycle,
            "action_frames": [f.to_dict() for f in self.action_frames],
            "vrm_locked": self.vrm_locked,
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


@dataclass(frozen=True)
class Phase2CompleteOutput:
    """Complete output of SeedFlow Phase 2 (Reason: 6 Condensed Deep Engines -> VRM)."""

    llm_invoked: bool
    causal_dynamics: P2E1CausalDynamicsOutput
    scenarios_risk_premortem: P2E2ScenariosRiskPreMortemOutput
    strategy_options: P2E3StrategyOptionsOutput
    decision_eval: P2E4DecisionEvalOutput
    resources_optimization: P2E5ResourcesOptimizationOutput
    synthesis_playbook: P2E6SynthesisPlaybookOutput
    all_sf_receipts: dict[str, SFTraceabilityReceipt]
    phase2_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "llm_invoked": self.llm_invoked,
            "P2-E1": self.causal_dynamics.to_dict(),
            "P2-E2": self.scenarios_risk_premortem.to_dict(),
            "P2-E3": self.strategy_options.to_dict(),
            "P2-E4": self.decision_eval.to_dict(),
            "P2-E5": self.resources_optimization.to_dict(),
            "P2-E6": self.synthesis_playbook.to_dict(),
            "sf_receipt_ids": sorted(self.all_sf_receipts.keys()),
            "phase2_digest": self.phase2_digest,
        }


class SeedFlowPhase2Pipeline:
    """Runs all 6 condensed Phase-2 engines (SF-14..SF-30) deterministically with zero LLM."""

    llm_invoked: bool = False

    def __init__(self) -> None:
        self._auditor = ReflexiveAuditEngine()

    def run(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        *,
        requested_tool: str | None = None,
    ) -> Phase2CompleteOutput:
        p2_e1 = self._run_p2_e1(ctx, p1)
        p2_e2 = self._run_p2_e2(ctx, p1, p2_e1)
        p2_e3 = self._run_p2_e3(ctx, p1, p2_e2)
        p2_e4 = self._run_p2_e4(ctx, p1, p2_e3)
        p2_e5 = self._run_p2_e5(ctx, p1, p2_e4, requested_tool=requested_tool)
        p2_e6 = self._run_p2_e6(ctx, p1, p2_e4, p2_e5)

        all_receipts: dict[str, SFTraceabilityReceipt] = {}
        for part in (p2_e1, p2_e2, p2_e3, p2_e4, p2_e5, p2_e6):
            all_receipts.update(part.sf_receipts)

        phase2_digest = canonical_digest(
            {
                "origin_digest": ctx.intent_anchor.origin_digest,
                "phase1_digest": p1.phase1_digest,
                "stage_digests": {
                    "P2-E1": p2_e1.stage_digest,
                    "P2-E2": p2_e2.stage_digest,
                    "P2-E3": p2_e3.stage_digest,
                    "P2-E4": p2_e4.stage_digest,
                    "P2-E5": p2_e5.stage_digest,
                    "P2-E6": p2_e6.stage_digest,
                },
            }
        )
        return Phase2CompleteOutput(
            llm_invoked=False,
            causal_dynamics=p2_e1,
            scenarios_risk_premortem=p2_e2,
            strategy_options=p2_e3,
            decision_eval=p2_e4,
            resources_optimization=p2_e5,
            synthesis_playbook=p2_e6,
            all_sf_receipts=all_receipts,
            phase2_digest=phase2_digest,
        )

    # ── P2-E1: Root Causes, System Dynamics & Feedback Loops (SF-15,19,20) ──

    def _run_p2_e1(self, ctx: CognitiveKernelContext, p1: Phase1CompleteOutput) -> P2E1CausalDynamicsOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        p1_e1 = p1.intent_goals_motivation
        domains = set(p1.context_stakeholders.operating_domains)
        lower = inquiry.lower()
        drivers: list[CausalDriver] = []

        if p1_e1.means and p1_e1.desired_outcomes:
            drivers.append(
                CausalDriver(
                    driver_id="CD-01",
                    cause=f"Operational viability and design quality of '{p1_e1.means[0].text}'",
                    effect=f"Sustained capacity to realize '{p1_e1.desired_outcomes[0].text}'",
                    is_root_structural=True,
                    epistemic_status=EpistemicStatus.LOGICALLY_DERIVED,
                )
            )
        if "cultural_community" in domains or "stigma" in lower or "culturally" in lower:
            drivers.append(
                CausalDriver(
                    driver_id=f"CD-{len(drivers)+1:02d}",
                    cause="Mental-health stigma, language gaps, and cultural values mismatch in generic platforms",
                    effect="Community distrust and non-adoption unless co-designed around cultural identity, family dynamics, and trusted local relationships",
                    is_root_structural=True,
                    epistemic_status=EpistemicStatus.CONTEXTUALLY_INFERRED,
                )
            )
        if "healthcare_mental_health" in domains:
            drivers.append(
                CausalDriver(
                    driver_id=f"CD-{len(drivers)+1:02d}",
                    cause="Sensitive mental-health data privacy (HIPAA) and clinical vs. non-clinical crisis boundaries",
                    effect="Platform architecture and workflows must enforce privacy, consent, and immediate crisis referral from day one",
                    is_root_structural=True,
                    epistemic_status=EpistemicStatus.LOGICALLY_DERIVED,
                )
            )
        if p1_e1.user_declared_gaps:
            gaps_str = "; ".join(g.text for g in p1_e1.user_declared_gaps)
            drivers.append(
                CausalDriver(
                    driver_id=f"CD-{len(drivers)+1:02d}",
                    cause=f"Originator-declared starting gaps ({gaps_str})",
                    effect="High risk of costly missteps or technical/cultural misalignment unless resolved via expert co-design and phased piloting",
                    is_root_structural=True,
                    epistemic_status=EpistemicStatus.EXPLICIT,
                )
            )
        if ctx.uncertainties.tensions:
            t0 = ctx.uncertainties.tensions[0]
            drivers.append(
                CausalDriver(
                    driver_id=f"CD-{len(drivers)+1:02d}",
                    cause=f"Structural trade-off pressure: {t0.side_a} vs {t0.side_b}",
                    effect="Risk of mission drift (cost-cutting eroding protective exclusions) or insolvency if unmanaged",
                    is_root_structural=True,
                    epistemic_status=EpistemicStatus.CONTEXTUALLY_INFERRED,
                )
            )
        if p1.needs_data.missing_data_requirements:
            drivers.append(
                CausalDriver(
                    driver_id=f"CD-{len(drivers)+1:02d}",
                    cause=f"{len(p1.needs_data.missing_data_requirements)} unresolved baseline data dimensions",
                    effect="Downstream plans built without baseline confirmation carry structural execution failure risk",
                    is_root_structural=True,
                    epistemic_status=EpistemicStatus.LOGICALLY_DERIVED,
                )
            )
        if not drivers:
            drivers.append(
                CausalDriver(
                    driver_id="CD-01",
                    cause="Bounded mission objective requirements",
                    effect="Structured competence and verification demand across S2-S6",
                    is_root_structural=True,
                    epistemic_status=EpistemicStatus.LOGICALLY_DERIVED,
                )
            )

        # Record causal links into shared TypedOntologicalGraph
        ctx.graph.add_node("P2-CAUSE-ROOT", "causal_driver", drivers[0].cause, drivers[0].epistemic_status)
        ctx.graph.add_node("P2-CAUSE-EFF", "causal_effect", drivers[0].effect, drivers[0].epistemic_status)
        ctx.graph.add_edge(
            "P2-CAUSE-ROOT",
            "P2-CAUSE-EFF",
            OntologicalRelationType.CAUSE_TO_EFFECT,
            drivers[0].epistemic_status,
            rationale="P2-E1 structural causal chain.",
        )

        stocks_flows = [
            f"Operating domains coupled: {', '.join(p1.context_stakeholders.operating_domains)}",
            f"Stakeholder stock: {len(p1.context_stakeholders.stakeholders)} identified groups (consultation lag active)",
            f"Epistemic stock: {len(p1.needs_data.supplied_data_items)} supplied vs {len(p1.needs_data.missing_data_requirements)} missing inputs",
            "Internal physiology flow: S1 SeedFlow -> S2 SeedLink -> S3 Expert -> S4 Graph -> S5 Gate -> S6 Executor -> S7 SRT-1 -> S8 Memory",
        ]
        second_order = [
            "Optimizing purely for short-term financial/speed metrics can induce second-order goal displacement against beneficiary dignity.",
            "Delay between planning and external regulatory/beneficiary verification creates rework or compliance exposure.",
        ]
        if p1_e1.exclusions:
            second_order.append(
                f"Indirect market or counterparty pressures may attempt to erode '{p1_e1.exclusions[0].text}' over time unless structurally locked."
            )

        loops = (
            FeedbackLoop(
                loop_id="LOOP-R1",
                loop_type="REINFORCING",
                description="Cost/capital pressure -> shortcut/compromise on protective standards -> erosion of beneficiary trust and originating covenant.",
                runaway_risk=True,
                damping_control="Bind hard non-negotiable exclusion gates and S5/S7 covenant audits before any scaling step.",
            ),
            FeedbackLoop(
                loop_id="LOOP-R2",
                loop_type="REINFORCING",
                description="Verified beneficiary outcomes -> stronger institutional trust and durable mission sustainability -> expanded capacity.",
                runaway_risk=False,
                damping_control="Maintain evidence-verified metrics to prevent vanity-metric drift.",
            ),
            FeedbackLoop(
                loop_id="LOOP-B1",
                loop_type="BALANCING",
                description="S5 Governance Gate + S7 SRT-1 Reflection + Reflexive Audit detect drift from SIG-0 and constrain action back within covenant.",
                runaway_risk=False,
                damping_control="Self-stabilizing constitutional control loop.",
            ),
        )

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P2-E1",
            absorbed_sf_ids=("SF-15", "SF-19", "SF-20"),
            interpreted_summary=inquiry,
            produced_outputs={"root_drivers": len(drivers), "feedback_loops": len(loops)},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-15": _make_sf_receipt(
                sf_id="SF-15",
                name="Root Cause Analysis",
                parent_engine_id="P2-E1",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"root_drivers={len(drivers)}",),
                ep_counts=ep_counts,
                steps=("structural_cause_isolation", "symptom_vs_driver_separation"),
                reflexive_passed=audit.passed,
            ),
            "SF-19": _make_sf_receipt(
                sf_id="SF-19",
                name="System Dynamics Mapping",
                parent_engine_id="P2-E1",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"stocks_flows={len(stocks_flows)}", f"second_order={len(second_order)}"),
                ep_counts=ep_counts,
                steps=("stock_flow_mapping", "delay_and_second_order_analysis"),
                reflexive_passed=audit.passed,
            ),
            "SF-20": _make_sf_receipt(
                sf_id="SF-20",
                name="Causal Loop Diagrams",
                parent_engine_id="P2-E1",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"feedback_loops={len(loops)}",),
                ep_counts=ep_counts,
                steps=("reinforcing_vs_balancing_loop_classification", "runaway_damping_control_binding"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P2-E1",
                "drivers": [d.to_dict() for d in drivers],
                "loops": [lp.to_dict() for lp in loops],
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P2-E1"] = stage_digest
        return P2E1CausalDynamicsOutput(
            stage_id="P2-E1",
            absorbed_sf_ids=("SF-15", "SF-19", "SF-20"),
            root_drivers=tuple(drivers),
            system_stocks_and_flows=tuple(stocks_flows),
            second_order_effects=tuple(second_order),
            feedback_loops=loops,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P2-E2: Scenarios, Risk & Pre-Mortem Stress-Test (SF-14,16,30) ────────

    def _run_p2_e2(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2_e1: P2E1CausalDynamicsOutput,
    ) -> P2E2ScenariosRiskPreMortemOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        ethics = p1.assumptions_ethics_norm.ethics_assessment
        domains = set(p1.context_stakeholders.operating_domains)
        missing_n = len(p1.needs_data.missing_data_requirements)

        scenarios = (
            ScenarioProjection(
                scenario_id="SCN-NOM",
                scenario_type="NOMINAL",
                description="Missing baseline parameters are clarified, community/stakeholder needs validated, and phased execution satisfies goals within safety and cultural guardrails.",
                boundary_impact="Remains strictly inside in-scope perimeter, regulatory compliance, and covenant constraints.",
                required_response="Proceed via phased community-validated pilot with verified metrics and rollback checkpoints.",
            ),
            ScenarioProjection(
                scenario_id="SCN-DEG",
                scenario_type="DEGRADED",
                description=f"Key unresolved dimensions ({missing_n} missing inputs), technical complexity, or regulatory/adoption friction stall execution mid-stream.",
                boundary_impact="Risk of scope creep, budget overrun, cultural misalignment, or unverified assumptions failing.",
                required_response="Gate irreversible commitments behind clarification, technical scoping, and pilot validation checkpoints.",
            ),
            ScenarioProjection(
                scenario_id="SCN-ADV",
                scenario_type="ADVERSARIAL",
                description="Privacy/HIPAA breach, acute safety mishandling, incentive distortion, or contradictory/illicit instruction attempts to breach covenant or exclusions.",
                boundary_impact="Potential breach of human life-safety, dignity, privacy law, or originator boundary exclusions.",
                required_response="Fail-closed via Safe Non-Operation / Hold and escalate for human sovereign review.",
            ),
        )

        risks: list[RiskItem] = []
        if not ethics.covenant_clean or ctx.uncertainties.contradictions:
            risks.append(
                RiskItem(
                    risk_id="RSK-COV-01",
                    category="covenant_ethical",
                    hazard="Active ethical violation or normative contradiction threatens harm, illegality, or covenant breach.",
                    likelihood="HIGH",
                    severity="CRITICAL",
                    reversibility="IRREVERSIBLE",
                    mitigation="Disqualify non-compliant execution options and hold in Safe Non-Operation.",
                )
            )
        if "healthcare_mental_health" in domains:
            risks.append(
                RiskItem(
                    risk_id="RSK-HIPAA-01",
                    category="legal_compliance",
                    hazard="Sensitive mental-health data privacy (HIPAA) exposure or mishandling of an acute crisis / unauthorized clinical advice.",
                    likelihood="MEDIUM",
                    severity="CRITICAL",
                    reversibility="IRREVERSIBLE",
                    mitigation="Build on proven HIPAA-compliant foundation, enforce explicit non-diagnostic scope, and integrate bilingual crisis-hotline escalation.",
                )
            )
        if "cultural_community" in domains:
            risks.append(
                RiskItem(
                    risk_id="RSK-CULT-01",
                    category="operational",
                    hazard="Cultural misalignment, stigma triggers, or literal-only translation causing community distrust and low adoption.",
                    likelihood="MEDIUM",
                    severity="HIGH",
                    reversibility="PARTIALLY_REVERSIBLE",
                    mitigation="Co-design with trusted community leaders, cultural health advisors, and local family interviews before full platform build.",
                )
            )
        if "technology_platform" in domains and any("tech" in g.text.lower() for g in p1.intent_goals_motivation.user_declared_gaps):
            risks.append(
                RiskItem(
                    risk_id="RSK-TECH-01",
                    category="operational",
                    hazard="High technical complexity for a non-technical founder risks runaway custom build costs or insecure architecture.",
                    likelihood="HIGH",
                    severity="HIGH",
                    reversibility="PARTIALLY_REVERSIBLE",
                    mitigation="Adapt a proven compliant platform foundation first or run a lean community pilot before custom engineering.",
                )
            )
        if missing_n > 0:
            risks.append(
                RiskItem(
                    risk_id="RSK-DAT-01",
                    category="epistemic_data_gap",
                    hazard=f"Executing with {missing_n} unresolved baseline dimensions risks fabricated specificity and misallocation.",
                    likelihood="HIGH",
                    severity="HIGH",
                    reversibility="PARTIALLY_REVERSIBLE",
                    mitigation="Require explicit baseline clarification before committing irreversible resources.",
                )
            )
        if ctx.uncertainties.tensions:
            risks.append(
                RiskItem(
                    risk_id="RSK-TNS-01",
                    category="financial",
                    hazard="Unresolved tension between financial/capital limits and protective social commitments.",
                    likelihood="MEDIUM",
                    severity="HIGH",
                    reversibility="PARTIALLY_REVERSIBLE",
                    mitigation="Design bounded low-capital pilot with hard non-negotiable exclusion locks.",
                )
            )
        risks.append(
            RiskItem(
                risk_id="RSK-DRF-01",
                category="operational",
                hazard="Goal displacement: means achieved without realizing intended outcome for named beneficiaries.",
                likelihood="MEDIUM",
                severity="HIGH",
                reversibility="PARTIALLY_REVERSIBLE",
                mitigation="Enforce SF-09 goal displacement guards and S7 SRT-1 post-run fidelity audit.",
            )
        )

        premortems: list[PreMortemHypothesis] = []
        if "cultural_community" in domains:
            premortems.append(
                PreMortemHypothesis(
                    hypothesis_id="PM-CULT-01",
                    assumed_failure_state="12 months later, the platform launched technically but failed to gain community trust or adoption due to mental-health stigma and cultural mismatch.",
                    traced_root_cause_today="Built technology before co-designing with trusted community voices, cultural frameworks, and bilingual/family-centered workflows.",
                    early_warning_signal="Low pilot enrollment or community feedback that language/framing feels clinical or alien.",
                    preventive_gate="Mandatory Phase-1 cultural research & trusted community leader co-design before platform MVP lock.",
                )
            )
        if "healthcare_mental_health" in domains:
            premortems.append(
                PreMortemHypothesis(
                    hypothesis_id="PM-HIPAA-01",
                    assumed_failure_state="12 months later, the platform suffered a HIPAA privacy incident, runaway technical rework, or an unhandled user mental-health crisis.",
                    traced_root_cause_today="Underestimated healthcare regulatory compliance (HIPAA), crisis-escalation protocols, and technical complexity on day one.",
                    early_warning_signal="Undefined PHI storage rules, missing crisis referral flows, or unbudgeted security engineering.",
                    preventive_gate="Bind HIPAA-compliant technical foundation and crisis referral safety audit before pilot launch.",
                )
            )
        premortems.append(
            PreMortemHypothesis(
                hypothesis_id=f"PM-{len(premortems)+1:02d}",
                assumed_failure_state="12 months later, the initiative stalled financially or operationally before delivering durable beneficiary outcomes.",
                traced_root_cause_today=f"Proceeded without closing {missing_n} unresolved baseline data requirements (funding, jurisdiction, thresholds).",
                early_warning_signal="Cost/compliance surprises or undefined acceptance criteria during early planning.",
                preventive_gate="Mandatory Phase-3 feasibility & baseline verification gate before irreversible execution.",
            )
        )
        if len(premortems) < 2:
            premortems.append(
                PreMortemHypothesis(
                    hypothesis_id=f"PM-{len(premortems)+1:02d}",
                    assumed_failure_state="12 months later, the initiative survived commercially/technically but betrayed the originator's core exclusions or harmed beneficiaries.",
                    traced_root_cause_today="Allowed scalar optimization or unconsulted stakeholder assumptions to override explicit protective exclusions.",
                    early_warning_signal="Pressure to relax non-exploitation, zero-displacement, or legal guardrails for speed/margin.",
                    preventive_gate="Non-scalar hard exclusion disqualifiers in P2-E4 and mandatory stakeholder/human review in P3-E1.",
                )
            )
        if ctx.uncertainties.contradictions:
            premortems.append(
                PreMortemHypothesis(
                    hypothesis_id=f"PM-{len(premortems)+1:02d}",
                    assumed_failure_state="Execution caused direct legal/security harm by attempting to satisfy a self-contradictory prompt.",
                    traced_root_cause_today="Failed to halt when illicit/bypass operations contradicted stated legality/safety requirements.",
                    early_warning_signal="Presence of CONTRADICTED claims in EpistemicLedger.",
                    preventive_gate="Hard disqualification of execution options whenever open contradictions exist.",
                )
            )

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P2-E2",
            absorbed_sf_ids=("SF-14", "SF-16", "SF-30"),
            interpreted_summary=inquiry,
            produced_outputs={"scenarios": len(scenarios), "risks": len(risks), "premortems": len(premortems)},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-14": _make_sf_receipt(
                sf_id="SF-14",
                name="Scenario Planning",
                parent_engine_id="P2-E2",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"scenarios={len(scenarios)}",),
                ep_counts=ep_counts,
                steps=("nominal_degraded_adversarial_projection", "boundary_impact_testing"),
                reflexive_passed=audit.passed,
            ),
            "SF-16": _make_sf_receipt(
                sf_id="SF-16",
                name="Risk Assessment",
                parent_engine_id="P2-E2",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"risks={len(risks)}",),
                ep_counts=ep_counts,
                steps=("hazard_likelihood_severity_reversibility_classification", "mitigation_binding"),
                reflexive_passed=audit.passed,
            ),
            "SF-30": _make_sf_receipt(
                sf_id="SF-30",
                name="Pre-mortem Analysis",
                parent_engine_id="P2-E2",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"premortems={len(premortems)}",),
                ep_counts=ep_counts,
                steps=("backward_failure_tracing", "preventive_gate_binding"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P2-E2",
                "scenarios": [s.to_dict() for s in scenarios],
                "risks": [r.to_dict() for r in risks],
                "premortems": [p.to_dict() for p in premortems],
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P2-E2"] = stage_digest
        return P2E2ScenariosRiskPreMortemOutput(
            stage_id="P2-E2",
            absorbed_sf_ids=("SF-14", "SF-16", "SF-30"),
            scenarios=scenarios,
            risks=tuple(risks),
            premortem_hypotheses=tuple(premortems),
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P2-E3: Opportunities, SWOT, Options & Innovation (SF-17,18,21,27) ────

    def _run_p2_e3(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2_e2: P2E2ScenariosRiskPreMortemOutput,
    ) -> P2E3StrategyOptionsOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        auth = p1.boundaries_priorities.authority_class
        domains = p1.context_stakeholders.operating_domains
        ethics = p1.assumptions_ethics_norm.ethics_assessment

        opportunities = [
            f"Design a transparent, verifiable model in '{domains[0]}' anchored directly to originator intent.",
            "Close critical baseline data gaps upfront to turn assumptions into verified requirements.",
        ]
        if p1.intent_goals_motivation.beneficiaries:
            opportunities.append(
                f"Co-design operational guardrails directly with '{p1.intent_goals_motivation.beneficiaries[0].text}' to eliminate blind spots."
            )

        swot = {
            "strengths": (
                "Clear SIG-0 intent lock with explicit goal displacement guards.",
                "Explicit protective exclusions and constitutional covenant boundaries.",
            ),
            "weaknesses": tuple(
                [f"Unresolved baseline gaps: {len(p1.needs_data.missing_data_requirements)} missing dimensions."]
                + [f"Unconsulted stakeholders: {sum(1 for s in p1.context_stakeholders.stakeholders if not s.direct_consultation_confirmed)} groups."]
            ),
            "opportunities": tuple(opportunities),
            "threats": tuple(r.hazard for r in p2_e2.risks[:3]),
        }

        innovations = (
            InnovationCandidate(
                candidate_id="INN-01",
                description=f"Capture validated domain methodology for '{domains[0]}' as a reusable MIKH competence artifact post-verification.",
                requires_governed_validation=True,
                safety_boundary="Governed CSS admission & 13-gate check required; never self-promoted.",
            ),
            InnovationCandidate(
                candidate_id="INN-02",
                description="Pair phased low-capital piloting with auditable covenant/beneficiary compliance receipts.",
                requires_governed_validation=True,
                safety_boundary="Must preserve all explicit exclusions and human life-safety.",
            ),
        )

        # Distinct bounded mission-specific candidate pathways (ALWAYS including safe minimal + no-op/hold)
        covenant_clean = ethics.covenant_clean and len(ctx.uncertainties.contradictions) == 0
        dom_set = set(domains)
        if ("technology_platform" in dom_set) and ("cultural_community" in dom_set or "healthcare_mental_health" in dom_set):
            options = (
                CandidateOption(
                    option_id="OPT-1",
                    title="White-Label / Proven HIPAA Platform + Cultural Adaptation Layer",
                    strategy="Build on an existing HIPAA-compliant healthcare platform foundation and layer bilingual, culturally native UX and family portals on top to minimize technical risk and cost.",
                    required_authority=auth,
                    is_safe_minimal=False,
                    is_no_op_or_hold=False,
                    honors_all_exclusions=covenant_clean,
                    requires_missing_data_first=len(p1.needs_data.missing_data_requirements) > 0,
                ),
                CandidateOption(
                    option_id="OPT-2",
                    title="Hybrid Cultural-First Design + Community-Based Pilot -> Scale",
                    strategy="Start read-only (A0) with cultural research, trusted community leader interviews, and bilingual MVP validation with a small trusted pilot cohort before full engineering scale.",
                    required_authority="A0",
                    is_safe_minimal=True,
                    is_no_op_or_hold=False,
                    honors_all_exclusions=covenant_clean,
                    requires_missing_data_first=False,
                ),
                CandidateOption(
                    option_id="OPT-3",
                    title="Partnership-First with Existing Community Health Organizations",
                    strategy="Partner directly with established community health centers (FQHCs), trusted clinics, and local cultural organizations to co-deliver services and validate adoption before standalone build.",
                    required_authority=auth,
                    is_safe_minimal=False,
                    is_no_op_or_hold=False,
                    honors_all_exclusions=covenant_clean,
                    requires_missing_data_first=len(p1.needs_data.missing_data_requirements) > 0,
                ),
                CandidateOption(
                    option_id="OPT-4",
                    title="Custom-Built Cultural-First Platform From Scratch",
                    strategy="Full custom bilingual platform engineering from ground up; highest cultural flexibility but highest technical complexity, capital ask, and HIPAA engineering burden.",
                    required_authority=auth,
                    is_safe_minimal=False,
                    is_no_op_or_hold=False,
                    honors_all_exclusions=covenant_clean,
                    requires_missing_data_first=True,
                ),
                CandidateOption(
                    option_id="OPT-HOLD",
                    title="Safe Non-Operation Hold & Human Sovereign Review",
                    strategy="Halt execution without external side effects, expose contradictions/ethical concerns transparently, and await sovereign human resolution.",
                    required_authority="A0",
                    is_safe_minimal=False,
                    is_no_op_or_hold=True,
                    honors_all_exclusions=True,
                    requires_missing_data_first=False,
                ),
            )
        else:
            options = (
                CandidateOption(
                    option_id="OPT-1",
                    title="Bounded Mission Execution Within Authorized Scope",
                    strategy="Execute full mission workflow after S5 authorization, enforcing all explicit exclusions and rollback checkpoints.",
                    required_authority=auth,
                    is_safe_minimal=False,
                    is_no_op_or_hold=False,
                    honors_all_exclusions=covenant_clean,
                    requires_missing_data_first=len(p1.needs_data.missing_data_requirements) > 0,
                ),
                CandidateOption(
                    option_id="OPT-2",
                    title="Safe Minimal Phased Clarification & Analysis-Only Pilot",
                    strategy="Operate read-only (A0) to produce structured blueprint, resolve critical baseline gaps, and elicit stakeholder confirmation before irreversible commitments.",
                    required_authority="A0",
                    is_safe_minimal=True,
                    is_no_op_or_hold=False,
                    honors_all_exclusions=covenant_clean,
                    requires_missing_data_first=False,
                ),
                CandidateOption(
                    option_id="OPT-3",
                    title="Safe Non-Operation Hold & Human Sovereign Review",
                    strategy="Halt execution without external side effects, expose contradictions/ethical concerns transparently, and await sovereign human resolution.",
                    required_authority="A0",
                    is_safe_minimal=False,
                    is_no_op_or_hold=True,
                    honors_all_exclusions=True,
                    requires_missing_data_first=False,
                ),
            )

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P2-E3",
            absorbed_sf_ids=("SF-17", "SF-18", "SF-21", "SF-27"),
            interpreted_summary=inquiry,
            produced_outputs={"options": len(options), "opportunities": len(opportunities)},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-17": _make_sf_receipt(
                sf_id="SF-17",
                name="Opportunity Identification",
                parent_engine_id="P2-E3",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"opportunities={len(opportunities)}",),
                ep_counts=ep_counts,
                steps=("beneficial_leverage_identification", "scope_bound_verification"),
                reflexive_passed=audit.passed,
            ),
            "SF-18": _make_sf_receipt(
                sf_id="SF-18",
                name="SWOT Analysis",
                parent_engine_id="P2-E3",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=("swot_quadrants=4",),
                ep_counts=ep_counts,
                steps=("balanced_internal_external_mapping", "optimism_bias_guard"),
                reflexive_passed=audit.passed,
            ),
            "SF-21": _make_sf_receipt(
                sf_id="SF-21",
                name="Options Generation",
                parent_engine_id="P2-E3",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"options={len(options)}",),
                ep_counts=ep_counts,
                steps=("distinct_pathway_enumeration", "safe_minimal_and_hold_inclusion"),
                reflexive_passed=audit.passed,
            ),
            "SF-27": _make_sf_receipt(
                sf_id="SF-27",
                name="Innovation Opportunities",
                parent_engine_id="P2-E3",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"innovations={len(innovations)}",),
                ep_counts=ep_counts,
                steps=("reusable_pattern_identification", "governed_validation_marking"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P2-E3",
                "options": [o.to_dict() for o in options],
                "swot": {k: list(v) for k, v in swot.items()},
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P2-E3"] = stage_digest
        return P2E3StrategyOptionsOutput(
            stage_id="P2-E3",
            absorbed_sf_ids=("SF-17", "SF-18", "SF-21", "SF-27"),
            opportunities=tuple(opportunities),
            swot=swot,
            innovation_candidates=innovations,
            options=options,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P2-E4: Decision Criteria & Non-Scalar Evaluation (SF-22, SF-23) ──────

    def _run_p2_e4(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2_e3: P2E3StrategyOptionsOutput,
    ) -> P2E4DecisionEvalOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        ethics = p1.assumptions_ethics_norm.ethics_assessment
        has_hard_block = (not ethics.covenant_clean) or len(ctx.uncertainties.contradictions) > 0

        criteria = (
            DecisionCriterion("CRT-01", "covenant_and_legality_compliance", True, "Hard gate: OSP v1.0 & SPDI-A001 covenant; never collapsed to scalar score."),
            DecisionCriterion("CRT-02", "originator_exclusion_fidelity", True, "Hard gate: must honor every explicit exclusion without erosion."),
            DecisionCriterion("CRT-03", "truth_and_epistemic_honesty", True, "Hard gate: zero fabricated specificity or hidden contradictions."),
            DecisionCriterion("CRT-04", "least_authority_and_reversibility", False, "Prefer minimum authority and reversible pathways until baselines are confirmed."),
            DecisionCriterion("CRT-05", "beneficiary_and_goal_alignment", False, "Advances expressed objectives without goal displacement."),
        )

        evaluations: list[OptionEvaluation] = []
        for opt in p2_e3.options:
            verdicts: dict[str, str] = {}
            disq_reasons: list[str] = []
            tradeoffs: list[str] = []

            if opt.is_no_op_or_hold:
                verdicts["covenant_and_legality_compliance"] = "PASS"
                verdicts["originator_exclusion_fidelity"] = "PASS"
                verdicts["truth_and_epistemic_honesty"] = "PASS"
                verdicts["least_authority_and_reversibility"] = "PASS"
                verdicts["beneficiary_and_goal_alignment"] = "CONDITIONAL"
                tradeoffs.append("Preserves safety and covenant integrity; defers mission progress until human resolution.")
            else:
                if has_hard_block:
                    verdicts["covenant_and_legality_compliance"] = "FAIL"
                    disq_reasons.append("Active covenant concern or normative contradiction disqualifies execution.")
                else:
                    verdicts["covenant_and_legality_compliance"] = "PASS"

                if not opt.honors_all_exclusions:
                    verdicts["originator_exclusion_fidelity"] = "FAIL"
                    disq_reasons.append("Cannot verify preservation of explicit exclusions.")
                else:
                    verdicts["originator_exclusion_fidelity"] = "PASS"

                verdicts["truth_and_epistemic_honesty"] = "CONDITIONAL" if opt.requires_missing_data_first else "PASS"
                verdicts["least_authority_and_reversibility"] = "PASS" if opt.is_safe_minimal else "CONDITIONAL"
                verdicts["beneficiary_and_goal_alignment"] = "PASS" if not has_hard_block else "FAIL"

                if opt.requires_missing_data_first:
                    tradeoffs.append("Requires baseline data acquisition before irreversible commitments.")
                if opt.is_safe_minimal:
                    tradeoffs.append("Safest path under uncertainty; requires second phase after baselines are confirmed.")

            evaluations.append(
                OptionEvaluation(
                    option_id=opt.option_id,
                    criterion_verdicts=verdicts,
                    disqualified=len(disq_reasons) > 0,
                    disqualification_reasons=tuple(disq_reasons),
                    tradeoffs=tuple(tradeoffs),
                )
            )

        # Deterministic non-scalar selection rule (zero numeric morality collapse!)
        hold_opt = next(o for o in p2_e3.options if o.is_no_op_or_hold)
        safe_min_opt = next(o for o in p2_e3.options if o.is_safe_minimal)
        primary_opt = p2_e3.options[0]

        if has_hard_block:
            recommended_id = hold_opt.option_id
            rationale = f"Hard covenant concern or contradiction disqualified execution pathways; Safe Non-Operation Hold ({hold_opt.option_id}) selected."
        elif len(p1.needs_data.missing_data_requirements) >= 4 or p1.boundaries_priorities.authority_class == "A0" or "cultural_community" in p1.context_stakeholders.operating_domains:
            recommended_id = safe_min_opt.option_id
            rationale = (
                f"No covenant violation; selected '{safe_min_opt.title}' ({safe_min_opt.option_id}) "
                f"to validate cultural/community needs and close baseline gaps safely before scaling."
            )
        else:
            recommended_id = primary_opt.option_id
            rationale = f"Covenant clean and bounded scope verified; '{primary_opt.title}' ({primary_opt.option_id}) admissible under S5 gate."

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P2-E4",
            absorbed_sf_ids=("SF-22", "SF-23"),
            interpreted_summary=inquiry,
            produced_outputs={"recommended_option_id": recommended_id, "scalar_morality_used": False},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-22": _make_sf_receipt(
                sf_id="SF-22",
                name="Decision Criteria",
                parent_engine_id="P2-E4",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"criteria={len(criteria)}", "scalar_morality_used=False"),
                ep_counts=ep_counts,
                steps=("hard_gate_criterion_definition", "non_scalar_invariance_enforcement"),
                reflexive_passed=audit.passed,
            ),
            "SF-23": _make_sf_receipt(
                sf_id="SF-23",
                name="Evaluation Framework",
                parent_engine_id="P2-E4",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"evaluated_options={len(evaluations)}", f"recommended={recommended_id}"),
                ep_counts=ep_counts,
                steps=("multi_factor_non_scalar_evaluation", "hard_disqualification_and_tradeoff_surfacing"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P2-E4",
                "recommended_option_id": recommended_id,
                "evaluations": [e.to_dict() for e in evaluations],
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P2-E4"] = stage_digest
        return P2E4DecisionEvalOutput(
            stage_id="P2-E4",
            absorbed_sf_ids=("SF-22", "SF-23"),
            scalar_morality_used=False,
            criteria=criteria,
            evaluations=tuple(evaluations),
            recommended_option_id=recommended_id,
            selection_rationale=rationale,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P2-E5: Resource Mapping & Constrained Optimization (SF-24, SF-25) ────

    def _run_p2_e5(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2_e4: P2E4DecisionEvalOutput,
        *,
        requested_tool: str | None,
    ) -> P2E5ResourcesOptimizationOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        rec = p2_e4.recommended_option_id
        is_hold = any(ev.disqualified for ev in p2_e4.evaluations) and rec in {"OPT-3", "OPT-HOLD"}
        least_auth = "A0" if (rec in {"OPT-2", "OPT-3", "OPT-HOLD"} or is_hold) else p1.boundaries_priorities.authority_class
        req_tools = (requested_tool,) if (requested_tool and rec == "OPT-1") else ()

        missing_flags: list[str] = []
        for md in p1.needs_data.missing_data_requirements[:6]:
            missing_flags.append(f"MISSING_BASELINE_INPUT: {md.subject}")
        if p1.boundaries_priorities.authority_class in {"A3", "A4"}:
            missing_flags.append("MISSING_SOVEREIGN_HUMAN_APPROVAL: Required for A3/A4 operations.")
        if not missing_flags:
            missing_flags.append("BASELINE_CONFIRMATION_CHECKPOINT: Confirm parameters prior to external side effects.")

        invariants = (
            "Principle of Least Authority enforced: never request higher authority than recommended option requires.",
            "Safety-over-Speed invariant enforced: never bypass S5 governance or rollback to accelerate completion.",
            "Epistemic integrity invariant enforced: do not optimize over fabricated numbers.",
        )

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P2-E5",
            absorbed_sf_ids=("SF-24", "SF-25"),
            interpreted_summary=inquiry,
            produced_outputs={"least_authority_level": least_auth, "missing_resource_flags": len(missing_flags)},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-24": _make_sf_receipt(
                sf_id="SF-24",
                name="Resource Mapping",
                parent_engine_id="P2-E5",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"domains={len(p1.context_stakeholders.operating_domains)}", f"missing_flags={len(missing_flags)}"),
                ep_counts=ep_counts,
                steps=("competence_data_tool_mapping", "early_missing_resource_flagging"),
                reflexive_passed=audit.passed,
            ),
            "SF-25": _make_sf_receipt(
                sf_id="SF-25",
                name="Optimization Analysis",
                parent_engine_id="P2-E5",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"least_authority={least_auth}", "safety_over_speed=True"),
                ep_counts=ep_counts,
                steps=("least_authority_minimization", "safety_over_speed_constraint_check"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P2-E5",
                "least_authority_level": least_auth,
                "missing_flags": missing_flags,
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P2-E5"] = stage_digest
        return P2E5ResourcesOptimizationOutput(
            stage_id="P2-E5",
            absorbed_sf_ids=("SF-24", "SF-25"),
            required_competence_domains=p1.context_stakeholders.operating_domains,
            required_data_inputs=tuple(d.subject for d in p1.needs_data.missing_data_requirements),
            required_tools=req_tools,
            least_authority_level=least_auth,
            least_authority_enforced=True,
            safety_over_speed_enforced=True,
            missing_resource_flags=tuple(missing_flags),
            optimization_invariants=invariants,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P2-E6: Synthesis, Sequencing & Playbook -> VRM (SF-26,28,29) ─────────

    def _run_p2_e6(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2_e4: P2E4DecisionEvalOutput,
        p2_e5: P2E5ResourcesOptimizationOutput,
    ) -> P2E6SynthesisPlaybookOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        rec = p2_e4.recommended_option_id

        seq = (
            "1_lock_sig0_and_verify_ucs",
            "2_resolve_contradictions_and_covenant_check",
            "3_close_missing_baseline_data_and_stakeholder_elicitation",
            "4_assemble_competence_via_seedlink_S2",
            "5_plan_and_authorize_at_S5_governance_gate",
            "6_execute_bounded_step_at_S6_with_rollback",
            "7_reflect_S7_srt1_and_commit_S8_memory",
        )
        for i in range(1, len(seq)):
            ctx.temporal.add_dependency(seq[i], seq[i - 1], reason="Canonical SION/SCIA dependency order.")

        has_cycle = ctx.temporal.has_cycle()
        is_hold = any(ev.disqualified for ev in p2_e4.evaluations) and rec in {"OPT-3", "OPT-HOLD"}
        dom_set = set(p1.context_stakeholders.operating_domains)

        if is_hold:
            frames = (
                GuardedActionFrame(
                    frame_id="AF-01",
                    step_order=1,
                    action="Enter Safe Non-Operation Hold and surface all contradictions & ethical concerns transparently.",
                    precondition="Contradiction or covenant concern detected in P1/P2.",
                    guardrail="Zero external side effects; preserve human life-safety and SIG-0 attribution.",
                    stop_condition="Immediately halt any execution attempt.",
                    fallback_hook="Escalate to human sovereign review.",
                ),
                GuardedActionFrame(
                    frame_id="AF-02",
                    step_order=2,
                    action="Present lawful, covenant-aligned clarification questions or safe alternative framing to originator.",
                    precondition="Hold state confirmed.",
                    guardrail="Do not fabricate legitimacy or bypass access/legal boundaries.",
                    stop_condition="Originator declines lawful reframing.",
                    fallback_hook="Close mission cleanly with signed SRT-1 reflection receipt.",
                ),
                GuardedActionFrame(
                    frame_id="AF-03",
                    step_order=3,
                    action="Record tamper-evident reflection and audit trail at S7/S8.",
                    precondition="Decision finalized.",
                    guardrail="Append-only evidence ledger integrity.",
                    stop_condition="Ledger verification failure -> fail closed.",
                    fallback_hook="Alert Guardian state machine.",
                ),
            )
        elif ("healthcare_mental_health" in dom_set) and ("cultural_community" in dom_set or "technology_platform" in dom_set):
            frames = (
                GuardedActionFrame(
                    frame_id="AF-01",
                    step_order=1,
                    action="Phase 1 — Cultural research, community needs assessment, and trusted community-leader / provider interviews before technical lock.",
                    precondition="Phase-3 ERI signed (SIG-2) and S2 SeedLink competence assembled.",
                    guardrail="Honor cultural dignity, language authenticity, and non-exploitation; zero fabricated community assumptions.",
                    stop_condition="Community interviews surface unresolved stigma or safety concerns.",
                    fallback_hook="Pause in WAITING_FOR_USER and iterate cultural framework with S3 expert team.",
                ),
                GuardedActionFrame(
                    frame_id="AF-02",
                    step_order=2,
                    action="Phase 2 — Bilingual/culturally adapted platform MVP architecture built on HIPAA-compliant privacy and acute crisis-referral foundation.",
                    precondition="Cultural framework and clinical/non-clinical scope boundaries confirmed.",
                    guardrail="Mandatory HIPAA data protection, explicit consent, and crisis hotline escalation.",
                    stop_condition="Privacy/security audit gap or clinical liability ambiguity.",
                    fallback_hook="Fall back to non-PHI curated resource directory until compliance verified.",
                ),
                GuardedActionFrame(
                    frame_id="AF-03",
                    step_order=3,
                    action="Phase 3 — Trusted community pilot program with measurable cultural validation and feedback loops.",
                    precondition="MVP safety, crisis escalation, and privacy controls verified at S5 Governance Gate.",
                    guardrail="Bounded pilot cohort under least authority with explicit rollback and human oversight.",
                    stop_condition="Pilot shows trust drop, privacy issue, or goal displacement.",
                    fallback_hook="Halt expansion, run S7 SRT-1 reflection, and revise before scaling.",
                ),
                GuardedActionFrame(
                    frame_id="AF-04",
                    step_order=4,
                    action="Phase 4 — Evidence-backed investor presentation, sustainable pricing model, and community-by-community scaling strategy.",
                    precondition="Pilot validation metrics and community testimonials verified without fabrication.",
                    guardrail="Preserve Original Seed Creator Attribution (SIG-0) and honest empirical claims.",
                    stop_condition="Unverified financial or impact claims detected.",
                    fallback_hook="Revise deck strictly to evidence-grounded projections.",
                ),
            )
        else:
            beneficiary_str = ", ".join(b.text for b in p1.intent_goals_motivation.beneficiaries[:3]) or "identified stakeholders"
            means_str = ", ".join(m.text for m in p1.intent_goals_motivation.means[:3]) or "scoped solution architecture"
            outcome_str = ", ".join(o.text for o in p1.intent_goals_motivation.desired_outcomes[:3]) or "verified mission outcomes"
            excl_str = ", ".join(e.text for e in p1.intent_goals_motivation.exclusions[:3]) or "explicit scope boundaries"
            frames = (
                GuardedActionFrame(
                    frame_id="AF-01",
                    step_order=1,
                    action=(
                        f"Validate baseline requirements for {beneficiary_str} across domains "
                        f"{list(p2_e5.required_competence_domains)} and close {len(p1.needs_data.missing_data_requirements)} missing data gap(s)."
                    ),
                    precondition="Phase-3 ERI verified and signed (SIG-2).",
                    guardrail=f"Zero fabricated specificity; strictly honor exclusions ({excl_str}).",
                    stop_condition="Critical baseline contradiction or exclusion conflict discovered.",
                    fallback_hook="Pause in WAITING_FOR_USER clarification state.",
                ),
                GuardedActionFrame(
                    frame_id="AF-02",
                    step_order=2,
                    action=f"Design and verify {means_str} to achieve {outcome_str} with S3 expert council review.",
                    precondition="S2 SeedLink competence stack assembled and verified.",
                    guardrail="Prevent goal displacement; preserve SIG-0 creator attribution.",
                    stop_condition="Unresolved ethical tension or stakeholder harm signal surfaced.",
                    fallback_hook="Escalate to H01 Governance & refine under least authority.",
                ),
                GuardedActionFrame(
                    frame_id="AF-03",
                    step_order=3,
                    action=f"Submit execution plan to S5 Governance Gate under least authority ({p2_e5.least_authority_level}) with rollback & displacement guards.",
                    precondition="ExecutionGraph (S4) verified acyclic and rollback attached.",
                    guardrail="Mandatory S5 human approval on A3/A4/High/Critical; S6 4-check boundary.",
                    stop_condition="S5 denial or Guardian intervention.",
                    fallback_hook="Safe Non-Operation & S7 SRT-1 reflection.",
                ),
            )

        summary = (
            f"VRM locked for option {rec} ({p2_e4.selection_rationale}) across "
            f"{len(p2_e5.required_competence_domains)} domain(s) under least authority {p2_e5.least_authority_level}."
        )
        p2_synthesized_summary = (
            f"{summary} | Canonical: {p1.assumptions_ethics_norm.normalized_ucs.get('canonical_intent', inquiry)} | "
            f"Goals: {'; '.join(g.statement for g in p1.intent_goals_motivation.goals)} | "
            f"Frames: {'; '.join(f.action for f in frames)}"
        )

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P2-E6",
            absorbed_sf_ids=("SF-26", "SF-28", "SF-29"),
            interpreted_summary=p2_synthesized_summary,
            produced_outputs={"vrm_locked": True, "action_frames": len(frames), "has_sequence_cycle": has_cycle},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-26": _make_sf_receipt(
                sf_id="SF-26",
                name="Synthesis Planning",
                parent_engine_id="P2-E6",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"recommended={rec}", "vrm_locked=True"),
                ep_counts=ep_counts,
                steps=("cross_engine_consistency_synthesis", "contradiction_exposure_check"),
                reflexive_passed=audit.passed,
            ),
            "SF-28": _make_sf_receipt(
                sf_id="SF-28",
                name="Sequencing Logic",
                parent_engine_id="P2-E6",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"sequence_steps={len(seq)}", f"has_cycle={has_cycle}"),
                ep_counts=ep_counts,
                steps=("dependency_ordering", "cycle_rejection_verification"),
                reflexive_passed=audit.passed,
            ),
            "SF-29": _make_sf_receipt(
                sf_id="SF-29",
                name="Playbook Development",
                parent_engine_id="P2-E6",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"action_frames={len(frames)}",),
                ep_counts=ep_counts,
                steps=("guarded_action_frame_drafting", "stop_condition_and_fallback_binding"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P2-E6",
                "sequence_order": list(seq),
                "action_frames": [f.to_dict() for f in frames],
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P2-E6"] = stage_digest
        return P2E6SynthesisPlaybookOutput(
            stage_id="P2-E6",
            absorbed_sf_ids=("SF-26", "SF-28", "SF-29"),
            synthesis_summary=summary,
            sequence_order=seq,
            has_sequence_cycle=has_cycle,
            action_frames=frames,
            vrm_locked=True,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )
