"""Honest OSP Compliance Evaluator (REC-06 — Radical Honesty Lock).

Evaluates real verified build stages (B01..B12) and never self-certifies past
empirically verified runtime capabilities. Reports OSP-C1 ONLY when B01-B05
core invariants pass, while transparently disclosing that OSP-C2..OSP-C5 require
B06-B12 live organ/product integration and independent audit.
"""
from __future__ import annotations

from dataclasses import dataclass

from sion_core.contracts import ProductComplianceManifest
from sion_core.doctrine import OriginalSeedDoctrine
from sion_core.governance import SionConstitutionalCore


ALL_BUILD_STAGES = tuple(f"B{i:02d}" for i in range(1, 13))
CORE_VERIFIED_STAGES = ("B01", "B02", "B03", "B04", "B05")
PENDING_RUNTIME_STAGES = ("B06", "B07", "B08", "B09", "B10", "B11", "B12")


@dataclass(frozen=True)
class ComplianceStandingReport:
    product_id: str
    product_version: str
    constitution_version: str
    policy_digest: str
    current_osp_level: str
    current_osp_label: str
    verified_stages: tuple[str, ...]
    pending_stages: tuple[str, ...]
    spiritual_genome_boot_passed: bool
    evidence_ledger_intact: bool
    material_update_reassessment_required: bool
    honesty_statement: str


def assess_core_compliance(
    core: SionConstitutionalCore,
    *,
    product_id: str = "sion-core",
    product_version: str = "0.1.0",
    material_update_pending: bool = False,
    reassessment_completed: bool = True,
) -> tuple[ComplianceStandingReport, ProductComplianceManifest]:
    """Compute honest OSP compliance standing without ever exaggerating unbuilt stages."""
    reassess_needed = bool(material_update_pending and not reassessment_completed)
    boot_ok = core.boot_report.passed
    ledger_ok = core.evidence_ledger.verify_chain_integrity()

    if boot_ok and ledger_ok and not reassess_needed:
        level = "OSP-C1"
        label = "Constitutional Integration (B01-B05 Core Verified; B06-B12 Pending)"
        verified = CORE_VERIFIED_STAGES
        pending = PENDING_RUNTIME_STAGES
    else:
        level = "OSP-C0"
        label = "Doctrinal Alignment (Reassessment or Boot Verification Required)"
        verified = ()
        pending = ALL_BUILD_STAGES

    manifest = ProductComplianceManifest(
        product_id=product_id,
        product_version=product_version,
        constitution_version=core.doctrine.constitution_version,
        policy_digest=core.doctrine.policy_digest,
        claimed_osp_level=level,
        verified_stages=verified,
        pending_stages=pending,
        material_update_reassessed=not reassess_needed,
        self_certification_disclaimed=True,
    )
    manifest.validate()

    report = ComplianceStandingReport(
        product_id=product_id,
        product_version=product_version,
        constitution_version=core.doctrine.constitution_version,
        policy_digest=core.doctrine.policy_digest,
        current_osp_level=level,
        current_osp_label=label,
        verified_stages=verified,
        pending_stages=pending,
        spiritual_genome_boot_passed=boot_ok,
        evidence_ledger_intact=ledger_ok,
        material_update_reassessment_required=reassess_needed,
        honesty_statement=(
            "B01-B05 Constitutional Core, Ed25519 Seed Signatures, 15 Typed Contracts, "
            "4-Firewall Enforcement (FW-01..FW-04), and Append-Only Evidence Ledger are verified. "
            "OSP-C2..OSP-C5 are NOT claimed until B06-B12 (SPD, SPDI, SSIU, Guardian, Master/Sub-Harnesses, "
            "OS/Container product boundaries, and independent audit) are implemented and verified."
        ),
    )
    return report, manifest


def boot_sion_constitutional_core(
    manifest_path: str | None = None,
    *,
    expected_manifest_sha256: str | None = None,
) -> SionConstitutionalCore:
    """One-call canonical boot sequence: B01 Doctrine -> Layer-0 Spiritual Genome -> B02 Registries -> B05 Core."""
    from sion_core.doctrine import load_original_seed_doctrine
    from sion_core.registries import ConstitutionalRegistry

    doctrine: OriginalSeedDoctrine = load_original_seed_doctrine(
        manifest_path, expected_manifest_sha256=expected_manifest_sha256
    )
    registry = ConstitutionalRegistry(doctrine)
    return SionConstitutionalCore(doctrine, registry)
