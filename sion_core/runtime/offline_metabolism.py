"""Phase 6 — Strictly Separated Offline System B (`S9` ACES RM Master Spec v1.0 + DataCraft).

Enforces REC-04 Law of Separation:
  - System B runs STRICTLY OFFLINE and ASYNCHRONOUSLY over cryptographically verified,
    Ed25519-signed `PostRuntimeHandoff` envelopes (`offline_only=True`, issued by
    `S8_MEMORY_COMPONENT`).
  - NEVER runs inside the live synchronous `S0..S6` loop, NEVER mutates live mission state,
    and NEVER auto-promotes manufactured `MI / MKH / MIKH` modules to `ACTIVE` (every
    admitted candidate lands strictly in `REVIEW_REQUIRED` inside `H05 CSS Registry`).
  - Preserves the strict ontological distinction between `ACES`, `ACES RN`, and `ACES RM`
    (never fabricating unbundled specifications for `ACES` or `ACES RN`).

Creator / Original Seed: William Darnell Jernigan IV — Patent USPTO #63/827,977
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Any

from sion_core.crypto import canonical_digest
from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.contracts import (
    H05_CSS_REGISTRY_COMPONENT,
    S8_MEMORY_COMPONENT,
    HarnessContractEnvelope,
    HarnessContractError,
    verify_harness_contract,
)
from sion_core.runtime.master_harness import _resolve_utc_window
from sion_core.runtime.seedlink import (
    CANONICAL_79_SECTION_IDS,
    CANONICAL_V2_26_SECTION_IDS,
    AutoMIKHConstructor,
    ModularCompetenceRecord,
)


# ── Canonical ACES RM Master Development Specification v1.0 Constants ────────


ACES_RM_12_LAWS: tuple[str, ...] = (
    "Original Seed Preservation",
    "Intellectual Continuity",
    "Intellectual Depth",
    "Intellectual Multidimensionality",
    "Intellectual Transcendence",
    "Intellectual Reflexivity",
    "Intellectual Integrity",
    "Intellectual Openness",
    "Intellectual Composition",
    "Competence Integrity",
    "Model Independence",
    "Controlled Intellectual Growth",
)

ACES_RM_16_LENSES: tuple[str, ...] = (
    "ontological",
    "epistemological",
    "functional",
    "mechanistic",
    "causal",
    "relational",
    "systemic",
    "structural",
    "mathematical",
    "methodological",
    "experiential",
    "strategic",
    "adaptive",
    "analogical",
    "generative",
    "reflexive",
)

ACES_RM_6_MODES: tuple[str, ...] = (
    "autonomous_discovery",
    "directed_investigation",
    "resource_processing",
    "recursive_re_examination",
    "competence_manufacturing",
    "continuous_manufacturing",
)

ACES_DISTINCT_SYSTEMS_BOUNDARY: dict[str, dict[str, str]] = {
    "ACES": {
        "spec_status": "UNBUNDLED_DISTINCT_SYSTEM",
        "note": "Distinct architectural node in Master Tree; standalone spec not bundled in this repo (never fabricated).",
    },
    "ACES_RN": {
        "spec_status": "UNBUNDLED_DISTINCT_SYSTEM",
        "note": "Distinct architectural node in Master Tree; standalone spec not bundled in this repo (never fabricated).",
    },
    "ACES_RM": {
        "spec_status": "SPECIFIED_V1_0",
        "note": "Standalone LLM-agnostic intellectual acquisition, examination, and MI/MKH/MIKH manufacturing system (Master Spec v1.0).",
    },
}

_VALID_EPISTEMIC_STATUSES = frozenset(
    {"SOURCE_ASSERTION", "VERIFIED_KNOWLEDGE", "INFERENCE", "ABSTRACTION", "REFLEXIVE_GAP"}
)

_LENS_DESCRIPTORS: dict[str, tuple[str, str]] = {
    "ontological": ("SOURCE_ASSERTION", "Entities, boundaries, and structural identities present in source"),
    "epistemological": ("VERIFIED_KNOWLEDGE", "Evidentiary basis, justification conditions, and verification criteria"),
    "functional": ("SOURCE_ASSERTION", "Operational purpose and capability enabled by the source"),
    "mechanistic": ("INFERENCE", "Underlying mechanism and dynamics explaining how functionality works"),
    "causal": ("INFERENCE", "Cause-and-effect drivers and systematic failure pathways"),
    "relational": ("INFERENCE", "Cross-element dependencies, constraints, and mutual influences"),
    "systemic": ("ABSTRACTION", "Contribution of component mechanisms to collective organism resilience"),
    "structural": ("ABSTRACTION", "Recurring organizational invariant underlying the source"),
    "mathematical": ("ABSTRACTION", "Formal invariants, bounds, or quantitative conservation relations"),
    "methodological": ("VERIFIED_KNOWLEDGE", "Reusable procedural pattern or disciplined reasoning method"),
    "experiential": ("SOURCE_ASSERTION", "Observed operational lessons accumulated through verified execution"),
    "strategic": ("INFERENCE", "Objective realization under real-world resource and governance constraints"),
    "adaptive": ("INFERENCE", "Behavioral adaptation rules under shifting context or uncertainty"),
    "analogical": ("ABSTRACTION", "Transferable cross-domain intellectual correspondence"),
    "generative": ("ABSTRACTION", "New candidate competence or investigative questions unlocked"),
    "reflexive": ("REFLEXIVE_GAP", "What remains overlooked, unverified, or where analogies break down"),
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


@dataclass(frozen=True)
class OriginalSeedRecord:
    """AC-03 Original Seed Registry — immutable preservation of source intelligence (Law 1)."""

    source_id: str
    source_title: str
    raw_content: str
    content_sha256: str
    origin_seed_id: str
    creator_id: str
    preserved_at: str


@dataclass(frozen=True)
class IntellectualDiscovery:
    """One epistemically qualified discovery in AC-11 Open Intellectual Knowledge Base."""

    discovery_id: str
    source_id: str
    origin_seed_id: str
    lens: str
    epistemic_status: str  # SOURCE_ASSERTION | VERIFIED_KNOWLEDGE | INFERENCE | ABSTRACTION | REFLEXIVE_GAP
    statement: str
    domains: tuple[str, ...]
    evidence_excerpt: str
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "discovery_id": self.discovery_id,
            "source_id": self.source_id,
            "origin_seed_id": self.origin_seed_id,
            "lens": self.lens,
            "epistemic_status": self.epistemic_status,
            "statement": self.statement,
            "domains": list(self.domains),
            "evidence_excerpt": self.evidence_excerpt,
            "created_at": self.created_at,
        }


@dataclass(frozen=True)
class ExaminationReport:
    """Result of multidimensional ACES RM examination across selected intellectual lenses."""

    examination_id: str
    source_id: str
    operating_mode: str
    origin_seed_id: str
    lens_discoveries: tuple[IntellectualDiscovery, ...]
    reflexive_questions: tuple[str, ...]
    examined_at: str


class ACESRMEngine:
    """Standalone, LLM-agnostic ACES RM intellectual examination & candidate manufacturing engine."""

    def __init__(self) -> None:
        self._original_seed_registry: dict[str, OriginalSeedRecord] = {}
        self._open_kb: list[IntellectualDiscovery] = []
        self._lineage_graph: list[dict[str, str]] = []
        self._constructor = AutoMIKHConstructor()

    @property
    def original_seed_registry(self) -> dict[str, OriginalSeedRecord]:
        return dict(self._original_seed_registry)

    @property
    def open_knowledge_base(self) -> tuple[IntellectualDiscovery, ...]:
        return tuple(self._open_kb)

    @property
    def lineage_graph(self) -> tuple[dict[str, str], ...]:
        return tuple(self._lineage_graph)

    def examine_source(
        self,
        *,
        source_id: str,
        source_title: str,
        raw_content: str,
        domains: tuple[str, ...],
        creator_attribution: OriginalSeedCreatorAttribution,
        lenses: tuple[str, ...] = ("ontological", "functional", "mechanistic", "epistemological", "systemic", "reflexive"),
        operating_mode: str = "directed_investigation",
        now_utc: str | None = None,
    ) -> ExaminationReport:
        if not raw_content.strip():
            raise ValueError("ACES RM cannot examine empty source content.")
        if operating_mode not in ACES_RM_6_MODES:
            raise ValueError(f"Unsupported ACES RM operating_mode: {operating_mode!r}")
        for lens in lenses:
            if lens not in ACES_RM_16_LENSES:
                raise ValueError(f"Unsupported ACES RM intellectual lens: {lens!r}")
        creator_attribution.validate()
        ts = now_utc or _utc_now()

        # Law 1: Original Seed Preservation — never overwrite an existing immutable seed record
        if source_id not in self._original_seed_registry:
            self._original_seed_registry[source_id] = OriginalSeedRecord(
                source_id=source_id,
                source_title=source_title,
                raw_content=raw_content,
                content_sha256=canonical_digest({"source_id": source_id, "raw_content": raw_content}),
                origin_seed_id=creator_attribution.origin_seed_id,
                creator_id=creator_attribution.creator_id,
                preserved_at=ts,
            )

        excerpt = raw_content.strip()[:220]
        discoveries: list[IntellectualDiscovery] = []
        # Always include reflexive lens to uphold Law 6 (Intellectual Reflexivity)
        ordered_lenses = tuple(dict.fromkeys(tuple(lenses) + ("reflexive",)))
        for lens in ordered_lenses:
            ep_status, lens_desc = _LENS_DESCRIPTORS[lens]
            assert ep_status in _VALID_EPISTEMIC_STATUSES
            disc_id = f"disc_{secrets.token_hex(6)}"
            statement = (
                f"[{lens.upper()} / {ep_status}] {lens_desc} for '{source_title}': {excerpt}"
                if lens != "reflexive"
                else (
                    f"[REFLEXIVE / REFLEXIVE_GAP] Verify boundary limits, missing empirical evidence, "
                    f"and where analogies break down for '{source_title}'."
                )
            )
            disc = IntellectualDiscovery(
                discovery_id=disc_id,
                source_id=source_id,
                origin_seed_id=creator_attribution.origin_seed_id,
                lens=lens,
                epistemic_status=ep_status,
                statement=statement,
                domains=tuple(domains) or ("general_reasoning",),
                evidence_excerpt=excerpt,
                created_at=ts,
            )
            discoveries.append(disc)
            self._open_kb.append(disc)
            # Law 2: Intellectual Continuity — immutable lineage edge back to Original Seed
            self._lineage_graph.append(
                {
                    "edge_id": f"lin_{secrets.token_hex(5)}",
                    "from_source_id": source_id,
                    "to_discovery_id": disc_id,
                    "origin_seed_id": creator_attribution.origin_seed_id,
                    "lens": lens,
                    "recorded_at": ts,
                }
            )

        reflexive_qs = (
            f"What boundary conditions limit '{source_title}' beyond its originating context?",
            f"Which assertions in '{source_title}' are source-grounded versus inferred abstractions?",
            f"What missing evidence must be validated before promoting competence derived from '{source_title}'?",
        )
        return ExaminationReport(
            examination_id=f"exam_{secrets.token_hex(6)}",
            source_id=source_id,
            operating_mode=operating_mode,
            origin_seed_id=creator_attribution.origin_seed_id,
            lens_discoveries=tuple(discoveries),
            reflexive_questions=reflexive_qs,
            examined_at=ts,
        )

    def query_open_knowledge_base(self, query: str, *, limit: int = 10) -> tuple[IntellectualDiscovery, ...]:
        """AC-11 Open Intelligence Repository: retrieve qualified discoveries independently of modules."""
        q_lower = (query or "").strip().lower()
        if not q_lower:
            return tuple(self._open_kb[:limit])
        hits = [
            d
            for d in self._open_kb
            if q_lower in d.statement.lower() or q_lower in d.evidence_excerpt.lower() or q_lower in " ".join(d.domains).lower()
        ]
        return tuple(hits[:limit])

    def manufacture_mikh_candidate(
        self,
        *,
        exam: ExaminationReport,
        domains: tuple[str, ...],
        capabilities: tuple[str, ...],
        creator_attribution: OriginalSeedCreatorAttribution,
    ) -> ModularCompetenceRecord:
        """AC-15 Asset Manufacturing Engine: manufacture a 79/26 MIKH candidate strictly in REVIEW_REQUIRED."""
        profile = {
            "required_domains": list(domains or ("general_reasoning",)),
            "required_capabilities": list(capabilities or ("analyze", "verify")),
            "suggested_competence_boundary": f"ACES_RM_OFFLINE::{exam.source_id}::{'+'.join(domains or ('general_reasoning',))}",
            "constraints": [
                "offline_manufactured_candidate",
                "requires_h01_governance_promotion_before_active",
                f"origin_seed:{creator_attribution.origin_seed_id}",
            ],
            "authority_class": "A0",
        }
        rec = self._constructor.construct(mission_profile=profile, creator_attribution=creator_attribution)
        # Law 10 (Competence Integrity): strictly REVIEW_REQUIRED, NEVER auto-ACTIVE
        assert rec.lifecycle_state == "REVIEW_REQUIRED"
        return rec


# ── DataCraft Structured Dataset & Portable Packaging Pipeline ──────────────


@dataclass(frozen=True)
class DataCraftDatasetPackage:
    """Portable, SHA-256 sealed structured dataset produced offline by DataCraft."""

    package_id: str
    mission_id: str
    origin_seed_id: str
    creator_id: str
    records: tuple[dict[str, Any], ...]
    package_digest: str
    packaged_at: str
    offline_only: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "package_id": self.package_id,
            "mission_id": self.mission_id,
            "origin_seed_id": self.origin_seed_id,
            "creator_id": self.creator_id,
            "records": list(self.records),
            "package_digest": self.package_digest,
            "packaged_at": self.packaged_at,
            "offline_only": self.offline_only,
        }


class DataCraftPipeline:
    """Offline DataCraft dataset structuring & SHA-256 packaging pipeline."""

    def package_examination(
        self,
        *,
        mission_id: str,
        exam: ExaminationReport,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str | None = None,
    ) -> DataCraftDatasetPackage:
        ts = now_utc or _utc_now()
        records = tuple(d.to_dict() for d in exam.lens_discoveries)
        pkg_id = f"dc_pkg_{secrets.token_hex(6)}"
        digest = canonical_digest(
            {
                "package_id": pkg_id,
                "mission_id": mission_id,
                "origin_seed_id": creator_attribution.origin_seed_id,
                "records": list(records),
            }
        )
        return DataCraftDatasetPackage(
            package_id=pkg_id,
            mission_id=mission_id,
            origin_seed_id=creator_attribution.origin_seed_id,
            creator_id=creator_attribution.creator_id,
            records=records,
            package_digest=digest,
            packaged_at=ts,
            offline_only=True,
        )


# ── Offline System B Coordinator (Strictly Separated from Live S0..S8) ──────


@dataclass(frozen=True)
class OfflineAdmissionResult:
    handoff_id: str
    mission_id: str
    examination: ExaminationReport
    datacraft_package: DataCraftDatasetPackage
    admitted_module: ModularCompetenceRecord
    admitted_at: str
    griot_context_package: Any | None = None


class OfflineMetabolismCoordinator:
    """System B (S9 ACES RM + DataCraft) asynchronous offline coordinator.

    Processes ONLY verified Ed25519-signed `PostRuntimeHandoff` contracts (`offline_only=True`)
    issued by `S8_MEMORY_COMPONENT`, and admits manufactured candidates strictly into
    `H05 CSS Registry` in `REVIEW_REQUIRED` (zero auto-ACTIVE promotion, zero live-spine mutation).
    """

    def __init__(
        self,
        *,
        organism: Any,
        aces_rm: ACESRMEngine | None = None,
        datacraft: DataCraftPipeline | None = None,
    ) -> None:
        self._organism = organism
        self.aces_rm = aces_rm or ACESRMEngine()
        self.datacraft = datacraft or DataCraftPipeline()
        self._processed_handoff_ids: set[str] = set()
        self._admission_history: list[OfflineAdmissionResult] = []

    @property
    def admission_history(self) -> tuple[OfflineAdmissionResult, ...]:
        return tuple(self._admission_history)

    def process_handoff(
        self,
        handoff_envelope: HarnessContractEnvelope,
        *,
        registry_auth_envelope: HarnessContractEnvelope,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str | None = None,
    ) -> OfflineAdmissionResult:
        """Verify S8 offline handoff, examine via ACES RM, package via DataCraft, admit to H05 REVIEW_REQUIRED."""
        ok, reason = verify_harness_contract(
            handoff_envelope,
            self._organism.core.key_registry,
            expected_constitution_version=self._organism.core.doctrine.constitution_version,
            expected_policy_digest=self._organism.core.doctrine.policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({S8_MEMORY_COMPONENT}),
            expected_contract_type="PostRuntimeHandoff",
        )
        if not ok:
            raise HarnessContractError(f"Offline System B rejected unverified PostRuntimeHandoff: {reason}")

        p = handoff_envelope.payload
        if p.get("offline_only") is not True:
            raise HarnessContractError("REC-04 Law of Separation violation: PostRuntimeHandoff must set offline_only=True.")
        if not p.get("eligible_for_s9_regeneration"):
            raise HarnessContractError("PostRuntimeHandoff is not eligible for S9 regeneration.")

        ts = now_utc or _utc_now()
        mission_id = str(p["mission_id"])
        handoff_id = str(p["handoff_id"])
        if handoff_id in self._processed_handoff_ids:
            raise HarnessContractError(
                f"Duplicate offline PostRuntimeHandoff replay blocked: {handoff_id!r} already processed."
            )

        # Pull validated Regenerative Memory record for this mission (read-only)
        regen_rec = next(
            (r for r in reversed(self._organism.harness.memory.regenerative_records) if r.get("mission_id") == mission_id),
            None,
        )
        domains = tuple(str(d) for d in (regen_rec.get("domains") if regen_rec else ("general_reasoning",)))

        # Griot Evolution Face (BEFORE ACES RM / DataCraft / Reconstitution):
        # Passively transmit preserved cultural, narrative, and contributor context so offline evolution is NEVER culturally blind!
        from sion_core.runtime.system_specs import OFFLINE_S9_METABOLISM_SERVICE

        griot_ctx = self._organism.harness.memory.griot.transmit_evolution_context(
            requester_component=OFFLINE_S9_METABOLISM_SERVICE,
            domains=domains,
            purpose="s9_aces_rm_datacraft_anti_erasure_grounding",
            mission_id=mission_id,
            now_utc=ts,
        )
        # Fail-closed cryptographic verification of transmitted GriotContextPackage BEFORE ACES RM examination!
        if not self._organism.harness.memory.griot.verify_context_package(griot_ctx):
            raise HarnessContractError(
                f"Offline System B rejected unverified GriotContextPackage {griot_ctx.package_id!r}."
            )
        all_warnings = list(griot_ctx.decontextualization_warnings)
        warnings_txt = "; ".join(all_warnings)
        if len(warnings_txt) > 2000:
            kept: list[str] = []
            used = 0
            for w in all_warnings:
                if used + len(w) + 2 > 1940:
                    break
                kept.append(w)
                used += len(w) + 2
            omitted = len(all_warnings) - len(kept)
            warnings_txt = "; ".join(kept) + f"; [+{omitted} more anti-erasure warning(s) truncated]"
        truth_ids = [t.truth_id for t in griot_ctx.primordial_seed_truths]
        source_summary = (
            f"Verified mission {mission_id} (source_commit={p['source_commit_id']}, "
            f"reflection={p['reflection_id']}, domains={list(domains)}, "
            f"origin={creator_attribution.origin_seed_id}, "
            f"griot_pkg={griot_ctx.package_id}, "
            f"primordial_truths={truth_ids}, "
            f"anti_erasure_warnings={warnings_txt})."
        )

        exam = self.aces_rm.examine_source(
            source_id=f"handoff:{handoff_id}",
            source_title=f"Mission {mission_id} Verified Intelligence",
            raw_content=source_summary,
            domains=domains,
            creator_attribution=creator_attribution,
            operating_mode="competence_manufacturing",
            now_utc=ts,
        )
        dc_pkg = self.datacraft.package_examination(
            mission_id=mission_id,
            exam=exam,
            creator_attribution=creator_attribution,
            now_utc=ts,
        )
        candidate = self.aces_rm.manufacture_mikh_candidate(
            exam=exam,
            domains=domains,
            capabilities=("analyze", "verify", "synthesize"),
            creator_attribution=creator_attribution,
        )
        # Spec 10 Regenerative Intelligence Specification (REC-04): enforce BEFORE mutating H05 catalog!
        from sion_core.runtime.system_specs import (
            OFFLINE_S9_METABOLISM_SERVICE,
            enforce_regenerative_separation,
        )

        orig_seed_rec = self.aces_rm._original_seed_registry.get(exam.source_id)
        seed_mutated = (
            orig_seed_rec is None
            or orig_seed_rec.content_sha256 != canonical_digest({"source_id": exam.source_id, "raw_content": source_summary})
        )
        enforce_regenerative_separation(
            actor_component=OFFLINE_S9_METABOLISM_SERVICE,
            action="EMIT_CANDIDATE",
            mutates_original_seed=seed_mutated,
            target_status=str(candidate.lifecycle_state),
            blocks_live_spine=(p.get("offline_only") is not True),
        )
        admitted = self._organism.harness.css_registry.register_constructed_candidate(
            registry_auth_envelope,
            candidate,
            now_utc=ts,
        )
        enforce_regenerative_separation(
            actor_component=OFFLINE_S9_METABOLISM_SERVICE,
            action="INGEST_OFFLINE_ASSET",
            mutates_original_seed=False,
            target_status=str(admitted.lifecycle_state),
            blocks_live_spine=(p.get("offline_only") is not True),
        )
        result = OfflineAdmissionResult(
            handoff_id=handoff_id,
            mission_id=mission_id,
            examination=exam,
            datacraft_package=dc_pkg,
            admitted_module=admitted,
            admitted_at=ts,
            griot_context_package=griot_ctx,
        )
        self._processed_handoff_ids.add(handoff_id)
        self._admission_history.append(result)
        return result

    def drain_offline_queue(self, *, now_utc: str | None = None) -> tuple[OfflineAdmissionResult, ...]:
        """Asynchronously drain all unprocessed signed S8 PostRuntimeHandoff envelopes."""
        ts, exp_ts = _resolve_utc_window(now_utc, None)
        results: list[OfflineAdmissionResult] = []

        for handoff_env in self._organism.harness.memory.offline_handoff_queue:
            hid = str(handoff_env.payload.get("handoff_id") or handoff_env.contract_id)
            if hid in self._processed_handoff_ids:
                continue
            attr_d = handoff_env.creator_attribution
            attr = OriginalSeedCreatorAttribution(
                origin_seed_id=str(attr_d["origin_seed_id"]),
                origin_digest=str(attr_d["origin_digest"]),
                creator_id=str(attr_d["creator_id"]),
                creator_display_name=str(attr_d["creator_display_name"]),
                created_at=str(attr_d["created_at"]),
                platform_attestation_key_id=str(attr_d["platform_attestation_key_id"]),
                creator_signature_b64=attr_d.get("creator_signature_b64"),
                creator_public_key_b64=attr_d.get("creator_public_key_b64"),
                license_terms=attr_d.get("license_terms"),
            )
            auth_env = self._organism.harness.issue_governed_registry_access(
                mission_id=handoff_env.mission_id,
                requester_harness=H05_CSS_REGISTRY_COMPONENT,
                allowed_operations=("READ", "REGISTER_CANDIDATE"),
                parent_sig_id=handoff_env.sig_id,
                creator_attribution=attr,
                now_utc=ts,
                expires_at=exp_ts,
            )
            results.append(
                self.process_handoff(
                    handoff_env,
                    registry_auth_envelope=auth_env,
                    creator_attribution=attr,
                    now_utc=ts,
                )
            )
        return tuple(results)


__all__ = [
    "ACES_DISTINCT_SYSTEMS_BOUNDARY",
    "ACES_RM_12_LAWS",
    "ACES_RM_16_LENSES",
    "ACES_RM_6_MODES",
    "ACESRMEngine",
    "DataCraftDatasetPackage",
    "DataCraftPipeline",
    "ExaminationReport",
    "IntellectualDiscovery",
    "OfflineAdmissionResult",
    "OfflineMetabolismCoordinator",
    "OriginalSeedRecord",
]
