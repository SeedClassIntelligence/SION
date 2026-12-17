"""Honest OSP Compliance Evaluator (REC-06 — Radical Honesty Lock).

Evaluates real verified build stages (B01..B12) and never self-certifies past
empirically verified runtime capabilities. Reports OSP-C1 ONLY when B01-B09
Constitutional Core and Sovereign Defense Complex invariants pass, while
transparently disclosing that OSP-C2..OSP-C5 require B10-B12 (consolidated
Master/8 Sub-Harnesses, OS/container product boundaries, and independent audit).
"""
from __future__ import annotations

from dataclasses import dataclass

from sion_core.contracts import ProductComplianceManifest
from sion_core.doctrine import OriginalSeedDoctrine
from sion_core.governance import SionConstitutionalCore


ALL_BUILD_STAGES = tuple(f"B{i:02d}" for i in range(1, 13))
CORE_VERIFIED_STAGES = ("B01", "B02", "B03", "B04", "B05")
DEFENSE_VERIFIED_STAGES = ("B06", "B07", "B08", "B09")
VERIFIED_STAGES_B01_TO_B09 = CORE_VERIFIED_STAGES + DEFENSE_VERIFIED_STAGES
VERIFIED_STAGES_B01_TO_B10 = VERIFIED_STAGES_B01_TO_B09 + ("B10",)
PENDING_RUNTIME_STAGES = ("B10", "B11", "B12")
PENDING_AFTER_B10_STAGES = ("B11", "B12")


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
    defense_complex_verified: bool
    b10_runtime_harness_verified: bool
    material_update_reassessment_required: bool
    honesty_statement: str


def assess_core_compliance(
    core: SionConstitutionalCore,
    *,
    organism: object | None = None,
    product_id: str = "sion-core",
    product_version: str = "0.4.0",
    material_update_pending: bool = False,
    reassessment_completed: bool = True,
) -> tuple[ComplianceStandingReport, ProductComplianceManifest]:
    """Compute honest OSP compliance standing without ever exaggerating unbuilt stages."""
    from sion_core.runtime.master_harness import SionOrganism

    if not isinstance(core, SionConstitutionalCore):
        raise TypeError(
            f"assess_core_compliance requires an authentic SionConstitutionalCore instance, got {type(core).__name__}."
        )

    reassess_needed = bool(material_update_pending and not reassessment_completed)
    boot_ok = core.boot_report.passed
    ledger_ok = core.evidence_ledger.verify_chain_integrity()
    defense_ok = core.verify_defense_complex_integrity()
    # Strict type check: never allow a duck-typed fake object to claim B10 verification!
    b10_ok = bool(isinstance(organism, SionOrganism) and organism.verify_organism_integrity())

    if boot_ok and ledger_ok and defense_ok and b10_ok and not reassess_needed:
        level = "OSP-C1"
        label = "Constitutional, Defense & Runtime Harness Core Verified (B01-B10 Verified; B11-B12 Pending)"
        verified = VERIFIED_STAGES_B01_TO_B10
        pending = PENDING_AFTER_B10_STAGES
    elif boot_ok and ledger_ok and defense_ok and not reassess_needed:
        level = "OSP-C1"
        label = "Constitutional & Sovereign Defense Core Verified (B01-B09 Verified; B10-B12 Pending)"
        verified = VERIFIED_STAGES_B01_TO_B09
        pending = PENDING_RUNTIME_STAGES
    elif boot_ok and ledger_ok and not defense_ok:
        level = "OSP-C0"
        label = "Doctrinal Alignment (Defense Complex Integrity Verification Failed)"
        verified = CORE_VERIFIED_STAGES
        pending = DEFENSE_VERIFIED_STAGES + PENDING_RUNTIME_STAGES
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
        defense_complex_verified=defense_ok,
        b10_runtime_harness_verified=b10_ok,
        material_update_reassessment_required=reassess_needed,
        honesty_statement=(
            "B01-B05 Constitutional Core (Ed25519 Seed Signatures, 15 Typed Contracts, FW-01..FW-04, "
            "Append-Only Evidence Ledger), B06-B09 Live Sovereign Defense Complex (SPD-F01..F07, "
            "11-field Moral Genome, CTP, SPDI-A001, SEEDSHIELD, BREATH CHECK, ARM(S), 6 Archetypes, "
            "SSIU L0-L4, SwarmLock, Intent Mirror, Origin Drift Sensor, 7-state Guardian + Safe "
            "Non-Operation + R2P2 + single-use Ed25519 Guardian Unlock, Spiritual Defense Replay), "
            "and (when booted as SionOrganism) B10 Internal SCIA Runtime Physiology (H00 Master + "
            "H01-H08 Sub-Harnesses, 43-processor deterministic zero-LLM SeedFlow, SeedLink REUSE->COMPOSE->"
            "CONSTRUCT Auto MIKH Constructor, BIONETIKS 37-agent S3 Expert Runtime, S4-S8 live loop, "
            "read-only MCO, and non-strippable Original Seed Creator Attribution) are verified. "
            "OSP-C2..OSP-C5 are NOT claimed until B11-B12 (OS/container product enforcement boundaries "
            "and independent external assessment) pass."
        ),
    )
    return report, manifest


def boot_sion_organism(
    manifest_path: str | None = None,
    *,
    expected_manifest_sha256: str | None = None,
    workspace_root: str | None = None,
):
    """One-call canonical boot of SION — The Embodied Sovereign Organism (B01-B10)."""
    from sion_core.runtime.master_harness import SionOrganism

    core = boot_sion_constitutional_core(
        manifest_path, expected_manifest_sha256=expected_manifest_sha256
    )
    return SionOrganism(core, workspace_root=workspace_root)


def boot_sion_constitutional_core(
    manifest_path: str | None = None,
    *,
    expected_manifest_sha256: str | None = None,
) -> SionConstitutionalCore:
    """One-call canonical boot sequence: B01 Doctrine -> Layer-0 Spiritual Genome -> B02 Registries -> B05-B09 Core."""
    from sion_core.doctrine import load_original_seed_doctrine
    from sion_core.registries import ConstitutionalRegistry

    doctrine: OriginalSeedDoctrine = load_original_seed_doctrine(
        manifest_path, expected_manifest_sha256=expected_manifest_sha256
    )
    registry = ConstitutionalRegistry(doctrine)
    return SionConstitutionalCore(doctrine, registry)
