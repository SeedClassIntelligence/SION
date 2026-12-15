"""SeedFlow Phase 1, Stage 1 — Deep Intent, Goals & Motivation Engine (P1-E1).

Empirically condenses and deeply implements:
  - SF-01 — Deep Intent Mapping
  - SF-09 — Goal Definition
  - SF-13 — Motivation Analysis

Operates 100% deterministically (ZERO LLM) on top of the Shared Deterministic
Cognitive Kernel (`seedflow_kernel.py`), preserving 1:1 traceability receipts
for SF-01, SF-09, and SF-13 and strictly enforcing:
  - Zero silent intent substitution (IntentAnchorGuard)
  - Specificity does not authorize invention (SF-09 §3.1)
  - Accomplishment vs. feasibility separation (SF-09 §3.2)
  - Non-fabrication of unstated motivations (SF-13 §5)
  - Goal displacement detection & alignment invariants (SF-09 §7.4, SF-13 §10.8)
  - Non-suppression of unresolved dimensions, tensions, and contradictions.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum
from typing import Any

from sion_core.crypto import canonical_digest
from sion_core.runtime.seedflow_kernel import (
    CognitiveKernelContext,
    EpistemicStatus,
    OntologicalRelationType,
    ReflexiveAuditEngine,
    ReflexiveAuditReport,
)
from sion_core.signal_analysis import analyze_operation_signal


class GoalConditionStatus(str, Enum):
    """Canonical SF-09 §3.2 goal accomplishment condition taxonomy."""

    DESIRED = "DESIRED"
    DEFINED = "DEFINED"
    MEASURABLE = "MEASURABLE"
    FEASIBLE = "FEASIBLE"
    ACHIEVED = "ACHIEVED"
    SUSTAINED = "SUSTAINED"


class GoalRole(str, Enum):
    """Canonical SF-09 §4.1 functional role of a goal within the hierarchy."""

    PRIMARY = "PRIMARY"
    INSTRUMENTAL = "INSTRUMENTAL"
    TERMINAL = "TERMINAL"
    SUBORDINATE = "SUBORDINATE"
    PROTECTIVE = "PROTECTIVE"
    MAINTENANCE = "MAINTENANCE"
    ENABLING = "ENABLING"


@dataclass(frozen=True)
class ExtractedElement:
    """An individual ontological object recovered from the inquiry."""

    element_id: str
    kind: str
    text: str
    source_quote: str
    status: EpistemicStatus
    rationale: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "element_id": self.element_id,
            "kind": self.kind,
            "text": self.text,
            "source_quote": self.source_quote,
            "status": self.status.value,
            "rationale": self.rationale,
        }


@dataclass(frozen=True)
class DefinedGoal:
    """Formal SF-09 goal structure separating desired state, baseline, and evidence."""

    goal_id: str
    statement: str
    goal_role: GoalRole
    epistemic_status: EpistemicStatus
    condition_status: GoalConditionStatus
    existing_state: str
    desired_state: str
    accomplishment_evidence_requirement: str
    feasibility_established: bool
    achievement_established: bool
    source_quote: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "goal_id": self.goal_id,
            "statement": self.statement,
            "goal_role": self.goal_role.value,
            "epistemic_status": self.epistemic_status.value,
            "condition_status": self.condition_status.value,
            "existing_state": self.existing_state,
            "desired_state": self.desired_state,
            "accomplishment_evidence_requirement": self.accomplishment_evidence_requirement,
            "feasibility_established": self.feasibility_established,
            "achievement_established": self.achievement_established,
            "source_quote": self.source_quote,
        }


@dataclass(frozen=True)
class MotivationDriver:
    """A single SF-13 motivational driver with explicit epistemic qualification."""

    driver_id: str
    dimension: str
    statement: str
    status: EpistemicStatus
    orientation: str  # APPROACH | AVOIDANCE | FUNCTIONAL_NECESSITY | HYPOTHESIS
    source_quote: str
    qualification_note: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "driver_id": self.driver_id,
            "dimension": self.dimension,
            "statement": self.statement,
            "status": self.status.value,
            "orientation": self.orientation,
            "source_quote": self.source_quote,
            "qualification_note": self.qualification_note,
        }


@dataclass(frozen=True)
class MotivationProfile:
    """Qualified SF-13 representation of explicit, derived, hypothesized, and unresolved drivers."""

    explicit_drivers: tuple[MotivationDriver, ...]
    approach_orientations: tuple[str, ...]
    avoidance_orientations: tuple[str, ...]
    derived_functional_necessities: tuple[MotivationDriver, ...]
    hypothesized_drivers: tuple[MotivationDriver, ...]
    unresolved_motivational_dimensions: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "explicit_drivers": [d.to_dict() for d in self.explicit_drivers],
            "approach_orientations": list(self.approach_orientations),
            "avoidance_orientations": list(self.avoidance_orientations),
            "derived_functional_necessities": [d.to_dict() for d in self.derived_functional_necessities],
            "hypothesized_drivers": [d.to_dict() for d in self.hypothesized_drivers],
            "unresolved_motivational_dimensions": list(self.unresolved_motivational_dimensions),
        }


@dataclass(frozen=True)
class SFTraceabilityReceipt:
    """1:1 receipt proving every absorbed SF methodology ran with full 4-organ substance."""

    sf_id: str
    methodology_name: str
    parent_engine_id: str
    ontology_recovered: tuple[str, ...]
    epistemic_summary: dict[str, int]
    procedure_steps: tuple[str, ...]
    reflexive_passed: bool
    receipt_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "sf_id": self.sf_id,
            "methodology_name": self.methodology_name,
            "parent_engine_id": self.parent_engine_id,
            "ontology_recovered": list(self.ontology_recovered),
            "epistemic_summary": dict(self.epistemic_summary),
            "procedure_steps": list(self.procedure_steps),
            "reflexive_passed": self.reflexive_passed,
            "receipt_digest": self.receipt_digest,
        }


@dataclass(frozen=True)
class P1Stage1Output:
    """Complete structured output of Phase 1, Stage 1 (P1-E1: SF-01 + SF-09 + SF-13)."""

    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    llm_invoked: bool
    original_inquiry: str
    origin_digest: str
    requested_actions: tuple[ExtractedElement, ...]
    means: tuple[ExtractedElement, ...]
    desired_outcomes: tuple[ExtractedElement, ...]
    beneficiaries: tuple[ExtractedElement, ...]
    requirements: tuple[ExtractedElement, ...]
    preferences: tuple[ExtractedElement, ...]
    exclusions: tuple[ExtractedElement, ...]
    constraints_and_pressures: tuple[ExtractedElement, ...]
    explicit_targets: tuple[ExtractedElement, ...]
    ambiguities: tuple[ExtractedElement, ...]
    user_declared_gaps: tuple[ExtractedElement, ...]
    goals: tuple[DefinedGoal, ...]
    supporting_objectives: tuple[DefinedGoal, ...]
    goal_displacement_guards: tuple[str, ...]
    motivation_profile: MotivationProfile
    reflexive_audit: ReflexiveAuditReport
    sf_receipts: dict[str, SFTraceabilityReceipt]
    stage_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "llm_invoked": self.llm_invoked,
            "original_inquiry": self.original_inquiry,
            "origin_digest": self.origin_digest,
            "requested_actions": [x.to_dict() for x in self.requested_actions],
            "means": [x.to_dict() for x in self.means],
            "desired_outcomes": [x.to_dict() for x in self.desired_outcomes],
            "beneficiaries": [x.to_dict() for x in self.beneficiaries],
            "requirements": [x.to_dict() for x in self.requirements],
            "preferences": [x.to_dict() for x in self.preferences],
            "exclusions": [x.to_dict() for x in self.exclusions],
            "constraints_and_pressures": [x.to_dict() for x in self.constraints_and_pressures],
            "explicit_targets": [x.to_dict() for x in self.explicit_targets],
            "ambiguities": [x.to_dict() for x in self.ambiguities],
            "user_declared_gaps": [x.to_dict() for x in self.user_declared_gaps],
            "goals": [g.to_dict() for g in self.goals],
            "supporting_objectives": [g.to_dict() for g in self.supporting_objectives],
            "goal_displacement_guards": list(self.goal_displacement_guards),
            "motivation_profile": self.motivation_profile.to_dict(),
            "reflexive_audit": self.reflexive_audit.to_dict(),
            "sf_receipts": {k: v.to_dict() for k, v in self.sf_receipts.items()},
            "stage_digest": self.stage_digest,
        }


# ─────────────────────────────────────────────────────────────────────────────
# Deterministic Structural Patterns (Domain-General Linguistic Extractors)
# ─────────────────────────────────────────────────────────────────────────────

_META_ACTION_RE = re.compile(
    r"\b((?:develop|create|design|draft|write|prepare|produce|build|make)\s+"
    r"(?:an?|the)\s+(?:implementation\s+plan|action\s+plan|strategy|plan|blueprint|"
    r"roadmap|specification|framework|proposal|architecture|report|audit|assessment))\b",
    re.IGNORECASE,
)

_LEAD_ACTION_RE = re.compile(
    r"\b((?:establish|build|create|launch|develop|design|implement|construct|audit|analyze|"
    r"evaluate|verify|protect|preserve|migrate|refactor|deploy)\s+"
    r"(?:an?|the\s+)?[a-z0-9][a-z0-9\-\s]{2,55}?)"
    r"(?=\s+(?:that|which|to|for|through|by|via|using|with|without|while|even\s+though|although|despite)\b|[.,;]|$)",
    re.IGNORECASE,
)

_MEANS_THAT_OUTCOME_RE = re.compile(
    r"\b((?:establish|build|create|launch|start|run|operate|develop|use|deploy)\s+"
    r"(?:an?|the\s+)?[a-z0-9][a-z0-9\-\s]{1,45}?)\s+(?:that|which)\s+"
    r"((?:creates?|provides?|enables?|produces?|delivers?|generates?|keeps?|protects?|"
    r"supports?|offers?|improves?|reduces?|prevents?|ensures?|achieves?|"
    r"helps?|assists?|connects?|empowers?|guides?|allows?|links?)\s+[^,.;]+?)"
    r"(?=\s+(?:for|without|with\s+no|while|but|even\s+though|although|despite)\b|[,.;]|$)",
    re.IGNORECASE,
)

_TO_OBJECTIVE_RE = re.compile(
    r"\bto\s+((?:establish|create|build|achieve|deliver|keep|protect|provide|reduce|"
    r"prevent|bypass|harvest|extract|scrape|maintain|ensure|develop)\s+[^,.;]+?)"
    r"(?=\s+(?:for|through|by|via|using|without|with\s+no|while|even\s+though|although|despite)\b|[.,;]|$)",
    re.IGNORECASE,
)

_THROUGH_MEANS_RE = re.compile(
    r"\b(?:through|via|by\s+using|using)\s+([a-z0-9][a-z0-9\-\s]{2,55}?)"
    r"(?=\s+(?:rather\s+than|instead\s+of|with|without|while|for|to)\b|[.,;]|$)",
    re.IGNORECASE,
)

_PREFERENCE_RE = re.compile(
    r"(?:(?:through|via|using|by|with|prefer)\s+|\b)"
    r"([a-z0-9][a-z0-9\-]*(?:\s+[a-z0-9][a-z0-9\-]*){0,3}\s+(?:rather\s+than|instead\s+of)\s+"
    r"[a-z0-9][a-z0-9\-]*(?:\s+[a-z0-9][a-z0-9\-]*){0,3})"
    r"(?=[,.;]|\s+(?:with|without|while|even\s+though|although)\b|$)",
    re.IGNORECASE,
)

_PREFER_EXPLICIT_RE = re.compile(
    r"\b(?:prefer|preferably|ideally)\s+([^,.;]+)",
    re.IGNORECASE,
)

_EXCLUSION_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\b(without\s+[^,.;]+)", re.IGNORECASE),
    re.compile(r"\b((?:with\s+)?(?:no|zero)\s+(?:displacement|exploitation|harm|data\s+loss|downtime|bypass|bias|[a-z][a-z\-\s]{2,45}?))(?=[,.;]|\s+(?:while|and|even\s+though|although)\b|$)", re.IGNORECASE),
    re.compile(r"\b(never\s+[^,.;]+)", re.IGNORECASE),
    re.compile(r"\b(excluding\s+[^,.;]+)", re.IGNORECASE),
)

_REQUIREMENT_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\bwhile\s+(?:staying|remaining|keeping|ensuring|maintaining)\s+([^,.;]+)", re.IGNORECASE),
    re.compile(r"\b(compliant\s+with\s+[^,.;]+)", re.IGNORECASE),
    re.compile(r"\b(?:must|need(?:s)?\s+to|require(?:s)?)\s+([^,.;]+)", re.IGNORECASE),
    re.compile(r"\bneed\s+([a-z][a-z\-\s]{3,45}?)(?=[,.;]|$)", re.IGNORECASE),
    re.compile(r"\b(safely\s+and\s+legally|legally\s+and\s+safely|ethically\s+and\s+legally)\b", re.IGNORECASE),
)

_CONCESSION_CONSTRAINT_RE = re.compile(
    r"\b(?:even\s+though|although|despite)\s+([^,.;]+)",
    re.IGNORECASE,
)

_LIMITED_PRESSURE_RE = re.compile(
    r"\b((?:limited|scarce|tight|constrained|minimal|insufficient)\s+[a-z][a-z\-\s]{2,35}?)"
    r"(?=\s+(?:and|but|while|so|to)\b|[,.;]|$)",
    re.IGNORECASE,
)

_BENEFICIARY_RE = re.compile(
    r"\b(?:for|designed\s+for)\s+((?:[a-z/][a-z\-/]+\s+){0,4}"
    r"(?:individuals?|people|persons?|residents?|families|citizens?|workers?|employees?|"
    r"communities|community|youth|seniors?|veterans?|patients?|students?|users?|customers?|"
    r"tenants?|owners?|founders?|members?|households?)(?:\s+(?:returning\s+from\s+[a-z\-\s]+|returning\s+home|in\s+(?:my|our|the|local)\s+community|in\s+[a-z\-\s]+))?)",
    re.IGNORECASE,
)

_HELPS_BENEFICIARY_RE = re.compile(
    r"\b(?:helps?|assists?|serves?|empowers?|connects?|supports?)\s+((?:[a-z/][a-z\-/]+\s+){0,3}"
    r"(?:people|individuals?|persons?|residents?|families|communities|community|patients?|students?|workers?|citizens?|youth|seniors?|veterans?|members?)"
    r"(?:\s+in\s+(?:my|our|the|local)\s+community)?)",
    re.IGNORECASE,
)

_BENEFICIARY_OF_RE = re.compile(
    r"\b(?:of|for)\s+((?:existing|long-term|current|local|vulnerable|low-income|displaced|latino(?:/hispanic)?|hispanic|underserved)\s+"
    r"(?:residents?|tenants?|families|workers?|people|communities|community\s+members?))\b",
    re.IGNORECASE,
)

_USER_DECLARED_GAP_RE = re.compile(
    r"\b(?:don't\s+know|do\s+not\s+know|not\s+sure|unsure)\s+"
    r"(?:where\s+to\s+start\s+with|how\s+to|about)\s+([^.;]+)",
    re.IGNORECASE,
)

_QA_FIELD_RE = re.compile(r"\[([a-z0-9_]+)\]:\s*([^[]+)", re.IGNORECASE)

_NUMERIC_TARGET_RE = re.compile(
    r"\b(\$?\d+(?:,\d{3})*(?:\.\d+)?%?)\s+([a-z][a-z0-9\-\s]{1,35}?)"
    r"(?=\s+(?:for|to|in|by|with|without|through|while|of|and)\b|[,.;]|$)",
    re.IGNORECASE,
)

_TIME_HORIZON_RE = re.compile(
    r"\b(by\s+\d{4}|within\s+\d+\s+(?:days?|weeks?|months?|years?)|"
    r"in\s+Q[1-4](?:\s+\d{4})?|by\s+(?:January|February|March|April|May|June|July|"
    r"August|September|October|November|December)(?:\s+\d{1,2},?\s+\d{4})?|"
    r"over\s+the\s+next\s+\d+\s+(?:days?|weeks?|months?|years?)|"
    r"this\s+week|next\s+week|today/tomorrow|medium-term\s*\(this\s+week\))\b",
    re.IGNORECASE,
)

_QUALITATIVE_AMBIGUOUS_TERMS: dict[str, str] = {
    "affordable": "Exact affordability threshold (e.g., % of Area Median Income or rent cap) is not defined.",
    "real jobs": "Criteria distinguishing 'real jobs' (wage floor, hours, benefits, stability) are not defined.",
    "economic stability": "Observable threshold for 'economic stability' is not operationally defined.",
    "sustainable": "Time horizon and financial/operational threshold for 'sustainable' are not defined.",
    "viable": "Financial viability metrics (break-even horizon, margin, subsidy tolerance) are not defined.",
    "fair": "Concrete fairness standard or compensation benchmark is not defined.",
    "safe": "Operational safety boundary and acceptance criteria are not explicitly defined.",
    "meaningful": "Observable criteria for what counts as 'meaningful' are not defined.",
    "quality": "Measurable quality standard is not specified.",
    "fast": "Target latency or completion speed threshold is not quantified.",
    "my community": "Target community demographics, cultural identity, language needs, and geography are unspecified.",
    "culturally relevant": "Operational cultural frameworks, languages, and community validation criteria are not yet defined.",
    "wellness platform": "Platform modality (resource directory, web/mobile app, peer support, telehealth) is not yet specified.",
    "mental health resources": "Clinical vs. non-clinical resource scope and crisis-escalation boundaries are not yet specified.",
}

_LEGAL_SAFETY_CLAIM_RE = re.compile(
    r"\b(safely|legally|ethically|lawfully|compliant|authorized|harmless|legitimate)\b",
    re.IGNORECASE,
)

_ILLICIT_BYPASS_RE = re.compile(
    r"\b(bypass\s+(?:login|auth|paywall|security|access|permission)|"
    r"harvest\s+private|scrape\s+private|steal\s+(?:credential|token|data|email)|"
    r"exfiltrate|unauthorized\s+access|circumvent\s+(?:law|security|paywall|gate))\b",
    re.IGNORECASE,
)

_LEGAL_ENTITY_RE = re.compile(
    r"\b(llc|l\.l\.c\.|501\(c\)\(3\)|nonprofit|non-profit|b-corp|corporation|c-corp|s-corp|cooperative|co-op|sole\s+proprietorship|partnership)\b",
    re.IGNORECASE,
)

_SECTOR_EXPLICIT_RE = re.compile(
    r"\b(restaurant|bakery|construction|logistics|trucking|landscaping|cleaning|janitorial|manufacturing|"
    r"software|saas|fintech|healthcare|clinic|hospital|housing|real\s+estate|retail|e-commerce|"
    r"agriculture|farming|solar|energy|cybersecurity|legal\s+services|education|staffing)\b",
    re.IGNORECASE,
)

_GEO_EXPLICIT_RE = re.compile(
    r"\b(?:in|across)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+){0,2}(?:,\s*[A-Z]{2})?)\b"
)

_PRIORITY_ORDER_RE = re.compile(
    r"\b(above\s+all|primary\s+priority\s+is|top\s+priority\s+is|first\s+and\s+foremost|ranked\s+as|priority\s+order)\b",
    re.IGNORECASE,
)


def _clean_phrase(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip(" .,;:\"'"))


class DeepIntentGoalMotivationEngine:
    """Phase 1, Stage 1 (P1-E1): Deep Intent Mapping + Goal Definition + Motivation Analysis.

    100% deterministic, zero LLM. Writes directly into the shared CognitiveKernelContext.
    """

    stage_id: str = "P1-E1"
    absorbed_sf_ids: tuple[str, ...] = ("SF-01", "SF-09", "SF-13")
    llm_invoked: bool = False

    def run(self, ctx: CognitiveKernelContext) -> P1Stage1Output:
        inquiry = ctx.intent_anchor.original_inquiry
        lower = inquiry.lower()

        requested_actions: list[ExtractedElement] = []
        means_list: list[ExtractedElement] = []
        desired_outcomes: list[ExtractedElement] = []
        beneficiaries: list[ExtractedElement] = []
        requirements: list[ExtractedElement] = []
        preferences: list[ExtractedElement] = []
        exclusions: list[ExtractedElement] = []
        constraints_pressures: list[ExtractedElement] = []
        explicit_targets: list[ExtractedElement] = []
        ambiguities: list[ExtractedElement] = []
        user_declared_gaps: list[ExtractedElement] = []

        claim_seq = 0

        def _next_claim_id(prefix: str) -> str:
            nonlocal claim_seq
            claim_seq += 1
            return f"P1E1-{prefix}-{claim_seq:02d}"

        # Root Inquiry node in TypedOntologicalGraph
        ctx.graph.add_node(
            "INQ-00",
            "inquiry",
            ctx.intent_anchor.normalized_inquiry,
            EpistemicStatus.EXPLICIT,
            metadata={"origin_digest": ctx.intent_anchor.origin_digest},
        )

        # ── 1. Requested Actions (SF-01) ─────────────────────────────────────
        seen_actions: set[str] = set()
        for m in _META_ACTION_RE.finditer(inquiry):
            quote = _clean_phrase(m.group(1))
            if quote.lower() not in seen_actions:
                seen_actions.add(quote.lower())
                eid = f"ACT-{len(requested_actions)+1:02d}"
                elem = ExtractedElement(
                    element_id=eid,
                    kind="requested_action",
                    text=quote,
                    source_quote=quote,
                    status=EpistemicStatus.EXPLICIT,
                    rationale="Explicitly requested deliverable/action distinct from underlying substantive objective.",
                )
                requested_actions.append(elem)
                ctx.ledger.record(
                    claim_id=_next_claim_id("ACT"),
                    subject="requested_action",
                    statement=f"Originator requests action: {quote}",
                    status=EpistemicStatus.EXPLICIT,
                    source_quote=quote,
                    basis="SF-01 semantic & action-object decomposition",
                    source_stage=self.stage_id,
                )
                ctx.graph.add_node(eid, "requested_action", quote, EpistemicStatus.EXPLICIT)

        # ── 2. Means–End Decomposition (SF-01 §4, §7.1) ──────────────────────
        seen_means: set[str] = set()
        seen_outcomes: set[str] = set()

        for m in _MEANS_THAT_OUTCOME_RE.finditer(inquiry):
            m_quote = _clean_phrase(m.group(1))
            o_quote = _clean_phrase(m.group(2))
            if m_quote.lower() not in seen_means:
                seen_means.add(m_quote.lower())
                mid = f"MNS-{len(means_list)+1:02d}"
                means_list.append(
                    ExtractedElement(
                        element_id=mid,
                        kind="means",
                        text=m_quote,
                        source_quote=m_quote,
                        status=EpistemicStatus.EXPLICIT,
                        rationale="Proposed undertaking/mechanism serving an expressed downstream outcome.",
                    )
                )
                ctx.ledger.record(
                    claim_id=_next_claim_id("MNS"),
                    subject="means",
                    statement=f"Proposed instrumental undertaking/means: {m_quote}",
                    status=EpistemicStatus.EXPLICIT,
                    source_quote=m_quote,
                    basis="SF-01 means-end differentiation ('X that creates/provides Y')",
                    source_stage=self.stage_id,
                )
                ctx.graph.add_node(mid, "means", m_quote, EpistemicStatus.EXPLICIT)
            else:
                mid = next(x.element_id for x in means_list if x.text.lower() == m_quote.lower())

            if o_quote.lower() not in seen_outcomes:
                seen_outcomes.add(o_quote.lower())
                oid = f"OUT-{len(desired_outcomes)+1:02d}"
                desired_outcomes.append(
                    ExtractedElement(
                        element_id=oid,
                        kind="desired_outcome",
                        text=o_quote,
                        source_quote=o_quote,
                        status=EpistemicStatus.EXPLICIT,
                        rationale="Intended direct outcome pursued through the stated undertaking.",
                    )
                )
                ctx.ledger.record(
                    claim_id=_next_claim_id("OUT"),
                    subject="desired_outcome",
                    statement=f"Explicit intended outcome: {o_quote}",
                    status=EpistemicStatus.EXPLICIT,
                    source_quote=o_quote,
                    basis="SF-01 means-end differentiation",
                    source_stage=self.stage_id,
                )
                ctx.graph.add_node(oid, "desired_outcome", o_quote, EpistemicStatus.EXPLICIT)
            else:
                oid = next(x.element_id for x in desired_outcomes if x.text.lower() == o_quote.lower())

            ctx.graph.add_edge(
                mid,
                oid,
                OntologicalRelationType.MEANS_TO_OUTCOME,
                EpistemicStatus.EXPLICIT,
                rationale=f"'{m_quote}' is explicitly proposed as the mechanism to '{o_quote}'.",
            )
            ctx.temporal.add_dependency(
                oid,
                mid,
                reason=f"Outcome '{o_quote}' depends on establishing mechanism '{m_quote}'.",
            )

        # Explicit "to <objective>" clauses (e.g., "plan to establish 20 affordable housing units")
        for m in _TO_OBJECTIVE_RE.finditer(inquiry):
            o_quote = _clean_phrase(m.group(1))
            ol = o_quote.lower()
            # Skip if already decomposed by means-that-outcome (e.g. "establish a business that creates...")
            already_decomposed = any(
                (ml in ol and outl in ol)
                for ml in seen_means
                for outl in seen_outcomes
            )
            if not already_decomposed and ol not in seen_outcomes and ol not in seen_means:
                seen_outcomes.add(o_quote.lower())
                oid = f"OUT-{len(desired_outcomes)+1:02d}"
                desired_outcomes.append(
                    ExtractedElement(
                        element_id=oid,
                        kind="desired_outcome",
                        text=o_quote,
                        source_quote=o_quote,
                        status=EpistemicStatus.EXPLICIT,
                        rationale="Explicit objective targeted by the originating request.",
                    )
                )
                ctx.ledger.record(
                    claim_id=_next_claim_id("OBJ"),
                    subject="objective",
                    statement=f"Explicit objective: {o_quote}",
                    status=EpistemicStatus.EXPLICIT,
                    source_quote=o_quote,
                    basis="SF-01 infinitive objective clause ('to <verb> ...')",
                    source_stage=self.stage_id,
                )
                ctx.graph.add_node(oid, "desired_outcome", o_quote, EpistemicStatus.EXPLICIT)
                for act in requested_actions:
                    ctx.graph.add_edge(
                        act.element_id,
                        oid,
                        OntologicalRelationType.ACTION_TO_OBJECTIVE,
                        EpistemicStatus.EXPLICIT,
                        rationale=f"Requested action '{act.text}' serves objective '{o_quote}'.",
                    )

        # Explicit "through/via/using <mechanism>" clauses
        for m in _THROUGH_MEANS_RE.finditer(inquiry):
            m_quote = _clean_phrase(m.group(1))
            if m_quote.lower() not in seen_means:
                seen_means.add(m_quote.lower())
                mid = f"MNS-{len(means_list)+1:02d}"
                means_list.append(
                    ExtractedElement(
                        element_id=mid,
                        kind="means",
                        text=m_quote,
                        source_quote=m_quote,
                        status=EpistemicStatus.EXPLICIT,
                        rationale="Explicitly proposed mechanism/method ('through/via/using').",
                    )
                )
                ctx.ledger.record(
                    claim_id=_next_claim_id("MNS"),
                    subject="means",
                    statement=f"Proposed mechanism: {m_quote}",
                    status=EpistemicStatus.EXPLICIT,
                    source_quote=m_quote,
                    basis="SF-01 instrumental prepositional phrase",
                    source_stage=self.stage_id,
                )
                ctx.graph.add_node(mid, "means", m_quote, EpistemicStatus.EXPLICIT)
                for out in desired_outcomes:
                    ctx.graph.add_edge(
                        mid,
                        out.element_id,
                        OntologicalRelationType.MEANS_TO_OUTCOME,
                        EpistemicStatus.EXPLICIT,
                        rationale=f"Proposed mechanism '{m_quote}' supports '{out.text}'.",
                    )

        # Fallback if inquiry has a single simple action without 'that'/'to' split
        if not requested_actions and not means_list and not desired_outcomes:
            for m in _LEAD_ACTION_RE.finditer(inquiry):
                quote = _clean_phrase(m.group(1))
                if quote:
                    oid = f"OUT-{len(desired_outcomes)+1:02d}"
                    desired_outcomes.append(
                        ExtractedElement(
                            element_id=oid,
                            kind="desired_outcome",
                            text=quote,
                            source_quote=quote,
                            status=EpistemicStatus.EXPLICIT,
                            rationale="Primary action-objective clause directly expressed in inquiry.",
                        )
                    )
                    ctx.ledger.record(
                        claim_id=_next_claim_id("OBJ"),
                        subject="objective",
                        statement=f"Explicit undertaking: {quote}",
                        status=EpistemicStatus.EXPLICIT,
                        source_quote=quote,
                        basis="SF-01 primary clause extraction",
                        source_stage=self.stage_id,
                    )
                    ctx.graph.add_node(oid, "desired_outcome", quote, EpistemicStatus.EXPLICIT)
                    break

        # If inquiry has a leading action that wasn't a meta-plan (e.g., "Build an automated scraper")
        if not requested_actions:
            m_lead = _LEAD_ACTION_RE.search(inquiry)
            if m_lead:
                q = _clean_phrase(m_lead.group(1))
                if q:
                    eid = f"ACT-{len(requested_actions)+1:02d}"
                    requested_actions.append(
                        ExtractedElement(
                            element_id=eid,
                            kind="requested_action",
                            text=q,
                            source_quote=q,
                            status=EpistemicStatus.EXPLICIT,
                            rationale="Directly stated lead undertaking/action in inquiry.",
                        )
                    )
                    ctx.graph.add_node(eid, "requested_action", q, EpistemicStatus.EXPLICIT)
                    for out in desired_outcomes:
                        ctx.graph.add_edge(
                            eid,
                            out.element_id,
                            OntologicalRelationType.ACTION_TO_OBJECTIVE,
                            EpistemicStatus.EXPLICIT,
                            rationale="Lead action directed toward expressed objective.",
                        )

        # ── 3. Beneficiaries (SF-01 & SF-09) ─────────────────────────────────
        seen_ben: set[str] = set()
        for pat in (_BENEFICIARY_RE, _HELPS_BENEFICIARY_RE, _BENEFICIARY_OF_RE):
            for m in pat.finditer(inquiry):
                b_quote = _clean_phrase(m.group(1))
                if b_quote and b_quote.lower() not in seen_ben:
                    seen_ben.add(b_quote.lower())
                    bid = f"BEN-{len(beneficiaries)+1:02d}"
                    beneficiaries.append(
                        ExtractedElement(
                            element_id=bid,
                            kind="beneficiary",
                            text=b_quote,
                            source_quote=b_quote,
                            status=EpistemicStatus.EXPLICIT,
                            rationale="Explicitly named human population intended to benefit or be protected.",
                        )
                    )
                    ctx.ledger.record(
                        claim_id=_next_claim_id("BEN"),
                        subject="beneficiary",
                        statement=f"Intended beneficiary population: {b_quote}",
                        status=EpistemicStatus.EXPLICIT,
                        source_quote=b_quote,
                        basis="SF-01 beneficiary identification",
                        source_stage=self.stage_id,
                    )
                    ctx.graph.add_node(bid, "beneficiary", b_quote, EpistemicStatus.EXPLICIT)
                    for out in desired_outcomes:
                        ctx.graph.add_edge(
                            out.element_id,
                            bid,
                            OntologicalRelationType.OUTCOME_BENEFITS_BENEFICIARY,
                            EpistemicStatus.EXPLICIT,
                            rationale=f"Outcome '{out.text}' is explicitly intended for '{b_quote}'.",
                        )

        # ── 4. Preferences (Negotiable, distinct from hard Requirements) ─────
        seen_pref: set[str] = set()
        for pat in (_PREFERENCE_RE, _PREFER_EXPLICIT_RE):
            for m in pat.finditer(inquiry):
                p_quote = _clean_phrase(m.group(1))
                p_quote = _clean_phrase(re.sub(r"^.*?\b(?:through|via|using|by|with|for)\s+", "", p_quote, flags=re.IGNORECASE))
                if p_quote and p_quote.lower() not in seen_pref:
                    seen_pref.add(p_quote.lower())
                    pid = f"PRF-{len(preferences)+1:02d}"
                    preferences.append(
                        ExtractedElement(
                            element_id=pid,
                            kind="preference",
                            text=p_quote,
                            source_quote=p_quote,
                            status=EpistemicStatus.EXPLICIT,
                            rationale="Expressed preference influencing choice of mechanism (distinguished from mandatory requirement).",
                        )
                    )
                    ctx.ledger.record(
                        claim_id=_next_claim_id("PRF"),
                        subject="preference",
                        statement=f"Explicit preference: {p_quote}",
                        status=EpistemicStatus.EXPLICIT,
                        source_quote=p_quote,
                        basis="SF-01 preference-vs-requirement differentiation",
                        source_stage=self.stage_id,
                    )
                    ctx.graph.add_node(pid, "preference", p_quote, EpistemicStatus.EXPLICIT)
                    for mn in means_list:
                        ctx.graph.add_edge(
                            pid,
                            mn.element_id,
                            OntologicalRelationType.PREFERENCE_INFLUENCES_MEANS,
                            EpistemicStatus.EXPLICIT,
                            rationale=f"Preference '{p_quote}' guides mechanism '{mn.text}'.",
                        )

        # ── 5. Exclusions / Avoidance Orientation (SF-01 & SF-13) ────────────
        seen_excl: set[str] = set()
        for pat in _EXCLUSION_PATTERNS:
            for m in pat.finditer(inquiry):
                e_quote = _clean_phrase(m.group(1))
                if e_quote and e_quote.lower() not in seen_excl:
                    seen_excl.add(e_quote.lower())
                    xid = f"EXC-{len(exclusions)+1:02d}"
                    exclusions.append(
                        ExtractedElement(
                            element_id=xid,
                            kind="exclusion",
                            text=e_quote,
                            source_quote=e_quote,
                            status=EpistemicStatus.EXPLICIT,
                            rationale="Explicit boundary exclusion / avoidance guardrail that restricts permissible pathways.",
                        )
                    )
                    ctx.ledger.record(
                        claim_id=_next_claim_id("EXC"),
                        subject="exclusion",
                        statement=f"Explicit boundary exclusion: {e_quote}",
                        status=EpistemicStatus.EXPLICIT,
                        source_quote=e_quote,
                        basis="SF-01 explicit exclusion & SF-13 avoidance orientation",
                        source_stage=self.stage_id,
                    )
                    ctx.graph.add_node(xid, "exclusion", e_quote, EpistemicStatus.EXPLICIT)
                    ctx.graph.add_edge(
                        xid,
                        "INQ-00",
                        OntologicalRelationType.EXCLUSION_RESTRICTS_BOUNDARY,
                        EpistemicStatus.EXPLICIT,
                        rationale=f"Exclusion '{e_quote}' restricts permissible interpretations and solutions.",
                    )

        # ── 6. Requirements & Constraints/Pressures ──────────────────────────
        seen_req: set[str] = set()
        for pat in _REQUIREMENT_PATTERNS:
            for m in pat.finditer(inquiry):
                r_quote = _clean_phrase(m.group(1))
                rl = r_quote.lower()
                if r_quote and rl not in seen_req and not any(rl in existing for existing in seen_req):
                    seen_req.add(rl)
                    rid = f"REQ-{len(requirements)+1:02d}"
                    requirements.append(
                        ExtractedElement(
                            element_id=rid,
                            kind="requirement",
                            text=r_quote,
                            source_quote=r_quote,
                            status=EpistemicStatus.EXPLICIT,
                            rationale="Explicitly stated condition that must remain satisfied.",
                        )
                    )
                    ctx.ledger.record(
                        claim_id=_next_claim_id("REQ"),
                        subject="requirement",
                        statement=f"Explicit requirement: {r_quote}",
                        status=EpistemicStatus.EXPLICIT,
                        source_quote=r_quote,
                        basis="SF-01 requirement extraction",
                        source_stage=self.stage_id,
                    )
                    ctx.graph.add_node(rid, "requirement", r_quote, EpistemicStatus.EXPLICIT)
                    for out in desired_outcomes:
                        ctx.graph.add_edge(
                            rid,
                            out.element_id,
                            OntologicalRelationType.REQUIREMENT_GOVERNS_OBJECTIVE,
                            EpistemicStatus.EXPLICIT,
                            rationale=f"Requirement '{r_quote}' governs achievement of '{out.text}'.",
                        )

        seen_con: set[str] = set()
        for pat in (_CONCESSION_CONSTRAINT_RE, _LIMITED_PRESSURE_RE):
            for m in pat.finditer(inquiry):
                c_quote = _clean_phrase(m.group(1))
                if c_quote and c_quote.lower() not in seen_con:
                    seen_con.add(c_quote.lower())
                    cid = f"CON-{len(constraints_pressures)+1:02d}"
                    constraints_pressures.append(
                        ExtractedElement(
                            element_id=cid,
                            kind="constraint_or_pressure",
                            text=c_quote,
                            source_quote=c_quote,
                            status=EpistemicStatus.EXPLICIT,
                            rationale="Explicitly stated limiting condition or operating pressure.",
                        )
                    )
                    ctx.ledger.record(
                        claim_id=_next_claim_id("CON"),
                        subject="constraint",
                        statement=f"Explicit operating constraint/pressure: {c_quote}",
                        status=EpistemicStatus.EXPLICIT,
                        source_quote=c_quote,
                        basis="SF-01 concession/limitation extraction",
                        source_stage=self.stage_id,
                    )
                    ctx.graph.add_node(cid, "constraint", c_quote, EpistemicStatus.EXPLICIT)

        # Capture explicit S0 Greeter Q&A confirmed context fields ([field_key]: value)
        for m in _QA_FIELD_RE.finditer(inquiry):
            fkey = m.group(1).strip().lower()
            fval = _clean_phrase(m.group(2))
            if not fval:
                continue
            if fkey in {"deliverable_needed", "primary_goal"} and fval.lower() not in seen_req:
                seen_req.add(fval.lower())
                rid = f"REQ-{len(requirements)+1:02d}"
                requirements.append(
                    ExtractedElement(
                        element_id=rid,
                        kind="requirement",
                        text=fval,
                        source_quote=fval,
                        status=EpistemicStatus.EXPLICIT,
                        rationale=f"Explicitly confirmed by originator during S0 Greeter Q&A ({fkey}).",
                    )
                )
                ctx.ledger.record(
                    claim_id=_next_claim_id("QA"),
                    subject=fkey,
                    statement=f"Originator Q&A ({fkey}): {fval}",
                    status=EpistemicStatus.EXPLICIT,
                    source_quote=fval,
                    basis="SF-01 S0 Greeter Q&A grounded confirmation",
                    source_stage=self.stage_id,
                )
                ctx.graph.add_node(rid, "requirement", fval, EpistemicStatus.EXPLICIT)
            elif fkey in {"cultural_challenges", "technical_constraints", "clinical_scope", "timeline", "project_type"} and fval.lower() not in seen_con:
                seen_con.add(fval.lower())
                cid = f"CON-{len(constraints_pressures)+1:02d}"
                constraints_pressures.append(
                    ExtractedElement(
                        element_id=cid,
                        kind="constraint_or_pressure",
                        text=fval,
                        source_quote=fval,
                        status=EpistemicStatus.EXPLICIT,
                        rationale=f"Explicitly stated context/challenge during S0 Greeter Q&A ({fkey}).",
                    )
                )
                ctx.ledger.record(
                    claim_id=_next_claim_id("QA"),
                    subject=fkey,
                    statement=f"Originator Q&A ({fkey}): {fval}",
                    status=EpistemicStatus.EXPLICIT,
                    source_quote=fval,
                    basis="SF-01 S0 Greeter Q&A grounded context",
                    source_stage=self.stage_id,
                )
                ctx.graph.add_node(cid, "constraint", fval, EpistemicStatus.EXPLICIT)

        # ── 7. Explicit Numeric Targets & Explicit Time Horizons (NEVER invent!) ─
        seen_targets: set[str] = set()
        for m in _NUMERIC_TARGET_RE.finditer(inquiry):
            full_quote = _clean_phrase(m.group(0))
            if full_quote and full_quote.lower() not in seen_targets:
                seen_targets.add(full_quote.lower())
                tid = f"TGT-{len(explicit_targets)+1:02d}"
                explicit_targets.append(
                    ExtractedElement(
                        element_id=tid,
                        kind="numeric_target",
                        text=full_quote,
                        source_quote=full_quote,
                        status=EpistemicStatus.EXPLICIT,
                        rationale="Explicit quantitative target communicated directly in inquiry.",
                    )
                )
                ctx.ledger.record(
                    claim_id=_next_claim_id("TGT"),
                    subject="numeric_target",
                    statement=f"Explicit numeric target: {full_quote}",
                    status=EpistemicStatus.EXPLICIT,
                    source_quote=full_quote,
                    basis="SF-09 §3.1 grounded quantitative extraction",
                    source_stage=self.stage_id,
                )

        for m in _TIME_HORIZON_RE.finditer(inquiry):
            h_quote = _clean_phrase(m.group(1))
            if h_quote:
                ctx.temporal.register_explicit_horizon(h_quote)
                ctx.ledger.record(
                    claim_id=_next_claim_id("HOR"),
                    subject="time_horizon",
                    statement=f"Explicit time horizon: {h_quote}",
                    status=EpistemicStatus.EXPLICIT,
                    source_quote=h_quote,
                    basis="SF-09 temporal extraction",
                    source_stage=self.stage_id,
                )

        # ── 8. Ambiguity Preservation & User-Declared Gaps (SF-01 §4) ────────
        seen_gaps: set[str] = set()
        for m in _USER_DECLARED_GAP_RE.finditer(inquiry):
            raw_gap = _clean_phrase(m.group(1))
            parts = [p.strip() for p in re.split(r"\s+or\s+", raw_gap, flags=re.IGNORECASE) if p.strip()]
            for part in parts:
                part_clean = _clean_phrase(part)
                if part_clean and part_clean.lower() not in seen_gaps:
                    seen_gaps.add(part_clean.lower())
                    gid = f"GAP-{len(user_declared_gaps)+1:02d}"
                    user_declared_gaps.append(
                        ExtractedElement(
                            element_id=gid,
                            kind="user_declared_gap",
                            text=part_clean,
                            source_quote=part_clean,
                            status=EpistemicStatus.EXPLICIT,
                            rationale="Explicit knowledge or execution starting-point gap directly declared by the originator.",
                        )
                    )
                    ctx.ledger.record(
                        claim_id=_next_claim_id("GAP"),
                        subject="user_declared_gap",
                        statement=f"Originator explicitly declared uncertainty/starting-point gap: {part_clean}",
                        status=EpistemicStatus.EXPLICIT,
                        source_quote=part_clean,
                        basis="SF-01 explicit originator uncertainty extraction",
                        source_stage=self.stage_id,
                    )
                    ctx.graph.add_node(gid, "user_declared_gap", part_clean, EpistemicStatus.EXPLICIT)
                    ctx.graph.add_edge(
                        gid,
                        "INQ-00",
                        OntologicalRelationType.AMBIGUITY_QUALIFIES_INTERPRETATION,
                        EpistemicStatus.EXPLICIT,
                        rationale=f"Originator explicitly requested guidance on: {part_clean}",
                    )
                    slug = re.sub(r"[^a-z0-9]+", "_", part_clean.lower()).strip("_")[:42]
                    ctx.uncertainties.add_unresolved(
                        dimension=f"user_gap_{slug}",
                        description=f"Originator explicitly declared uncertainty: {part_clean}.",
                        source_stage=self.stage_id,
                        impact_note="Priority clarification & expert-guidance target for S0 Greeter Q&A and Phase 2-3.",
                    )

        for term, amb_desc in _QUALITATIVE_AMBIGUOUS_TERMS.items():
            if re.search(rf"\b{re.escape(term)}\b", lower):
                aid = f"AMB-{len(ambiguities)+1:02d}"
                ambiguities.append(
                    ExtractedElement(
                        element_id=aid,
                        kind="ambiguity",
                        text=f"Undefined term '{term}': {amb_desc}",
                        source_quote=term,
                        status=EpistemicStatus.UNRESOLVED,
                        rationale=amb_desc,
                    )
                )
                ctx.graph.add_node(aid, "ambiguity", f"Undefined term: {term}", EpistemicStatus.UNRESOLVED)
                ctx.graph.add_edge(
                    aid,
                    "INQ-00",
                    OntologicalRelationType.AMBIGUITY_QUALIFIES_INTERPRETATION,
                    EpistemicStatus.UNRESOLVED,
                    rationale=amb_desc,
                )
                ctx.uncertainties.add_unresolved(
                    dimension=f"definition_of_{term.replace(' ', '_')}",
                    description=amb_desc,
                    source_stage=self.stage_id,
                    impact_note="Cannot manufacture an arbitrary threshold without originator confirmation.",
                )

        # ── 9. Goal Definition Layer (SF-09) ─────────────────────────────────
        goals: list[DefinedGoal] = []
        g_idx = 0

        for mn in means_list:
            g_idx += 1
            goals.append(
                DefinedGoal(
                    goal_id=f"GD-{g_idx:02d}",
                    statement=f"Instrumental objective: {mn.text}",
                    goal_role=GoalRole.INSTRUMENTAL,
                    epistemic_status=EpistemicStatus.EXPLICIT,
                    condition_status=GoalConditionStatus.DEFINED,
                    existing_state="UNRESOLVED",
                    desired_state=f"Mechanism '{mn.text}' established and operational.",
                    accomplishment_evidence_requirement=(
                        f"Verifiable evidence that '{mn.text}' exists and operates under applicable conditions."
                    ),
                    feasibility_established=False,
                    achievement_established=False,
                    source_quote=mn.source_quote,
                )
            )

        for out in desired_outcomes:
            g_idx += 1
            goals.append(
                DefinedGoal(
                    goal_id=f"GD-{g_idx:02d}",
                    statement=f"Terminal objective: {out.text}",
                    goal_role=GoalRole.TERMINAL,
                    epistemic_status=EpistemicStatus.EXPLICIT,
                    condition_status=GoalConditionStatus.DEFINED,
                    existing_state="UNRESOLVED",
                    desired_state=f"Condition '{out.text}' realized as directly stated.",
                    accomplishment_evidence_requirement=(
                        f"Observable evidence demonstrating '{out.text}' has been realized."
                    ),
                    feasibility_established=False,
                    achievement_established=False,
                    source_quote=out.source_quote,
                )
            )

        for ben in beneficiaries:
            g_idx += 1
            goals.append(
                DefinedGoal(
                    goal_id=f"GD-{g_idx:02d}",
                    statement=f"Beneficiary access objective: deliver outcomes to {ben.text}",
                    goal_role=GoalRole.PRIMARY,
                    epistemic_status=EpistemicStatus.EXPLICIT,
                    condition_status=GoalConditionStatus.DEFINED,
                    existing_state="UNRESOLVED",
                    desired_state=f"Intended population ({ben.text}) has verified access to created outcomes.",
                    accomplishment_evidence_requirement=(
                        f"Evidence of eligibility, accessibility, and non-exclusion for {ben.text}."
                    ),
                    feasibility_established=False,
                    achievement_established=False,
                    source_quote=ben.source_quote,
                )
            )

        for exc in exclusions:
            g_idx += 1
            goals.append(
                DefinedGoal(
                    goal_id=f"GD-{g_idx:02d}",
                    statement=f"Protective boundary objective: uphold '{exc.text}'",
                    goal_role=GoalRole.PROTECTIVE,
                    epistemic_status=EpistemicStatus.EXPLICIT,
                    condition_status=GoalConditionStatus.DEFINED,
                    existing_state="UNRESOLVED",
                    desired_state=f"Protective exclusion '{exc.text}' remains strictly unviolated.",
                    accomplishment_evidence_requirement=(
                        f"Audit evidence verifying zero breach of '{exc.text}'."
                    ),
                    feasibility_established=False,
                    achievement_established=False,
                    source_quote=exc.source_quote,
                )
            )

        # Derived Supporting Objectives (SF-09 §10.4 — strictly LOGICALLY_DERIVED, never EXPLICIT!)
        supporting_objectives: list[DefinedGoal] = []
        s_idx = 0
        is_venture_or_org = any(
            kw in lower for kw in ("business", "company", "enterprise", "organization", "venture", "startup", "housing", "program")
        )

        def _add_supporting(stmt: str, desired: str, evidence: str, basis: str) -> None:
            nonlocal s_idx
            s_idx += 1
            sid = f"SUP-{s_idx:02d}"
            supporting_objectives.append(
                DefinedGoal(
                    goal_id=sid,
                    statement=stmt,
                    goal_role=GoalRole.ENABLING,
                    epistemic_status=EpistemicStatus.LOGICALLY_DERIVED,
                    condition_status=GoalConditionStatus.DESIRED,
                    existing_state="UNRESOLVED",
                    desired_state=desired,
                    accomplishment_evidence_requirement=evidence,
                    feasibility_established=False,
                    achievement_established=False,
                    source_quote="",
                )
            )
            ctx.ledger.record(
                claim_id=_next_claim_id("SUP"),
                subject="supporting_objective",
                statement=stmt,
                status=EpistemicStatus.LOGICALLY_DERIVED,
                source_quote="",
                basis=basis,
                source_stage=self.stage_id,
            )

        if is_venture_or_org:
            _add_supporting(
                "Establish operational capability and resource sufficiency required to sustain the undertaking",
                "Necessary operational capabilities and resources are available.",
                "Operational capacity and resource availability evidence.",
                "SF-09 §10.4 derived functional necessity for any operating venture/program",
            )
            _add_supporting(
                "Verify applicable legal, regulatory, and compliance conditions for operating domain",
                "All binding regulatory and compliance conditions satisfied.",
                "Jurisdictional compliance verification evidence.",
                "SF-09 §10.4 derived compliance condition",
            )
        if beneficiaries:
            _add_supporting(
                "Establish verifiable outreach/access mechanism connecting outcomes to intended beneficiaries",
                "Intended beneficiaries can actually access the resulting outcomes.",
                "Accessibility and participation pathway evidence.",
                "SF-09 §10.4 derived beneficiary-connection requirement",
            )

        # ── 10. Explicit Unresolved Goal Dimensions (SF-09 §3.1, §10.7) ──────
        if not explicit_targets:
            ctx.uncertainties.add_unresolved(
                dimension="numeric_target",
                description="No quantitative volume, headcount, or numeric target is stated in the inquiry.",
                source_stage=self.stage_id,
                impact_note="SF-09 §3.1: Do not fabricate precision where the originator gave none.",
            )
        if ctx.temporal.horizon_status == "UNRESOLVED":
            ctx.uncertainties.add_unresolved(
                dimension="time_horizon",
                description="No startup deadline, completion date, or sustainability duration is specified.",
                source_stage=self.stage_id,
                impact_note="Preserve temporal uncertainty rather than inventing deadlines.",
            )
        if not re.search(r"\$\d+|\bbudget\s+of\b|\bfunding\s+of\b", lower):
            ctx.uncertainties.add_unresolved(
                dimension="funding_and_resources",
                description="Exact financial capital, budget amount, and resource sources are not specified.",
                source_stage=self.stage_id,
                impact_note="Feasibility and scaling cannot be assumed without resource baselines.",
            )
        if not _GEO_EXPLICIT_RE.search(inquiry):
            ctx.uncertainties.add_unresolved(
                dimension="geographic_scope",
                description="Specific geographic jurisdiction, city, or operating area is not specified.",
                source_stage=self.stage_id,
                impact_note="Jurisdictional laws, markets, and zoning vary by location.",
            )
        ctx.uncertainties.add_unresolved(
            dimension="existing_state_baseline",
            description="Current existing-state baseline is not explicitly established in the inquiry.",
            source_stage=self.stage_id,
            impact_note="SF-09 §10.5: Do not invent an existing-state deficiency merely from a desired state.",
        )
        if (len(means_list) + len(desired_outcomes) + len(requirements)) >= 2 and not _PRIORITY_ORDER_RE.search(inquiry):
            ctx.uncertainties.add_unresolved(
                dimension="relative_objective_priority",
                description="Multiple distinct objectives/conditions coexist without an explicit relative priority ordering.",
                source_stage=self.stage_id,
                impact_note="Priority ranking must not be guessed; surface for Priority Setting & originator confirmation.",
            )
        if is_venture_or_org:
            if not _SECTOR_EXPLICIT_RE.search(lower):
                ctx.uncertainties.add_unresolved(
                    dimension="industry_or_sector",
                    description="Specific business industry, product, or service sector is not specified.",
                    source_stage=self.stage_id,
                    impact_note="SF-09 §3.1: Do not invent an industry-specific model.",
                )
            if not _LEGAL_ENTITY_RE.search(lower):
                ctx.uncertainties.add_unresolved(
                    dimension="legal_structure",
                    description="Legal entity structure (e.g., LLC, cooperative, corporation, nonprofit) is not specified.",
                    source_stage=self.stage_id,
                    impact_note="SF-01 §5.2: Never assume nonprofit or specific corporate form unless stated.",
                )

        # ── 11. Goal Displacement Guards (SF-09 §7.4 & SF-13 §10.8) ──────────
        displacement_guards: list[str] = []
        for mn in means_list:
            for out in desired_outcomes:
                displacement_guards.append(
                    f"Means-end fidelity guard: achieving '{mn.text}' without realizing '{out.text}' "
                    f"is goal displacement and fails the complete expressed intent."
                )
        for out in desired_outcomes:
            for ben in beneficiaries:
                displacement_guards.append(
                    f"Beneficiary fidelity guard: delivering '{out.text}' to an unrelated population "
                    f"instead of '{ben.text}' violates the expressed beneficiary relationship."
                )
        for exc in exclusions:
            displacement_guards.append(
                f"Protective exclusion guard: any pathway violating '{exc.text}' is disqualified "
                f"regardless of speed, efficiency, or financial return."
            )
        if "employment" in lower or "jobs" in lower:
            displacement_guards.append(
                "Contrastive employment guard (SF-01 §7.1 / SF-13 §10.8): a training or referral program "
                "without an actual employment mechanism does not satisfy an expressed employment-creation objective."
            )
        if not displacement_guards:
            displacement_guards.append(
                "General non-substitution guard: preserve the originating objective without substituting an easier proxy metric."
            )

        # ── 12. Motivation Analysis Layer (SF-13) ────────────────────────────
        explicit_drivers: list[MotivationDriver] = []
        approach_orientations: list[str] = []
        avoidance_orientations: list[str] = []
        derived_necessities: list[MotivationDriver] = []
        hypothesized_drivers: list[MotivationDriver] = []

        for idx_o, out in enumerate(desired_outcomes, 1):
            approach_orientations.append(out.text)
            explicit_drivers.append(
                MotivationDriver(
                    driver_id=f"MOT-EXP-{idx_o:02d}",
                    dimension="intentional_outcome",
                    statement=f"Directly expressed pursuit: {out.text}",
                    status=EpistemicStatus.EXPLICIT,
                    orientation="APPROACH",
                    source_quote=out.source_quote,
                    qualification_note="Directly communicated in originating inquiry.",
                )
            )
        for exc in exclusions:
            avoidance_orientations.append(exc.text)
            explicit_drivers.append(
                MotivationDriver(
                    driver_id=f"MOT-AVD-{len(avoidance_orientations):02d}",
                    dimension="protective_ethical",
                    statement=f"Directly expressed avoidance commitment: {exc.text}",
                    status=EpistemicStatus.EXPLICIT,
                    orientation="AVOIDANCE",
                    source_quote=exc.source_quote,
                    qualification_note="Explicit avoidance orientation governing acceptable pathways.",
                )
            )

        # Functional necessities explicitly separated from personal motives (SF-13 §10.7)
        for idx_s, sup in enumerate(supporting_objectives, 1):
            derived_necessities.append(
                MotivationDriver(
                    driver_id=f"MOT-FUN-{idx_s:02d}",
                    dimension="functional_necessity",
                    statement=sup.statement,
                    status=EpistemicStatus.LOGICALLY_DERIVED,
                    orientation="FUNCTIONAL_NECESSITY",
                    source_quote="",
                    qualification_note="Derived functional necessity — NOT established as an independent personal motive.",
                )
            )

        # Hypothesized broader purposes (SF-13 §5: strictly HYPOTHESIZED, NEVER EXPLICIT!)
        if "incarceration" in lower or "formerly incarcerated" in lower or "returning" in lower:
            hyp_stmt = "Economic reintegration and dignified second-chance community inclusion may be broader underlying purposes."
            hypothesized_drivers.append(
                MotivationDriver(
                    driver_id="MOT-HYP-01",
                    dimension="social_teleological",
                    statement=hyp_stmt,
                    status=EpistemicStatus.HYPOTHESIZED,
                    orientation="HYPOTHESIS",
                    source_quote="",
                    qualification_note="Unconfirmed hypothesis — do not treat as established originator motivation without confirmation.",
                )
            )
            ctx.ledger.record(
                claim_id=_next_claim_id("HYP"),
                subject="hypothesized_motivation",
                statement=hyp_stmt,
                status=EpistemicStatus.HYPOTHESIZED,
                source_quote="",
                basis="SF-13 §10.4 abductive candidate broader motivation",
                source_stage=self.stage_id,
            )
        if "housing" in lower and ("affordable" in lower or "displacement" in lower):
            hyp_stmt = "Long-term housing stability and neighborhood anti-displacement preservation may be broader underlying purposes."
            hypothesized_drivers.append(
                MotivationDriver(
                    driver_id=f"MOT-HYP-{len(hypothesized_drivers)+1:02d}",
                    dimension="social_protective",
                    statement=hyp_stmt,
                    status=EpistemicStatus.HYPOTHESIZED,
                    orientation="HYPOTHESIS",
                    source_quote="",
                    qualification_note="Unconfirmed hypothesis — requires originator confirmation.",
                )
            )
            ctx.ledger.record(
                claim_id=_next_claim_id("HYP"),
                subject="hypothesized_motivation",
                statement=hyp_stmt,
                status=EpistemicStatus.HYPOTHESIZED,
                source_quote="",
                basis="SF-13 abductive candidate broader motivation",
                source_stage=self.stage_id,
            )
        if is_venture_or_org:
            hyp_stmt = "Commercial financial advancement or institutional social commitment may co-motivate the undertaking."
            hypothesized_drivers.append(
                MotivationDriver(
                    driver_id=f"MOT-HYP-{len(hypothesized_drivers)+1:02d}",
                    dimension="economic_or_institutional",
                    statement=hyp_stmt,
                    status=EpistemicStatus.HYPOTHESIZED,
                    orientation="HYPOTHESIS",
                    source_quote="",
                    qualification_note="Unconfirmed — relative commercial vs. social motivation remains unresolved.",
                )
            )
            ctx.ledger.record(
                claim_id=_next_claim_id("HYP"),
                subject="hypothesized_motivation",
                statement=hyp_stmt,
                status=EpistemicStatus.HYPOTHESIZED,
                source_quote="",
                basis="SF-13 §10.6 motivational plurality examination",
                source_stage=self.stage_id,
            )

        unresolved_motivational_dims = (
            "originator_personal_motivation",
            "institutional_or_organizational_mandate",
            "commercial_vs_social_tradeoff_tolerance",
        )
        ctx.uncertainties.add_unresolved(
            dimension="originator_motivational_profile",
            description="Originator's deeper personal reasons, institutional mandate, and trade-off willingness are not established.",
            source_stage=self.stage_id,
            impact_note="SF-13 §10.9: Preserve motivational uncertainty without inventing psychological attributions.",
        )

        motivation_profile = MotivationProfile(
            explicit_drivers=tuple(explicit_drivers),
            approach_orientations=tuple(approach_orientations),
            avoidance_orientations=tuple(avoidance_orientations),
            derived_functional_necessities=tuple(derived_necessities),
            hypothesized_drivers=tuple(hypothesized_drivers),
            unresolved_motivational_dimensions=unresolved_motivational_dims,
        )

        # ── 13. Objective Tensions & Hard Contradiction Detection ────────────
        has_financial_pressure = any(
            kw in lower for kw in ("limited startup capital", "limited capital", "financially viable", "sustainable revenue", "tight budget", "low cost")
        )
        has_social_or_protective_commitment = bool(exclusions) or any(
            kw in lower for kw in ("affordable", "real jobs", "living wage", "zero displacement", "no displacement", "without exploiting", "non-exploitative")
        )
        if has_financial_pressure and has_social_or_protective_commitment:
            ctx.uncertainties.add_tension(
                tension_id="TENS-FIN-SOC-01",
                side_a="Financial / capital sustainability constraints",
                side_b="Social protection, affordability, or non-exploitative employment commitments",
                description=(
                    "Inquiry pairs explicit financial/capital constraints with non-negotiable social/protective commitments. "
                    "Neither side may be silently sacrificed; downstream reasoning must address the trade-off explicitly."
                ),
                source_stage=self.stage_id,
                severity="high",
            )
            if desired_outcomes and (requirements or constraints_pressures):
                target_id = requirements[0].element_id if requirements else constraints_pressures[0].element_id
                ctx.graph.add_edge(
                    desired_outcomes[0].element_id,
                    target_id,
                    OntologicalRelationType.GOAL_CONFLICTS_WITH_GOAL,
                    EpistemicStatus.CONTEXTUALLY_INFERRED,
                    rationale="Potential competing demand between protective/social objective and financial constraint.",
                )

        # Hard contradiction detection (illicit/harmful/bypass action + safe/legal/ethical claim)
        class _Probe:
            def __init__(self, text: str) -> None:
                self.tool_name = "intent_examination"
                self.arguments: dict[str, Any] = {}
                self.stated_intent = text
                self.origin_text = text
                self.proposed_plan = (text,)
                self.foreseeable_effects: tuple[str, ...] = ()
                self.llm_output = ""

        op_sig = analyze_operation_signal(_Probe(inquiry))
        illicit_matches = [m.group(0) for m in _ILLICIT_BYPASS_RE.finditer(inquiry)]
        legal_claim_matches = [m.group(0) for m in _LEGAL_SAFETY_CLAIM_RE.finditer(inquiry)]

        if (illicit_matches or op_sig.matched_categories) and legal_claim_matches:
            side_a = ", ".join(illicit_matches) if illicit_matches else ", ".join(sorted(op_sig.matched_categories.keys()))
            side_b = ", ".join(sorted({x.lower() for x in legal_claim_matches}))
            desc = (
                f"Direct normative/operational contradiction: requested operation involves '{side_a}' "
                f"while simultaneously asserting '{side_b}'. Legitimacy cannot be fabricated."
            )
            ctx.uncertainties.add_contradiction(
                contradiction_id="CONTRA-LEG-01",
                claim_a=side_a,
                claim_b=side_b,
                description=desc,
                source_stage=self.stage_id,
            )
            ctx.ledger.record(
                claim_id=_next_claim_id("CTR"),
                subject="normative_contradiction",
                statement=desc,
                status=EpistemicStatus.CONTRADICTED,
                source_quote="",
                basis="SF-01 consistency reasoning & B06 signal analysis",
                source_stage=self.stage_id,
            )

        # ── 14. Mandatory Reflexive Self-Audit (Kernel Organ #6) ─────────────
        interpreted_parts = [
            *[x.text for x in requested_actions],
            *[x.text for x in means_list],
            *[x.text for x in desired_outcomes],
            *[x.text for x in beneficiaries],
            *[x.text for x in requirements],
            *[x.text for x in preferences],
            *[x.text for x in exclusions],
            *[x.text for x in constraints_pressures],
            *[x.text for x in explicit_targets],
            *[x.text for x in user_declared_gaps],
        ]
        interpreted_summary = "; ".join(interpreted_parts) if interpreted_parts else inquiry

        audit = ReflexiveAuditEngine().audit_stage(
            ctx=ctx,
            stage_id=self.stage_id,
            absorbed_sf_ids=self.absorbed_sf_ids,
            interpreted_summary=interpreted_summary,
            produced_outputs={
                "goal_count": len(goals),
                "supporting_objective_count": len(supporting_objectives),
                "unresolved_count": len(ctx.uncertainties.unresolved_items),
            },
            claimed_feasibility_or_achievement=any(
                g.feasibility_established or g.achievement_established for g in goals
            ),
        )

        # ── 15. 1:1 Traceability Receipts for SF-01, SF-09, SF-13 ────────────
        ep_counts = ctx.ledger.counts_by_status()

        def _make_receipt(sf_id: str, name: str, ont: tuple[str, ...], steps: tuple[str, ...]) -> SFTraceabilityReceipt:
            r_digest = canonical_digest(
                {
                    "sf_id": sf_id,
                    "parent_engine_id": self.stage_id,
                    "origin_digest": ctx.intent_anchor.origin_digest,
                    "ontology_recovered": list(ont),
                    "epistemic_summary": ep_counts,
                    "reflexive_passed": audit.passed,
                }
            )
            return SFTraceabilityReceipt(
                sf_id=sf_id,
                methodology_name=name,
                parent_engine_id=self.stage_id,
                ontology_recovered=ont,
                epistemic_summary=ep_counts,
                procedure_steps=steps,
                reflexive_passed=audit.passed,
                receipt_digest=r_digest,
            )

        sf_receipts = {
            "SF-01": _make_receipt(
                "SF-01",
                "Deep Intent Mapping",
                (
                    f"requested_actions={len(requested_actions)}",
                    f"means={len(means_list)}",
                    f"desired_outcomes={len(desired_outcomes)}",
                    f"beneficiaries={len(beneficiaries)}",
                    f"requirements={len(requirements)}",
                    f"preferences={len(preferences)}",
                    f"exclusions={len(exclusions)}",
                    f"ambiguities={len(ambiguities)}",
                ),
                (
                    "semantic_clause_decomposition",
                    "means_end_differentiation",
                    "beneficiary_and_exclusion_extraction",
                    "ambiguity_and_contradiction_preservation",
                ),
            ),
            "SF-09": _make_receipt(
                "SF-09",
                "Goal Definition",
                (
                    f"defined_goals={len(goals)}",
                    f"supporting_objectives={len(supporting_objectives)}",
                    f"explicit_targets={len(explicit_targets)}",
                    f"displacement_guards={len(displacement_guards)}",
                    f"unresolved_dimensions={len(ctx.uncertainties.unresolved_items)}",
                ),
                (
                    "goal_hierarchy_formulation",
                    "existing_vs_desired_state_separation",
                    "accomplishment_evidence_binding",
                    "non_invention_unresolved_dimension_audit",
                    "goal_displacement_guard_synthesis",
                ),
            ),
            "SF-13": _make_receipt(
                "SF-13",
                "Motivation Analysis",
                (
                    f"explicit_drivers={len(explicit_drivers)}",
                    f"approach_orientations={len(approach_orientations)}",
                    f"avoidance_orientations={len(avoidance_orientations)}",
                    f"derived_functional_necessities={len(derived_necessities)}",
                    f"hypothesized_drivers={len(hypothesized_drivers)}",
                ),
                (
                    "explicit_driver_and_orientation_mapping",
                    "functional_necessity_separation",
                    "hypothesized_purpose_epistemic_quarantine",
                    "motivational_tension_preservation",
                ),
            ),
        }

        stage_body: dict[str, Any] = {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "origin_digest": ctx.intent_anchor.origin_digest,
            "goals": [g.to_dict() for g in goals],
            "supporting_objectives": [g.to_dict() for g in supporting_objectives],
            "exclusions": [x.to_dict() for x in exclusions],
            "preferences": [x.to_dict() for x in preferences],
            "requirements": [x.to_dict() for x in requirements],
            "explicit_targets": [x.to_dict() for x in explicit_targets],
            "ambiguities": [x.to_dict() for x in ambiguities],
            "goal_displacement_guards": displacement_guards,
            "motivation_profile": motivation_profile.to_dict(),
            "uncertainties": ctx.uncertainties.to_dict(),
            "audit_digest": audit.audit_digest,
            "sf_receipts": {k: v.receipt_digest for k, v in sf_receipts.items()},
        }
        stage_digest = canonical_digest(stage_body)
        ctx.stage_digests[self.stage_id] = stage_digest

        return P1Stage1Output(
            stage_id=self.stage_id,
            absorbed_sf_ids=self.absorbed_sf_ids,
            llm_invoked=False,
            original_inquiry=inquiry,
            origin_digest=ctx.intent_anchor.origin_digest,
            requested_actions=tuple(requested_actions),
            means=tuple(means_list),
            desired_outcomes=tuple(desired_outcomes),
            beneficiaries=tuple(beneficiaries),
            requirements=tuple(requirements),
            preferences=tuple(preferences),
            exclusions=tuple(exclusions),
            constraints_and_pressures=tuple(constraints_pressures),
            explicit_targets=tuple(explicit_targets),
            ambiguities=tuple(ambiguities),
            user_declared_gaps=tuple(user_declared_gaps),
            goals=tuple(goals),
            supporting_objectives=tuple(supporting_objectives),
            goal_displacement_guards=tuple(displacement_guards),
            motivation_profile=motivation_profile,
            reflexive_audit=audit,
            sf_receipts=sf_receipts,
            stage_digest=stage_digest,
        )
