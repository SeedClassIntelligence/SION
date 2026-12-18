"""SCIA Module 5 (FORGE C24) — Passive Dual-Domain Griot Engine (SIG-7).

Founder-Ratified Placement & Architecture (William Darnell Jernigan IV — 2026-12-18):
  - Canonical Identity: Griot Engine — passive cross-cutting Memory + Evolution subsystem
    anchored at SIG-7 inside MemorySystemOrgan (zero 10th harness).
  - Purpose: Anti-erasure context-continuity intelligence preserving "the why and who beneath
    the what" — human, cultural, genealogical, historical, and contributor-centered meaning
    that structured memory alone cannot retain.
  - Three-Way Memory Division:
      * Regenerative Memory -> "What does SCIA know?"
      * Lineage Tree        -> "Where did it come from?" (SIG-0 -> SIG-7 ancestry)
      * Griot Engine        -> "Who carried it, under what circumstances, what does it mean
                                in human/cultural context, and what breaks if stripped?"
  - One Passive Engine, Two Lifecycle Faces:
      1. Memory Face    (preserve_context / reconstruct_context): preserves & reconstructs
         contextual meaning from Regenerative Memory + Lineage Tree + Original Seed attribution.
      2. Evolution Face (transmit_evolution_context -> GriotContextPackage): passively
         transmits preserved context BEFORE offline S9 ACES RM/DataCraft, H06 Auto-MIKH,
         and future S10 Cognitive Reconstitution so evolution is never culturally blind.
  - Strict Passive Boundary Law:
      * NEVER autonomous, NEVER a planner, NEVER a tool executor, NEVER a governance authority,
        NEVER invokes LLMs, NEVER fabricates empirical truth from narrative.
      * Preserves explicit 8-category epistemic distinctions (Narrative != Verified Fact).
      * Append-only: history is never erased, it is lineage.
"""
from __future__ import annotations

import base64
import secrets
import threading
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Mapping

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, canonical_digest
from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.contracts import (
    H00_MASTER_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    H08_EXECUTION_COMPONENT,
    S7_SRT1_COMPONENT,
    S8_MEMORY_COMPONENT,
)
from sion_core.runtime.system_specs import (
    OFFLINE_S9_METABOLISM_SERVICE,
    enforce_state_access,
    validate_artifact_registration,
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ── Griot Exceptions (Non-Retryable Architectural / Anti-Erasure Violations) ─


class GriotError(RuntimeError):
    """Base error raised by the passive Griot Engine."""


class GriotAntiErasureError(PermissionError, GriotError):
    """Raised on any attempt to erase history, strip contributor attribution, or overwrite primordial truths."""


class GriotValidationError(ValueError, GriotError):
    """Raised on invalid epistemic classification, malformed records, NUL injection, or forged signatures."""


class GriotAccessError(PermissionError, GriotError):
    """Raised when an unauthorized caller attempts to query or mutate Griot."""


def _reject_nul_and_validate_str(field_name: str, value: Any, *, allow_empty: bool = False, exc_cls: type[Exception] = GriotValidationError) -> str:
    if not isinstance(value, str):
        raise exc_cls(f"Griot field {field_name!r} must be a string (got {type(value).__name__}).")
    if "\x00" in value:
        raise GriotValidationError(f"Griot rejected NUL-byte injection in field {field_name!r}.")
    if not allow_empty and not value.strip():
        raise exc_cls(f"Griot field {field_name!r} must be non-empty.")
    return value


def _reject_untrimmed_or_control_chars(field_name: str, value: Any, *, exc_cls: type[Exception]) -> str:
    if not isinstance(value, str) or not value:
        raise exc_cls(f"Griot field {field_name!r} must be a non-empty string.")
    if value != value.strip() or any(ord(ch) < 32 or ord(ch) == 127 for ch in value):
        raise exc_cls(f"Griot rejected untrimmed or control-character {field_name!r}: {value!r}.")
    return value


# ── Canonical Constants & 8-Category Epistemic Honesty ──────────────────────

GRIOT_EPISTEMIC_CATEGORIES: frozenset[str] = frozenset(
    {
        "verified_event",
        "contributor_testimony",
        "oral_history",
        "cultural_interpretation",
        "memory",
        "inference",
        "tradition",
        "documented_record",
    }
)

# ONLY these two categories (when backed by verified evidence/lineage) qualify as empirical record claims;
# narrative/testimony/tradition/interpretation enrich context WITHOUT claiming verified empirical proof!
GRIOT_EMPIRICAL_CATEGORIES: frozenset[str] = frozenset({"verified_event", "documented_record"})

GRIOT_PRIMORDIAL_CATEGORIES: frozenset[str] = frozenset(
    {"identity", "anti_erasure", "covenant", "evolution_fidelity", "architectural"}
)

GRIOT_CANONICAL_PRIMORDIAL_IDS: frozenset[str] = frozenset({"PST-001", "PST-002", "PST-003", "PST-004"})

GRIOT_AUTHORIZED_TRANSMISSION_CONSUMERS: frozenset[str] = frozenset(
    {
        H00_MASTER_COMPONENT,
        H06_SEEDLINK_COMPONENT,
        H07_EXPERT_RUNTIME_COMPONENT,
        H08_EXECUTION_COMPONENT,
        S7_SRT1_COMPONENT,
        S8_MEMORY_COMPONENT,
        OFFLINE_S9_METABOLISM_SERVICE,
        "sion.offline.s10_cognitive_reconstitution",
    }
)


# ── Immutable Griot Data Structures ─────────────────────────────────────────


@dataclass(frozen=True)
class PrimordialSeedTruth:
    """Immutable bedrock principle of Origin, Identity, Purpose & Anti-Erasure."""

    truth_id: str
    category: str  # identity | anti_erasure | covenant | evolution_fidelity | architectural
    statement: str
    origin_seed_id: str
    creator_id: str
    anchored_at: str
    immutable: bool = True

    def validate(self) -> None:
        if type(self.immutable) is not bool or self.immutable is not True:
            raise GriotAntiErasureError("PrimordialSeedTruth MUST set immutable=True (strict boolean).")
        _reject_untrimmed_or_control_chars("truth_id", self.truth_id, exc_cls=GriotValidationError)
        _reject_nul_and_validate_str("statement", self.statement)
        if self.category not in GRIOT_PRIMORDIAL_CATEGORIES:
            raise GriotValidationError(
                f"Invalid PrimordialSeedTruth category {self.category!r}; "
                f"allowed={sorted(GRIOT_PRIMORDIAL_CATEGORIES)}."
            )
        _reject_nul_and_validate_str("origin_seed_id", self.origin_seed_id, exc_cls=GriotAntiErasureError)
        _reject_nul_and_validate_str("creator_id", self.creator_id, exc_cls=GriotAntiErasureError)
        _reject_nul_and_validate_str("anchored_at", self.anchored_at)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "PrimordialSeedTruth":
        if not isinstance(data, dict):
            raise GriotValidationError("PrimordialSeedTruth data must be a dict.")
        try:
            imm = data.get("immutable", True)
            if type(imm) is not bool:
                raise GriotAntiErasureError("PrimordialSeedTruth.immutable must be a strict bool.")
            obj = cls(
                truth_id=data["truth_id"],
                category=data["category"],
                statement=data["statement"],
                origin_seed_id=data["origin_seed_id"],
                creator_id=data["creator_id"],
                anchored_at=data["anchored_at"],
                immutable=imm,
            )
        except (KeyError, TypeError) as exc:
            raise GriotValidationError(f"Malformed PrimordialSeedTruth payload: {exc}") from exc
        obj.validate()
        return obj


@dataclass(frozen=True)
class GriotPerspective:
    """One preserved contributor or community perspective (prevents flattening contradictions)."""

    holder_id: str
    holder_role: str  # e.g., community_elder | lived_experience | practitioner | institutional_research | creator
    epistemic_category: str
    viewpoint: str
    cultural_or_lived_context: str

    def validate(self) -> None:
        _reject_nul_and_validate_str("holder_id", self.holder_id, exc_cls=GriotAntiErasureError)
        _reject_nul_and_validate_str("holder_role", self.holder_role, exc_cls=GriotAntiErasureError)
        if self.epistemic_category not in GRIOT_EPISTEMIC_CATEGORIES:
            raise GriotValidationError(
                f"Invalid GriotPerspective epistemic_category {self.epistemic_category!r}; "
                f"must be one of {sorted(GRIOT_EPISTEMIC_CATEGORIES)}."
            )
        _reject_nul_and_validate_str("viewpoint", self.viewpoint)
        _reject_nul_and_validate_str("cultural_or_lived_context", self.cultural_or_lived_context)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "GriotPerspective":
        if not isinstance(data, dict):
            raise GriotValidationError("GriotPerspective payload must be a dict.")
        try:
            obj = cls(
                holder_id=data["holder_id"],
                holder_role=data["holder_role"],
                epistemic_category=data["epistemic_category"],
                viewpoint=data["viewpoint"],
                cultural_or_lived_context=data["cultural_or_lived_context"],
            )
        except (KeyError, TypeError) as exc:
            raise GriotValidationError(f"Malformed GriotPerspective payload: {exc}") from exc
        obj.validate()
        return obj


@dataclass(frozen=True)
class ConceptLineagePath:
    """Append-only evolution lineage for a concept, wisdom thread, or practice across missions."""

    concept_id: str
    concept_name: str
    origin_seed_id: str
    evolution_steps: tuple[Mapping[str, Any], ...]
    current_embodiment: str
    lineage_strength: float
    preserved_warning_notes: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "concept_id": self.concept_id,
            "concept_name": self.concept_name,
            "origin_seed_id": self.origin_seed_id,
            "evolution_steps": [dict(s) for s in self.evolution_steps],
            "current_embodiment": self.current_embodiment,
            "lineage_strength": self.lineage_strength,
            "preserved_warning_notes": list(self.preserved_warning_notes),
        }


@dataclass(frozen=True)
class GriotNarrativeRecord:
    """Ed25519 SIG-7 anchored narrative/contextual record preserving the 'who' and 'why' beneath the 'what'."""

    record_id: str
    mission_id: str
    domains: tuple[str, ...]
    origin_seed_id: str
    creator_id: str
    creator_display_name: str
    contributor_context: str
    origin_circumstances: str
    cultural_and_narrative_meaning: str
    epistemic_category: str
    is_empirical_fact: bool
    preserved_perspectives: tuple[GriotPerspective, ...]
    decontextualization_warnings: tuple[str, ...]
    linked_regenerative_record_ids: tuple[str, ...]
    lineage_sig_chain: tuple[str, ...]
    signature_anchor_id: str | None
    sig_id: str
    content_digest: str
    signing_key_id: str
    signer_public_key_b64: str
    signature_b64: str
    recorded_at: str
    concept_names: tuple[str, ...] = ()
    sig_stage: str = "SIG-7"
    artifact_type: str = "GriotNarrativeRecord"

    def signing_payload(self) -> dict[str, Any]:
        return {
            "record_id": self.record_id,
            "mission_id": self.mission_id,
            "domains": list(self.domains),
            "concept_names": list(self.concept_names),
            "origin_seed_id": self.origin_seed_id,
            "creator_id": self.creator_id,
            "creator_display_name": self.creator_display_name,
            "contributor_context": self.contributor_context,
            "origin_circumstances": self.origin_circumstances,
            "cultural_and_narrative_meaning": self.cultural_and_narrative_meaning,
            "epistemic_category": self.epistemic_category,
            "is_empirical_fact": self.is_empirical_fact,
            "preserved_perspectives": [p.to_dict() for p in self.preserved_perspectives],
            "decontextualization_warnings": list(self.decontextualization_warnings),
            "linked_regenerative_record_ids": list(self.linked_regenerative_record_ids),
            "lineage_sig_chain": list(self.lineage_sig_chain),
            "signature_anchor_id": self.signature_anchor_id,
            "sig_id": self.sig_id,
            "sig_stage": self.sig_stage,
            "recorded_at": self.recorded_at,
        }

    def to_dict(self) -> dict[str, Any]:
        d = self.signing_payload()
        d["content_digest"] = self.content_digest
        d["signing_key_id"] = self.signing_key_id
        d["signer_public_key_b64"] = self.signer_public_key_b64
        d["signature_b64"] = self.signature_b64
        d["artifact_type"] = self.artifact_type
        # Backwards-compatible convenience aliases for storage / inspection callers
        d["wisdom_id"] = self.record_id
        d["narrative_summary"] = self.cultural_and_narrative_meaning
        return d

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "GriotNarrativeRecord":
        if not isinstance(data, dict):
            raise GriotValidationError("GriotNarrativeRecord payload must be a dict.")
        try:
            raw_emp = data["is_empirical_fact"]
            if type(raw_emp) is not bool:
                raise GriotValidationError(
                    f"GriotNarrativeRecord.is_empirical_fact must be a strict bool (got {type(raw_emp).__name__})."
                )
            perspectives = tuple(
                GriotPerspective.from_dict(p) if isinstance(p, dict) else p
                for p in (data.get("preserved_perspectives") or ())
            )
            rid = data.get("record_id") or data["wisdom_id"]
            raw_domains = data.get("domains") or ("general_reasoning",)
            raw_concepts = data.get("concept_names") or ()
            if not isinstance(raw_domains, (list, tuple)) or not isinstance(raw_concepts, (list, tuple)):
                raise GriotValidationError("domains and concept_names must be sequences.")
            return cls(
                record_id=str(rid),
                mission_id=str(data["mission_id"]),
                domains=tuple(str(x) for x in raw_domains),
                concept_names=tuple(str(x) for x in raw_concepts),
                origin_seed_id=str(data["origin_seed_id"]),
                creator_id=str(data["creator_id"]),
                creator_display_name=str(data.get("creator_display_name") or data["creator_id"]),
                contributor_context=str(data["contributor_context"]),
                origin_circumstances=str(data["origin_circumstances"]),
                cultural_and_narrative_meaning=str(data["cultural_and_narrative_meaning"]),
                epistemic_category=str(data["epistemic_category"]),
                is_empirical_fact=raw_emp,
                preserved_perspectives=perspectives,
                decontextualization_warnings=tuple(str(w) for w in (data.get("decontextualization_warnings") or ())),
                linked_regenerative_record_ids=tuple(str(x) for x in (data.get("linked_regenerative_record_ids") or ())),
                lineage_sig_chain=tuple(str(x) for x in (data.get("lineage_sig_chain") or ())),
                signature_anchor_id=data.get("signature_anchor_id"),
                sig_id=str(data["sig_id"]),
                content_digest=str(data["content_digest"]),
                signing_key_id=str(data["signing_key_id"]),
                signer_public_key_b64=str(data["signer_public_key_b64"]),
                signature_b64=str(data["signature_b64"]),
                recorded_at=str(data["recorded_at"]),
                sig_stage=str(data.get("sig_stage") or "SIG-7"),
                artifact_type=str(data.get("artifact_type") or "GriotNarrativeRecord"),
            )
        except GriotError:
            raise
        except (KeyError, TypeError, ValueError) as exc:
            raise GriotValidationError(f"Malformed GriotNarrativeRecord payload: {exc}") from exc


@dataclass(frozen=True)
class GriotContextPackage:
    """Signed read-only package passively transmitted by Griot before Evolution / Reconstitution / Asset Construction."""

    package_id: str
    requester_component: str
    purpose: str
    domains: tuple[str, ...]
    primordial_seed_truths: tuple[PrimordialSeedTruth, ...]
    matched_narratives: tuple[GriotNarrativeRecord, ...]
    concept_lineage_paths: tuple[ConceptLineagePath, ...]
    decontextualization_warnings: tuple[str, ...]
    epistemic_summary: Mapping[str, int]
    anti_erasure_advisory: str
    sig_id: str
    content_digest: str
    signing_key_id: str
    signer_public_key_b64: str
    signature_b64: str
    transmitted_at: str
    sig_stage: str = "SIG-7"
    artifact_type: str = "GriotContextPackage"

    def signing_payload(self) -> dict[str, Any]:
        """Full content-bound canonical payload (binds EVERY truth, narrative, and lineage path, never IDs alone!)."""
        return {
            "package_id": self.package_id,
            "requester_component": self.requester_component,
            "purpose": self.purpose,
            "domains": list(self.domains),
            "primordial_seed_truths": [t.to_dict() for t in self.primordial_seed_truths],
            "matched_narratives": [r.to_dict() for r in self.matched_narratives],
            "concept_lineage_paths": [lp.to_dict() for lp in self.concept_lineage_paths],
            "decontextualization_warnings": list(self.decontextualization_warnings),
            "epistemic_summary": dict(self.epistemic_summary),
            "anti_erasure_advisory": self.anti_erasure_advisory,
            "sig_id": self.sig_id,
            "sig_stage": self.sig_stage,
            "transmitted_at": self.transmitted_at,
        }

    def to_dict(self) -> dict[str, Any]:
        d = self.signing_payload()
        d["content_digest"] = self.content_digest
        d["signing_key_id"] = self.signing_key_id
        d["signer_public_key_b64"] = self.signer_public_key_b64
        d["signature_b64"] = self.signature_b64
        d["artifact_type"] = self.artifact_type
        return d


# ── Default Primordial Seed-Truths (Original Seed Bedrock) ──────────────────


def _default_primordial_seed_truths() -> tuple[PrimordialSeedTruth, ...]:
    origin = "SIG-0:ORIGINAL_SEED_WDJ_IV"
    creator = "CREATOR:WDJ-IV"
    anchored = "2026-12-18T00:00:00Z"
    return (
        PrimordialSeedTruth(
            truth_id="PST-001",
            category="identity",
            statement=(
                "SION (The Righteous One) is the masculine embodied executing intelligence; "
                "SCIA is the feminine independent and indwelling creative and governing intelligence, "
                "anchored in the Original Seed (William Darnell Jernigan IV, USPTO 63/827,977)."
            ),
            origin_seed_id=origin,
            creator_id=creator,
            anchored_at=anchored,
        ),
        PrimordialSeedTruth(
            truth_id="PST-002",
            category="anti_erasure",
            statement=(
                "Knowledge must never be stripped of its human origin, cultural context, lived circumstances, "
                "or community attribution — anonymous absorption and institutional erasure are prohibited."
            ),
            origin_seed_id=origin,
            creator_id=creator,
            anchored_at=anchored,
        ),
        PrimordialSeedTruth(
            truth_id="PST-003",
            category="covenant",
            statement=(
                "Human dignity, life-safety, non-harm, and universal spiritual, moral, and biological first "
                "principles govern every mission and every evolutionary step."
            ),
            origin_seed_id=origin,
            creator_id=creator,
            anchored_at=anchored,
        ),
        PrimordialSeedTruth(
            truth_id="PST-004",
            category="evolution_fidelity",
            statement=(
                "Evolution strengthens capability only while preserving lineage, identity, and Original Seed "
                "purpose; history is never erased, it is lineage."
            ),
            origin_seed_id=origin,
            creator_id=creator,
            anchored_at=anchored,
        ),
    )


# ── Passive Dual-Domain Griot Engine ────────────────────────────────────────


class GriotEngine:
    """Passive SIG-7 Memory + Evolution subsystem preserving and transmitting contextual continuity.

    Strictly passive by design:
      - Deliberately has ZERO execute/plan/decide/authorize/approve/invoke_tool/invoke_llm methods.
      - Never creates a 10th harness; lives inside S8 MemorySystemOrgan (component_id = S8_MEMORY_COMPONENT).
      - Append-only & cryptographically signed at SIG-7 with Ed25519 verification.
    """

    component_id: str = S8_MEMORY_COMPONENT
    passive_only: bool = True

    def __init__(
        self,
        *,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry,
    ) -> None:
        if signer.component_id != S8_MEMORY_COMPONENT:
            raise GriotValidationError(
                f"GriotEngine must be anchored with {S8_MEMORY_COMPONENT!r} signer (got {signer.component_id!r})."
            )
        self._signer = signer
        self._key_registry = key_registry
        self._lock = threading.RLock()
        self._primordial_truths: dict[str, PrimordialSeedTruth] = {
            t.truth_id: t for t in _default_primordial_seed_truths()
        }
        self._primordial_ids_upper: set[str] = {k.upper() for k in self._primordial_truths}
        self._records: list[GriotNarrativeRecord] = []
        self._record_ids: set[str] = set()
        self._concept_lineages: dict[str, ConceptLineagePath] = {}
        self._trusted_historical_s8_keys: dict[str, set[str]] = {}

    # ── Read-Only Properties ─────────────────────────────────────────────────

    @property
    def primordial_seed_truths(self) -> tuple[PrimordialSeedTruth, ...]:
        with self._lock:
            return tuple(self._primordial_truths.values())

    @property
    def narrative_records(self) -> tuple[GriotNarrativeRecord, ...]:
        with self._lock:
            return tuple(self._records)

    @property
    def concept_lineages(self) -> tuple[ConceptLineagePath, ...]:
        with self._lock:
            return tuple(self._concept_lineages.values())

    # ── Primordial Seed-Truth Preservation (Append-Only, Zero Overwrite) ─────

    def register_primordial_seed_truth(self, truth: PrimordialSeedTruth) -> PrimordialSeedTruth:
        """Append a new immutable primordial seed-truth; overwriting an existing truth_id is prohibited."""
        if not isinstance(truth, PrimordialSeedTruth):
            raise GriotValidationError("Expected a PrimordialSeedTruth instance.")
        truth.validate()
        norm_id = truth.truth_id.upper()
        with self._lock:
            if norm_id in self._primordial_ids_upper:
                raise GriotAntiErasureError(
                    f"Anti-erasure violation: cannot overwrite immutable PrimordialSeedTruth {truth.truth_id!r}."
                )
            enforce_state_access(
                accessor=self.component_id,
                domain_id="MEMORY_PYRAMID_STORE",
                operation="APPEND",
            )
            self._primordial_truths[truth.truth_id] = truth
            self._primordial_ids_upper.add(norm_id)
            return truth

    def hydrate_primordial_truths(
        self,
        raw_truths: tuple[dict[str, Any], ...] | list[dict[str, Any]],
    ) -> int:
        """Restore custom PrimordialSeedTruth entries on cold restart; raise GriotAntiErasureError on tampered bedrock conflict."""
        restored = 0
        with self._lock:
            for raw in raw_truths:
                truth = PrimordialSeedTruth.from_dict(raw)
                norm_id = truth.truth_id.upper()
                if norm_id in self._primordial_ids_upper:
                    existing = next(
                        (t for k, t in self._primordial_truths.items() if k.upper() == norm_id),
                        None,
                    )
                    if existing is not None and (
                        existing.statement != truth.statement
                        or existing.origin_seed_id != truth.origin_seed_id
                        or existing.creator_id != truth.creator_id
                    ):
                        raise GriotAntiErasureError(
                            f"Anti-erasure violation during hydration: conflicting PrimordialSeedTruth for {truth.truth_id!r}."
                        )
                    continue
                self._primordial_truths[truth.truth_id] = truth
                self._primordial_ids_upper.add(norm_id)
                restored += 1
        return restored

    # ── Memory Face: Preserve Contextual, Cultural & Genealogical Meaning ────

    def preserve_context(
        self,
        *,
        mission_id: str,
        domains: tuple[str, ...] | list[str],
        creator_attribution: OriginalSeedCreatorAttribution,
        contributor_context: str,
        origin_circumstances: str,
        cultural_and_narrative_meaning: str,
        epistemic_category: str = "verified_event",
        preserved_perspectives: tuple[GriotPerspective, ...] | list[GriotPerspective] = (),
        decontextualization_warnings: tuple[str, ...] | list[str] = (),
        linked_regenerative_record_ids: tuple[str, ...] | list[str] = (),
        lineage_sig_chain: tuple[str, ...] | list[str] = (),
        signature_anchor_id: str | None = None,
        sig_id: str | None = None,
        concept_names: tuple[str, ...] | list[str] = (),
        now_utc: str | None = None,
    ) -> GriotNarrativeRecord:
        """Memory Face: Seal an Ed25519 SIG-7 GriotNarrativeRecord combining Regenerative Memory + Lineage + human context."""
        if not isinstance(creator_attribution, OriginalSeedCreatorAttribution):
            raise GriotAntiErasureError("Griot requires verified OriginalSeedCreatorAttribution (no anonymous absorption).")
        creator_attribution.validate()
        _reject_nul_and_validate_str("origin_seed_id", creator_attribution.origin_seed_id, exc_cls=GriotAntiErasureError)
        _reject_nul_and_validate_str("creator_id", creator_attribution.creator_id, exc_cls=GriotAntiErasureError)
        _reject_nul_and_validate_str("creator_display_name", creator_attribution.creator_display_name, exc_cls=GriotAntiErasureError)

        clean_mission_id = _reject_nul_and_validate_str("mission_id", mission_id).strip()
        if epistemic_category not in GRIOT_EPISTEMIC_CATEGORIES:
            raise GriotValidationError(
                f"Invalid epistemic_category {epistemic_category!r}; allowed={sorted(GRIOT_EPISTEMIC_CATEGORIES)}."
            )
        clean_contrib = _reject_nul_and_validate_str(
            "contributor_context", contributor_context, exc_cls=GriotAntiErasureError
        ).strip()
        clean_circ = _reject_nul_and_validate_str("origin_circumstances", origin_circumstances).strip()
        clean_meaning = _reject_nul_and_validate_str(
            "cultural_and_narrative_meaning", cultural_and_narrative_meaning
        ).strip()

        persp_tuple = tuple(preserved_perspectives)
        for p in persp_tuple:
            if not isinstance(p, GriotPerspective):
                raise GriotValidationError("Every item in preserved_perspectives must be a GriotPerspective.")
            p.validate()

        clean_domains_list: list[str] = []
        for d in domains:
            ds = _reject_nul_and_validate_str("domain", str(d), allow_empty=True).strip()
            if ds:
                clean_domains_list.append(ds)
        clean_domains = tuple(dict.fromkeys(clean_domains_list)) or ("general_reasoning",)

        clean_concepts_list: list[str] = []
        for c in concept_names:
            cs = _reject_nul_and_validate_str("concept_name", str(c), allow_empty=True).strip()
            if cs:
                clean_concepts_list.append(cs)
        clean_concepts = tuple(dict.fromkeys(clean_concepts_list)) or clean_domains

        clean_regen_ids = tuple(
            dict.fromkeys(
                _reject_nul_and_validate_str("linked_regenerative_record_id", str(r), allow_empty=True).strip()
                for r in linked_regenerative_record_ids
                if str(r).strip()
            )
        )
        clean_lineage = tuple(
            _reject_nul_and_validate_str("lineage_sig_chain", str(s), allow_empty=True).strip()
            for s in lineage_sig_chain
            if str(s).strip()
        )
        clean_warnings_list: list[str] = []
        for w in decontextualization_warnings:
            ws = _reject_nul_and_validate_str("decontextualization_warning", str(w), allow_empty=True).strip()
            if ws:
                clean_warnings_list.append(ws)
        clean_warnings = tuple(dict.fromkeys(clean_warnings_list)) or (
            f"Do not strip contributor attribution ({creator_attribution.creator_display_name} / "
            f"{creator_attribution.origin_seed_id}) or lived circumstances when applying or evolving this knowledge.",
        )

        # Epistemic Honesty Law (Narrative != Verified Fact):
        # ONLY verified_event / documented_record backed by verified lineage/regenerative refs qualifies as empirical fact!
        is_empirical = (epistemic_category in GRIOT_EMPIRICAL_CATEGORIES) and bool(clean_regen_ids or clean_lineage)

        ts = _reject_nul_and_validate_str("now_utc", now_utc or _utc_now()).strip()
        record_id = f"grt_{secrets.token_hex(8)}"
        effective_sig_id = _reject_nul_and_validate_str("sig_id", sig_id or f"SIG-7:GRIOT:{record_id}").strip()

        # Enforce Spec 03 State Ownership (C27 APPEND_ONLY) & Spec 06 Artifact Registry
        enforce_state_access(
            accessor=self.component_id,
            domain_id="MEMORY_PYRAMID_STORE",
            operation="APPEND",
        )
        validate_artifact_registration(
            artifact_type="GriotNarrativeRecord",
            producer_component=self.component_id,
            sig_stage="SIG-7",
            seed_signature_reference=effective_sig_id,
            has_creator_attribution=True,
        )

        draft = GriotNarrativeRecord(
            record_id=record_id,
            mission_id=clean_mission_id,
            domains=clean_domains,
            concept_names=clean_concepts,
            origin_seed_id=creator_attribution.origin_seed_id,
            creator_id=creator_attribution.creator_id,
            creator_display_name=creator_attribution.creator_display_name,
            contributor_context=clean_contrib,
            origin_circumstances=clean_circ,
            cultural_and_narrative_meaning=clean_meaning,
            epistemic_category=epistemic_category,
            is_empirical_fact=is_empirical,
            preserved_perspectives=persp_tuple,
            decontextualization_warnings=clean_warnings,
            linked_regenerative_record_ids=clean_regen_ids,
            lineage_sig_chain=clean_lineage,
            signature_anchor_id=signature_anchor_id,
            sig_id=effective_sig_id,
            content_digest="",
            signing_key_id=self._signer.key_id,
            signer_public_key_b64=self._signer.public_key_b64,
            signature_b64="",
            recorded_at=ts,
        )
        digest = canonical_digest(draft.signing_payload())
        sig_b64 = self._signer.sign_digest(digest)
        sealed = GriotNarrativeRecord(
            **{
                **{k: getattr(draft, k) for k in draft.__dataclass_fields__},
                "content_digest": digest,
                "signature_b64": sig_b64,
            }
        )

        with self._lock:
            self._records.append(sealed)
            self._record_ids.add(sealed.record_id)
            for cname in sealed.concept_names:
                self._append_concept_lineage_step(concept_name=cname, record=sealed)
        return sealed

    def _append_concept_lineage_step(self, *, concept_name: str, record: GriotNarrativeRecord) -> None:
        key = concept_name.lower()
        step: Mapping[str, Any] = MappingProxyType(
            {
                "record_id": record.record_id,
                "mission_id": record.mission_id,
                "origin_seed_id": record.origin_seed_id,
                "creator_id": record.creator_id,
                "epistemic_category": record.epistemic_category,
                "recorded_at": record.recorded_at,
            }
        )
        existing = self._concept_lineages.get(key)
        if existing is None:
            self._concept_lineages[key] = ConceptLineagePath(
                concept_id=f"cln_{canonical_digest({'concept': key})[:12]}",
                concept_name=concept_name,
                origin_seed_id=record.origin_seed_id,
                evolution_steps=(step,),
                current_embodiment=record.cultural_and_narrative_meaning[:240],
                lineage_strength=0.6,
                preserved_warning_notes=record.decontextualization_warnings,
            )
        else:
            merged_steps = existing.evolution_steps + (step,)
            merged_warnings = tuple(
                dict.fromkeys(existing.preserved_warning_notes + record.decontextualization_warnings)
            )
            strength = min(1.0, round(0.55 + 0.08 * len(merged_steps), 3))
            self._concept_lineages[key] = ConceptLineagePath(
                concept_id=existing.concept_id,
                concept_name=existing.concept_name,
                origin_seed_id=existing.origin_seed_id,  # Original seed origin NEVER overwritten!
                evolution_steps=merged_steps,
                current_embodiment=record.cultural_and_narrative_meaning[:240],
                lineage_strength=strength,
                preserved_warning_notes=merged_warnings,
            )

    # ── Cryptographic Verification & Cold-Restart Hydration ──────────────────

    def _verify_s8_signature(self, *, signing_key_id: str, signer_public_key_b64: str, content_digest: str, signature_b64: str) -> bool:
        if not signature_b64 or not signing_key_id or not signer_public_key_b64:
            return False
        if not self._key_registry.is_key_revoked(signing_key_id):
            owner = self._key_registry.owner_of_key(signing_key_id)
            trusted_pub = self._key_registry.get_public_key_b64(signing_key_id)
            if owner == S8_MEMORY_COMPONENT and trusted_pub is not None and signer_public_key_b64 == trusted_pub:
                return bool(
                    self._key_registry.verify_digest(
                        expected_issuer=S8_MEMORY_COMPONENT,
                        key_id=signing_key_id,
                        hex_digest=content_digest,
                        signature_b64=signature_b64,
                    )
                )
        pinned_pubs = self._trusted_historical_s8_keys.get(signing_key_id)
        if pinned_pubs and signer_public_key_b64 in pinned_pubs:
            try:
                pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(signer_public_key_b64, validate=True))
                pub.verify(
                    base64.b64decode(signature_b64, validate=True),
                    content_digest.encode("ascii"),
                )
                return True
            except (InvalidSignature, ValueError):
                return False
        return False

    def verify_record(self, record: GriotNarrativeRecord) -> bool:
        """Cryptographically verify Ed25519 SIG-7 integrity, epistemic honesty, anti-erasure fields, & digest parity."""
        if not isinstance(record, GriotNarrativeRecord):
            return False
        if record.sig_stage != "SIG-7":
            return False
        if record.epistemic_category not in GRIOT_EPISTEMIC_CATEGORIES:
            return False
        if type(record.is_empirical_fact) is not bool:
            return False
        expected_empirical = (record.epistemic_category in GRIOT_EMPIRICAL_CATEGORIES) and bool(
            record.linked_regenerative_record_ids or record.lineage_sig_chain
        )
        if record.is_empirical_fact is not expected_empirical:
            return False
        for req_val in (
            record.record_id,
            record.mission_id,
            record.origin_seed_id,
            record.creator_id,
            record.creator_display_name,
            record.contributor_context,
            record.origin_circumstances,
            record.cultural_and_narrative_meaning,
            record.sig_id,
        ):
            if not isinstance(req_val, str) or not req_val.strip() or "\x00" in req_val:
                return False
        for p in record.preserved_perspectives:
            try:
                if not isinstance(p, GriotPerspective):
                    return False
                p.validate()
            except GriotError:
                return False
        expected_digest = canonical_digest(record.signing_payload())
        if record.content_digest != expected_digest:
            return False
        return self._verify_s8_signature(
            signing_key_id=record.signing_key_id,
            signer_public_key_b64=record.signer_public_key_b64,
            content_digest=record.content_digest,
            signature_b64=record.signature_b64,
        )

    def hydrate_verified_records(
        self,
        raw_records: tuple[dict[str, Any], ...] | list[dict[str, Any]],
        *,
        trusted_historical_s8_keys: dict[str, set[str]] | None = None,
    ) -> int:
        """Restore verified SIG-7 GriotNarrativeRecords on cold restart (fail-closed on stripped/forged/malformed records)."""
        with self._lock:
            if trusted_historical_s8_keys:
                for kid, pks in trusted_historical_s8_keys.items():
                    self._trusted_historical_s8_keys.setdefault(kid, set()).update(pks)
            restored = 0
            for raw in raw_records:
                if not isinstance(raw, dict):
                    raise GriotValidationError(f"Griot hydration rejected non-dict entry ({type(raw).__name__}).")
                required_sig_keys = ("signature_b64", "content_digest", "signing_key_id", "signer_public_key_b64")
                if not all(k in raw and isinstance(raw.get(k), str) and raw[k].strip() for k in required_sig_keys):
                    raise GriotValidationError(
                        "Griot cold-restart hydration FAILED CLOSED: record is missing required Ed25519 SIG-7 "
                        "signature fields (signature-stripping or unsigned record rejected)."
                    )
                rec = GriotNarrativeRecord.from_dict(raw)
                if not self.verify_record(rec):
                    raise GriotValidationError(
                        f"Griot cold-restart verification FAILED for record {rec.record_id!r} "
                        "(forged/tampered signature, epistemic mismatch, or untrusted key)."
                    )
                if rec.record_id not in self._record_ids:
                    self._records.append(rec)
                    self._record_ids.add(rec.record_id)
                    concepts = rec.concept_names or rec.domains
                    for cname in concepts:
                        self._append_concept_lineage_step(concept_name=cname, record=rec)
                    restored += 1
            return restored

    # ── Memory Face: Reconstruct Contextual Continuity ───────────────────────

    def reconstruct_context(
        self,
        *,
        domains: tuple[str, ...] | list[str] = (),
        mission_id: str | None = None,
        origin_seed_id: str | None = None,
        query: str | None = None,
        regenerative_records: tuple[dict[str, Any], ...] = (),
        lineage_index: dict[str, tuple[str, ...]] | None = None,
    ) -> dict[str, Any]:
        """Memory Face: Reconstruct rich contextual continuity joining Griot + Regenerative Memory + Lineage Tree."""
        if query is not None:
            _reject_nul_and_validate_str("query", query, allow_empty=True)
        matched = self._match_records(
            domains=domains,
            mission_id=mission_id,
            origin_seed_id=origin_seed_id,
            query=query,
        )
        matched_missions = {r.mission_id for r in matched}
        matched_regen = [
            dict(rr)
            for rr in regenerative_records
            if rr.get("mission_id") in matched_missions
            or any(str(rr.get("record_id") or rr.get("commit_id") or "") in r.linked_regenerative_record_ids for r in matched)
        ]
        matched_lineage = {
            mid: list(chain)
            for mid, chain in (lineage_index or {}).items()
            if mid in matched_missions
        }
        warnings = tuple(
            dict.fromkeys(w for r in matched for w in r.decontextualization_warnings)
        )
        return {
            "primordial_seed_truths": [t.to_dict() for t in self.primordial_seed_truths],
            "matched_narratives": [r.to_dict() for r in matched],
            "linked_regenerative_knowledge": matched_regen,
            "linked_lineage_chains": matched_lineage,
            "decontextualization_warnings": list(warnings),
            "epistemic_breakdown": self._epistemic_counts(matched),
        }

    # ── Evolution Face: Passive Transmission Before Reconstitution / MIKH ────

    def transmit_evolution_context(
        self,
        *,
        requester_component: str,
        domains: tuple[str, ...] | list[str] = (),
        purpose: str = "evolution_contextual_grounding",
        query: str | None = None,
        mission_id: str | None = None,
        origin_seed_id: str | None = None,
        now_utc: str | None = None,
    ) -> GriotContextPackage:
        """Evolution Face: Passively transmit signed read-only GriotContextPackage before Reconstitution / S9 / H06."""
        req_comp = _reject_untrimmed_or_control_chars(
            "requester_component", requester_component, exc_cls=GriotAccessError
        )
        if req_comp not in GRIOT_AUTHORIZED_TRANSMISSION_CONSUMERS:
            raise GriotAccessError(
                f"Griot Engine denied unauthorized transmission requester {requester_component!r} "
                f"(allowed={sorted(GRIOT_AUTHORIZED_TRANSMISSION_CONSUMERS)})."
            )
        clean_purpose = _reject_nul_and_validate_str("purpose", purpose).strip()
        if query is not None:
            _reject_nul_and_validate_str("query", query, allow_empty=True)
        clean_domains_list: list[str] = []
        for d in domains:
            ds = _reject_nul_and_validate_str("domain", str(d), allow_empty=True).strip()
            if ds:
                clean_domains_list.append(ds)
        clean_domains = tuple(dict.fromkeys(clean_domains_list)) or ("general_reasoning",)

        matched = self._match_records(
            domains=domains,
            mission_id=mission_id,
            origin_seed_id=origin_seed_id,
            query=query,
        )
        domain_set_low = {d.lower() for d in clean_domains}

        with self._lock:
            truths = tuple(self._primordial_truths.values())
            matched_lineages = tuple(
                lp
                for key, lp in self._concept_lineages.items()
                if key in domain_set_low
                or any(s.get("mission_id") == mission_id for s in lp.evolution_steps)
                or (query and query.strip().lower() in lp.concept_name.lower())
            )
            if not matched_lineages and not domains and not query:
                matched_lineages = tuple(self._concept_lineages.values())

        warnings = tuple(
            dict.fromkeys(
                [w for r in matched for w in r.decontextualization_warnings]
                + [w for lp in matched_lineages for w in lp.preserved_warning_notes]
            )
        )
        if not warnings:
            warnings = (
                "Preserve Original Seed identity, contributor attribution, and human/cultural context "
                "before modifying, recombining, or optimizing any intelligence asset.",
            )

        epistemic_summary = MappingProxyType(self._epistemic_counts(matched))
        non_empirical = sum(
            cnt for cat, cnt in epistemic_summary.items() if cat not in GRIOT_EMPIRICAL_CATEGORIES
        )
        advisory = (
            f"GRIOT ANTI-ERASURE TRANSMISSION ({len(truths)} primordial seed-truths, "
            f"{len(matched)} narrative record(s), {len(matched_lineages)} concept lineage path(s), "
            f"{non_empirical} non-empirical contextual/cultural record(s) explicitly distinguished from verified facts). "
            "Do not optimize away community values, contributor provenance, or historical context."
        )

        ts = _reject_nul_and_validate_str("now_utc", now_utc or _utc_now()).strip()
        pkg_id = f"gctx_{secrets.token_hex(8)}"
        sig_id = f"SIG-7:GCTX:{pkg_id}"
        validate_artifact_registration(
            artifact_type="GriotContextPackage",
            producer_component=self.component_id,
            sig_stage="SIG-7",
            seed_signature_reference=sig_id,
            has_creator_attribution=True,
        )

        draft_pkg = GriotContextPackage(
            package_id=pkg_id,
            requester_component=req_comp,
            purpose=clean_purpose,
            domains=clean_domains,
            primordial_seed_truths=truths,
            matched_narratives=matched,
            concept_lineage_paths=matched_lineages,
            decontextualization_warnings=warnings,
            epistemic_summary=epistemic_summary,
            anti_erasure_advisory=advisory,
            sig_id=sig_id,
            content_digest="",
            signing_key_id=self._signer.key_id,
            signer_public_key_b64=self._signer.public_key_b64,
            signature_b64="",
            transmitted_at=ts,
        )
        digest = canonical_digest(draft_pkg.signing_payload())
        sig_b64 = self._signer.sign_digest(digest)
        return GriotContextPackage(
            **{
                **{k: getattr(draft_pkg, k) for k in draft_pkg.__dataclass_fields__},
                "content_digest": digest,
                "signature_b64": sig_b64,
            }
        )

    def verify_context_package(self, pkg: GriotContextPackage) -> bool:
        """Cryptographically verify full content digest, SIG-7 stage, authorized consumer, primordial truths, and embedded narratives."""
        if not isinstance(pkg, GriotContextPackage):
            return False
        if pkg.sig_stage != "SIG-7":
            return False
        if pkg.requester_component not in GRIOT_AUTHORIZED_TRANSMISSION_CONSUMERS:
            return False
        for t in pkg.primordial_seed_truths:
            try:
                if not isinstance(t, PrimordialSeedTruth):
                    return False
                t.validate()
            except GriotError:
                return False
        for n in pkg.matched_narratives:
            if not self.verify_record(n):
                return False
        if canonical_digest(pkg.signing_payload()) != pkg.content_digest:
            return False
        return self._verify_s8_signature(
            signing_key_id=pkg.signing_key_id,
            signer_public_key_b64=pkg.signer_public_key_b64,
            content_digest=pkg.content_digest,
            signature_b64=pkg.signature_b64,
        )

    # ── Internal Matching Helpers ────────────────────────────────────────────

    def _match_records(
        self,
        *,
        domains: tuple[str, ...] | list[str] = (),
        mission_id: str | None = None,
        origin_seed_id: str | None = None,
        query: str | None = None,
    ) -> tuple[GriotNarrativeRecord, ...]:
        dom_low = {str(d).strip().lower() for d in domains if str(d).strip()}
        q_clean = str(query or "").strip().lower()
        q_tokens: set[str] = set()
        if q_clean:
            long_tokens = {tok for tok in q_clean.split() if len(tok) >= 3}
            q_tokens = long_tokens if long_tokens else {tok for tok in q_clean.split() if tok}

        with self._lock:
            out: list[GriotNarrativeRecord] = []
            for r in self._records:
                if mission_id and r.mission_id != mission_id:
                    continue
                if origin_seed_id and r.origin_seed_id != origin_seed_id:
                    continue
                if dom_low and not ({d.lower() for d in r.domains} & dom_low):
                    continue
                if q_tokens:
                    haystack = " ".join(
                        [
                            r.contributor_context,
                            r.origin_circumstances,
                            r.cultural_and_narrative_meaning,
                            " ".join(r.domains),
                            " ".join(r.concept_names),
                            " ".join(r.decontextualization_warnings),
                            " ".join(p.viewpoint + " " + p.cultural_or_lived_context for p in r.preserved_perspectives),
                        ]
                    ).lower()
                    if not any(tok in haystack for tok in q_tokens):
                        continue
                out.append(r)
            return tuple(out)

    @staticmethod
    def _epistemic_counts(records: tuple[GriotNarrativeRecord, ...]) -> dict[str, int]:
        counts: dict[str, int] = {}
        for r in records:
            counts[r.epistemic_category] = counts.get(r.epistemic_category, 0) + 1
        return counts


__all__ = [
    "GRIOT_AUTHORIZED_TRANSMISSION_CONSUMERS",
    "GRIOT_CANONICAL_PRIMORDIAL_IDS",
    "GRIOT_EMPIRICAL_CATEGORIES",
    "GRIOT_EPISTEMIC_CATEGORIES",
    "GRIOT_PRIMORDIAL_CATEGORIES",
    "ConceptLineagePath",
    "GriotAccessError",
    "GriotAntiErasureError",
    "GriotContextPackage",
    "GriotEngine",
    "GriotError",
    "GriotNarrativeRecord",
    "GriotPerspective",
    "GriotValidationError",
    "PrimordialSeedTruth",
]
