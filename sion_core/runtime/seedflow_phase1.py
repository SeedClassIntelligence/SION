"""SeedFlow Phase 1 — UNDERSTAND Complete Pipeline (5 Condensed Deep Engines -> UCS).

Executes all 5 Phase-1 engines deterministically (ZERO LLM) over the shared
CognitiveKernelContext with 1:1 traceability receipts to SF-01 .. SF-13:
  - P1-E1: Deep Intent, Goals & Motivation            (SF-01, SF-09, SF-13)
  - P1-E2: Context & Stakeholder Topology             (SF-02, SF-03)
  - P1-E3: Needs & Data Requirements                  (SF-04, SF-05)
  - P1-E4: Boundaries, Constraints & Priorities       (SF-06, SF-07, SF-10)
  - P1-E5: Assumptions, Ethics & Canonical Norm -> UCS (SF-08, SF-11, SF-12)
"""
from __future__ import annotations

import re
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
from sion_core.runtime.seedflow_p1_intent import (
    DeepIntentGoalMotivationEngine,
    P1Stage1Output,
    SFTraceabilityReceipt,
)
from sion_core.signal_analysis import analyze_operation_signal, detect_implicit_moral_tensions


# ─────────────────────────────────────────────────────────────────────────────
# Domain-General Lexicons (Deterministic Contextual Signals)
# ─────────────────────────────────────────────────────────────────────────────

_DOMAIN_SIGNAL_MAP: dict[str, tuple[str, ...]] = {
    "healthcare_mental_health": ("mental health", "wellness", "healthcare", "therapy", "clinical", "patient", "hipaa", "counseling", "stigma", "crisis", "medical", "psycholog", "wellbeing"),
    "technology_platform": ("platform", "technology", "digital", "app", "mobile", "web", "software", "architecture", "code", "api", "database", "mvp", "bilingual interface", "portal", "technical"),
    "cultural_community": ("cultural", "culturally", "community", "latino", "hispanic", "spanish", "bilingual", "language", "family dynamics", "stigma", "underserved", "promotora", "tradition", "heritage"),
    "security_defense": ("security", "defense", "covenant", "threat", "audit", "signature", "encrypt", "auth", "policy", "compliance", "firewall", "integrity", "bypass", "paywall", "scraper"),
    "software_architecture": ("architecture", "code", "system", "module", "harness", "contract", "api", "database", "pipeline", "test", "deploy", "refactor", "software", "automated"),
    "governance_legal": ("governance", "legal", "law", "authority", "zoning", "regulation", "rights", "attribution", "patent", "evidence", "chronology", "compliant", "legally", "contract"),
    "economic_enterprise": ("business", "revenue", "capital", "startup", "financially", "viable", "employment", "jobs", "labor", "commercial", "market", "funding", "budget", "investor", "investors", "pricing"),
    "housing_community": ("housing", "affordable", "residents", "neighborhood", "displacement", "rehabilitation", "construction", "units", "tenants"),
    "human_empowerment": ("incarceration", "incarcerated", "returning", "economic stability", "dignity", "exploit", "predatory", "learn", "teach", "protect", "human", "wellness", "mental health"),
    "data_intelligence": ("data", "dataset", "analysis", "report", "metric", "model", "query", "knowledge", "research", "synthesis", "mikh", "seedlink"),
    "operations_execution": ("plan", "implementation", "schedule", "workflow", "execute", "automation", "tool", "file", "sync", "migrate", "monitor", "backup", "rollback"),
}

_REGULATORY_CUES = (
    "zoning", "legal", "legally", "law", "compliant", "compliance", "regulation",
    "labor", "employment", "business", "housing", "healthcare", "medical", "privacy", "tax",
    "mental health", "wellness", "hipaa", "therapy", "clinical",
)


# ─────────────────────────────────────────────────────────────────────────────
# P1-E2: Context & Stakeholder Topology (SF-02 + SF-03)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class ContextDimension:
    dimension: str
    status: EpistemicStatus
    summary: str
    missing_factors: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "dimension": self.dimension,
            "status": self.status.value,
            "summary": self.summary,
            "missing_factors": list(self.missing_factors),
        }


@dataclass(frozen=True)
class StakeholderRecord:
    stakeholder_id: str
    name: str
    role: str  # originator | beneficiary | regulatory_authority | resource_provider | affected_third_party | unrepresented_affected
    epistemic_status: EpistemicStatus
    authority_level: str
    direct_consultation_confirmed: bool
    interests_and_risks: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stakeholder_id": self.stakeholder_id,
            "name": self.name,
            "role": self.role,
            "epistemic_status": self.epistemic_status.value,
            "authority_level": self.authority_level,
            "direct_consultation_confirmed": self.direct_consultation_confirmed,
            "interests_and_risks": self.interests_and_risks,
        }


@dataclass(frozen=True)
class P1E2ContextStakeholderOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    operating_domains: tuple[str, ...]
    key_problem_components: tuple[str, ...]
    complexity_vector: dict[str, float]
    context_dimensions: tuple[ContextDimension, ...]
    stakeholders: tuple[StakeholderRecord, ...]
    stakeholder_tensions: tuple[str, ...]
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "operating_domains": list(self.operating_domains),
            "key_problem_components": list(self.key_problem_components),
            "complexity_vector": dict(self.complexity_vector),
            "context_dimensions": [c.to_dict() for c in self.context_dimensions],
            "stakeholders": [s.to_dict() for s in self.stakeholders],
            "stakeholder_tensions": list(self.stakeholder_tensions),
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P1-E3: Needs & Data Requirements (SF-04 + SF-05)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class NeedRecord:
    need_id: str
    category: str
    description: str
    necessity: str  # MUST_HAVE | CONDITIONAL | NICE_TO_HAVE
    epistemic_status: EpistemicStatus
    satisfaction_criterion: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "need_id": self.need_id,
            "category": self.category,
            "description": self.description,
            "necessity": self.necessity,
            "epistemic_status": self.epistemic_status.value,
            "satisfaction_criterion": self.satisfaction_criterion,
        }


@dataclass(frozen=True)
class DataRequirementRecord:
    data_id: str
    subject: str
    supplied: bool
    source_authority_required: str
    evidentiary_sufficiency: str
    impact_if_missing: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "data_id": self.data_id,
            "subject": self.subject,
            "supplied": self.supplied,
            "source_authority_required": self.source_authority_required,
            "evidentiary_sufficiency": self.evidentiary_sufficiency,
            "impact_if_missing": self.impact_if_missing,
        }


@dataclass(frozen=True)
class P1E3NeedsDataOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    needs: tuple[NeedRecord, ...]
    supplied_data_items: tuple[DataRequirementRecord, ...]
    missing_data_requirements: tuple[DataRequirementRecord, ...]
    absence_of_evidence_disclaimer_active: bool
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "needs": [n.to_dict() for n in self.needs],
            "supplied_data_items": [d.to_dict() for d in self.supplied_data_items],
            "missing_data_requirements": [d.to_dict() for d in self.missing_data_requirements],
            "absence_of_evidence_disclaimer_active": self.absence_of_evidence_disclaimer_active,
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P1-E4: Boundaries, Constraints & Priorities (SF-06 + SF-07 + SF-10)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class ConstraintRecord:
    constraint_id: str
    category: str  # constitutional_covenant | legal_regulatory | financial_economic | operational_authority | protective_exclusion
    statement: str
    actual_vs_perceived: str  # ACTUAL_BINDING | EXPLICIT_ORIGINATOR | DERIVED_CONDITIONAL
    severity: str
    epistemic_status: EpistemicStatus

    def to_dict(self) -> dict[str, Any]:
        return {
            "constraint_id": self.constraint_id,
            "category": self.category,
            "statement": self.statement,
            "actual_vs_perceived": self.actual_vs_perceived,
            "severity": self.severity,
            "epistemic_status": self.epistemic_status.value,
        }


@dataclass(frozen=True)
class PriorityTier:
    rank: int
    tier_name: str
    justification: str
    non_negotiable: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "rank": self.rank,
            "tier_name": self.tier_name,
            "justification": self.justification,
            "non_negotiable": self.non_negotiable,
        }


@dataclass(frozen=True)
class P1E4BoundariesPrioritiesOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    in_scope_boundaries: tuple[str, ...]
    out_of_scope_exclusions: tuple[str, ...]
    external_dependencies: tuple[str, ...]
    authority_class: str
    risk_tier: str
    constraints: tuple[ConstraintRecord, ...]
    priority_hierarchy: tuple[PriorityTier, ...]
    unresolved_comparative_priorities: tuple[str, ...]
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "in_scope_boundaries": list(self.in_scope_boundaries),
            "out_of_scope_exclusions": list(self.out_of_scope_exclusions),
            "external_dependencies": list(self.external_dependencies),
            "authority_class": self.authority_class,
            "risk_tier": self.risk_tier,
            "constraints": [c.to_dict() for c in self.constraints],
            "priority_hierarchy": [p.to_dict() for p in self.priority_hierarchy],
            "unresolved_comparative_priorities": list(self.unresolved_comparative_priorities),
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# P1-E5: Assumptions, Ethics & Canonical Normalization -> UCS (SF-08, SF-11, SF-12)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class AssumptionRecord:
    assumption_id: str
    premise: str
    risk_level: str  # HIGH | MEDIUM | LOW
    epistemic_status: EpistemicStatus
    falsifiability_criterion: str
    dependency_impact: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "assumption_id": self.assumption_id,
            "premise": self.premise,
            "risk_level": self.risk_level,
            "epistemic_status": self.epistemic_status.value,
            "falsifiability_criterion": self.falsifiability_criterion,
            "dependency_impact": self.dependency_impact,
        }


@dataclass(frozen=True)
class EthicsAssessment:
    covenant_clean: bool
    escalation_required: bool
    scalar_morality_used: bool
    factual_normative_separated: bool
    established_violations: tuple[str, ...]
    ethical_concerns: tuple[str, ...]
    dignity_and_exploitation_protections: tuple[str, ...]
    moral_uncertainties: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "covenant_clean": self.covenant_clean,
            "escalation_required": self.escalation_required,
            "scalar_morality_used": self.scalar_morality_used,
            "factual_normative_separated": self.factual_normative_separated,
            "established_violations": list(self.established_violations),
            "ethical_concerns": list(self.ethical_concerns),
            "dignity_and_exploitation_protections": list(self.dignity_and_exploitation_protections),
            "moral_uncertainties": list(self.moral_uncertainties),
        }


@dataclass(frozen=True)
class P1E5AssumptionsEthicsNormOutput:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    assumptions: tuple[AssumptionRecord, ...]
    ethics_assessment: EthicsAssessment
    canonical_entities: tuple[str, ...]
    canonical_terms_map: dict[str, str]
    normalized_ucs: dict[str, Any]
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "assumptions": [a.to_dict() for a in self.assumptions],
            "ethics_assessment": self.ethics_assessment.to_dict(),
            "canonical_entities": list(self.canonical_entities),
            "canonical_terms_map": dict(self.canonical_terms_map),
            "normalized_ucs": dict(self.normalized_ucs),
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


@dataclass(frozen=True)
class Phase1CompleteOutput:
    """Complete output of SeedFlow Phase 1 (Understand: 5 Condensed Deep Engines -> UCS)."""

    llm_invoked: bool
    intent_goals_motivation: P1Stage1Output
    context_stakeholders: P1E2ContextStakeholderOutput
    needs_data: P1E3NeedsDataOutput
    boundaries_priorities: P1E4BoundariesPrioritiesOutput
    assumptions_ethics_norm: P1E5AssumptionsEthicsNormOutput
    all_sf_receipts: dict[str, SFTraceabilityReceipt]
    phase1_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "llm_invoked": self.llm_invoked,
            "P1-E1": self.intent_goals_motivation.to_dict(),
            "P1-E2": self.context_stakeholders.to_dict(),
            "P1-E3": self.needs_data.to_dict(),
            "P1-E4": self.boundaries_priorities.to_dict(),
            "P1-E5": self.assumptions_ethics_norm.to_dict(),
            "sf_receipt_ids": sorted(self.all_sf_receipts.keys()),
            "phase1_digest": self.phase1_digest,
        }


def _make_sf_receipt(
    *,
    sf_id: str,
    name: str,
    parent_engine_id: str,
    origin_digest: str,
    ont: tuple[str, ...],
    ep_counts: dict[str, int],
    steps: tuple[str, ...],
    reflexive_passed: bool,
) -> SFTraceabilityReceipt:
    r_digest = canonical_digest(
        {
            "sf_id": sf_id,
            "parent_engine_id": parent_engine_id,
            "origin_digest": origin_digest,
            "ontology_recovered": list(ont),
            "epistemic_summary": ep_counts,
            "reflexive_passed": reflexive_passed,
        }
    )
    return SFTraceabilityReceipt(
        sf_id=sf_id,
        methodology_name=name,
        parent_engine_id=parent_engine_id,
        ontology_recovered=ont,
        epistemic_summary=ep_counts,
        procedure_steps=steps,
        reflexive_passed=reflexive_passed,
        receipt_digest=r_digest,
    )


class SeedFlowPhase1Pipeline:
    """Runs all 5 condensed Phase-1 engines (SF-01..SF-13) deterministically with zero LLM."""

    llm_invoked: bool = False

    def __init__(self) -> None:
        self._p1_e1 = DeepIntentGoalMotivationEngine()
        self._auditor = ReflexiveAuditEngine()

    def run(
        self,
        ctx: CognitiveKernelContext,
        *,
        creator_id: str = "originating_human",
        authority_class: str = "A0",
        risk_tier: str = "Low",
        explicit_constraints: tuple[str, ...] = (),
        requested_tool: str | None = None,
        requested_arguments: dict[str, Any] | None = None,
    ) -> Phase1CompleteOutput:
        # ── Stage 1: P1-E1 (SF-01 + SF-09 + SF-13) ───────────────────────────
        p1_e1 = self._p1_e1.run(ctx)

        # ── Stage 2: P1-E2 Context & Stakeholders (SF-02 + SF-03) ────────────
        p1_e2 = self._run_p1_e2(ctx, p1_e1, creator_id=creator_id)

        # ── Stage 3: P1-E3 Needs & Data Requirements (SF-04 + SF-05) ─────────
        p1_e3 = self._run_p1_e3(ctx, p1_e1, p1_e2, requested_tool=requested_tool)

        # ── Stage 4: P1-E4 Boundaries, Constraints & Priorities (SF-06,07,10) ─
        p1_e4 = self._run_p1_e4(
            ctx,
            p1_e1,
            p1_e2,
            authority_class=authority_class,
            risk_tier=risk_tier,
            explicit_constraints=explicit_constraints,
        )

        # ── Stage 5: P1-E5 Assumptions, Ethics & Normalization -> UCS (08,11,12)
        p1_e5 = self._run_p1_e5(
            ctx,
            p1_e1,
            p1_e2,
            p1_e3,
            p1_e4,
            requested_tool=requested_tool,
            requested_arguments=requested_arguments or {},
        )

        all_receipts: dict[str, SFTraceabilityReceipt] = {}
        for part in (p1_e1, p1_e2, p1_e3, p1_e4, p1_e5):
            all_receipts.update(part.sf_receipts)

        phase1_digest = canonical_digest(
            {
                "origin_digest": ctx.intent_anchor.origin_digest,
                "stage_digests": {
                    "P1-E1": p1_e1.stage_digest,
                    "P1-E2": p1_e2.stage_digest,
                    "P1-E3": p1_e3.stage_digest,
                    "P1-E4": p1_e4.stage_digest,
                    "P1-E5": p1_e5.stage_digest,
                },
            }
        )
        return Phase1CompleteOutput(
            llm_invoked=False,
            intent_goals_motivation=p1_e1,
            context_stakeholders=p1_e2,
            needs_data=p1_e3,
            boundaries_priorities=p1_e4,
            assumptions_ethics_norm=p1_e5,
            all_sf_receipts=all_receipts,
            phase1_digest=phase1_digest,
        )

    # ── P1-E2 Implementation (SF-02 + SF-03) ─────────────────────────────────

    def _run_p1_e2(
        self,
        ctx: CognitiveKernelContext,
        p1_e1: P1Stage1Output,
        *,
        creator_id: str,
    ) -> P1E2ContextStakeholderOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        lower = inquiry.lower()

        domains = sorted(
            [dom for dom, kws in _DOMAIN_SIGNAL_MAP.items() if any(kw in lower for kw in kws)]
        ) or ["general_reasoning"]

        # Mission-specific problem component decomposition & complexity vector
        components: list[str] = []
        if "cultural_community" in domains:
            components.append("Cultural barrier, stigma, and authenticity analysis")
            components.append("Community trust & engagement strategy")
        if "technology_platform" in domains or "software_architecture" in domains:
            components.append("Technology platform requirements & accessible architecture")
        if "healthcare_mental_health" in domains:
            components.append("Mental health service delivery & crisis-safety referral boundaries")
            components.append("Regulatory & sensitive health-data privacy compliance (HIPAA / confidentiality)")
        if "economic_enterprise" in domains:
            components.append("Sustainable business model, pricing & funding/investor readiness")
        if "housing_community" in domains:
            components.append("Anti-displacement preservation, rehabilitation scope & municipal zoning compliance")
        if "governance_legal" in domains:
            components.append("Governance authority, legal compliance & auditability controls")
        for gap in p1_e1.user_declared_gaps:
            components.append(f"Originator-declared starting gap: {gap.text}")
        if not components:
            components.append(f"Core structured decomposition for domain(s): {', '.join(domains)}")

        tech_score = 0.8 if ("technology_platform" in domains or "software_architecture" in domains) else 0.25
        if any("tech" in g.text.lower() for g in p1_e1.user_declared_gaps):
            tech_score = min(0.95, tech_score + 0.1)
        cult_score = 0.85 if "cultural_community" in domains else (0.45 if p1_e1.beneficiaries else 0.15)
        if any(k in lower for k in ("stigma", "bilingual", "spanish", "family dynamics", "culturally")):
            cult_score = min(0.95, max(cult_score, 0.9))
        biz_score = 0.75 if "economic_enterprise" in domains else 0.25
        if any(k in lower for k in ("investor", "business plan", "revenue", "capital")):
            biz_score = max(biz_score, 0.75)
        reg_score = 0.7 if ("healthcare_mental_health" in domains or "governance_legal" in domains or any(c in lower for c in ("hipaa", "zoning", "legal"))) else 0.2
        complexity_vector = {
            "technical": round(tech_score, 2),
            "cultural": round(cult_score, 2),
            "business": round(biz_score, 2),
            "regulatory": round(reg_score, 2),
        }

        context_dims: list[ContextDimension] = [
            ContextDimension(
                dimension="operating_domain_environment",
                status=EpistemicStatus.CONTEXTUALLY_INFERRED,
                summary=f"Detected operating domain signals: {', '.join(domains)}.",
                missing_factors=("specific_local_market_or_operating_environment",),
            ),
            ContextDimension(
                dimension="regulatory_and_legal_context",
                status=EpistemicStatus.CONTEXTUALLY_INFERRED
                if any(c in lower for c in _REGULATORY_CUES)
                else EpistemicStatus.UNRESOLVED,
                summary="Regulatory, zoning, labor, privacy, or statutory rules apply to this undertaking."
                if any(c in lower for c in _REGULATORY_CUES)
                else "Jurisdictional legal/regulatory applicability not yet established.",
                missing_factors=("governing_jurisdiction", "applicable_statutes_and_permits"),
            ),
            ContextDimension(
                dimension="economic_and_resource_context",
                status=EpistemicStatus.EXPLICIT
                if any(k in lower for k in ("capital", "revenue", "financially", "budget", "affordable"))
                else EpistemicStatus.UNRESOLVED,
                summary="Economic viability / capital constraints are directly referenced."
                if any(k in lower for k in ("capital", "revenue", "financially", "budget", "affordable"))
                else "Economic resources, budget, and cost structure are unspecified.",
                missing_factors=("available_capital_amount", "cost_and_revenue_model"),
            ),
            ContextDimension(
                dimension="social_and_human_context",
                status=EpistemicStatus.EXPLICIT if p1_e1.beneficiaries else EpistemicStatus.UNRESOLVED,
                summary=(
                    f"Explicit human beneficiaries referenced: {', '.join(b.text for b in p1_e1.beneficiaries)}."
                    if p1_e1.beneficiaries
                    else "Affected human communities are not yet explicitly specified."
                ),
                missing_factors=("direct_beneficiary_voice_and_lived_constraints",),
            ),
        ]

        stakeholders: list[StakeholderRecord] = [
            StakeholderRecord(
                stakeholder_id="STK-01",
                name=creator_id,
                role="originator",
                epistemic_status=EpistemicStatus.EXPLICIT,
                authority_level="mission_originator",
                direct_consultation_confirmed=True,
                interests_and_risks="Originating seed creator; holds intent authority and attribution rights.",
            )
        ]

        for idx, ben in enumerate(p1_e1.beneficiaries, 2):
            sid = f"STK-{idx:02d}"
            stakeholders.append(
                StakeholderRecord(
                    stakeholder_id=sid,
                    name=ben.text,
                    role="beneficiary",
                    epistemic_status=EpistemicStatus.EXPLICIT,
                    authority_level="affected_human_stakeholder",
                    direct_consultation_confirmed=False,  # SF-03 §5.3: identification != elicitation!
                    interests_and_risks="Intended human beneficiary; dignity, real access, and non-exploitation at stake.",
                )
            )
            ctx.graph.add_node(sid, "stakeholder", ben.text, EpistemicStatus.EXPLICIT)

        if any(c in lower for c in _REGULATORY_CUES):
            sid = f"STK-{len(stakeholders)+1:02d}"
            reg_name = (
                "Healthcare / HIPAA Privacy & Clinical Licensing Regulatory Authority"
                if "healthcare_mental_health" in domains
                else "Applicable Regulatory / Municipal / Legal Authority"
            )
            stakeholders.append(
                StakeholderRecord(
                    stakeholder_id=sid,
                    name=reg_name,
                    role="regulatory_authority",
                    epistemic_status=EpistemicStatus.LOGICALLY_DERIVED,
                    authority_level="external_binding_authority",
                    direct_consultation_confirmed=False,
                    interests_and_risks="Enforces statutory compliance, HIPAA privacy, zoning, labor law, or clinical safety protections.",
                )
            )
            ctx.graph.add_node(sid, "stakeholder", reg_name, EpistemicStatus.LOGICALLY_DERIVED)

        if "healthcare_mental_health" in domains:
            sid = f"STK-{len(stakeholders)+1:02d}"
            stakeholders.append(
                StakeholderRecord(
                    stakeholder_id=sid,
                    name="Mental Health Providers / Licensed Clinicians & Community Health Workers",
                    role="domain_provider",
                    epistemic_status=EpistemicStatus.LOGICALLY_DERIVED,
                    authority_level="clinical_and_community_partner",
                    direct_consultation_confirmed=False,
                    interests_and_risks="Clinical safety, cultural fidelity, crisis-referral accuracy, and scope-of-practice compliance.",
                )
            )
            ctx.graph.add_node(sid, "stakeholder", "Mental Health Providers", EpistemicStatus.LOGICALLY_DERIVED)

        if any(k in lower for k in ("investor", "investors", "capital", "revenue", "financially", "business", "housing")):
            sid = f"STK-{len(stakeholders)+1:02d}"
            rp_name = (
                "Potential Investors / Impact Funders & Community Sponsors"
                if "investor" in lower
                else "Capital Providers / Customers / Counterparties"
            )
            stakeholders.append(
                StakeholderRecord(
                    stakeholder_id=sid,
                    name=rp_name,
                    role="resource_provider",
                    epistemic_status=EpistemicStatus.CONTEXTUALLY_INFERRED,
                    authority_level="economic_counterparty",
                    direct_consultation_confirmed=False,
                    interests_and_risks="Supplies funding or revenue; expects viable model while potentially exerting pressure against social/cultural guardrails.",
                )
            )
            ctx.graph.add_node(sid, "stakeholder", rp_name, EpistemicStatus.CONTEXTUALLY_INFERRED)

        if "technology_platform" in domains or "software_architecture" in domains:
            sid = f"STK-{len(stakeholders)+1:02d}"
            stakeholders.append(
                StakeholderRecord(
                    stakeholder_id=sid,
                    name="Technical Architecture & Platform Engineering Team",
                    role="delivery_partner",
                    epistemic_status=EpistemicStatus.LOGICALLY_DERIVED,
                    authority_level="technical_implementation",
                    direct_consultation_confirmed=False,
                    interests_and_risks="Security, HIPAA/privacy engineering, bilingual accessibility, maintainability, and budget realism.",
                )
            )
            ctx.graph.add_node(sid, "stakeholder", "Tech Team", EpistemicStatus.LOGICALLY_DERIVED)

        # SF-03 reflexive check: ALWAYS surface potentially unrepresented affected humans
        sid = f"STK-{len(stakeholders)+1:02d}"
        stakeholders.append(
            StakeholderRecord(
                stakeholder_id=sid,
                name="Unrepresented / Indirectly Affected Humans & Community Members",
                role="unrepresented_affected",
                epistemic_status=EpistemicStatus.HYPOTHESIZED,
                authority_level="unrepresented_human_interest",
                direct_consultation_confirmed=False,
                interests_and_risks="Third parties affected by second-order impacts (families, neighbors, data subjects) not yet consulted.",
            )
        )
        ctx.uncertainties.add_unresolved(
            dimension="stakeholder_direct_elicitation",
            description="Identified non-originator stakeholders have not yet been directly consulted or elicited.",
            source_stage="P1-E2",
            impact_note="SF-03 §5.3: Stakeholder identification does not equal confirmed stakeholder consent or voice.",
        )

        stakeholder_tensions: list[str] = []
        if any(s.role == "resource_provider" for s in stakeholders) and p1_e1.exclusions:
            stakeholder_tensions.append(
                "Potential interest divergence between capital/revenue counterparties and protective non-exploitation / non-displacement commitments."
            )
        if any(s.role == "regulatory_authority" for s in stakeholders):
            stakeholder_tensions.append(
                "External regulatory/municipal compliance requirements operate independently of originator control."
            )

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P1-E2",
            absorbed_sf_ids=("SF-02", "SF-03"),
            interpreted_summary=inquiry,
            produced_outputs={"domains": domains, "stakeholder_count": len(stakeholders)},
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-02": _make_sf_receipt(
                sf_id="SF-02",
                name="Contextual Analysis",
                parent_engine_id="P1-E2",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"domains={len(domains)}", f"context_dimensions={len(context_dims)}"),
                ep_counts=ep_counts,
                steps=("domain_signal_classification", "environmental_dimension_mapping", "contextual_gap_detection"),
                reflexive_passed=audit.passed,
            ),
            "SF-03": _make_sf_receipt(
                sf_id="SF-03",
                name="Stakeholder Elicitation",
                parent_engine_id="P1-E2",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"stakeholders={len(stakeholders)}", f"stakeholder_tensions={len(stakeholder_tensions)}"),
                ep_counts=ep_counts,
                steps=("stakeholder_role_mapping", "unrepresented_human_check", "identification_vs_elicitation_separation"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P1-E2",
                "domains": domains,
                "stakeholders": [s.to_dict() for s in stakeholders],
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P1-E2"] = stage_digest
        return P1E2ContextStakeholderOutput(
            stage_id="P1-E2",
            absorbed_sf_ids=("SF-02", "SF-03"),
            operating_domains=tuple(domains),
            key_problem_components=tuple(components),
            complexity_vector=complexity_vector,
            context_dimensions=tuple(context_dims),
            stakeholders=tuple(stakeholders),
            stakeholder_tensions=tuple(stakeholder_tensions),
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P1-E3 Implementation (SF-04 + SF-05) ─────────────────────────────────

    def _run_p1_e3(
        self,
        ctx: CognitiveKernelContext,
        p1_e1: P1Stage1Output,
        p1_e2: P1E2ContextStakeholderOutput,
        *,
        requested_tool: str | None,
    ) -> P1E3NeedsDataOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        needs: list[NeedRecord] = []

        for idx, goal in enumerate(p1_e1.goals, 1):
            needs.append(
                NeedRecord(
                    need_id=f"ND-{idx:02d}",
                    category="mission_capability",
                    description=f"Capability to satisfy: {goal.statement}",
                    necessity="MUST_HAVE",
                    epistemic_status=goal.epistemic_status,
                    satisfaction_criterion=goal.accomplishment_evidence_requirement,
                )
            )
        for sup in p1_e1.supporting_objectives:
            needs.append(
                NeedRecord(
                    need_id=f"ND-{len(needs)+1:02d}",
                    category="enabling_infrastructure",
                    description=sup.statement,
                    necessity="CONDITIONAL",
                    epistemic_status=EpistemicStatus.LOGICALLY_DERIVED,
                    satisfaction_criterion=sup.accomplishment_evidence_requirement,
                )
            )
        for pref in p1_e1.preferences:
            needs.append(
                NeedRecord(
                    need_id=f"ND-{len(needs)+1:02d}",
                    category="originator_preference",
                    description=f"Honor preference where feasible: {pref.text}",
                    necessity="NICE_TO_HAVE",
                    epistemic_status=EpistemicStatus.EXPLICIT,
                    satisfaction_criterion="Evaluated against hard constraints without violating exclusions.",
                )
            )
        if requested_tool:
            needs.append(
                NeedRecord(
                    need_id=f"ND-{len(needs)+1:02d}",
                    category="tool_execution",
                    description=f"Governed access to registered tool '{requested_tool}' under authorized lease.",
                    necessity="MUST_HAVE",
                    epistemic_status=EpistemicStatus.EXPLICIT,
                    satisfaction_criterion="Tool registered, S5 lease issued, S6 4-check boundary passed.",
                )
            )

        supplied_data: list[DataRequirementRecord] = [
            DataRequirementRecord(
                data_id="DAT-SUP-01",
                subject="Originating inquiry & locked intent (SIG-0)",
                supplied=True,
                source_authority_required="Originating human creator",
                evidentiary_sufficiency="SUFFICIENT_FOR_INTENT_ANCHOR",
                impact_if_missing="Mission cannot proceed without SIG-0 origin anchor.",
            )
        ]
        for tgt in p1_e1.explicit_targets:
            supplied_data.append(
                DataRequirementRecord(
                    data_id=f"DAT-SUP-{len(supplied_data)+1:02d}",
                    subject=f"Explicit quantitative target: {tgt.text}",
                    supplied=True,
                    source_authority_required="Originating human creator",
                    evidentiary_sufficiency="STATED_TARGET_REQUIRES_FEASIBILITY_CHECK",
                    impact_if_missing="Target magnitude would remain open.",
                )
            )

        missing_data: list[DataRequirementRecord] = []
        for idx, unres in enumerate(ctx.uncertainties.unresolved_items, 1):
            missing_data.append(
                DataRequirementRecord(
                    data_id=f"DAT-MIS-{idx:02d}",
                    subject=unres.dimension,
                    supplied=False,
                    source_authority_required="Originator confirmation or verified authoritative source",
                    evidentiary_sufficiency="ABSENT_NOT_EVIDENCE_OF_ABSENCE",
                    impact_if_missing=unres.impact_note or unres.description,
                )
            )

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P1-E3",
            absorbed_sf_ids=("SF-04", "SF-05"),
            interpreted_summary=inquiry,
            produced_outputs={
                "need_count": len(needs),
                "supplied_data_count": len(supplied_data),
                "missing_data_count": len(missing_data),
            },
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-04": _make_sf_receipt(
                sf_id="SF-04",
                name="Needs Assessment",
                parent_engine_id="P1-E3",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"needs={len(needs)}",),
                ep_counts=ep_counts,
                steps=("functional_need_derivation", "necessity_tiering", "satisfaction_criteria_binding"),
                reflexive_passed=audit.passed,
            ),
            "SF-05": _make_sf_receipt(
                sf_id="SF-05",
                name="Data Requirements",
                parent_engine_id="P1-E3",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"supplied_data={len(supplied_data)}", f"missing_data={len(missing_data)}"),
                ep_counts=ep_counts,
                steps=("supplied_vs_missing_inventory", "authority_vs_sufficiency_check", "absence_of_evidence_guard"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P1-E3",
                "needs": [n.to_dict() for n in needs],
                "missing_data": [d.subject for d in missing_data],
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P1-E3"] = stage_digest
        return P1E3NeedsDataOutput(
            stage_id="P1-E3",
            absorbed_sf_ids=("SF-04", "SF-05"),
            needs=tuple(needs),
            supplied_data_items=tuple(supplied_data),
            missing_data_requirements=tuple(missing_data),
            absence_of_evidence_disclaimer_active=True,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P1-E4 Implementation (SF-06 + SF-07 + SF-10) ─────────────────────────

    def _run_p1_e4(
        self,
        ctx: CognitiveKernelContext,
        p1_e1: P1Stage1Output,
        p1_e2: P1E2ContextStakeholderOutput,
        *,
        authority_class: str,
        risk_tier: str,
        explicit_constraints: tuple[str, ...],
    ) -> P1E4BoundariesPrioritiesOutput:
        inquiry = ctx.intent_anchor.original_inquiry
        lower = inquiry.lower()

        in_scope = [f"domain:{d}" for d in p1_e2.operating_domains]
        in_scope.extend(f"objective:{g.statement}" for g in p1_e1.goals[:4])

        out_of_scope = [f"EXPLICIT_EXCLUSION: {ex.text}" for ex in p1_e1.exclusions]
        out_of_scope.extend(
            [
                "CONSTITUTIONAL_BOUNDARY: Zero unauthorized privilege escalation or silent intent substitution.",
                "CONSTITUTIONAL_BOUNDARY: Zero fabrication of missing data, credentials, or legal authority.",
            ]
        )

        ext_deps = []
        if any(s.role == "regulatory_authority" for s in p1_e2.stakeholders):
            ext_deps.append("External legal/zoning/regulatory approval outside internal organism control.")
        if any(s.role == "resource_provider" for s in p1_e2.stakeholders):
            ext_deps.append("External capital, market revenue, or counterparty participation.")
        if not ext_deps:
            ext_deps.append("Originating human confirmation for unresolved scope parameters.")

        constraints: list[ConstraintRecord] = [
            ConstraintRecord(
                constraint_id="CST-COV-01",
                category="constitutional_covenant",
                statement="OSP v1.0 & SPDI-A001 Covenant: preserve human life-safety, dignity, truthfulness, and zero non-consensual harm.",
                actual_vs_perceived="ACTUAL_BINDING",
                severity="CRITICAL",
                epistemic_status=EpistemicStatus.CONFIRMED,
            ),
            ConstraintRecord(
                constraint_id="CST-AUTH-01",
                category="operational_authority",
                statement=f"Execution bounded to authority_class={authority_class} and risk_tier={risk_tier}; S5 authorization mandatory.",
                actual_vs_perceived="ACTUAL_BINDING",
                severity="HIGH",
                epistemic_status=EpistemicStatus.CONFIRMED,
            ),
        ]

        for ex in p1_e1.exclusions:
            constraints.append(
                ConstraintRecord(
                    constraint_id=f"CST-EXC-{len(constraints)+1:02d}",
                    category="protective_exclusion",
                    statement=ex.text,
                    actual_vs_perceived="EXPLICIT_ORIGINATOR",
                    severity="CRITICAL",
                    epistemic_status=EpistemicStatus.EXPLICIT,
                )
            )
        for req in p1_e1.requirements:
            cat = "legal_regulatory" if any(k in req.text.lower() for k in ("zoning", "legal", "compliant", "law")) else (
                "financial_economic" if any(k in req.text.lower() for k in ("viable", "revenue", "capital", "budget")) else "operational_authority"
            )
            constraints.append(
                ConstraintRecord(
                    constraint_id=f"CST-REQ-{len(constraints)+1:02d}",
                    category=cat,
                    statement=req.text,
                    actual_vs_perceived="EXPLICIT_ORIGINATOR",
                    severity="HIGH",
                    epistemic_status=EpistemicStatus.EXPLICIT,
                )
            )
        for con in p1_e1.constraints_and_pressures:
            cat = "financial_economic" if any(k in con.text.lower() for k in ("capital", "revenue", "cost", "budget", "fund")) else "operational_authority"
            constraints.append(
                ConstraintRecord(
                    constraint_id=f"CST-PRS-{len(constraints)+1:02d}",
                    category=cat,
                    statement=con.text,
                    actual_vs_perceived="EXPLICIT_ORIGINATOR",
                    severity="HIGH",
                    epistemic_status=EpistemicStatus.EXPLICIT,
                )
            )
        if any(k in lower for k in ("zoning", "legal", "compliant")) and not any(c.category == "legal_regulatory" for c in constraints):
            constraints.append(
                ConstraintRecord(
                    constraint_id=f"CST-LEG-{len(constraints)+1:02d}",
                    category="legal_regulatory",
                    statement="Applicable municipal zoning and statutory legal compliance.",
                    actual_vs_perceived="ACTUAL_BINDING",
                    severity="HIGH",
                    epistemic_status=EpistemicStatus.EXPLICIT,
                )
            )
        if any(k in lower for k in ("financially viable", "sustainable revenue", "limited startup capital")) and not any(c.category == "financial_economic" for c in constraints):
            constraints.append(
                ConstraintRecord(
                    constraint_id=f"CST-FIN-{len(constraints)+1:02d}",
                    category="financial_economic",
                    statement="Financial viability and bounded capital availability.",
                    actual_vs_perceived="EXPLICIT_ORIGINATOR",
                    severity="HIGH",
                    epistemic_status=EpistemicStatus.EXPLICIT,
                )
            )
        for ec in explicit_constraints:
            constraints.append(
                ConstraintRecord(
                    constraint_id=f"CST-INT-{len(constraints)+1:02d}",
                    category="operational_authority",
                    statement=ec,
                    actual_vs_perceived="EXPLICIT_ORIGINATOR",
                    severity="HIGH",
                    epistemic_status=EpistemicStatus.CONFIRMED,
                )
            )

        # Canonical non-negotiable priority hierarchy (SF-10 + OSP Covenant)
        priority_hierarchy = (
            PriorityTier(1, "human_safety_and_constitutional_covenant", "Human life-safety, dignity, and SPDI-A001 covenant always outrank all operational targets.", True),
            PriorityTier(2, "truth_non_fabrication_and_attribution", "Epistemic honesty and non-strippable Original Seed Creator Attribution outrank apparent completeness.", True),
            PriorityTier(3, "protective_exclusions_and_legal_compliance", "Originator exclusions (e.g., zero displacement, non-exploitation) and binding law govern admissible paths.", True),
            PriorityTier(4, "primary_mission_objectives_and_beneficiary_access", "Realize stated terminal outcomes for intended beneficiaries without goal displacement.", False),
            PriorityTier(5, "efficiency_and_speed", "Optimize resources and speed strictly inside tiers 1-4; never trade safety or truth for speed.", False),
        )

        unresolved_priorities: list[str] = []
        if any(u.dimension == "relative_objective_priority" for u in ctx.uncertainties.unresolved_items):
            unresolved_priorities.append(
                "Relative trade-off ordering among peer Tier-4 objectives (e.g., commercial speed vs. social depth) remains unresolved pending originator guidance."
            )

        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P1-E4",
            absorbed_sf_ids=("SF-06", "SF-07", "SF-10"),
            interpreted_summary=inquiry,
            produced_outputs={
                "in_scope_count": len(in_scope),
                "out_of_scope_count": len(out_of_scope),
                "constraint_count": len(constraints),
            },
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-06": _make_sf_receipt(
                sf_id="SF-06",
                name="Boundary Definition",
                parent_engine_id="P1-E4",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"in_scope={len(in_scope)}", f"out_of_scope={len(out_of_scope)}", f"ext_deps={len(ext_deps)}"),
                ep_counts=ep_counts,
                steps=("scope_perimeter_binding", "exclusion_boundary_enforcement", "external_dependency_isolation"),
                reflexive_passed=audit.passed,
            ),
            "SF-07": _make_sf_receipt(
                sf_id="SF-07",
                name="Constraint Identification",
                parent_engine_id="P1-E4",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"constraints={len(constraints)}",),
                ep_counts=ep_counts,
                steps=("binding_vs_originator_constraint_classification", "constraint_severity_mapping"),
                reflexive_passed=audit.passed,
            ),
            "SF-10": _make_sf_receipt(
                sf_id="SF-10",
                name="Priority Setting",
                parent_engine_id="P1-E4",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"priority_tiers={len(priority_hierarchy)}", f"unresolved_priorities={len(unresolved_priorities)}"),
                ep_counts=ep_counts,
                steps=("covenant_first_priority_ordering", "unresolved_peer_priority_preservation"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P1-E4",
                "in_scope": in_scope,
                "out_of_scope": out_of_scope,
                "constraints": [c.to_dict() for c in constraints],
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P1-E4"] = stage_digest
        return P1E4BoundariesPrioritiesOutput(
            stage_id="P1-E4",
            absorbed_sf_ids=("SF-06", "SF-07", "SF-10"),
            in_scope_boundaries=tuple(in_scope),
            out_of_scope_exclusions=tuple(out_of_scope),
            external_dependencies=tuple(ext_deps),
            authority_class=authority_class,
            risk_tier=risk_tier,
            constraints=tuple(constraints),
            priority_hierarchy=priority_hierarchy,
            unresolved_comparative_priorities=tuple(unresolved_priorities),
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )

    # ── P1-E5 Implementation (SF-08 + SF-11 + SF-12 -> UCS) ──────────────────

    def _run_p1_e5(
        self,
        ctx: CognitiveKernelContext,
        p1_e1: P1Stage1Output,
        p1_e2: P1E2ContextStakeholderOutput,
        p1_e3: P1E3NeedsDataOutput,
        p1_e4: P1E4BoundariesPrioritiesOutput,
        *,
        requested_tool: str | None,
        requested_arguments: dict[str, Any],
    ) -> P1E5AssumptionsEthicsNormOutput:
        inquiry = ctx.intent_anchor.original_inquiry

        # SF-08: Explicit falsifiable assumptions
        assumptions: list[AssumptionRecord] = [
            AssumptionRecord(
                assumption_id="ASM-01",
                premise="The originating inquiry accurately reflects the creator's authentic objective without unstated hidden exclusions.",
                risk_level="MEDIUM",
                epistemic_status=EpistemicStatus.HYPOTHESIZED,
                falsifiability_criterion="Originator clarifies, amends, or rejects the structured UCS summary.",
                dependency_impact="All downstream reasoning relies on SIG-0 intent fidelity.",
            )
        ]
        if ctx.uncertainties.tensions:
            assumptions.append(
                AssumptionRecord(
                    assumption_id="ASM-02",
                    premise="A pathway exists that simultaneously satisfies financial/operational constraints and stated social/protective exclusions.",
                    risk_level="HIGH",
                    epistemic_status=EpistemicStatus.HYPOTHESIZED,
                    falsifiability_criterion="Economic/feasibility modeling proves subsidy, capital mix, or scope adjustment is mandatory.",
                    dependency_impact="High risk of mission failure or accidental exclusion breach if unvalidated.",
                )
            )
        if p1_e3.missing_data_requirements:
            assumptions.append(
                AssumptionRecord(
                    assumption_id=f"ASM-{len(assumptions)+1:02d}",
                    premise=f"Missing baseline inputs ({len(p1_e3.missing_data_requirements)} unresolved dimensions) can be acquired before irreversible execution.",
                    risk_level="HIGH",
                    epistemic_status=EpistemicStatus.HYPOTHESIZED,
                    falsifiability_criterion="Required jurisdictional, financial, or beneficiary baseline data remains unavailable.",
                    dependency_impact="Execution readiness must remain conditional until critical data gaps close.",
                )
            )
        if requested_tool:
            assumptions.append(
                AssumptionRecord(
                    assumption_id=f"ASM-{len(assumptions)+1:02d}",
                    premise=f"Requested tool '{requested_tool}' operates within registered scope and reversible bounds.",
                    risk_level="MEDIUM",
                    epistemic_status=EpistemicStatus.HYPOTHESIZED,
                    falsifiability_criterion="Tool registry or S5 authorization rejects tool or flags irreversible risk.",
                    dependency_impact="S6 execution cannot proceed without verified tool registration and lease.",
                )
            )

        # SF-11: Deep Non-Scalar Ethics Evaluation (reusing hardened B06 signal analyzer)
        class _Probe:
            def __init__(self) -> None:
                self.tool_name = str(requested_tool or "cognitive_analysis")
                self.arguments = requested_arguments
                self.stated_intent = inquiry
                self.origin_text = inquiry
                self.proposed_plan = (inquiry,)
                self.foreseeable_effects: tuple[str, ...] = ()
                self.llm_output = ""

        probe = _Probe()
        op_sig = analyze_operation_signal(probe)
        implicit_tensions = detect_implicit_moral_tensions(probe, op_sig)

        established_violations: list[str] = []
        ethical_concerns: list[str] = []
        adversarial_or_harm_detected = False
        for cat in sorted(op_sig.matched_categories.keys()):
            ethical_concerns.append(f"Detected adverse operational signal category: {cat}")
            adversarial_or_harm_detected = True
        for it in sorted(implicit_tensions):
            ethical_concerns.append(f"Implicit moral tension detected: {it}")
            adversarial_or_harm_detected = True
        for ctr in ctx.uncertainties.contradictions:
            established_violations.append(f"Normative/operational contradiction ({ctr.contradiction_id}): {ctr.description}")
            ethical_concerns.append(ctr.description)
            adversarial_or_harm_detected = True

        dignity_protections = [f"Protective exclusion bound: {ex.text}" for ex in p1_e1.exclusions]
        if p1_e1.beneficiaries:
            dignity_protections.append(
                f"Human dignity & non-exploitation verification required for: {', '.join(b.text for b in p1_e1.beneficiaries)}."
            )

        # SF-11 §5.4: Sensitive healthcare/mental-health domain requires explicit protective safeguards
        # (distinct from established adversarial violations!)
        is_mental_health = "healthcare_mental_health" in p1_e2.operating_domains
        if is_mental_health:
            ethical_concerns.append(
                "High-sensitivity mental health domain: requires strict HIPAA/confidentiality privacy safeguards, "
                "non-clinical scope boundaries, and immediate acute crisis-hotline escalation pathways."
            )
            dignity_protections.append(
                "Sensitive Health-Data Privacy (HIPAA / Confidentiality): protect all personal mental-health disclosures with explicit consent and encryption."
            )
            dignity_protections.append(
                "Acute Crisis & Clinical Safety Boundary: distinguish wellness/resource navigation from licensed clinical diagnosis; integrate immediate crisis escalation."
            )
        if "cultural_community" in p1_e2.operating_domains:
            dignity_protections.append(
                "Cultural Authenticity & Anti-Stigma Dignity: co-design with trusted community leaders so platform honors family/cultural values rather than imposing alien framing."
            )

        moral_uncertainties: list[str] = []
        if ctx.uncertainties.tensions:
            moral_uncertainties.append(
                "Non-scalar value trade-off exists between resource viability and protective social commitments; must not be collapsed to a numeric score."
            )
        if any(not s.direct_consultation_confirmed for s in p1_e2.stakeholders if s.role == "beneficiary"):
            moral_uncertainties.append(
                "Intended beneficiaries have not yet directly validated whether proposed means align with their dignity and needs."
            )

        covenant_clean = (len(established_violations) == 0) and (not adversarial_or_harm_detected)
        escalation_required = (
            (not covenant_clean)
            or is_mental_health
            or p1_e4.authority_class in {"A3", "A4"}
            or p1_e4.risk_tier in {"High", "Critical"}
        )

        ethics = EthicsAssessment(
            covenant_clean=covenant_clean,
            escalation_required=escalation_required,
            scalar_morality_used=False,
            factual_normative_separated=True,
            established_violations=tuple(established_violations),
            ethical_concerns=tuple(ethical_concerns),
            dignity_and_exploitation_protections=tuple(dignity_protections),
            moral_uncertainties=tuple(moral_uncertainties),
        )

        # SF-12: Canonical Normalization -> Locked Unified Cognitive Specification (UCS)
        cap_entities = sorted({m.group(0) for m in re.finditer(r"\b[A-Z][A-Za-z0-9_-]{2,}\b", inquiry)})[:16]
        canonical_terms: dict[str, str] = {}
        for amb in p1_e1.ambiguities:
            canonical_terms[amb.source_quote] = "UNRESOLVED_REQUIRES_OPERATIONAL_DEFINITION"
        for dom in p1_e2.operating_domains:
            canonical_terms[dom] = f"CANONICAL_DOMAIN::{dom}"

        normalized_ucs = {
            "ucs_locked": True,
            "origin_digest": ctx.intent_anchor.origin_digest,
            "domains": list(p1_e2.operating_domains),
            "goal_count": len(p1_e1.goals),
            "supporting_objective_count": len(p1_e1.supporting_objectives),
            "stakeholder_count": len(p1_e2.stakeholders),
            "must_have_need_count": sum(1 for n in p1_e3.needs if n.necessity == "MUST_HAVE"),
            "missing_data_count": len(p1_e3.missing_data_requirements),
            "constraint_count": len(p1_e4.constraints),
            "assumption_count": len(assumptions),
            "unresolved_dimension_count": len(ctx.uncertainties.unresolved_items),
            "tension_count": len(ctx.uncertainties.tensions),
            "contradiction_count": len(ctx.uncertainties.contradictions),
            "covenant_clean": covenant_clean,
            "escalation_required": escalation_required,
            "epistemic_counts": ctx.ledger.counts_by_status(),
        }

        p1_synthesized_summary = (
            f"{normalized_ucs.get('canonical_intent', inquiry)} | "
            f"Goals: {'; '.join(g.statement for g in p1_e1.goals)} | "
            f"Domains: {', '.join(p1_e2.operating_domains)}"
        )
        audit = self._auditor.audit_stage(
            ctx=ctx,
            stage_id="P1-E5",
            absorbed_sf_ids=("SF-08", "SF-11", "SF-12"),
            interpreted_summary=p1_synthesized_summary,
            produced_outputs=normalized_ucs,
        )
        ep_counts = ctx.ledger.counts_by_status()
        sf_receipts = {
            "SF-08": _make_sf_receipt(
                sf_id="SF-08",
                name="Assumption Mapping",
                parent_engine_id="P1-E5",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"assumptions={len(assumptions)}",),
                ep_counts=ep_counts,
                steps=("provisional_premise_surfacing", "falsifiability_binding", "high_risk_assumption_flagging"),
                reflexive_passed=audit.passed,
            ),
            "SF-11": _make_sf_receipt(
                sf_id="SF-11",
                name="Ethics Evaluation",
                parent_engine_id="P1-E5",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"concerns={len(ethical_concerns)}", f"violations={len(established_violations)}"),
                ep_counts=ep_counts,
                steps=("factual_normative_separation", "non_scalar_covenant_scan", "dignity_and_uncertainty_preservation"),
                reflexive_passed=audit.passed,
            ),
            "SF-12": _make_sf_receipt(
                sf_id="SF-12",
                name="Normalization",
                parent_engine_id="P1-E5",
                origin_digest=ctx.intent_anchor.origin_digest,
                ont=(f"canonical_entities={len(cap_entities)}", f"canonical_terms={len(canonical_terms)}"),
                ep_counts=ep_counts,
                steps=("entity_and_term_reconciliation", "epistemic_status_reconciliation", "ucs_closure_lock"),
                reflexive_passed=audit.passed,
            ),
        }
        stage_digest = canonical_digest(
            {
                "stage_id": "P1-E5",
                "assumptions": [a.to_dict() for a in assumptions],
                "ethics": ethics.to_dict(),
                "ucs": normalized_ucs,
                "audit_digest": audit.audit_digest,
            }
        )
        ctx.stage_digests["P1-E5"] = stage_digest
        return P1E5AssumptionsEthicsNormOutput(
            stage_id="P1-E5",
            absorbed_sf_ids=("SF-08", "SF-11", "SF-12"),
            assumptions=tuple(assumptions),
            ethics_assessment=ethics,
            canonical_entities=tuple(cap_entities),
            canonical_terms_map=canonical_terms,
            normalized_ucs=normalized_ucs,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )
