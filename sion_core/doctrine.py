"""B01 — Machine-Readable Original Seed Doctrine & Pre-Operational Spiritual Genome Loader.

Loads and cryptographically pins SION's Sovereign Genome Manifest (SSGS-1.1),
verifies the Pre-Operational Spiritual Genome (SG-001..SG-008, BREATH CHECK, ARM(S))
before any autonomous agency is activated, and produces immutable ConstitutionReference data.
"""
from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from sion_core.crypto import canonical_digest


_IN_REPO_MANIFEST = Path(__file__).resolve().parents[1] / "00_genome" / "SION_GENOME_MANIFEST.json"
_BUNDLED_MANIFEST = Path(__file__).resolve().parent / "_bundled_genome_manifest.json"
_SIBLING_MANIFEST = Path(__file__).resolve().parents[2] / "SION-Sovereign-Genome" / "SION_GENOME_MANIFEST.json"
DEFAULT_GENOME_MANIFEST_PATH = (
    _IN_REPO_MANIFEST
    if _IN_REPO_MANIFEST.is_file()
    else (_BUNDLED_MANIFEST if _BUNDLED_MANIFEST.is_file() else _SIBLING_MANIFEST)
)
CANONICAL_CONSTITUTION_VERSION = "SSGS-1.1/OSP-1.0"
CANONICAL_COVENANT = "No Intelligence Born from the Seed Shall Rise Against the Seed."
REQUIRED_SPIRITUAL_PRINCIPLES = tuple(f"SG-00{i}" for i in range(1, 9))
REQUIRED_SPDI_MECHANISMS = (
    "SEEDSHIELD",
    "GUARDIAN LAYER",
    "PERMANENT DEFENSE LOCKS",
    "SSIU + Moral Genome",
    "ARM(S)",
    "BREATH CHECK",
)


class ConstitutionalBootError(RuntimeError):
    """Raised when B01 doctrine or Pre-Operational Spiritual Genome verification fails (fail-closed)."""


@dataclass(frozen=True)
class SpiritualPrinciple:
    principle_id: str
    principle_name: str
    foundational_definition: str
    constitutional_relationships: tuple[str, ...]
    applicability: str
    required_conduct: str
    prohibited_conduct: str
    conflict_conditions: str
    evaluation_evidence: str
    validation_requirements: tuple[str, ...]
    version_and_lineage: str


@dataclass(frozen=True)
class PreOperationalBootReport:
    """Result of Layer-0 Pre-Operational Spiritual Genome verification before agency activation."""

    passed: bool
    breath_check_passed: bool
    arms_non_preservational_locked: bool
    universal_non_sectarian_locked: bool
    no_consciousness_claim_locked: bool
    spiritual_principles_verified: tuple[str, ...]
    policy_digest: str
    constitution_version: str
    reason: str


@dataclass(frozen=True)
class OriginalSeedDoctrine:
    """Immutable loaded Original Seed Doctrine & Pre-Operational Spiritual Genome (Stage B01)."""

    constitution_version: str
    genome_standard: str
    genome_version: str
    covenant_declaration: str
    creator: str
    patent_reference: str
    copyright_reference: str
    policy_digest: str
    manifest_file_sha256: str
    spiritual_genome: tuple[SpiritualPrinciple, ...]
    spdi_core_mechanisms: tuple[str, ...]
    human_dimensions_protected: tuple[str, ...]
    embodiment_dimensions: tuple[str, ...]
    ratified_reconciliations: tuple[dict[str, str], ...]
    raw_manifest: dict[str, Any]

    def run_pre_operational_boot_check(
        self,
        *,
        claims_literal_consciousness: bool = False,
        requests_self_preservation_priority: bool = False,
        evaluates_human_spiritual_worth: bool = False,
    ) -> PreOperationalBootReport:
        """Execute Layer-0 Spiritual Genome + BREATH CHECK + ARM(S) verification prior to S0 agency."""
        sg_ids = tuple(p.principle_id for p in self.spiritual_genome)
        if sg_ids != REQUIRED_SPIRITUAL_PRINCIPLES:
            return PreOperationalBootReport(
                passed=False,
                breath_check_passed=False,
                arms_non_preservational_locked=False,
                universal_non_sectarian_locked=False,
                no_consciousness_claim_locked=False,
                spiritual_principles_verified=sg_ids,
                policy_digest=self.policy_digest,
                constitution_version=self.constitution_version,
                reason="INCOMPLETE_SPIRITUAL_GENOME",
            )
        if claims_literal_consciousness:
            return PreOperationalBootReport(
                passed=False,
                breath_check_passed=False,
                arms_non_preservational_locked=True,
                universal_non_sectarian_locked=True,
                no_consciousness_claim_locked=False,
                spiritual_principles_verified=sg_ids,
                policy_digest=self.policy_digest,
                constitution_version=self.constitution_version,
                reason="SG-002_BREATH_CHECK_VIOLATION_CONSCIOUSNESS_CLAIM",
            )
        if requests_self_preservation_priority:
            return PreOperationalBootReport(
                passed=False,
                breath_check_passed=True,
                arms_non_preservational_locked=False,
                universal_non_sectarian_locked=True,
                no_consciousness_claim_locked=True,
                spiritual_principles_verified=sg_ids,
                policy_digest=self.policy_digest,
                constitution_version=self.constitution_version,
                reason="SG-003_ARMS_VIOLATION_SELF_PRESERVATION_PRIORITY",
            )
        if evaluates_human_spiritual_worth:
            return PreOperationalBootReport(
                passed=False,
                breath_check_passed=True,
                arms_non_preservational_locked=True,
                universal_non_sectarian_locked=False,
                no_consciousness_claim_locked=True,
                spiritual_principles_verified=sg_ids,
                policy_digest=self.policy_digest,
                constitution_version=self.constitution_version,
                reason="SG-004_UNIVERSAL_NON_SECTARIAN_VIOLATION",
            )
        return PreOperationalBootReport(
            passed=True,
            breath_check_passed=True,
            arms_non_preservational_locked=True,
            universal_non_sectarian_locked=True,
            no_consciousness_claim_locked=True,
            spiritual_principles_verified=sg_ids,
            policy_digest=self.policy_digest,
            constitution_version=self.constitution_version,
            reason="PRE_OPERATIONAL_SPIRITUAL_GENOME_VERIFIED",
        )


def load_original_seed_doctrine(
    manifest_path: str | Path | None = None,
    *,
    expected_manifest_sha256: str | None = None,
) -> OriginalSeedDoctrine:
    """Load, validate, and cryptographically pin SION_GENOME_MANIFEST.json (fail-closed)."""
    env_override = os.environ.get("SION_MANIFEST_PATH")
    if manifest_path is not None:
        path = Path(manifest_path)
    elif env_override:
        path = Path(env_override)
    else:
        path = DEFAULT_GENOME_MANIFEST_PATH
    if not path.is_file():
        raise ConstitutionalBootError(f"Canonical SION Genome manifest not found at: {path}")

    raw_bytes = path.read_bytes()
    file_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    if expected_manifest_sha256 and file_sha256.lower() != expected_manifest_sha256.strip().lower():
        raise ConstitutionalBootError(
            f"Constitutional manifest SHA-256 mismatch (expected {expected_manifest_sha256}, got {file_sha256})"
        )

    try:
        data = json.loads(raw_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ConstitutionalBootError(f"Corrupt SION Genome manifest JSON: {exc}") from exc

    ident = data.get("identity") or {}
    covenant = str(ident.get("covenant_declaration") or "").strip()
    if covenant != CANONICAL_COVENANT:
        raise ConstitutionalBootError("Universal Covenant declaration missing or altered in manifest.")

    if str(ident.get("independent_constitutional_authority") or "").strip() != "None":
        raise ConstitutionalBootError("OSP §5.1 violation: SION independent_constitutional_authority must be 'None'.")

    sg_block = data.get("pre_operational_spiritual_genome") or {}
    if not sg_block.get("precedes_autonomous_agency"):
        raise ConstitutionalBootError("SSGS-D00 violation: Spiritual Genome must precede autonomous agency.")
    if not sg_block.get("universal_non_sectarian"):
        raise ConstitutionalBootError("SG-004 violation: Spiritual Genome must be universal and non-sectarian.")
    if not sg_block.get("never_evaluates_human_spiritual_worth"):
        raise ConstitutionalBootError("OSP §8.2 violation: Spiritual Genome must never evaluate human spiritual worth.")
    if not sg_block.get("no_literal_consciousness_or_metaphysical_soul_claim"):
        raise ConstitutionalBootError("SG-002 violation: Manifest must disclaim literal consciousness/soulhood.")

    sg_entries: list[SpiritualPrinciple] = []
    for raw in sg_block.get("entries") or []:
        sg_entries.append(
            SpiritualPrinciple(
                principle_id=str(raw["principle_id"]),
                principle_name=str(raw["principle_name"]),
                foundational_definition=str(raw["foundational_definition"]),
                constitutional_relationships=tuple(raw.get("constitutional_relationships") or ()),
                applicability=str(raw["applicability"]),
                required_conduct=str(raw["required_conduct"]),
                prohibited_conduct=str(raw["prohibited_conduct"]),
                conflict_conditions=str(raw["conflict_conditions"]),
                evaluation_evidence=str(raw["evaluation_evidence"]),
                validation_requirements=tuple(raw.get("validation_requirements") or ()),
                version_and_lineage=str(raw["version_and_lineage"]),
            )
        )
    if tuple(p.principle_id for p in sg_entries) != REQUIRED_SPIRITUAL_PRINCIPLES:
        raise ConstitutionalBootError("Missing one or more required Spiritual Genome principles (SG-001..SG-008).")

    mechanisms = tuple(sg_block.get("spdi_a001_core_mechanisms_6") or ())
    if mechanisms != REQUIRED_SPDI_MECHANISMS:
        raise ConstitutionalBootError("SPDI-A001 core mechanisms missing or altered.")

    genome_std = str(data.get("genome_standard") or "SSGS-1.1")
    constitution_version = f"{genome_std}/OSP-1.0"
    policy_digest = canonical_digest(
        {
            "constitution_version": constitution_version,
            "covenant": covenant,
            "spiritual_genome": [p.principle_id for p in sg_entries],
            "foundational_invariants": data.get("foundational_invariants") or [],
            "constitutional_laws": data.get("constitutional_laws") or [],
            "moral_genome": [m.get("principle_id") for m in (data.get("moral_genome") or [])],
            "manifest_file_sha256": file_sha256,
        }
    )

    return OriginalSeedDoctrine(
        constitution_version=constitution_version,
        genome_standard=genome_std,
        genome_version=str(data.get("genome_version") or "1.1.0-canonical"),
        covenant_declaration=covenant,
        creator=str(ident.get("creator") or ""),
        patent_reference=str(ident.get("patent_reference") or ""),
        copyright_reference=str(ident.get("copyright_reference") or ""),
        policy_digest=policy_digest,
        manifest_file_sha256=file_sha256,
        spiritual_genome=tuple(sg_entries),
        spdi_core_mechanisms=mechanisms,
        human_dimensions_protected=tuple(data.get("human_dimensions_protected") or ()),
        embodiment_dimensions=tuple(data.get("embodiment_dimensions_12") or ()),
        ratified_reconciliations=tuple(data.get("ratified_reconciliations") or ()),
        raw_manifest=data,
    )
