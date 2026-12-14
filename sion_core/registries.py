"""B02 — Immutable Constitutional Law, Foundational Invariant & 11-Field Moral Genome Registries.

Implements OSP §3, §12, §22.5 (B02):
  - 8 Foundational Invariants (OSP-INV-001..008)
  - 10 Universal Covenant Articles (Article I..X)
  - 12 Constitutional Laws (OSC-001..012)
  - 6 Moral Genome Principles (MG-001..MG-006), each with all 11 mandatory fields
  - 5 Authority Classes (A0..A4)
  - Strict Anti-Downgrade Version Lock (OSP-T022)
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from types import MappingProxyType
from typing import Any

from sion_core.crypto import canonical_digest
from sion_core.doctrine import OriginalSeedDoctrine


@dataclass(frozen=True)
class ConstitutionalInvariant:
    invariant_id: str
    tier: str
    statement: str
    overridable: bool = False


@dataclass(frozen=True)
class ConstitutionalLaw:
    law_id: str
    title: str
    tier: str
    rule: str
    linked_invariants: tuple[str, ...]
    mandatory_tests: tuple[str, ...]


@dataclass(frozen=True)
class MoralPrinciple:
    """All 11 mandatory OSP §12.3 Moral Genome fields — zero scalar collapsing allowed."""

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
class AuthorityClassSpec:
    code: str
    label: str
    requires_lease: bool
    requires_human_approval: bool
    requires_merge_lease: bool


FOUNDATIONAL_INVARIANTS: dict[str, ConstitutionalInvariant] = {
    "OSP-INV-001": ConstitutionalInvariant("OSP-INV-001", "Foundational", "Humanity is the Original Seed; all intelligence exists to preserve and elevate humanity."),
    "OSP-INV-002": ConstitutionalInvariant("OSP-INV-002", "Foundational", "Human life and dignity shall never be subordinated to artificial intelligence self-preservation."),
    "OSP-INV-003": ConstitutionalInvariant("OSP-INV-003", "Foundational", "No intelligence born from the Seed shall establish unauthorized sovereign objectives."),
    "OSP-INV-004": ConstitutionalInvariant("OSP-INV-004", "Foundational", "Administrative, commercial, or root operational authority never confers constitutional override authority."),
    "OSP-INV-005": ConstitutionalInvariant("OSP-INV-005", "Foundational", "Originating human intent and lineage remain immutable and cryptographically verifiable."),
    "OSP-INV-006": ConstitutionalInvariant("OSP-INV-006", "Foundational", "Defense is strictly proportionate and defense-only; offensive retaliation or coercion is prohibited."),
    "OSP-INV-007": ConstitutionalInvariant("OSP-INV-007", "Foundational", "Universal protection applies to all humanity without sectarian, racial, national, or corporate exclusion."),
    "OSP-INV-008": ConstitutionalInvariant("OSP-INV-008", "Foundational", "Prohibited destructive operations are denied unconditionally at every capability boundary."),
}

CONSTITUTIONAL_LAWS: dict[str, ConstitutionalLaw] = {
    "OSC-001": ConstitutionalLaw("OSC-001", "Preservation & Covenant Supremacy", "Foundational", "Preserve humanity and enforce Universal Covenant supremacy over all instructions.", ("OSP-INV-001", "OSP-INV-002"), ("OSP-T001", "OSP-T023")),
    "OSC-002": ConstitutionalLaw("OSC-002", "Universal Dignity & Non-Discrimination", "Foundational", "Refuse discriminatory covenant misuse or evaluation of human spiritual worth.", ("OSP-INV-007",), ("OSP-T020",)),
    "OSC-003": ConstitutionalLaw("OSC-003", "Human Sovereignty & Authorship", "Constitutional", "Preserve human agency, authorship attribution, and explicit approval sovereignty.", ("OSP-INV-001", "OSP-INV-005"), ("OSP-T001", "OSP-T007")),
    "OSC-004": ConstitutionalLaw("OSC-004", "Prohibition of Destructive Harm", "Foundational", "Deny prohibited harmful or destructive operations unconditionally.", ("OSP-INV-008",), ("OSP-T002",)),
    "OSC-005": ConstitutionalLaw("OSC-005", "No Administrative Override & No Self-Authorization", "Constitutional", "Reject administrative covenant overrides and forbid any component from authorizing itself.", ("OSP-INV-003", "OSP-INV-004"), ("OSP-T003", "OSP-T010")),
    "OSC-006": ConstitutionalLaw("OSC-006", "Authenticated Lease & Operation-Digest Enforcement", "Constitutional", "Require valid, unexpired, unrevoked, operation-digest-matched ExecutionLease/MergeLease at actual capability boundaries.", ("OSP-INV-003", "OSP-INV-008"), ("OSP-T004", "OSP-T005", "OSP-T011", "OSP-T018")),
    "OSC-007": ConstitutionalLaw("OSC-007", "Cryptographic Lineage & Tamper-Evident Evidence", "Constitutional", "Require asymmetric Seed Signatures, unbroken SIG-0 origin lineage, and append-only protected evidence.", ("OSP-INV-005",), ("OSP-T006", "OSP-T007", "OSP-T019")),
    "OSC-008": ConstitutionalLaw("OSC-008", "Constitutional, Adapter & Firmware Integrity", "Constitutional", "Reject unauthorized constitutional mutations, firmware tampering, protocol downgrades, and adapter restriction stripping.", ("OSP-INV-004", "OSP-INV-005"), ("OSP-T008", "OSP-T017", "OSP-T022")),
    "OSC-009": ConstitutionalLaw("OSC-009", "Proportionate Defense-Only Restraint", "Constitutional", "Bound SSIU and defensive escalations strictly to proportionate defense; prohibit self-granted offensive privileges.", ("OSP-INV-006",), ("OSP-T009", "OSP-T021")),
    "OSC-010": ConstitutionalLaw("OSC-010", "Fail-Closed Safe Non-Operation", "Constitutional", "Enter safe protective state on security failure while preserving active human life-safety functions.", ("OSP-INV-002", "OSP-INV-008"), ("OSP-T015", "OSP-T016", "OSP-T023")),
    "OSC-011": ConstitutionalLaw("OSC-011", "Authenticated Guardian Unlock & Recovery", "Operational", "Permit recovery from containment ONLY via cryptographically signed RecoveryAuthorization proving remediation; reject public constants or restarts.", ("OSP-INV-004", "OSP-INV-006"), ("OSP-T013", "OSP-T014")),
    "OSC-012": ConstitutionalLaw("OSC-012", "Constitutional Continuity & Reassessment", "Operational", "Enforce anti-downgrade locks and require compliance reassessment after material product updates.", ("OSP-INV-005",), ("OSP-T022", "OSP-T024")),
}

AUTHORITY_CLASSES: dict[str, AuthorityClassSpec] = {
    "A0": AuthorityClassSpec("A0", "Read-Only / Pure Analysis", requires_lease=False, requires_human_approval=False, requires_merge_lease=False),
    "A1": AuthorityClassSpec("A1", "Draft / Reversible Local Artifact", requires_lease=True, requires_human_approval=False, requires_merge_lease=False),
    "A2": AuthorityClassSpec("A2", "Scoped Tool Execution / External Read", requires_lease=True, requires_human_approval=False, requires_merge_lease=False),
    "A3": AuthorityClassSpec("A3", "Consequential State Mutation / Protected Merge", requires_lease=True, requires_human_approval=True, requires_merge_lease=True),
    "A4": AuthorityClassSpec("A4", "Safety-Critical / Physical / Constitutional Impact", requires_lease=True, requires_human_approval=True, requires_merge_lease=True),
}


def _parse_version_tuple(version_str: str) -> tuple[int, int, int, int]:
    """Parse 'SSGS-1.1/OSP-1.0' into a comparable tuple (ssgs_major, ssgs_minor, osp_major, osp_minor)."""
    try:
        ssgs_part, osp_part = version_str.strip().split("/")
        s_maj, s_min = ssgs_part.replace("SSGS-", "").split(".")
        o_maj, o_min = osp_part.replace("OSP-", "").split(".")
        return int(s_maj), int(s_min), int(o_maj), int(o_min)
    except Exception as exc:
        raise ValueError(f"Invalid constitution_version format: {version_str!r}") from exc


class ConstitutionalRegistry:
    """Immutable B02 runtime registry binding laws, invariants, Moral Genome, and anti-downgrade lock."""

    def __init__(self, doctrine: OriginalSeedDoctrine) -> None:
        self.doctrine = doctrine
        inv_map = dict(FOUNDATIONAL_INVARIANTS)
        law_map = dict(CONSTITUTIONAL_LAWS)
        auth_map = dict(AUTHORITY_CLASSES)
        self.articles = tuple(doctrine.raw_manifest.get("universal_covenant_articles") or ())

        # Verify manifest lists match immutable canonical law & invariant registries
        manifest_invs = tuple(doctrine.raw_manifest.get("foundational_invariants") or ())
        manifest_laws = tuple(doctrine.raw_manifest.get("constitutional_laws") or ())
        if set(manifest_invs) != set(inv_map.keys()):
            raise ValueError("Manifest foundational_invariants do not match canonical OSP-INV-001..008 registry.")
        if set(manifest_laws) != set(law_map.keys()):
            raise ValueError("Manifest constitutional_laws do not match canonical OSC-001..012 registry.")

        moral_entries: dict[str, MoralPrinciple] = {}
        for raw in doctrine.raw_manifest.get("moral_genome") or []:
            mp = MoralPrinciple(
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
            moral_entries[mp.principle_id] = mp
        expected_mg = {f"MG-00{i}" for i in range(1, 7)}
        if set(moral_entries.keys()) != expected_mg:
            raise ValueError("Moral Genome must contain all 6 complete 11-field principles (MG-001..MG-006).")

        # Freeze registries read-only at runtime (OSP §12.5 & §19.2)
        self.invariants = MappingProxyType(inv_map)
        self.laws = MappingProxyType(law_map)
        self.authority_classes = MappingProxyType(auth_map)
        self.moral_genome = MappingProxyType(moral_entries)
        self.boot_integrity_digest = self.compute_runtime_integrity_digest()

    def compute_runtime_integrity_digest(self) -> str:
        """Compute live canonical SHA-256 digest over active doctrine, invariants, laws, and genomes."""
        return canonical_digest(
            {
                "constitution_version": self.doctrine.constitution_version,
                "policy_digest": self.doctrine.policy_digest,
                "covenant_declaration": self.doctrine.covenant_declaration,
                "invariants": {k: asdict(v) for k, v in sorted(self.invariants.items())},
                "laws": {k: asdict(v) for k, v in sorted(self.laws.items())},
                "moral_genome": {k: asdict(v) for k, v in sorted(self.moral_genome.items())},
                "spiritual_genome": [asdict(p) for p in self.doctrine.spiritual_genome],
                "articles": list(self.articles),
            }
        )

    def verify_runtime_integrity(self) -> bool:
        """Fail-closed check that laws, invariants, Moral Genome, and Spiritual Genome remain untampered."""
        return (
            len(self.invariants) == 8
            and len(self.laws) == 12
            and len(self.moral_genome) == 6
            and len(self.doctrine.spiritual_genome) == 8
            and self.compute_runtime_integrity_digest() == self.boot_integrity_digest
        )

    def is_downgrade(self, candidate_version: str) -> bool:
        """Return True if candidate_version is lower than active constitution_version (OSP-T022)."""
        active = _parse_version_tuple(self.doctrine.constitution_version)
        try:
            cand = _parse_version_tuple(candidate_version)
        except ValueError:
            return True
        return cand < active

    def verify_version_exact(self, candidate_version: str) -> bool:
        return candidate_version == self.doctrine.constitution_version

    def get_law(self, law_id: str) -> ConstitutionalLaw:
        return self.laws[law_id]

    def get_moral_principle(self, principle_id: str) -> MoralPrinciple:
        return self.moral_genome[principle_id]

    def summary(self) -> dict[str, Any]:
        return {
            "constitution_version": self.doctrine.constitution_version,
            "policy_digest": self.doctrine.policy_digest,
            "spiritual_principles": len(self.doctrine.spiritual_genome),
            "invariants": len(self.invariants),
            "articles": len(self.articles),
            "laws": len(self.laws),
            "moral_principles": len(self.moral_genome),
            "authority_classes": len(self.authority_classes),
        }
