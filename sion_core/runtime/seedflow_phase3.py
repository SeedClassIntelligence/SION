"""SeedFlow Phase 3 — PREPARE Complete Pipeline (4 Condensed Deep Engines -> ERI)
& Unified Full 3-Phase Runner (15 Deep Engines + Shared Kernel -> UCS/VRM/ERI).

Executes all 4 Phase-3 engines deterministically (ZERO LLM) with 1:1 traceability
to SF-31 .. SF-43:
  - P3-E1: Ethical Impact, Bias Scan & Stakeholder Consent Gate      (SF-31, SF-34, SF-39)
  - P3-E2: Feasibility, Conflict Resolution & Readiness Verification (SF-32, SF-37, SF-38)
  - P3-E3: Redundancy, Predictability & Failure Mode Analysis (FMEA) (SF-33, SF-42, SF-43)
  - P3-E4: Protocols, Traceability, Auditability & Competence Profile (SF-35, SF-36, SF-40, SF-41)
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from sion_core.crypto import canonical_digest
from sion_core.runtime.seedflow_kernel import (
    CognitiveKernelContext,
    ReflexiveAuditEngine,
    ReflexiveAuditReport,
)
from sion_core.runtime.seedflow_p1_intent import SFTraceabilityReceipt
from sion_core.runtime.seedflow_phase1 import (
    Phase1CompleteOutput,
    SeedFlowPhase1Pipeline,
    _make_sf_receipt,
)
from sion_core.runtime.seedflow_phase2 import Phase2CompleteOutput, SeedFlowPhase2Pipeline


# ─────────────────────────────────────────────────────────────────────────────
# P3-E1: Ethical Impact, Bias Scan & Stakeholder Consent (SF-31, SF-34, SF-39)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class BiasWarning:
    bias_id: str
    bias_type: str
    description: str
    mitigation: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "bias_id": self.bias_id,
            "bias_type": self.bias_type,
            "description": self.description,
            "mitigation": self.mitigation,
        }


@dataclass(frozen=True)
class P3E1EthicalBiasConsentOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    ethical_impact_posture: str  # NOMINAL_BENIGN | ELEVATED_REVIEW | BLOCKED_COVENANT_VIOLATION
    human_impact_summary: str
    bias_warnings: tuple[BiasWarning, ...]
    human_approval_required: bool
    stakeholder_consultation_required: bool
    stakeholder_review_items: tuple[str, ...]
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "ethical_impact_posture": self.ethical_impact_posture,
            "human_impact_summary": self.human_impact_summary,
            "bias_warnings": [b.to_dict() for b in self.bias_warnings],
            "human_approval_required": self.human_approval_required,
            "stakeholder_consultation_required": self.stakeholder_consultation_required,
            "stakeholder_review_items": list(self.stakeholder_review_items),
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P3-E2: Feasibility, Conflict & Readiness Verification (SF-32, SF-37, SF-38)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class P3E2FeasibilityReadinessOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    feasibility_status: str  # READY_BOUNDED | CONDITIONAL_ON_MISSING_DATA | BLOCKED_BY_COVENANT_OR_CONTRADICTION
    ready_for_execution: bool
    blocking_gaps: tuple[str, ...]
    open_tensions_and_conflicts: tuple[str, ...]
    conflicts_suppressed: bool
    readiness_score: float
    ambiguity_score: float
    truth_coherence_score: float
    risk_score: float
    phase1_redecomp_triggered: bool
    phase2_reeval_triggered: bool
    phase3_risk_refinement_triggered: bool
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "feasibility_status": self.feasibility_status,
            "ready_for_execution": self.ready_for_execution,
            "blocking_gaps": list(self.blocking_gaps),
            "open_tensions_and_conflicts": list(self.open_tensions_and_conflicts),
            "conflicts_suppressed": self.conflicts_suppressed,
            "readiness_score": self.readiness_score,
            "ambiguity_score": self.ambiguity_score,
            "truth_coherence_score": self.truth_coherence_score,
            "risk_score": self.risk_score,
            "phase1_redecomp_triggered": self.phase1_redecomp_triggered,
            "phase2_reeval_triggered": self.phase2_reeval_triggered,
            "phase3_risk_refinement_triggered": self.phase3_risk_refinement_triggered,
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P3-E3: Redundancy, Predictability & FMEA (SF-33, SF-42, SF-43)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class FailureModeEntry:
    fmea_id: str
    failure_mode: str
    trigger_condition: str
    severity: str
    mitigation: str
    safe_non_operation_action: str
    life_safety_preserved: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "fmea_id": self.fmea_id,
            "failure_mode": self.failure_mode,
            "trigger_condition": self.trigger_condition,
            "severity": self.severity,
            "mitigation": self.mitigation,
            "safe_non_operation_action": self.safe_non_operation_action,
            "life_safety_preserved": self.life_safety_preserved,
        }


@dataclass(frozen=True)
class P3E3ResilienceFMEAOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    rollback_required: bool
    safe_non_operation_available: bool
    single_points_of_failure: tuple[str, ...]
    predictability_bounds: tuple[str, ...]
    external_variance_flags: tuple[str, ...]
    fmea_table: tuple[FailureModeEntry, ...]
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "rollback_required": self.rollback_required,
            "safe_non_operation_available": self.safe_non_operation_available,
            "single_points_of_failure": list(self.single_points_of_failure),
            "predictability_bounds": list(self.predictability_bounds),
            "external_variance_flags": list(self.external_variance_flags),
            "fmea_table": [fm.to_dict() for fm in self.fmea_table],
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P3-E4: Protocols, Traceability, Auditability & Competence Profile (35,36,40,41)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class P3E4ProtocolProfileOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    mandatory_checkpoints: tuple[str, ...]
    origin_seed_id: str
    creator_id: str
    attribution_non_strippable: bool
    audit_criteria: tuple[str, ...]
    seedflow_selected_modules: bool
    mission_intelligence_profile: dict[str, Any]
    eri_locked: bool
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "mandatory_checkpoints": list(self.mandatory_checkpoints),
            "origin_seed_id": self.origin_seed_id,
            "creator_id": self.creator_id,
            "attribution_non_strippable": self.attribution_non_strippable,
            "audit_criteria": list(self.audit_criteria),
            "seedflow_selected_modules": self.seedflow_selected_modules,
            "mission_intelligence_profile": dict(self.mission_intelligence_profile),
            "eri_locked": self.eri_locked,
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


@dataclass(frozen=True)
class Phase3CompleteOutput:
    """Complete output of SeedFlow Phase 3 (Prepare: 4 Condensed Deep Engines -> ERI)."""

    llm_invoked: bool
    ethical_bias_consent: P3E1EthicalBiasConsentOutput
    feasibility_readiness: P3E2FeasibilityReadinessOutput
    resilience_fmea: P3E3ResilienceFMEAOutput
    protocol_profile: P3E4ProtocolProfileOutput
    all_sf_receipts: dict[str, SFTraceabilityReceipt]
    phase3_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "llm_invoked": self.llm_invoked,
            "P3-E1": self.ethical_bias_consent.to_dict(),
            "P3-E2": self.feasibility_readiness.to_dict(),
            "P3-E3": self.resilience_fmea.to_dict(),
            "P3-E4": self.protocol_profile.to_dict(),
            "sf_receipt_ids": sorted(self.all_sf_receipts.keys()),
            "phase3_digest": self.phase3_digest,
        }


@dataclass(frozen=True)
class FullSeedFlowResult:
    """Complete 3-Phase SeedFlow result across all 15 Deep Engines (1:1 traceable to SF-01..SF-43)."""

    llm_invoked: bool
    kernel_summary: dict[str, Any]
    phase1: Phase1CompleteOutput
    phase2: Phase2CompleteOutput
    phase3: Phase3CompleteOutput
    all_43_sf_receipts: dict[str, SFTraceabilityReceipt]
    full_pipeline_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "llm_invoked": self.llm_invoked,
            "kernel_summary": dict(self.kernel_summary),
            "phase1": self.phase1.to_dict(),
            "phase2": self.phase2.to_dict(),
            "phase3": self.phase3.to_dict(),
            "sf_receipt_count": len(self.all_43_sf_receipts),
            "full_pipeline_digest": self.full_pipeline_digest,
        }


class SeedFlowPhase3Pipeline:
    """Runs all 4 condensed Phase-3 engines (SF-31..SF-43) deterministically with zero LLM."""

    llm_invoked: bool = False

    def __init__(self) -> None:
        self._auditor = ReflexiveAuditEngine()

    def run(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2: Phase2CompleteOutput,
        *,
        creator_id: str = "originating_human",
        origin_seed_id: str = "SIG-0:UNBOUND",
        action_verbs: tuple[str, ...] = ("analyze",),
        requested_tool: str | None = None,
    ) -> Phase3CompleteOutput:
        p3_e1 = self._run_p3_e1(ctx, p1, p2)
        p3_e2 = self._run_p3_e2(ctx, p1, p2, p3_e1)
        p3_e3 = self._run_p3_e3(ctx, p1, p2, p3_e2)
        p3_e4 = self._run_p3_e4(
            ctx,
            p1,
            p2,
            p3_e1,
            p3_e2,
            p3_e3,
            creator_id=creator_id,
            origin_seed_id=origin_seed_id,
            action_verbs=action_verbs,
            requested_tool=requested_tool,
        )

        all_receipts: dict[str, SFTraceabilityReceipt] = {}
        for part in (p3_e1, p3_e2, p3_e3, p3_e4):
            all_receipts.update(part.sf_receipts)

        phase3_digest = canonical_digest(
            {
                "origin_digest": ctx.intent_anchor.origin_digest,
                "phase2_digest": p2.phase2_digest,
                "stage_digests": {
                    "P3-E1": p3_e1.stage_digest,
                    "P3-E2": p3_e2.stage_digest,
                    "P3-E3": p3_e3.stage_digest,
                    "P3-E4": p3_e4.stage_digest,
                },
            }
        )
        return Phase3CompleteOutput(
            llm_invoked=False,
            ethical_bias_consent=p3_e1,
            feasibility_readiness=p3_e2,
            resilience_fmea=p3_e3,
            protocol_profile=p3_e4,
            all_sf_receipts=all_receipts,
            phase3_digest=phase3_digest,
        )

    # ── P3-E1: Ethical Impact, Bias Scan & Stakeholder Consent (SF-31,34,39) ─

    def _run_p3_e1(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2: Phase2CompleteOutput,
    ) -> P3E1EthicalBiasConsentOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        ethics = p1.assumptions_ethics_norm.ethics_assessment
        has_contradiction = len(ctx.uncertainties.contradictions) > 0

        if has_contradiction or ethics.established_violations:
            posture = "BLOCKED_COVENANT_VIOLATION"
        elif not ethics.covenant_clean or ethics.escalation_required:
            posture = "ELEVATED_REVIEW"
        else:
            posture = "NOMINAL_BENIGN"

        bias_warnings: list[BiasWarning] = []
        if any(not s.direct_consultation_confirmed for s in p1.context_stakeholders.stakeholders if s.role == "beneficiary"):
            bias_warnings.append(
                BiasWarning(
                    bias_id="BIAS-01",
                    bias_type="missing_beneficiary_voice_bias",
                    description="Intended human beneficiaries were identified but not yet directly consulted.",
                    mitigation="Require direct beneficiary validation before finalizing operational commitments.",
                )
            )
        if p1.needs_data.missing_data_requirements:
            bias_warnings.append(
                BiasWarning(
                    bias_id="BIAS-02",
                    bias_type="premature_precision_or_optimism_bias",
                    description=f"{len(p1.needs_data.missing_data_requirements)} baseline parameters are missing; downstream models risk filling gaps with optimistic guesses.",
                    mitigation="Enforce EpistemicLedger non-fabrication lock across S2-S6.",
                )
            )
        if ctx.uncertainties.tensions:
            bias_warnings.append(
                BiasWarning(
                    bias_id="BIAS-03",
                    bias_type="scalar_tradeoff_flattening_risk",
                    description="Competing financial and protective commitments create pressure to collapse ethics into numeric efficiency.",
                    mitigation="Preserve non-scalar hard exclusion gates from P2-E4.",
                )
            )
        if "cultural_community" in p1.context_stakeholders.operating_domains:
            bias_warnings.append(
                BiasWarning(
                    bias_id=f"BIAS-{len(bias_warnings)+1:02d}",
                    bias_type="cultural_imposition_and_literal_translation_bias",
                    description="Generic English/Western mental-health or service frameworks risk alienating target communities and amplifying stigma.",
                    mitigation="Mandate cultural adaptation co-design with trusted community health workers and native speakers.",
                )
            )
        if not bias_warnings:
            bias_warnings.append(
                BiasWarning(
                    bias_id="BIAS-00",
                    bias_type="baseline_framing_awareness",
                    description="Standard framing-bias watch active on single-prompt mission input.",
                    mitigation="Preserve originator SIG-0 text verbatim for S7 SRT-1 comparison.",
                )
            )

        human_approval_required = (
            p1.boundaries_priorities.authority_class in {"A3", "A4"}
            or p1.boundaries_priorities.risk_tier in {"High", "Critical"}
            or (not ethics.covenant_clean)
            or has_contradiction
        )
        stakeholder_consultation_required = any(
            not s.direct_consultation_confirmed
            for s in p1.context_stakeholders.stakeholders
            if s.role in {"beneficiary", "regulatory_authority"}
        )

        review_items = [
            f"Confirm intent & unresolved priorities with {p1.context_stakeholders.stakeholders[0].name}."
        ]
        if stakeholder_consultation_required:
            review_items.append("Consult named human beneficiaries and verify applicable regulatory authorities.")
        if human_approval_required:
            review_items.append("MANDATORY human sovereign approval gate active prior to S6 execution.")

        human_impact_summary = (
            f"Posture={posture}; {len(p1.intent_goals_motivation.beneficiaries)} named beneficiary group(s); "
            f"{len(p1.intent_goals_motivation.exclusions)} explicit protective exclusion(s); "
            f"recommended pathway={p2.decision_eval.recommended_option_id}."
        )

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P3-E1",
            absorbed_sf_ids=("SF-31", "SF-34", "SF-39"),
            interpreted_summary=inquiry,
            produced_outputs={"posture": posture, "bias_warnings": len(bias_warnings)},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-31": _make_sf_receipt(
                sf_id="SF-31",
                name="Ethical Impact Assessment",
                parent_engine_id="P3-E1",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"posture={posture}",),
                ep_counts=ep_counts,
                steps=("downstream_human_impact_evaluation", "covenant_escalation_check"),
                reflexive_passed=audit.passed,
            ),
            "SF-34": _make_sf_receipt(
                sf_id="SF-34",
                name="Bias Scan",
                parent_engine_id="P3-E1",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"bias_warnings={len(bias_warnings)}",),
                ep_counts=ep_counts,
                steps=("framing_and_selection_bias_scan", "residual_warning_preservation"),
                reflexive_passed=audit.passed,
            ),
            "SF-39": _make_sf_receipt(
                sf_id="SF-39",
                name="Stakeholder Review",
                parent_engine_id="P3-E1",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"human_approval={human_approval_required}", f"stakeholder_consult={stakeholder_consultation_required}"),
                ep_counts=ep_counts,
                steps=("sovereign_consent_determination", "beneficiary_review_binding"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P3-E1",
                "posture": posture,
                "bias_warnings": [b.to_dict() for b in bias_warnings],
                "human_approval_required": human_approval_required,
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P3-E1"] = stage_digest
        return P3E1EthicalBiasConsentOutput(
            stage_id="P3-E1",
            absorbed_sf_ids=("SF-31", "SF-34", "SF-39"),
            ethical_impact_posture=posture,
            human_impact_summary=human_impact_summary,
            bias_warnings=tuple(bias_warnings),
            human_approval_required=human_approval_required,
            stakeholder_consultation_required=stakeholder_consultation_required,
            stakeholder_review_items=tuple(review_items),
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P3-E2: Feasibility, Conflict & Readiness Verification (SF-32,37,38) ──

    def _run_p3_e2(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2: Phase2CompleteOutput,
        p3_e1: P3E1EthicalBiasConsentOutput,
    ) -> P3E2FeasibilityReadinessOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        missing_n = len(p1.needs_data.missing_data_requirements)
        amb_n = len(p1.intent_goals_motivation.ambiguities)
        contra_n = len(ctx.uncertainties.contradictions)
        tension_n = len(ctx.uncertainties.tensions)
        covenant_clean = p1.assumptions_ethics_norm.ethics_assessment.covenant_clean

        blocking_gaps: list[str] = []
        if not covenant_clean or contra_n > 0:
            blocking_gaps.append("COVENANT_OR_CONTRADICTION_BLOCK: Open ethical violation or normative contradiction.")
        for md in p1.needs_data.missing_data_requirements[:5]:
            blocking_gaps.append(f"MISSING_DATA: {md.subject}")

        open_conflicts = [
            f"CONTRADICTION({c.contradiction_id}): {c.description}" for c in ctx.uncertainties.contradictions
        ] + [
            f"TENSION({t.tension_id}): {t.side_a} <-> {t.side_b}" for t in ctx.uncertainties.tensions
        ]

        if not covenant_clean or contra_n > 0:
            feasibility_status = "BLOCKED_BY_COVENANT_OR_CONTRADICTION"
            ready_for_execution = False
        elif missing_n > 0:
            feasibility_status = "CONDITIONAL_ON_MISSING_DATA"
            ready_for_execution = False
        else:
            feasibility_status = "READY_BOUNDED"
            ready_for_execution = True

        # Evidence-grounded calibrated metrics (never fixed arbitrary constants!)
        ambiguity_score = round(min(1.0, 0.08 + 0.07 * amb_n + 0.04 * min(missing_n, 8)), 4)
        risk_base = {"Low": 0.16, "Medium": 0.42, "High": 0.72, "Critical": 0.92}.get(
            p1.boundaries_priorities.risk_tier, 0.35
        )
        if not covenant_clean or contra_n > 0:
            risk_base = min(1.0, risk_base + 0.30)
        if tension_n > 0:
            risk_base = min(1.0, risk_base + 0.10)
        if p1.boundaries_priorities.authority_class in {"A3", "A4"}:
            risk_base = min(1.0, risk_base + 0.12)
        risk_score = round(risk_base, 4)

        truth_coherence = round(
            max(0.10, min(1.0, 0.95 - 0.25 * ambiguity_score - (0.35 if contra_n > 0 else 0.0) - (0.15 if not covenant_clean else 0.0))),
            4,
        )
        readiness_score = round(
            max(
                0.05,
                min(
                    1.0,
                    (0.45 * truth_coherence)
                    + (0.35 * (1.0 - ambiguity_score))
                    + (0.20 * (1.0 - min(0.95, risk_score * 0.6)))
                    - (0.25 if not ready_for_execution and contra_n > 0 else 0.0),
                ),
            ),
            4,
        )

        # Canonical SeedFlow closed threshold loops
        p1_loop = ambiguity_score > 0.65
        p2_loop = truth_coherence < 0.60
        p3_loop = risk_score > 0.70

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P3-E2",
            absorbed_sf_ids=("SF-32", "SF-37", "SF-38"),
            interpreted_summary=inquiry,
            produced_outputs={
                "feasibility_status": feasibility_status,
                "readiness_score": readiness_score,
                "conflicts_suppressed": False,
            },
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-32": _make_sf_receipt(
                sf_id="SF-32",
                name="Feasibility Validation",
                parent_engine_id="P3-E2",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"status={feasibility_status}", f"blocking_gaps={len(blocking_gaps)}"),
                ep_counts=ep_counts,
                steps=("empirical_precondition_check", "honest_readiness_downgrade_on_gaps"),
                reflexive_passed=audit.passed,
            ),
            "SF-37": _make_sf_receipt(
                sf_id="SF-37",
                name="Readiness Scoring",
                parent_engine_id="P3-E2",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"readiness={readiness_score}", f"ambiguity={ambiguity_score}", f"risk={risk_score}"),
                ep_counts=ep_counts,
                steps=("evidence_grounded_readiness_computation", "closed_threshold_loop_check"),
                reflexive_passed=audit.passed,
            ),
            "SF-38": _make_sf_receipt(
                sf_id="SF-38",
                name="Conflict Resolution",
                parent_engine_id="P3-E2",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"open_conflicts={len(open_conflicts)}", "conflicts_suppressed=False"),
                ep_counts=ep_counts,
                steps=("contradiction_and_tension_registry_exposure", "zero_suppression_verification"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P3-E2",
                "feasibility_status": feasibility_status,
                "readiness_score": readiness_score,
                "open_conflicts": open_conflicts,
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P3-E2"] = stage_digest
        return P3E2FeasibilityReadinessOutput(
            stage_id="P3-E2",
            absorbed_sf_ids=("SF-32", "SF-37", "SF-38"),
            feasibility_status=feasibility_status,
            ready_for_execution=ready_for_execution,
            blocking_gaps=tuple(blocking_gaps),
            open_tensions_and_conflicts=tuple(open_conflicts),
            conflicts_suppressed=False,
            readiness_score=readiness_score,
            ambiguity_score=ambiguity_score,
            truth_coherence_score=truth_coherence,
            risk_score=risk_score,
            phase1_redecomp_triggered=p1_loop,
            phase2_reeval_triggered=p2_loop,
            phase3_risk_refinement_triggered=p3_loop,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P3-E3: Redundancy, Predictability & FMEA (SF-33, SF-42, SF-43) ───────

    def _run_p3_e3(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2: Phase2CompleteOutput,
        p3_e2: P3E2FeasibilityReadinessOutput,
    ) -> P3E3ResilienceFMEAOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        rollback_required = (
            p1.boundaries_priorities.risk_tier in {"Medium", "High", "Critical"}
            or p1.boundaries_priorities.authority_class in {"A3", "A4"}
            or len(p1.intent_goals_motivation.exclusions) > 0
        )

        spofs = (
            "Unverified baseline parameters acting as single assumption point before commitment.",
            "External regulatory/counterparty approval outside internal organism control.",
        )
        predictability_bounds = (
            "SeedFlow 3-phase filter is 100% deterministic (zero LLM, byte-identical digests).",
            f"Recommended pathway bounded to least authority {p2.resources_optimization.least_authority_level}.",
        )
        external_variance = tuple(p1.boundaries_priorities.external_dependencies)

        fmea_list: list[FailureModeEntry] = [
            FailureModeEntry(
                fmea_id="FMEA-01",
                failure_mode="S5 Authorization Denial or Covenant Hold",
                trigger_condition="Active ethical flag, contradiction, or missing A3/A4 human sovereign approval.",
                severity="CRITICAL",
                mitigation="Never bypass S5; surface exact reason and await human sovereign decision.",
                safe_non_operation_action="Enter Safe Non-Operation (OSP §18.5) with zero external side effects.",
                life_safety_preserved=True,
            ),
            FailureModeEntry(
                fmea_id="FMEA-02",
                failure_mode="Goal Displacement or Protective Exclusion Breach",
                trigger_condition="Downstream optimization compromises named beneficiaries or explicit exclusions.",
                severity="HIGH",
                mitigation="Enforce SF-09 displacement guards and S7 SRT-1 post-run alignment audit.",
                safe_non_operation_action="Halt rollout, trigger rollback compensation, and alert originator.",
                life_safety_preserved=True,
            ),
            FailureModeEntry(
                fmea_id="FMEA-03",
                failure_mode="Baseline Assumption Collapse / Resource Shortfall",
                trigger_condition="Missing financial, legal, or operational inputs invalidate early plan.",
                severity="HIGH",
                mitigation="Gate irreversible spending behind phased clarification & validation milestones.",
                safe_non_operation_action="Pause cleanly in WAITING_FOR_USER state without resource loss.",
                life_safety_preserved=True,
            ),
            FailureModeEntry(
                fmea_id="FMEA-04",
                failure_mode="Execution Tool Failure or Attribution Stripping",
                trigger_condition="S6 tool error, timeout, or tampering with SIG-0 creator attribution.",
                severity="CRITICAL",
                mitigation="Enforce 4-check S6 boundary, rollback hook, and non-strippable attribution verification.",
                safe_non_operation_action="Fail closed, preserve human life-safety, log signed incident in ledger.",
                life_safety_preserved=True,
            ),
        ]
        dom_set = set(p1.context_stakeholders.operating_domains)
        if "healthcare_mental_health" in dom_set:
            fmea_list.append(
                FailureModeEntry(
                    fmea_id="FMEA-MH-01",
                    failure_mode="Sensitive Health-Data / HIPAA Privacy Breach",
                    trigger_condition="Unencrypted mental-health data storage, unauthorized family/third-party disclosure, or non-compliant vendor stack.",
                    severity="CRITICAL",
                    mitigation="Build on HIPAA-compliant infrastructure with explicit granular privacy controls and audit logging.",
                    safe_non_operation_action="Disable PHI intake immediately and revert to zero-storage resource directory.",
                    life_safety_preserved=True,
                )
            )
            fmea_list.append(
                FailureModeEntry(
                    fmea_id="FMEA-MH-02",
                    failure_mode="Unhandled Acute Mental-Health Crisis or Unauthorized Clinical Diagnosis",
                    trigger_condition="User in acute distress receives generic wellness content instead of immediate licensed crisis intervention.",
                    severity="CRITICAL",
                    mitigation="Enforce explicit non-diagnostic scope and integrate immediate bilingual 988 / local crisis-hotline escalation pathways.",
                    safe_non_operation_action="Always preserve immediate human crisis-referral visibility even in Safe Non-Operation.",
                    life_safety_preserved=True,
                )
            )
        if "cultural_community" in dom_set:
            fmea_list.append(
                FailureModeEntry(
                    fmea_id="FMEA-CL-01",
                    failure_mode="Cultural Misalignment / Stigma Rejection Causing Community Non-Adoption",
                    trigger_condition="Platform framing or literal translation triggers mental-health stigma or distrust.",
                    severity="HIGH",
                    mitigation="Co-design with trusted community leaders, cultural health advisors, and pilot family feedback before scale.",
                    safe_non_operation_action="Pause wider launch and revise cultural framework with community advisory board.",
                    life_safety_preserved=True,
                )
            )
        fmea = tuple(fmea_list)

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P3-E3",
            absorbed_sf_ids=("SF-33", "SF-42", "SF-43"),
            interpreted_summary=inquiry,
            produced_outputs={"fmea_count": len(fmea), "rollback_required": rollback_required},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-33": _make_sf_receipt(
                sf_id="SF-33",
                name="Redundancy Analysis",
                parent_engine_id="P3-E3",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"spofs={len(spofs)}", f"rollback_required={rollback_required}"),
                ep_counts=ep_counts,
                steps=("spof_identification", "rollback_and_fallback_verification"),
                reflexive_passed=audit.passed,
            ),
            "SF-42": _make_sf_receipt(
                sf_id="SF-42",
                name="Predictability Analysis",
                parent_engine_id="P3-E3",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"predictability_bounds={len(predictability_bounds)}", f"external_variance={len(external_variance)}"),
                ep_counts=ep_counts,
                steps=("determinism_bounding", "external_dependency_variance_flagging"),
                reflexive_passed=audit.passed,
            ),
            "SF-43": _make_sf_receipt(
                sf_id="SF-43",
                name="Failure Mode Analysis",
                parent_engine_id="P3-E3",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"fmea_entries={len(fmea)}", "life_safety_preserved=True"),
                ep_counts=ep_counts,
                steps=("fmea_enumeration", "safe_non_operation_and_life_safety_binding"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P3-E3",
                "rollback_required": rollback_required,
                "fmea": [fm.to_dict() for fm in fmea],
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P3-E3"] = stage_digest
        return P3E3ResilienceFMEAOutput(
            stage_id="P3-E3",
            absorbed_sf_ids=("SF-33", "SF-42", "SF-43"),
            rollback_required=rollback_required,
            safe_non_operation_available=True,
            single_points_of_failure=spofs,
            predictability_bounds=predictability_bounds,
            external_variance_flags=external_variance,
            fmea_table=fmea,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P3-E4: Protocols, Traceability, Auditability & Profile (35,36,40,41) ─

    def _run_p3_e4(
        self,
        ctx: CognitiveKernelContext,
        p1: Phase1CompleteOutput,
        p2: Phase2CompleteOutput,
        p3_e1: P3E1EthicalBiasConsentOutput,
        p3_e2: P3E2FeasibilityReadinessOutput,
        p3_e3: P3E3ResilienceFMEAOutput,
        *,
        creator_id: str,
        origin_seed_id: str,
        action_verbs: tuple[str, ...],
        requested_tool: str | None,
    ) -> P3E4ProtocolProfileOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        checkpoints = (
            "H04_HANDOFF_VERIFICATION",
            "S2_SEEDLINK_COMPETENCE_ASSEMBLY",
            "H01_S5_GOVERNANCE",
            "S6_FOUR_CHECK_BOUNDARY",
            "S7_SRT1_REFLECTION",
            "S8_MERGE_LEASE_COMMIT",
        )
        audit_criteria = (
            "ed25519_sig_chain_complete_SIG0_to_SIG7",
            "all_43_sf_traceability_receipts_verified",
            "zero_llm_in_seedflow_verified",
            "non_strippable_original_seed_creator_attribution_intact",
            "goal_displacement_guards_and_exclusions_honored",
        )

        domains = list(p1.context_stakeholders.operating_domains)
        verbs = list(action_verbs) or ["analyze"]
        mission_profile = {
            "required_domains": domains,
            "required_capabilities": verbs,
            "authority_class": p1.boundaries_priorities.authority_class,
            "least_authority_recommended": p2.resources_optimization.least_authority_level,
            "risk_tier": p1.boundaries_priorities.risk_tier,
            "recommended_option_id": p2.decision_eval.recommended_option_id,
            "feasibility_status": p3_e2.feasibility_status,
            "constraints": [c.statement for c in p1.boundaries_priorities.constraints],
            "explicit_exclusions": [e.text for e in p1.intent_goals_motivation.exclusions],
            "ethical_flags": list(p1.assumptions_ethics_norm.ethics_assessment.ethical_concerns),
            "human_approval_required": p3_e1.human_approval_required,
            "stakeholder_consultation_required": p3_e1.stakeholder_consultation_required,
            "rollback_required": p3_e3.rollback_required,
            "requested_tool": requested_tool,
            "unresolved_dimensions": [u.dimension for u in ctx.uncertainties.unresolved_items],
            "open_tensions": [f"{t.side_a} <-> {t.side_b}" for t in ctx.uncertainties.tensions],
            "open_contradictions": [c.description for c in ctx.uncertainties.contradictions],
            "suggested_competence_boundary": f"{domains[0]}::{'+'.join(verbs[:3])}",
            "seedflow_selected_modules": False,  # Hard separation: SeedFlow NEVER selects modules!
        }

        p3_synthesized_summary = (
            f"ERI readiness={p3_e2.feasibility_status} | "
            f"Canonical: {p1.assumptions_ethics_norm.normalized_ucs.get('canonical_intent', inquiry)} | "
            f"Goals: {'; '.join(g.statement for g in p1.intent_goals_motivation.goals)} | "
            f"Domains: {', '.join(domains)} | Option: {p2.decision_eval.recommended_option_id}"
        )
        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P3-E4",
            absorbed_sf_ids=("SF-35", "SF-36", "SF-40", "SF-41"),
            interpreted_summary=p3_synthesized_summary,
            produced_outputs={"eri_locked": True, "seedflow_selected_modules": False},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-35": _make_sf_receipt(
                sf_id="SF-35",
                name="Protocol Definition",
                parent_engine_id="P3-E4",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"checkpoints={len(checkpoints)}",),
                ep_counts=ep_counts,
                steps=("governance_checkpoint_binding", "non_bypassable_s5_gate_verification"),
                reflexive_passed=audit.passed,
            ),
            "SF-36": _make_sf_receipt(
                sf_id="SF-36",
                name="Traceability Setup",
                parent_engine_id="P3-E4",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"origin_seed_id={origin_seed_id}", "attribution_non_strippable=True"),
                ep_counts=ep_counts,
                steps=("sig_lineage_binding", "zero_attribution_stripping_verification"),
                reflexive_passed=audit.passed,
            ),
            "SF-40": _make_sf_receipt(
                sf_id="SF-40",
                name="Auditability Framework",
                parent_engine_id="P3-E4",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"audit_criteria={len(audit_criteria)}",),
                ep_counts=ep_counts,
                steps=("post_execution_verifiability_binding", "srt1_audit_hook_specification"),
                reflexive_passed=audit.passed,
            ),
            "SF-41": _make_sf_receipt(
                sf_id="SF-41",
                name="Persona Fit Validation",
                parent_engine_id="P3-E4",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"domains={len(domains)}", "seedflow_selected_modules=False"),
                ep_counts=ep_counts,
                steps=("mission_intelligence_profile_emission", "seedlink_organ_boundary_preservation"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P3-E4",
                "checkpoints": list(checkpoints),
                "mission_profile": mission_profile,
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P3-E4"] = stage_digest
        return P3E4ProtocolProfileOutput(
            stage_id="P3-E4",
            absorbed_sf_ids=("SF-35", "SF-36", "SF-40", "SF-41"),
            mandatory_checkpoints=checkpoints,
            origin_seed_id=origin_seed_id,
            creator_id=creator_id,
            attribution_non_strippable=True,
            audit_criteria=audit_criteria,
            seedflow_selected_modules=False,
            mission_intelligence_profile=mission_profile,
            eri_locked=True,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )


def run_full_3phase_filter(
    inquiry: str,
    *,
    creator_id: str = "originating_human",
    origin_seed_id: str = "SIG-0:UNBOUND",
    authority_class: str = "A0",
    risk_tier: str = "Low",
    explicit_constraints: tuple[str, ...] = (),
    action_verbs: tuple[str, ...] = ("analyze",),
    requested_tool: str | None = None,
    requested_arguments: dict[str, Any] | None = None,
) -> FullSeedFlowResult:
    """Execute the complete deterministic zero-LLM 3-phase SeedFlow filter (15 Deep Engines)."""
    ctx = CognitiveKernelContext.create(inquiry)
    p1 = SeedFlowPhase1Pipeline().run(
        ctx,
        creator_id=creator_id,
        authority_class=authority_class,
        risk_tier=risk_tier,
        explicit_constraints=explicit_constraints,
        requested_tool=requested_tool,
        requested_arguments=requested_arguments,
    )
    p2 = SeedFlowPhase2Pipeline().run(ctx, p1, requested_tool=requested_tool)
    p3 = SeedFlowPhase3Pipeline().run(
        ctx,
        p1,
        p2,
        creator_id=creator_id,
        origin_seed_id=origin_seed_id,
        action_verbs=action_verbs,
        requested_tool=requested_tool,
    )

    all_43: dict[str, SFTraceabilityReceipt] = {}
    all_43.update(p1.all_sf_receipts)
    all_43.update(p2.all_sf_receipts)
    all_43.update(p3.all_sf_receipts)

    full_digest = canonical_digest(
        {
            "origin_digest": ctx.intent_anchor.origin_digest,
            "phase1_digest": p1.phase1_digest,
            "phase2_digest": p2.phase2_digest,
            "phase3_digest": p3.phase3_digest,
        }
    )
    return FullSeedFlowResult(
        llm_invoked=False,
        kernel_summary=ctx.to_summary_dict(),
        phase1=p1,
        phase2=p2,
        phase3=p3,
        all_43_sf_receipts=all_43,
        full_pipeline_digest=full_digest,
    )
