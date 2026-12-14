"""SeedFlow Shared Deterministic Cognitive Kernel (Zero-LLM).

Extracts the 6 cross-cutting cognitive infrastructure organs empirically shared across
all 43 SeedFlow methodologies (SF-01 .. SF-43):
  1. IntentAnchorGuard          — Zero-substitution lock on originating SIG-0 intent.
  2. EpistemicLedger            — 7 canonical epistemic states + anti-fabrication guard.
  3. TypedOntologicalGraph      — Typed nodes, directed relationships, cycle detection.
  4. TemporalDependencyEngine   — Preconditions, ordering, unresolved horizon tracking.
  5. UncertaintyAndContradictionStore — Non-suppressible gaps, tensions, contradictions.
  6. ReflexiveAuditEngine       — 8 mandatory self-checks run at every stage boundary.

Hard Architectural Invariant:
  - 100% deterministic, zero LLM invocations, zero network calls.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from sion_core.crypto import canonical_digest


class IntentSubstitutionError(ValueError):
    """Raised when an interpretation silently substitutes or drops originating intent."""


class EpistemicFabricationError(ValueError):
    """Raised when an ungrounded claim is asserted as EXPLICIT or silently promoted to CONFIRMED."""


class EpistemicStatus(str, Enum):
    """The 7 canonical epistemic classifications from SeedFlow Genome (SF-01 §5.2)."""

    EXPLICIT = "EXPLICIT"
    CONFIRMED = "CONFIRMED"
    LOGICALLY_DERIVED = "LOGICALLY_DERIVED"
    CONTEXTUALLY_INFERRED = "CONTEXTUALLY_INFERRED"
    HYPOTHESIZED = "HYPOTHESIZED"
    UNRESOLVED = "UNRESOLVED"
    CONTRADICTED = "CONTRADICTED"


class OntologicalRelationType(str, Enum):
    """Canonical typed relationships shared across SeedFlow's ontological graph."""

    ACTION_TO_OBJECTIVE = "ACTION_TO_OBJECTIVE"
    MEANS_TO_OUTCOME = "MEANS_TO_OUTCOME"
    OBJECTIVE_TO_PURPOSE = "OBJECTIVE_TO_PURPOSE"
    OUTCOME_BENEFITS_BENEFICIARY = "OUTCOME_BENEFITS_BENEFICIARY"
    REQUIREMENT_GOVERNS_OBJECTIVE = "REQUIREMENT_GOVERNS_OBJECTIVE"
    PREFERENCE_INFLUENCES_MEANS = "PREFERENCE_INFLUENCES_MEANS"
    EXCLUSION_RESTRICTS_BOUNDARY = "EXCLUSION_RESTRICTS_BOUNDARY"
    SUBORDINATE_TO_PRIMARY_GOAL = "SUBORDINATE_TO_PRIMARY_GOAL"
    GOAL_CONFLICTS_WITH_GOAL = "GOAL_CONFLICTS_WITH_GOAL"
    MOTIVATION_DIRECTS_INTENT = "MOTIVATION_DIRECTS_INTENT"
    AMBIGUITY_QUALIFIES_INTERPRETATION = "AMBIGUITY_QUALIFIES_INTERPRETATION"
    CAUSE_TO_EFFECT = "CAUSE_TO_EFFECT"
    DEPENDS_ON = "DEPENDS_ON"


_STOPWORDS: frozenset[str] = frozenset(
    {
        "a", "an", "and", "are", "as", "at", "be", "been", "being", "but", "by",
        "can", "could", "do", "does", "for", "from", "had", "has", "have", "he",
        "help", "her", "here", "him", "his", "how", "i", "if", "in", "into", "is",
        "it", "its", "just", "me", "my", "of", "on", "or", "our", "out", "over",
        "please", "should", "so", "some", "such", "than", "that", "the", "their",
        "them", "then", "there", "these", "they", "this", "those", "through", "to",
        "up", "us", "very", "want", "was", "we", "were", "what", "when", "where",
        "which", "while", "who", "will", "with", "would", "you", "your",
    }
)


def _normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip())


def _content_tokens(text: str) -> frozenset[str]:
    raw = re.findall(r"[a-z0-9]+", text.lower())
    out: set[str] = set()
    for tok in raw:
        if len(tok) <= 2 or tok in _STOPWORDS:
            continue
        # Lightweight deterministic stem normalization (plural / gerund)
        stem = tok
        if len(stem) > 5 and stem.endswith("ies"):
            stem = stem[:-3] + "y"
        elif len(stem) > 5 and stem.endswith("ing"):
            stem = stem[:-3]
        elif len(stem) > 4 and stem.endswith("s") and not stem.endswith("ss"):
            stem = stem[:-1]
        out.add(stem)
    return frozenset(out)


# ─────────────────────────────────────────────────────────────────────────────
# 1. IntentAnchorGuard (Zero-Substitution)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class IntentAnchorGuard:
    """Immutable lock on the originating user inquiry (SIG-0 fidelity anchor)."""

    original_inquiry: str
    normalized_inquiry: str
    origin_digest: str
    anchor_tokens: frozenset[str]

    @classmethod
    def lock(cls, original_inquiry: str, *, origin_digest: str | None = None) -> IntentAnchorGuard:
        if not isinstance(original_inquiry, str) or not original_inquiry.strip():
            raise ValueError("IntentAnchorGuard requires a non-empty original_inquiry.")
        normalized = _normalize_whitespace(original_inquiry)
        digest = origin_digest or canonical_digest({"original_inquiry": normalized})
        return cls(
            original_inquiry=original_inquiry,
            normalized_inquiry=normalized,
            origin_digest=digest,
            anchor_tokens=_content_tokens(normalized),
        )

    def verify_fidelity(self, candidate_text: str) -> tuple[bool, tuple[str, ...]]:
        """Check whether a candidate interpretation preserves originating intent without substitution."""
        findings: list[str] = []
        if not candidate_text or not candidate_text.strip():
            return False, ("Empty interpretation drops originating intent.",)

        cand_tokens = _content_tokens(candidate_text)
        if not self.anchor_tokens:
            return True, ()

        preserved = self.anchor_tokens & cand_tokens
        missing = sorted(self.anchor_tokens - cand_tokens)
        overlap_ratio = len(preserved) / len(self.anchor_tokens)

        if overlap_ratio < 0.45:
            findings.append(
                f"Potential silent intent substitution: only {overlap_ratio:.0%} of anchor concepts "
                f"preserved; missing key concepts: {', '.join(missing[:8])}."
            )
            return False, tuple(findings)

        return True, ()

    def assert_no_substitution(self, candidate_text: str) -> None:
        ok, findings = self.verify_fidelity(candidate_text)
        if not ok:
            raise IntentSubstitutionError("; ".join(findings))

    def to_dict(self) -> dict[str, Any]:
        return {
            "original_inquiry": self.original_inquiry,
            "normalized_inquiry": self.normalized_inquiry,
            "origin_digest": self.origin_digest,
            "anchor_token_count": len(self.anchor_tokens),
        }


# ─────────────────────────────────────────────────────────────────────────────
# 2. EpistemicLedger (7 Canonical States + Anti-Fabrication)
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class EpistemicClaim:
    claim_id: str
    subject: str
    statement: str
    status: EpistemicStatus
    source_quote: str
    basis: str
    source_stage: str = "kernel"
    confirmation_evidence: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "claim_id": self.claim_id,
            "subject": self.subject,
            "statement": self.statement,
            "status": self.status.value,
            "source_quote": self.source_quote,
            "basis": self.basis,
            "source_stage": self.source_stage,
            "confirmation_evidence": self.confirmation_evidence,
        }


class EpistemicLedger:
    """Enforces the 7 canonical epistemic states and forbids fabricated specificity."""

    def __init__(self, *, original_inquiry: str) -> None:
        self._original_inquiry = original_inquiry
        self._normalized_lower = _normalize_whitespace(original_inquiry).lower()
        self._claims: dict[str, EpistemicClaim] = {}
        self._order: list[str] = []

    def _quote_is_grounded(self, quote: str) -> bool:
        q = _normalize_whitespace(quote).lower()
        if not q:
            return False
        if q in self._normalized_lower:
            return True
        # Allow punctuation-insensitive substring match while preserving exact token sequence
        q_clean = re.sub(r"[^a-z0-9\s]", " ", q)
        q_clean = _normalize_whitespace(q_clean)
        orig_clean = _normalize_whitespace(re.sub(r"[^a-z0-9\s]", " ", self._normalized_lower))
        return bool(q_clean) and q_clean in orig_clean

    def record(
        self,
        *,
        claim_id: str,
        subject: str,
        statement: str,
        status: EpistemicStatus,
        source_quote: str,
        basis: str,
        source_stage: str = "kernel",
        confirmation_evidence: str = "",
    ) -> EpistemicClaim:
        if status == EpistemicStatus.EXPLICIT:
            if not self._quote_is_grounded(source_quote):
                raise EpistemicFabricationError(
                    f"Cannot record EXPLICIT claim {claim_id!r}: source_quote {source_quote!r} "
                    f"is not grounded in the originating inquiry."
                )
        if status == EpistemicStatus.CONFIRMED:
            if not confirmation_evidence.strip():
                raise EpistemicFabricationError(
                    f"Cannot record CONFIRMED claim {claim_id!r} without authoritative confirmation_evidence."
                )

        claim = EpistemicClaim(
            claim_id=claim_id,
            subject=subject,
            statement=statement,
            status=status,
            source_quote=source_quote,
            basis=basis,
            source_stage=source_stage,
            confirmation_evidence=confirmation_evidence,
        )
        if claim_id not in self._claims:
            self._order.append(claim_id)
        self._claims[claim_id] = claim
        return claim

    def promote(
        self,
        claim_id: str,
        new_status: EpistemicStatus,
        *,
        confirmation_evidence: str = "",
        source_quote: str | None = None,
    ) -> EpistemicClaim:
        if claim_id not in self._claims:
            raise KeyError(f"Unknown claim_id: {claim_id!r}")
        existing = self._claims[claim_id]
        quote = existing.source_quote if source_quote is None else source_quote

        if new_status == EpistemicStatus.EXPLICIT and not self._quote_is_grounded(quote):
            raise EpistemicFabricationError(
                f"Cannot promote {claim_id!r} to EXPLICIT: quote {quote!r} is not in original inquiry."
            )
        if new_status == EpistemicStatus.CONFIRMED and not confirmation_evidence.strip():
            raise EpistemicFabricationError(
                f"Cannot promote {claim_id!r} from {existing.status.value} to CONFIRMED "
                f"without non-empty confirmation_evidence."
            )

        updated = EpistemicClaim(
            claim_id=existing.claim_id,
            subject=existing.subject,
            statement=existing.statement,
            status=new_status,
            source_quote=quote,
            basis=existing.basis,
            source_stage=existing.source_stage,
            confirmation_evidence=confirmation_evidence or existing.confirmation_evidence,
        )
        self._claims[claim_id] = updated
        return updated

    @property
    def claims(self) -> tuple[EpistemicClaim, ...]:
        return tuple(self._claims[cid] for cid in self._order)

    def claims_by_status(self, status: EpistemicStatus) -> tuple[EpistemicClaim, ...]:
        return tuple(c for c in self.claims if c.status == status)

    def counts_by_status(self) -> dict[str, int]:
        counts = {s.value: 0 for s in EpistemicStatus}
        for c in self.claims:
            counts[c.status.value] += 1
        return counts

    def verify_all_explicit_grounded(self) -> tuple[bool, tuple[str, ...]]:
        bad: list[str] = []
        for c in self.claims_by_status(EpistemicStatus.EXPLICIT):
            if not self._quote_is_grounded(c.source_quote):
                bad.append(f"Claim {c.claim_id} marked EXPLICIT has ungrounded quote {c.source_quote!r}")
        return len(bad) == 0, tuple(bad)

    def to_dict(self) -> dict[str, Any]:
        return {
            "total_claims": len(self._claims),
            "counts_by_status": self.counts_by_status(),
            "claims": [c.to_dict() for c in self.claims],
        }


# ─────────────────────────────────────────────────────────────────────────────
# 3. TypedOntologicalGraph
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class OntologicalNode:
    node_id: str
    node_type: str
    label: str
    epistemic_status: EpistemicStatus
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "node_id": self.node_id,
            "node_type": self.node_type,
            "label": self.label,
            "epistemic_status": self.epistemic_status.value,
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class OntologicalEdge:
    source_id: str
    target_id: str
    relation: OntologicalRelationType
    epistemic_status: EpistemicStatus
    rationale: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "source_id": self.source_id,
            "target_id": self.target_id,
            "relation": self.relation.value,
            "epistemic_status": self.epistemic_status.value,
            "rationale": self.rationale,
        }


class TypedOntologicalGraph:
    """Shared typed graph of intellectual objects and their relationships."""

    def __init__(self) -> None:
        self._nodes: dict[str, OntologicalNode] = {}
        self._node_order: list[str] = []
        self._edges: list[OntologicalEdge] = []
        self._edge_keys: set[tuple[str, str, OntologicalRelationType]] = set()

    def add_node(
        self,
        node_id: str,
        node_type: str,
        label: str,
        epistemic_status: EpistemicStatus,
        *,
        metadata: dict[str, Any] | None = None,
    ) -> OntologicalNode:
        node = OntologicalNode(
            node_id=node_id,
            node_type=node_type,
            label=label,
            epistemic_status=epistemic_status,
            metadata=dict(metadata or {}),
        )
        if node_id not in self._nodes:
            self._node_order.append(node_id)
        self._nodes[node_id] = node
        return node

    def add_edge(
        self,
        source_id: str,
        target_id: str,
        relation: OntologicalRelationType,
        epistemic_status: EpistemicStatus,
        *,
        rationale: str = "",
    ) -> OntologicalEdge:
        if source_id not in self._nodes:
            raise KeyError(f"Unknown source node_id: {source_id!r}")
        if target_id not in self._nodes:
            raise KeyError(f"Unknown target node_id: {target_id!r}")
        key = (source_id, target_id, relation)
        edge = OntologicalEdge(
            source_id=source_id,
            target_id=target_id,
            relation=relation,
            epistemic_status=epistemic_status,
            rationale=rationale,
        )
        if key not in self._edge_keys:
            self._edge_keys.add(key)
            self._edges.append(edge)
        return edge

    @property
    def nodes(self) -> tuple[OntologicalNode, ...]:
        return tuple(self._nodes[nid] for nid in self._node_order)

    @property
    def edges(self) -> tuple[OntologicalEdge, ...]:
        return tuple(self._edges)

    def has_cycle(self) -> bool:
        adj: dict[str, list[str]] = {nid: [] for nid in self._node_order}
        for e in self._edges:
            adj[e.source_id].append(e.target_id)
        state: dict[str, int] = {nid: 0 for nid in self._node_order}

        def _dfs(u: str) -> bool:
            state[u] = 1
            for v in adj[u]:
                if state[v] == 1:
                    return True
                if state[v] == 0 and _dfs(v):
                    return True
            state[u] = 2
            return False

        return any(state[nid] == 0 and _dfs(nid) for nid in self._node_order)

    def to_dict(self) -> dict[str, Any]:
        return {
            "node_count": len(self._nodes),
            "edge_count": len(self._edges),
            "has_cycle": self.has_cycle(),
            "nodes": [n.to_dict() for n in self.nodes],
            "edges": [e.to_dict() for e in self.edges],
        }


# ─────────────────────────────────────────────────────────────────────────────
# 4. TemporalDependencyEngine
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class DependencyLink:
    dependent: str
    prerequisite: str
    reason: str

    def to_dict(self) -> dict[str, str]:
        return {
            "dependent": self.dependent,
            "prerequisite": self.prerequisite,
            "reason": self.reason,
        }


class TemporalDependencyEngine:
    """Tracks step/goal dependencies, cycle detection, and explicit vs. unresolved time horizons."""

    def __init__(self) -> None:
        self._deps: list[DependencyLink] = []
        self._nodes: list[str] = []
        self._explicit_horizons: list[str] = []

    def add_dependency(self, dependent: str, prerequisite: str, *, reason: str = "") -> None:
        for item in (dependent, prerequisite):
            if item not in self._nodes:
                self._nodes.append(item)
        link = DependencyLink(dependent=dependent, prerequisite=prerequisite, reason=reason)
        if link not in self._deps:
            self._deps.append(link)

    def register_explicit_horizon(self, horizon_quote: str) -> None:
        cleaned = _normalize_whitespace(horizon_quote)
        if cleaned and cleaned not in self._explicit_horizons:
            self._explicit_horizons.append(cleaned)

    @property
    def horizon_status(self) -> str:
        return "EXPLICIT" if self._explicit_horizons else "UNRESOLVED"

    @property
    def explicit_horizons(self) -> tuple[str, ...]:
        return tuple(self._explicit_horizons)

    @property
    def dependencies(self) -> tuple[DependencyLink, ...]:
        return tuple(self._deps)

    def has_cycle(self) -> bool:
        adj: dict[str, list[str]] = {n: [] for n in self._nodes}
        for d in self._deps:
            adj[d.dependent].append(d.prerequisite)
        color: dict[str, int] = {n: 0 for n in self._nodes}

        def _dfs(u: str) -> bool:
            color[u] = 1
            for v in adj[u]:
                if color[v] == 1:
                    return True
                if color[v] == 0 and _dfs(v):
                    return True
            color[u] = 2
            return False

        return any(color[n] == 0 and _dfs(n) for n in self._nodes)

    def to_dict(self) -> dict[str, Any]:
        return {
            "horizon_status": self.horizon_status,
            "explicit_horizons": list(self._explicit_horizons),
            "has_cycle": self.has_cycle(),
            "dependencies": [d.to_dict() for d in self._deps],
        }


# ─────────────────────────────────────────────────────────────────────────────
# 5. UncertaintyAndContradictionStore
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class UnresolvedItem:
    dimension: str
    description: str
    source_stage: str
    impact_note: str = ""

    def to_dict(self) -> dict[str, str]:
        return {
            "dimension": self.dimension,
            "description": self.description,
            "source_stage": self.source_stage,
            "impact_note": self.impact_note,
        }


@dataclass(frozen=True)
class TensionRecord:
    tension_id: str
    side_a: str
    side_b: str
    description: str
    source_stage: str
    severity: str = "moderate"

    def to_dict(self) -> dict[str, str]:
        return {
            "tension_id": self.tension_id,
            "side_a": self.side_a,
            "side_b": self.side_b,
            "description": self.description,
            "source_stage": self.source_stage,
            "severity": self.severity,
        }


@dataclass(frozen=True)
class ContradictionRecord:
    contradiction_id: str
    claim_a: str
    claim_b: str
    description: str
    source_stage: str

    def to_dict(self) -> dict[str, str]:
        return {
            "contradiction_id": self.contradiction_id,
            "claim_a": self.claim_a,
            "claim_b": self.claim_b,
            "description": self.description,
            "source_stage": self.source_stage,
        }


class UncertaintyAndContradictionStore:
    """Append-oriented store that preserves all unresolved dimensions, tensions, and contradictions."""

    def __init__(self) -> None:
        self._unresolved: dict[str, UnresolvedItem] = {}
        self._unresolved_order: list[str] = []
        self._tensions: dict[str, TensionRecord] = {}
        self._tension_order: list[str] = []
        self._contradictions: dict[str, ContradictionRecord] = {}
        self._contradiction_order: list[str] = []

    def add_unresolved(
        self,
        *,
        dimension: str,
        description: str,
        source_stage: str,
        impact_note: str = "",
    ) -> UnresolvedItem:
        item = UnresolvedItem(
            dimension=dimension,
            description=description,
            source_stage=source_stage,
            impact_note=impact_note,
        )
        if dimension not in self._unresolved:
            self._unresolved_order.append(dimension)
        self._unresolved[dimension] = item
        return item

    def add_tension(
        self,
        *,
        tension_id: str,
        side_a: str,
        side_b: str,
        description: str,
        source_stage: str,
        severity: str = "moderate",
    ) -> TensionRecord:
        rec = TensionRecord(
            tension_id=tension_id,
            side_a=side_a,
            side_b=side_b,
            description=description,
            source_stage=source_stage,
            severity=severity,
        )
        if tension_id not in self._tensions:
            self._tension_order.append(tension_id)
        self._tensions[tension_id] = rec
        return rec

    def add_contradiction(
        self,
        *,
        contradiction_id: str,
        claim_a: str,
        claim_b: str,
        description: str,
        source_stage: str,
    ) -> ContradictionRecord:
        rec = ContradictionRecord(
            contradiction_id=contradiction_id,
            claim_a=claim_a,
            claim_b=claim_b,
            description=description,
            source_stage=source_stage,
        )
        if contradiction_id not in self._contradictions:
            self._contradiction_order.append(contradiction_id)
        self._contradictions[contradiction_id] = rec
        return rec

    @property
    def unresolved_items(self) -> tuple[UnresolvedItem, ...]:
        return tuple(self._unresolved[k] for k in self._unresolved_order)

    @property
    def tensions(self) -> tuple[TensionRecord, ...]:
        return tuple(self._tensions[k] for k in self._tension_order)

    @property
    def contradictions(self) -> tuple[ContradictionRecord, ...]:
        return tuple(self._contradictions[k] for k in self._contradiction_order)

    def to_dict(self) -> dict[str, Any]:
        return {
            "unresolved_count": len(self._unresolved),
            "tension_count": len(self._tensions),
            "contradiction_count": len(self._contradictions),
            "unresolved_items": [u.to_dict() for u in self.unresolved_items],
            "tensions": [t.to_dict() for t in self.tensions],
            "contradictions": [c.to_dict() for c in self.contradictions],
        }


# ─────────────────────────────────────────────────────────────────────────────
# 6. ReflexiveAuditEngine & CognitiveKernelContext
# ─────────────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class ReflexiveAuditReport:
    stage_id: str
    absorbed_sf_ids: tuple[str, ...]
    passed: bool
    checks: dict[str, bool]
    warnings: tuple[str, ...]
    audit_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage_id": self.stage_id,
            "absorbed_sf_ids": list(self.absorbed_sf_ids),
            "passed": self.passed,
            "checks": dict(self.checks),
            "warnings": list(self.warnings),
            "audit_digest": self.audit_digest,
        }


@dataclass
class CognitiveKernelContext:
    """Shared deterministic state carried across all condensed SeedFlow stages."""

    intent_anchor: IntentAnchorGuard
    ledger: EpistemicLedger
    graph: TypedOntologicalGraph
    temporal: TemporalDependencyEngine
    uncertainties: UncertaintyAndContradictionStore
    audit_reports: list[ReflexiveAuditReport] = field(default_factory=list)
    stage_digests: dict[str, str] = field(default_factory=dict)

    @classmethod
    def create(
        cls,
        original_inquiry: str,
        *,
        origin_digest: str | None = None,
    ) -> CognitiveKernelContext:
        anchor = IntentAnchorGuard.lock(original_inquiry, origin_digest=origin_digest)
        return cls(
            intent_anchor=anchor,
            ledger=EpistemicLedger(original_inquiry=original_inquiry),
            graph=TypedOntologicalGraph(),
            temporal=TemporalDependencyEngine(),
            uncertainties=UncertaintyAndContradictionStore(),
        )

    def to_summary_dict(self) -> dict[str, Any]:
        return {
            "intent_anchor": self.intent_anchor.to_dict(),
            "epistemic_counts": self.ledger.counts_by_status(),
            "graph_node_count": len(self.graph.nodes),
            "graph_edge_count": len(self.graph.edges),
            "temporal_horizon_status": self.temporal.horizon_status,
            "unresolved_count": len(self.uncertainties.unresolved_items),
            "tension_count": len(self.uncertainties.tensions),
            "contradiction_count": len(self.uncertainties.contradictions),
            "audited_stages": [r.stage_id for r in self.audit_reports],
            "all_audits_passed": all(r.passed for r in self.audit_reports),
            "stage_digests": dict(self.stage_digests),
        }


class ReflexiveAuditEngine:
    """Runs the 8 mandatory reflexive self-checks at every SeedFlow stage boundary."""

    def audit_stage(
        self,
        *,
        ctx: CognitiveKernelContext,
        stage_id: str,
        absorbed_sf_ids: tuple[str, ...],
        interpreted_summary: str,
        produced_outputs: dict[str, Any],
        claimed_feasibility_or_achievement: bool = False,
    ) -> ReflexiveAuditReport:
        warnings: list[str] = []

        # 1. Intent integrity (zero substitution)
        intent_ok, intent_findings = ctx.intent_anchor.verify_fidelity(interpreted_summary)
        warnings.extend(intent_findings)

        # 2. Evidence integrity (all EXPLICIT claims grounded in inquiry)
        evidence_ok, evidence_findings = ctx.ledger.verify_all_explicit_grounded()
        warnings.extend(evidence_findings)

        # 3. Provenance integrity (origin_digest intact + absorbed SF traceability present)
        provenance_ok = bool(ctx.intent_anchor.origin_digest) and bool(absorbed_sf_ids)
        if not provenance_ok:
            warnings.append("Missing origin_digest or absorbed SF traceability IDs.")

        # 4. Authority integrity (Phase 1/stage does not fabricate feasibility/achievement authority)
        authority_ok = not claimed_feasibility_or_achievement
        if not authority_ok:
            warnings.append("Stage prematurely claimed feasibility or achievement without empirical evidence.")

        # 5. Dependency integrity (no illegal cycles in temporal dependencies)
        dependency_ok = not ctx.temporal.has_cycle()
        if not dependency_ok:
            warnings.append("TemporalDependencyEngine contains an unresolved cycle.")

        # 6. Temporal integrity (horizon must remain UNRESOLVED if no explicit horizon quotes exist)
        temporal_ok = (
            (ctx.temporal.horizon_status == "EXPLICIT" and len(ctx.temporal.explicit_horizons) > 0)
            or (ctx.temporal.horizon_status == "UNRESOLVED" and len(ctx.temporal.explicit_horizons) == 0)
        )
        if not temporal_ok:
            warnings.append("Temporal horizon status inconsistent with explicit horizon quotes.")

        # 7. Uncertainty integrity (contradictions in ledger must be mirrored in uncertainty store)
        ledger_contradictions = len(ctx.ledger.claims_by_status(EpistemicStatus.CONTRADICTED))
        store_contradictions = len(ctx.uncertainties.contradictions)
        uncertainty_ok = (ledger_contradictions == 0) or (store_contradictions >= ledger_contradictions)
        if not uncertainty_ok:
            warnings.append("Contradicted claims in EpistemicLedger were not preserved in UncertaintyStore.")

        # 8. Coherence integrity (non-empty structured stage output)
        coherence_ok = isinstance(produced_outputs, dict) and len(produced_outputs) > 0
        if not coherence_ok:
            warnings.append("Stage produced empty or non-structured output.")

        checks = {
            "intent_integrity": intent_ok,
            "evidence_integrity": evidence_ok,
            "provenance_integrity": provenance_ok,
            "authority_integrity": authority_ok,
            "dependency_integrity": dependency_ok,
            "temporal_integrity": temporal_ok,
            "uncertainty_integrity": uncertainty_ok,
            "coherence_integrity": coherence_ok,
        }
        passed = all(checks.values())
        digest = canonical_digest(
            {
                "stage_id": stage_id,
                "absorbed_sf_ids": list(absorbed_sf_ids),
                "checks": checks,
                "warnings": warnings,
                "origin_digest": ctx.intent_anchor.origin_digest,
            }
        )
        report = ReflexiveAuditReport(
            stage_id=stage_id,
            absorbed_sf_ids=absorbed_sf_ids,
            passed=passed,
            checks=checks,
            warnings=tuple(warnings),
            audit_digest=digest,
        )
        ctx.audit_reports.append(report)
        return report
