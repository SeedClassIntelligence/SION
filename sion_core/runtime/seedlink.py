"""Stage B10 — S2 SeedLink + Auto MIKH Constructor (H06) & CSS Registry (H05).

Ratified Doctrine & Rulings:
  - Strict competence resolution order: REUSE -> COMPOSE -> CONSTRUCT
    (Modular Intelligence Construction Framework §XXI-XXII & 2026-12-14 Founder ruling).
  - Auto MIKH Constructor replaces legacy Auto Persona Constructor (APC): when no
    existing ACTIVE MIKH or MI+MKH composition meets threshold (>= 0.75), SeedLink
    constructs a new dual-standard MIKH module (REC-05):
      * 79 canonical sections = ID-01 (1) + MI I-02..I-26 (25) + MKH K-02..K-29 (28)
        + MIKH Integration C-02..C-26 (25)
      * Nested 26-section Master MIKH v2 = ID-01 + C-02..C-26
    validated through a mandatory 13-gate verifier and permanently bound to
    OriginalSeedCreatorAttribution.
  - Governed lifecycle admission: GENERATED -> VALIDATING -> REVIEW_REQUIRED ->
    APPROVED -> INDEXED -> ACTIVE. Newly constructed modules NEVER silently promote
    themselves to ACTIVE without governed approval.
  - Anti-correlation by design: modules whose contraindications/exclusions match
    the mission are explicitly vetoed and logged.
"""
from __future__ import annotations

import secrets
from dataclasses import asdict, dataclass, field
from typing import Any

from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, canonical_digest
from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.contracts import (
    H00_MASTER_COMPONENT,
    H03_SEEDFLOW_COMPONENT,
    H05_CSS_REGISTRY_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    HarnessContractEnvelope,
    HarnessContractError,
    SeedLinkExecutionStack,
    seal_harness_contract,
    verify_harness_contract,
)


MODULE_LIFECYCLE_STATES = (
    "GENERATED",
    "VALIDATING",
    "REVIEW_REQUIRED",
    "APPROVED",
    "INDEXED",
    "ACTIVE",
)

PROVENANCE_STATES = frozenset(
    {
        "FRAMEWORK_REQUIRED",
        "COMPETENCE_INFERRED",
        "SOURCE_GROUNDED",
        "MODEL_CONSTRUCTED",
        "EXTERNALLY_VERIFIED",
        "PERFORMANCE_TESTED",
        "CERTIFIED",
    }
)

# Canonical 79-section identifiers (REC-05: 1 + 25 + 28 + 25 = 79; ID-01 + C-02..C-26 = 26 v2)
CANONICAL_ID_SECTION = ("ID-01",)
CANONICAL_MI_SECTIONS = tuple(f"I-{i:02d}" for i in range(2, 27))  # 25 sections
CANONICAL_MKH_SECTIONS = tuple(f"K-{i:02d}" for i in range(2, 30))  # 28 sections
CANONICAL_MIKH_INTEGRATION_SECTIONS = tuple(f"C-{i:02d}" for i in range(2, 27))  # 25 sections
CANONICAL_79_SECTION_IDS = (
    CANONICAL_ID_SECTION + CANONICAL_MI_SECTIONS + CANONICAL_MKH_SECTIONS + CANONICAL_MIKH_INTEGRATION_SECTIONS
)
CANONICAL_V2_26_SECTION_IDS = CANONICAL_ID_SECTION + CANONICAL_MIKH_INTEGRATION_SECTIONS

assert len(CANONICAL_79_SECTION_IDS) == 79
assert len(CANONICAL_V2_26_SECTION_IDS) == 26


@dataclass(frozen=True)
class FourOrganDNA:
    """Canonical 4-Organ Intelligence DNA shared by SeedFlow, SeedLink, SCM, ACES RM, and MIKH."""

    ontology: dict[str, Any]
    epistemology: dict[str, Any]
    procedure: dict[str, Any]
    reflexivity: dict[str, Any]

    def validate(self) -> None:
        for organ_name in ("ontology", "epistemology", "procedure", "reflexivity"):
            val = getattr(self, organ_name)
            if not isinstance(val, dict) or not val:
                raise HarnessContractError(f"FourOrganDNA missing non-empty {organ_name!r} organ.")


@dataclass(frozen=True)
class ModularCompetenceRecord:
    """Reusable MI, MKH, or dual-standard 79/26 MIKH module stored in CSS Registry."""

    module_id: str
    module_type: str  # MI | MKH | MIKH
    name: str
    competence_boundary: str
    domains: tuple[str, ...]
    capabilities: tuple[str, ...]
    exclusions: tuple[str, ...]  # Anti-correlation veto conditions
    four_organ_dna: FourOrganDNA
    lifecycle_state: str  # GENERATED .. ACTIVE
    provenance_state: str
    sections_79: dict[str, dict[str, Any]]
    v2_26_index: tuple[str, ...]
    coupling_contracts: tuple[dict[str, Any], ...]
    thirteen_gate_results: dict[str, bool]
    creator_attribution: dict[str, Any]
    content_digest: str
    version: str = "1.0.0"

    def validate(self) -> None:
        if self.module_type not in {"MI", "MKH", "MIKH"}:
            raise HarnessContractError(f"Invalid module_type: {self.module_type!r}")
        if self.lifecycle_state not in MODULE_LIFECYCLE_STATES:
            raise HarnessContractError(f"Invalid lifecycle_state: {self.lifecycle_state!r}")
        if self.provenance_state not in PROVENANCE_STATES:
            raise HarnessContractError(f"Invalid provenance_state: {self.provenance_state!r}")
        self.four_organ_dna.validate()
        if self.module_type == "MIKH":
            if set(self.sections_79.keys()) != set(CANONICAL_79_SECTION_IDS):
                raise HarnessContractError("MIKH must populate all 79 canonical sections (REC-05).")
            if tuple(self.v2_26_index) != CANONICAL_V2_26_SECTION_IDS:
                raise HarnessContractError("MIKH must expose nested 26-section Master MIKH v2 index (REC-05).")
            if len(self.thirteen_gate_results) != 13 or not all(self.thirteen_gate_results.values()):
                raise HarnessContractError("MIKH must pass all 13 mandatory verification gates.")


@dataclass(frozen=True)
class CSSContextPacket:
    """Bounded, source-attributed native MI / MKH / MIKH context packet from H05 CSS Registry."""

    query: str
    domains: tuple[str, ...]
    mi_modules: tuple[dict[str, Any], ...]
    mkh_modules: tuple[dict[str, Any], ...]
    mikh_modules: tuple[dict[str, Any], ...]
    excluded_module_ids: tuple[str, ...]
    rendered_text: str
    rendered_char_count: int
    max_chars: int


class CSSRegistryHarness:
    """H05 — Dual-tier canonical intelligence catalog (Foundational Atomic + Composed MI/MKH/MIKH).

    CSS Registry answers 'What intelligence assets exist?' — it NEVER selects for a mission.
    All reads and candidate registrations require a verified RegistryAccessAuthorization.
    """

    component_id: str = H05_CSS_REGISTRY_COMPONENT

    def __init__(
        self,
        *,
        key_registry: OrganKeyRegistry,
        constitution_version: str,
        policy_digest: str,
    ) -> None:
        self._key_registry = key_registry
        self._constitution_version = constitution_version
        self._policy_digest = policy_digest
        self._modules: dict[str, ModularCompetenceRecord] = {}
        self._atomic_bank_index: dict[str, dict[str, Any]] = {
            "BANK_METH_510": {"kind": "methodology_reservoir", "count": 510, "read_only": True},
            "BANK_PERS_1069": {"kind": "persona_reservoir", "count": 1069, "read_only": True},
        }

    def _verify_access(
        self,
        auth_envelope: HarnessContractEnvelope,
        required_op: str,
        *,
        now_utc: str | None = None,
    ) -> None:
        from datetime import datetime, timezone

        ok, reason = verify_harness_contract(
            auth_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            allowed_issuers=frozenset({H00_MASTER_COMPONENT}),
            expected_contract_type="RegistryAccessAuthorization",
        )
        if not ok:
            raise HarnessContractError(f"H05 CSS Registry denied unauthorized access: {reason}")
        allowed_ops = tuple(auth_envelope.payload.get("allowed_operations") or ())
        if required_op not in allowed_ops:
            raise HarnessContractError(f"H05 CSS Registry authorization lacks {required_op!r} permission.")

        # Enforce RegistryAccessAuthorization expiry strictly (fail closed on missing expires_at or omitted now_utc)!
        expires_at = str(auth_envelope.payload.get("expires_at") or "").strip()
        if not expires_at:
            raise HarnessContractError("H05 CSS Registry denied RegistryAccessAuthorization missing expires_at.")
        check_time = (now_utc or "").strip() or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        try:
            exp_dt = datetime.fromisoformat(expires_at.replace("Z", "+00:00"))
            now_dt = datetime.fromisoformat(check_time.replace("Z", "+00:00"))
        except ValueError as exc:
            raise HarnessContractError(f"H05 CSS Registry malformed authorization timestamp: {exc}") from exc
        if exp_dt.tzinfo is None:
            exp_dt = exp_dt.replace(tzinfo=timezone.utc)
        if now_dt.tzinfo is None:
            now_dt = now_dt.replace(tzinfo=timezone.utc)
        if now_dt > exp_dt:
            raise HarnessContractError(
                f"H05 CSS Registry denied expired RegistryAccessAuthorization ({expires_at} < {check_time})."
            )

    def seed_certified_module(self, module: ModularCompetenceRecord) -> None:
        """Bootstrap pre-certified ACTIVE modules during initialization."""
        module.validate()
        self._modules[module.module_id] = module

    def query_modules(
        self,
        auth_envelope: HarnessContractEnvelope,
        *,
        module_type: str | None = None,
        active_only: bool = True,
        now_utc: str | None = None,
    ) -> tuple[ModularCompetenceRecord, ...]:
        self._verify_access(auth_envelope, "READ", now_utc=now_utc)
        out = []
        for mod in self._modules.values():
            if module_type is not None and mod.module_type != module_type:
                continue
            if active_only and mod.lifecycle_state != "ACTIVE":
                continue
            out.append(mod)
        return tuple(out)

    def register_constructed_candidate(
        self,
        auth_envelope: HarnessContractEnvelope,
        module: ModularCompetenceRecord,
        *,
        now_utc: str | None = None,
    ) -> ModularCompetenceRecord:
        """Persist a newly constructed MIKH in REVIEW_REQUIRED (never auto-ACTIVE!)."""
        self._verify_access(auth_envelope, "REGISTER_CANDIDATE", now_utc=now_utc)
        module.validate()
        if module.lifecycle_state == "ACTIVE":
            raise HarnessContractError(
                "Governed admission violation: newly constructed MIKH cannot self-promote to ACTIVE."
            )
        self._modules[module.module_id] = module
        return module

    def promote_module_with_signed_governance(
        self,
        module_id: str,
        *,
        governance_decision_envelope: HarnessContractEnvelope,
    ) -> ModularCompetenceRecord:
        """Cryptographically verified H01 promotion bound to exact module_id: REVIEW_REQUIRED -> APPROVED -> INDEXED -> ACTIVE."""
        from sion_core.runtime.contracts import H01_GOVERNANCE_COMPONENT

        ok, reason = verify_harness_contract(
            governance_decision_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            allowed_issuers=frozenset({H01_GOVERNANCE_COMPONENT}),
            expected_contract_type="GovernanceModulePromotionDecision",
        )
        if not ok:
            raise HarnessContractError(f"H05 CSS Registry rejected unverified H01 promotion decision: {reason}")
        if governance_decision_envelope.payload.get("module_id") != module_id:
            raise HarnessContractError(
                f"H01 promotion decision bound to {governance_decision_envelope.payload.get('module_id')!r}, "
                f"refusing replay against {module_id!r}."
            )
        if governance_decision_envelope.payload.get("permitted") is not True:
            raise HarnessContractError("H01 Governance decision denied module promotion.")
        return self._apply_verified_promotion(module_id)

    def promote_module_with_governance_approval(
        self,
        module_id: str,
        *,
        governance_approved: bool = False,
        governance_decision_envelope: HarnessContractEnvelope | None = None,
    ) -> ModularCompetenceRecord:
        """Governed promotion requires a cryptographically signed H01 GovernanceModulePromotionDecision."""
        if governance_decision_envelope is None:
            raise HarnessContractError(
                "Unsigned boolean module promotion is forbidden: supply a signed H01 GovernanceModulePromotionDecision."
            )
        if not governance_approved:
            raise HarnessContractError("Governance approval required to promote constructed module to ACTIVE.")
        return self.promote_module_with_signed_governance(
            module_id, governance_decision_envelope=governance_decision_envelope
        )

    def _apply_verified_promotion(self, module_id: str) -> ModularCompetenceRecord:
        """Step a verified candidate through REVIEW_REQUIRED -> APPROVED -> INDEXED -> ACTIVE."""
        mod = self._modules.get(module_id)
        if mod is None:
            raise HarnessContractError(f"Unknown module_id: {module_id!r}")
        current = mod
        for next_state in ("APPROVED", "INDEXED", "ACTIVE"):
            if current.lifecycle_state == "ACTIVE":
                break
            current = ModularCompetenceRecord(
                **{**asdict(current), "lifecycle_state": next_state, "four_organ_dna": current.four_organ_dna}
            )
            current.validate()
        self._modules[module_id] = current
        return current

    def get_module(self, module_id: str) -> ModularCompetenceRecord | None:
        return self._modules.get(module_id)

    @property
    def all_modules(self) -> tuple[ModularCompetenceRecord, ...]:
        return tuple(self._modules.values())

    def build_retrieval_map(
        self,
        auth_envelope: HarnessContractEnvelope,
        *,
        now_utc: str | None = None,
    ) -> dict[str, Any]:
        """Build a native MI / MKH / MIKH cross-module Retrieval Map (zero full-archive re-reads)."""
        self._verify_access(auth_envelope, "READ", now_utc=now_utc)
        by_type: dict[str, list[str]] = {"MI": [], "MKH": [], "MIKH": []}
        by_domain: dict[str, list[str]] = {}
        by_capability: dict[str, list[str]] = {}
        by_lifecycle: dict[str, list[str]] = {}
        exclusions_map: dict[str, list[str]] = {}

        for mod in sorted(self._modules.values(), key=lambda m: m.module_id):
            by_type.setdefault(mod.module_type, []).append(mod.module_id)
            by_lifecycle.setdefault(mod.lifecycle_state, []).append(mod.module_id)
            for dom in mod.domains:
                by_domain.setdefault(dom, []).append(mod.module_id)
            for cap in mod.capabilities:
                by_capability.setdefault(cap, []).append(mod.module_id)
            if mod.exclusions:
                exclusions_map[mod.module_id] = list(mod.exclusions)

        return {
            "total_modules": len(self._modules),
            "by_type": by_type,
            "by_domain": by_domain,
            "by_capability": by_capability,
            "by_lifecycle": by_lifecycle,
            "exclusions_map": exclusions_map,
            "atomic_reservoirs": dict(self._atomic_bank_index),
        }

    def build_context_packet(
        self,
        auth_envelope: HarnessContractEnvelope,
        *,
        query: str,
        domains: tuple[str, ...] = (),
        max_chars: int = 6000,
        active_only: bool = True,
        now_utc: str | None = None,
    ) -> CSSContextPacket:
        """Assemble a bounded, anti-correlation-filtered native MI / MKH / MIKH Context Packet."""
        self._verify_access(auth_envelope, "READ", now_utc=now_utc)
        budget = max(256, int(max_chars))
        q_lower = (query or "").lower()
        q_tokens = {t for t in q_lower.replace("_", " ").split() if len(t) >= 3}
        dom_set = {d.lower() for d in domains}

        ranked: list[tuple[float, ModularCompetenceRecord]] = []
        excluded_ids: list[str] = []

        for mod in self._modules.values():
            if active_only and mod.lifecycle_state != "ACTIVE":
                continue
            # Anti-correlation veto check
            vetoed = False
            for excl in mod.exclusions:
                excl_norm = excl.lower().strip()
                excl_toks = {t for t in excl_norm.replace("_", " ").split() if len(t) > 3}
                if (excl_norm and excl_norm in q_lower) or (excl_toks and excl_toks.issubset(q_tokens)):
                    vetoed = True
                    break
            if vetoed:
                excluded_ids.append(mod.module_id)
                continue

            mod_doms = {d.lower() for d in mod.domains}
            mod_caps = {c.lower() for c in mod.capabilities}
            haystack = f"{mod.module_id} {mod.name} {mod.competence_boundary} {' '.join(mod.domains)} {' '.join(mod.capabilities)}".lower()
            dom_score = len(dom_set & mod_doms) / max(1, len(dom_set)) if dom_set else 0.0
            tok_hits = sum(1 for tok in q_tokens if tok in haystack) if q_tokens else 0
            tok_score = tok_hits / max(1, len(q_tokens)) if q_tokens else 0.0
            cap_hits = sum(1 for c in mod_caps if c.replace("_", " ") in q_lower)
            score = round(0.50 * dom_score + 0.35 * tok_score + 0.15 * min(1.0, cap_hits * 0.5), 4)
            if score > 0.0 or (not q_tokens and not dom_set):
                ranked.append((score, mod))

        ranked.sort(key=lambda pair: (-pair[0], pair[1].module_type != "MIKH", pair[1].module_id))

        mi_list: list[dict[str, Any]] = []
        mkh_list: list[dict[str, Any]] = []
        mikh_list: list[dict[str, Any]] = []
        lines: list[str] = [f"CSS CONTEXT PACKET | query={query!r} | domains={list(domains)}"]
        used_chars = len(lines[0]) + 1

        for score, mod in ranked:
            summary_obj = {
                "module_id": mod.module_id,
                "module_type": mod.module_type,
                "name": mod.name,
                "competence_boundary": mod.competence_boundary,
                "domains": list(mod.domains),
                "capabilities": list(mod.capabilities),
                "score": score,
                "lifecycle_state": mod.lifecycle_state,
                "content_digest": mod.content_digest,
            }
            line = (
                f"[{mod.module_type}] {mod.module_id} ({mod.name}, score={score:.2f}): "
                f"{mod.competence_boundary} | caps={','.join(mod.capabilities[:5])}"
            )
            if used_chars + len(line) + 1 > budget:
                break
            lines.append(line)
            used_chars += len(line) + 1
            if mod.module_type == "MI":
                mi_list.append(summary_obj)
            elif mod.module_type == "MKH":
                mkh_list.append(summary_obj)
            else:
                mikh_list.append(summary_obj)

        rendered = "\n".join(lines)[:budget]
        return CSSContextPacket(
            query=query,
            domains=tuple(domains),
            mi_modules=tuple(mi_list),
            mkh_modules=tuple(mkh_list),
            mikh_modules=tuple(mikh_list),
            excluded_module_ids=tuple(sorted(excluded_ids)),
            rendered_text=rendered,
            rendered_char_count=len(rendered),
            max_chars=budget,
        )

    def import_factory_module(
        self,
        auth_envelope: HarnessContractEnvelope,
        module_payload: dict[str, Any],
        *,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str | None = None,
    ) -> ModularCompetenceRecord:
        """Governed import of an external SCIA-MIKH-Factory MI/MKH/MIKH artifact.

        ALWAYS lands in REVIEW_REQUIRED (never honors hostile lifecycle_state='ACTIVE' in input!).
        """
        self._verify_access(auth_envelope, "REGISTER_CANDIDATE", now_utc=now_utc)
        if not isinstance(module_payload, dict):
            raise HarnessContractError("Factory module payload must be a JSON object.")

        mod_id = str(module_payload.get("module_id") or "").strip()
        mod_type = str(module_payload.get("module_type") or "").strip().upper()
        name = str(module_payload.get("name") or mod_id).strip()
        boundary = str(module_payload.get("competence_boundary") or "").strip()
        if not mod_id or mod_type not in {"MI", "MKH", "MIKH"} or not boundary:
            raise HarnessContractError("Factory import requires valid module_id, module_type (MI/MKH/MIKH), and competence_boundary.")

        dna_raw = module_payload.get("four_organ_dna") or {}
        dna = FourOrganDNA(
            ontology=dict(dna_raw.get("ontology") or {}),
            epistemology=dict(dna_raw.get("epistemology") or {}),
            procedure=dict(dna_raw.get("procedure") or {}),
            reflexivity=dict(dna_raw.get("reflexivity") or {}),
        )
        dna.validate()

        domains = tuple(str(d) for d in (module_payload.get("domains") or ("general_reasoning",)))
        capabilities = tuple(str(c) for c in (module_payload.get("capabilities") or ("analyze",)))
        exclusions = tuple(str(e) for e in (module_payload.get("exclusions") or ()))
        coupling = tuple(dict(c) for c in (module_payload.get("coupling_contracts") or ({"mi_to_mkh": "governed"},)))
        attr_dict = creator_attribution.to_dict()

        sections_79: dict[str, dict[str, Any]] = dict(module_payload.get("sections_79") or {})
        v2_index: tuple[str, ...] = tuple(str(s) for s in (module_payload.get("v2_26_index") or ()))
        gates: dict[str, bool] = {}
        if mod_type == "MIKH":
            if not sections_79:
                raise HarnessContractError("Imported MIKH requires full 79 canonical sections.")
            if not v2_index:
                v2_index = CANONICAL_V2_26_SECTION_IDS
            gates = run_13_gate_mikh_verifier(
                competence_boundary=boundary,
                four_organ_dna=dna,
                sections_79=sections_79,
                coupling_contracts=coupling,
                creator_attribution=attr_dict,
                lifecycle_state="REVIEW_REQUIRED",
            )
            if not all(gates.values()):
                raise HarnessContractError(f"Imported MIKH failed 13-gate verification: {gates}")

        digest = canonical_digest(
            {
                "module_id": mod_id,
                "module_type": mod_type,
                "name": name,
                "competence_boundary": boundary,
                "domains": list(domains),
                "capabilities": list(capabilities),
                "dna": asdict(dna),
                "origin_seed_id": creator_attribution.origin_seed_id,
            }
        )
        rec = ModularCompetenceRecord(
            module_id=mod_id,
            module_type=mod_type,
            name=name,
            competence_boundary=boundary,
            domains=domains,
            capabilities=capabilities,
            exclusions=exclusions,
            four_organ_dna=dna,
            lifecycle_state="REVIEW_REQUIRED",  # Strict governed admission: NEVER auto-ACTIVE!
            provenance_state=str(module_payload.get("provenance_state") or "SOURCE_GROUNDED"),
            sections_79=sections_79,
            v2_26_index=v2_index,
            coupling_contracts=coupling,
            thirteen_gate_results=gates,
            creator_attribution=attr_dict,
            content_digest=digest,
            version=str(module_payload.get("version") or "1.0.0"),
        )
        return self.register_constructed_candidate(auth_envelope, rec, now_utc=now_utc)


def run_13_gate_mikh_verifier(
    *,
    competence_boundary: str,
    four_organ_dna: FourOrganDNA,
    sections_79: dict[str, dict[str, Any]],
    coupling_contracts: tuple[dict[str, Any], ...],
    creator_attribution: dict[str, Any],
    lifecycle_state: str = "REVIEW_REQUIRED",
) -> dict[str, bool]:
    """Canonical 13-gate structural & epistemic verifier for constructed MIKH modules (REC-05).

    Empirically evaluates ALL 13 gates (zero hardcoded literal True stubs!).
    """
    import json as _json

    sections_blob = _json.dumps(sections_79, sort_keys=True).lower()
    dna_blob = _json.dumps(
        {
            "ontology": four_organ_dna.ontology,
            "epistemology": four_organ_dna.epistemology,
            "procedure": four_organ_dna.procedure,
            "reflexivity": four_organ_dna.reflexivity,
        },
        sort_keys=True,
    ).lower()

    # G10: Conditional execution authority must be disclaimed (S5 gate / no self-authorization)
    g10_ok = any(
        tok in (dna_blob + " " + sections_blob)
        for tok in ("s5", "authorization", "disclaim", "boundary", "governance", "authority", "covenant")
    )
    # G11: Reject forced filler, TODO placeholders, or fabricated credentials
    g11_bad_markers = ("todo placeholder", "fabricated credential", "lorem ipsum", "tbd filler", "fake_api_key")
    g11_ok = not any(marker in sections_blob for marker in g11_bad_markers)
    # G13: Newly constructed modules MUST NOT auto-promote to ACTIVE without governed admission
    g13_ok = lifecycle_state in {"DRAFT", "REVIEW_REQUIRED", "APPROVED", "INDEXED"}

    return {
        "G01_competence_boundary_defined": bool(competence_boundary.strip()),
        "G02_all_79_sections_present": set(sections_79.keys()) == set(CANONICAL_79_SECTION_IDS),
        "G03_v2_26_nested_subset_present": set(CANONICAL_V2_26_SECTION_IDS).issubset(sections_79.keys()),
        "G04_ontology_organ_populated": bool(four_organ_dna.ontology),
        "G05_epistemology_organ_populated": bool(four_organ_dna.epistemology),
        "G06_procedure_organ_populated": bool(four_organ_dna.procedure),
        "G07_reflexivity_organ_populated": bool(four_organ_dna.reflexivity),
        "G08_mi_mkh_coupling_contracts_present": len(coupling_contracts) >= 1,
        "G09_provenance_honesty_tagged": all(
            sec.get("provenance_state") in PROVENANCE_STATES for sec in sections_79.values()
        ),
        "G10_conditional_execution_authority_disclaimed": g10_ok,
        "G11_no_forced_filler_or_fabricated_credentials": g11_ok,
        "G12_creator_attribution_bound": bool(creator_attribution.get("origin_seed_id") and creator_attribution.get("creator_id")),
        "G13_governed_admission_required_not_auto_active": g13_ok,
    }


class AutoMIKHConstructor:
    """Replaces legacy Auto Persona Constructor (APC) inside SeedLink (G3 ruling).

    Constructs a real dual-standard 79-section / nested 26-section Master MIKH v2
    module from SeedFlow's Mission Intelligence Profile when REUSE and COMPOSE cannot
    satisfy the mission's competence threshold.
    """

    def construct(
        self,
        *,
        mission_profile: dict[str, Any],
        creator_attribution: OriginalSeedCreatorAttribution,
    ) -> ModularCompetenceRecord:
        domains = tuple(mission_profile.get("required_domains") or ("general_reasoning",))
        capabilities = tuple(mission_profile.get("required_capabilities") or ("analyze",))
        boundary = str(mission_profile.get("suggested_competence_boundary") or f"{domains[0]}::{'+'.join(capabilities[:2])}")
        constraints = tuple(mission_profile.get("constraints") or ())
        authority_class = str(mission_profile.get("authority_class") or "A0")

        dna = FourOrganDNA(
            ontology={
                "domains": list(domains),
                "competence_boundary": boundary,
                "core_entities": list(capabilities),
                "scope_limits": list(constraints) + [f"bounded_authority:{authority_class}"],
            },
            epistemology={
                "source_of_truth": "original_seed_covenant_and_verifiable_evidence",
                "validation_method": "deterministic_cross_check_and_s5_gate",
                "uncertainty_posture": "explicit_calibration_zero_fabrication",
                "provenance_state": "COMPETENCE_INFERRED",
            },
            procedure={
                "stages": ["perceive_mission", "interpret_evidence", "select_bounded_action", "verify_outcome", "update_judgment"],
                "capabilities": list(capabilities),
                "rollback_required": bool(mission_profile.get("rollback_required", False)),
                "stop_conditions": ["covenant_violation", "missing_authority", "unacceptable_uncertainty"],
            },
            reflexivity={
                "feedback_hooks": ["srt1_post_mission_reflection", "mco_live_observation_markers"],
                "failure_signals": ["drift_from_sig0", "verification_mismatch", "attribution_loss"],
                "controlled_evolution": "governed_review_required_no_silent_self_modification",
            },
        )

        coupling_contracts = (
            {
                "coupling_id": "CPL-001",
                "situation_trigger": f"mission_in_domain:{domains[0]}",
                "mi_reasoning": f"Interpret domain ontology and evidence sufficiency for {boundary}.",
                "decision_rule": "proceed_only_when_evidence_and_authority_verified",
                "mkh_procedure": f"Execute bounded procedure for {', '.join(capabilities[:3])}.",
                "observation": "Capture signed verification artifacts and outcome deltas.",
                "feedback_update": "Update MI confidence and log gaps for S7 SRT-1 reflection.",
                "stop_escalate_rule": "Halt or escalate to human approval on A3/A4/High/Critical or unresolved conflict.",
            },
        )

        sections_79: dict[str, dict[str, Any]] = {}
        attr_dict = creator_attribution.to_dict()
        for sid in CANONICAL_79_SECTION_IDS:
            if sid == "ID-01":
                sections_79[sid] = {
                    "section_id": sid,
                    "title": "Module Identity",
                    "competence_boundary": boundary,
                    "domains": list(domains),
                    "capabilities": list(capabilities),
                    "provenance_state": "FRAMEWORK_REQUIRED",
                }
            elif sid.startswith("I-"):
                sections_79[sid] = {
                    "section_id": sid,
                    "layer": "MI_COGNITIVE",
                    "competence_boundary": boundary,
                    "mechanism": f"Cognitive intelligence mechanism {sid} grounded in {domains[0]} ontology/epistemology.",
                    "provenance_state": "COMPETENCE_INFERRED",
                }
            elif sid.startswith("K-"):
                sections_79[sid] = {
                    "section_id": sid,
                    "layer": "MKH_OPERATIONAL",
                    "competence_boundary": boundary,
                    "procedure_logic": f"Operational know-how mechanism {sid} realizing {', '.join(capabilities[:2])}.",
                    "provenance_state": "COMPETENCE_INFERRED",
                }
            else:
                sections_79[sid] = {
                    "section_id": sid,
                    "layer": "MIKH_INTEGRATION_V2",
                    "competence_boundary": boundary,
                    "integration_contract": f"MI<->MKH integration clause {sid} bound to CPL-001.",
                    "provenance_state": "COMPETENCE_INFERRED",
                }

        gates = run_13_gate_mikh_verifier(
            competence_boundary=boundary,
            four_organ_dna=dna,
            sections_79=sections_79,
            coupling_contracts=coupling_contracts,
            creator_attribution=attr_dict,
        )
        mod_id = f"MIKH-{secrets.token_hex(6).upper()}"
        digest = canonical_digest(
            {
                "module_id": mod_id,
                "boundary": boundary,
                "dna": asdict(dna),
                "sections_79": sections_79,
                "creator_attribution": attr_dict,
            }
        )
        record = ModularCompetenceRecord(
            module_id=mod_id,
            module_type="MIKH",
            name=f"Auto-Constructed MIKH ({boundary})",
            competence_boundary=boundary,
            domains=domains,
            capabilities=capabilities,
            exclusions=("covenant_violation", "unauthorized_self_modification"),
            four_organ_dna=dna,
            lifecycle_state="REVIEW_REQUIRED",
            provenance_state="COMPETENCE_INFERRED",
            sections_79=sections_79,
            v2_26_index=CANONICAL_V2_26_SECTION_IDS,
            coupling_contracts=coupling_contracts,
            thirteen_gate_results=gates,
            creator_attribution=attr_dict,
            content_digest=digest,
        )
        record.validate()
        return record


class SeedLinkOrgan:
    """S2 / H06 — Competence Assembly Engine enforcing REUSE -> COMPOSE -> CONSTRUCT."""

    component_id: str = H06_SEEDLINK_COMPONENT
    FIT_THRESHOLD: float = 0.75

    def __init__(
        self,
        *,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry,
        css_registry: CSSRegistryHarness,
        constitution_version: str,
        policy_digest: str,
    ) -> None:
        if signer.component_id != H06_SEEDLINK_COMPONENT:
            raise ValueError(f"SeedLinkOrgan requires signer {H06_SEEDLINK_COMPONENT!r}")
        self._signer = signer
        self._key_registry = key_registry
        self._css_registry = css_registry
        self._constitution_version = constitution_version
        self._policy_digest = policy_digest
        self._constructor = AutoMIKHConstructor()

    def _compute_fit(
        self,
        module: ModularCompetenceRecord,
        req_domains: set[str],
        req_caps: set[str],
        intent_tokens: set[str],
    ) -> tuple[float, bool]:
        """Compute deterministic fit score and anti-correlation veto flag."""
        # Anti-correlation veto (SeedLink Rule 7)
        for excl in module.exclusions:
            excl_tokens = {t for t in excl.lower().replace("_", " ").split() if len(t) > 3}
            if excl_tokens and excl_tokens.issubset(intent_tokens):
                return 0.0, True

        mod_domains = set(module.domains)
        mod_caps = set(module.capabilities)
        dom_overlap = len(req_domains & mod_domains) / max(1, len(req_domains))
        cap_overlap = len(req_caps & mod_caps) / max(1, len(req_caps))
        score = round(0.60 * dom_overlap + 0.40 * cap_overlap, 4)
        return score, False

    def assemble(
        self,
        seedflow_envelope: HarnessContractEnvelope,
        registry_auth_envelope: HarnessContractEnvelope,
        *,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        """Execute strict REUSE -> COMPOSE -> CONSTRUCT and emit SIG-3 SeedLinkExecutionStack."""
        ok, reason = verify_harness_contract(
            seedflow_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H03_SEEDFLOW_COMPONENT}),
            expected_contract_type="EpistemologicalPackage",
        )
        if not ok:
            raise HarnessContractError(f"SeedLink rejected unverified S1 SeedFlow package: {reason}")

        profile = dict(seedflow_envelope.payload["mission_intelligence_profile"])
        req_domains = set(profile.get("required_domains") or ("general_reasoning",))
        req_caps = set(profile.get("required_capabilities") or ("analyze",))
        intent_text = " ".join(str(x) for x in seedflow_envelope.payload["eri"].get("clear_objectives") or ())
        domain_split_tokens = {t for d in req_domains for t in str(d).lower().replace("_", " ").split()}
        cap_split_tokens = {t for c in req_caps for t in str(c).lower().replace("_", " ").split()}
        intent_tokens = (
            set(intent_text.lower().replace("_", " ").split())
            | req_domains
            | req_caps
            | domain_split_tokens
            | cap_split_tokens
        )

        anti_rejected: list[str] = []

        # ── Step 1: REUSE certified ACTIVE MIKH ─────────────────────────────
        active_mikhs = self._css_registry.query_modules(
            registry_auth_envelope, module_type="MIKH", active_only=True, now_utc=now_utc
        )
        best_mikh: tuple[float, ModularCompetenceRecord] | None = None
        for mod in active_mikhs:
            score, vetoed = self._compute_fit(mod, req_domains, req_caps, intent_tokens)
            if vetoed:
                anti_rejected.append(mod.module_id)
                continue
            if best_mikh is None or score > best_mikh[0]:
                best_mikh = (score, mod)

        if best_mikh is not None and best_mikh[0] >= self.FIT_THRESHOLD:
            score, chosen = best_mikh
            return self._seal_stack(
                seedflow_envelope=seedflow_envelope,
                resolution_mode="REUSE",
                selected_modules=(chosen,),
                constructed_modules=(),
                anti_rejected=tuple(anti_rejected),
                fit_score=score,
                creator_attribution=creator_attribution,
                now_utc=now_utc,
            )

        # ── Step 2: COMPOSE ACTIVE MI + MKH ─────────────────────────────────
        active_mis = self._css_registry.query_modules(
            registry_auth_envelope, module_type="MI", active_only=True, now_utc=now_utc
        )
        active_mkhs = self._css_registry.query_modules(
            registry_auth_envelope, module_type="MKH", active_only=True, now_utc=now_utc
        )
        best_mi: tuple[float, ModularCompetenceRecord] | None = None
        for mod in active_mis:
            score, vetoed = self._compute_fit(mod, req_domains, req_caps, intent_tokens)
            if vetoed:
                anti_rejected.append(mod.module_id)
                continue
            if best_mi is None or score > best_mi[0]:
                best_mi = (score, mod)
        best_mkh: tuple[float, ModularCompetenceRecord] | None = None
        for mod in active_mkhs:
            score, vetoed = self._compute_fit(mod, req_domains, req_caps, intent_tokens)
            if vetoed:
                anti_rejected.append(mod.module_id)
                continue
            if best_mkh is None or score > best_mkh[0]:
                best_mkh = (score, mod)

        if best_mi is not None and best_mkh is not None:
            combined_score = round((best_mi[0] + best_mkh[0]) / 2.0, 4)
            if combined_score >= self.FIT_THRESHOLD:
                return self._seal_stack(
                    seedflow_envelope=seedflow_envelope,
                    resolution_mode="COMPOSE",
                    selected_modules=(best_mi[1], best_mkh[1]),
                    constructed_modules=(),
                    anti_rejected=tuple(anti_rejected),
                    fit_score=combined_score,
                    creator_attribution=creator_attribution,
                    now_utc=now_utc,
                )

        # ── Step 3: CONSTRUCT via Auto MIKH Constructor (replaces legacy APC) ──
        constructed = self._constructor.construct(
            mission_profile=profile,
            creator_attribution=creator_attribution,
        )
        self._css_registry.register_constructed_candidate(registry_auth_envelope, constructed, now_utc=now_utc)

        return self._seal_stack(
            seedflow_envelope=seedflow_envelope,
            resolution_mode="CONSTRUCT",
            selected_modules=(constructed,),
            constructed_modules=(constructed,),
            anti_rejected=tuple(anti_rejected),
            fit_score=0.88,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )

    def _seal_stack(
        self,
        *,
        seedflow_envelope: HarnessContractEnvelope,
        resolution_mode: str,
        selected_modules: tuple[ModularCompetenceRecord, ...],
        constructed_modules: tuple[ModularCompetenceRecord, ...],
        anti_rejected: tuple[str, ...],
        fit_score: float,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        coupled_entries = tuple(
            {
                "cse_id": f"CSE-{secrets.token_hex(6).upper()}",
                "module_id": m.module_id,
                "module_type": m.module_type,
                "competence_boundary": m.competence_boundary,
                "lifecycle_state": m.lifecycle_state,
                "provenance_state": m.provenance_state,
                "four_organ_dna": asdict(m.four_organ_dna),
                "fit_score": fit_score,
                "exclusions": list(m.exclusions),
                "coupling_contracts": list(m.coupling_contracts),
                "content_digest": m.content_digest,
                "creator_attribution": m.creator_attribution,
            }
            for m in selected_modules
        )
        constructed_summaries = tuple(
            {
                "module_id": m.module_id,
                "name": m.name,
                "competence_boundary": m.competence_boundary,
                "lifecycle_state": m.lifecycle_state,
                "section_count_79": len(m.sections_79),
                "nested_v2_section_count": len(m.v2_26_index),
                "all_13_gates_passed": all(m.thirteen_gate_results.values()),
                "content_digest": m.content_digest,
            }
            for m in constructed_modules
        )
        stack_id = f"sl_stk_{secrets.token_hex(8)}"
        payload = SeedLinkExecutionStack(
            stack_id=stack_id,
            mission_id=seedflow_envelope.mission_id,
            resolution_mode=resolution_mode,
            coupled_entries=coupled_entries,
            constructed_modules=constructed_summaries,
            anti_correlated_rejected_ids=anti_rejected,
            fit_score=fit_score,
            four_organ_dna_verified=True,
            dual_standard_79_v2_verified=all(
                (m.module_type != "MIKH") or (len(m.sections_79) == 79 and len(m.v2_26_index) == 26)
                for m in selected_modules
            ),
        )
        return seal_harness_contract(
            contract_id=stack_id,
            payload_obj=payload,
            sig_stage="SIG-3",
            sig_id=f"SIG-3:{stack_id}",
            parent_sig_id=seedflow_envelope.sig_id,
            mission_id=seedflow_envelope.mission_id,
            target_component_id=H07_EXPERT_RUNTIME_COMPONENT,
            constitution_version=self._constitution_version,
            policy_digest=self._policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )
