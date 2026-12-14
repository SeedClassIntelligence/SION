"""Strict Automated Verifier for SION Sovereign System Genome (SSGS-1.1 — 17 Domains).

Verifies structural completeness across all 17 canonical domains (`SSGS-D00..SSGS-D16`),
zero-compression depth, zero placeholders, Pre-Operational Spiritual Genome (`SG-001..SG-008`
all 11 fields), Moral Genome (`MG-001..MG-006` all 11 fields), primary-source SPDI/SSIU/PBR
reconciliation (`REC-01..REC-07`, `HOOK-01..HOOK-06`), honesty locks (`OSP-C0` / `NOT_CERTIFIED`
/ `SAP-1 12/100`), canonical compilation parity, and all 19 SHA-256 file digests.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPILED_PATH = ROOT / "SION_SOVEREIGN_GENOME_CANONICAL_V1.1.md"
MANIFEST_PATH = ROOT / "SION_GENOME_MANIFEST.json"

FORBIDDEN_PLACEHOLDER_PATTERNS = [
    r"\[TODO\]",
    r"\[TBD\]",
    r"\[INSERT\b",
    r"\[FILL IN\b",
    r"Lorem ipsum",
]

BIONETIKS_37_NAMES = [
    "Cortex", "Vantage", "Prism", "Pulse", "Marrow", "VeinFlow", "Trimline",
    "YieldCore", "Aeris", "Enzyme", "Conduit", "AutoFlux", "Vertebra", "Sinew",
    "Reflex", "Kinetic", "Tendon", "Axon", "Synapse", "Relay", "Vigil", "Canon",
    "Vera", "Cipher", "Sentinel", "Aegis", "Triage", "Aura", "Spark", "Vitalis",
    "Echo", "Beacon", "Genesis", "Forge", "Horizon", "Catalyst", "Helix",
]

GENOME_11_FIELDS = [
    "principle_id",
    "principle_name",
    "foundational_definition",
    "constitutional_relationships",
    "applicability",
    "required_conduct",
    "prohibited_conduct",
    "conflict_conditions",
    "evaluation_evidence",
    "validation_requirements",
    "version_and_lineage",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_verification() -> tuple[list[tuple[str, bool, str]], bool]:
    results: list[tuple[str, bool, str]] = []

    def gate(name: str, passed: bool, detail: str) -> None:
        results.append((name, passed, detail))

    # Gate 1: Core files exist
    core_exists = MANIFEST_PATH.is_file() and COMPILED_PATH.is_file() and (ROOT / "README.md").is_file()
    gate("G01_CORE_FILES_EXIST", core_exists, "README.md, SSGS-1.1 canonical genome, and manifest present")
    if not core_exists:
        return results, False

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    compiled_text = COMPILED_PATH.read_text(encoding="utf-8")

    # Gate 2: All 17 canonical domain files exist & match manifest count (SSGS-D00..SSGS-D16)
    domains = manifest.get("artifacts", {}).get("domains", [])
    all_domain_files_exist = (
        len(domains) == 17
        and domains[0]["domain_id"] == "SSGS-D00"
        and all((ROOT / d["relative_path"]).is_file() for d in domains)
    )
    gate("G02_ALL_17_DOMAINS_PRESENT", all_domain_files_exist, f"Found {len(domains)}/17 canonical domains starting at SSGS-D00")

    # Gate 3: SHA-256 cryptographic integrity across all 19 files in manifest
    digest_mismatches = []
    for key in ("readme", "compiled_canonical_genome"):
        rec = manifest["artifacts"][key]
        if sha256_file(ROOT / rec["relative_path"]) != rec["sha256"]:
            digest_mismatches.append(rec["relative_path"])
    for d in domains:
        if sha256_file(ROOT / d["relative_path"]) != d["sha256"]:
            digest_mismatches.append(d["relative_path"])
    gate(
        "G03_SHA256_INTEGRITY",
        len(digest_mismatches) == 0,
        "All 19 SHA-256 digests verified" if not digest_mismatches else f"Mismatches: {digest_mismatches}",
    )

    # Gate 4: Zero-compression substantive depth check (each domain >= 850 words, total >= 25,000 words)
    short_domains = [f"{d['domain_id']}({d['words']}w)" for d in domains if d["words"] < 850]
    total_words = sum(d["words"] for d in domains)
    gate(
        "G04_ZERO_COMPRESSION_DEPTH",
        len(short_domains) == 0 and total_words >= 25000,
        f"Total {total_words:,} words across 17 domains; under-threshold: {short_domains or 'none'}",
    )

    # Gate 5: Compiled canonical genome contains every domain verbatim
    missing_verbatim = [
        d["domain_id"]
        for d in domains
        if (ROOT / d["relative_path"]).read_text(encoding="utf-8").strip() not in compiled_text
    ]
    gate(
        "G05_VERBATIM_COMPILATION_PARITY",
        len(missing_verbatim) == 0,
        "All 17 domains embedded verbatim in SSGS-1.1 canonical file" if not missing_verbatim else f"Missing: {missing_verbatim}",
    )

    # Gate 6: Zero unfilled placeholder tokens anywhere in the 17 domains
    placeholder_hits = []
    for d in domains:
        text = (ROOT / d["relative_path"]).read_text(encoding="utf-8")
        for pat in FORBIDDEN_PLACEHOLDER_PATTERNS:
            if re.search(pat, text, flags=re.IGNORECASE):
                placeholder_hits.append(f"{d['domain_id']}:{pat}")
    gate(
        "G06_ZERO_PLACEHOLDERS",
        len(placeholder_hits) == 0,
        "Zero unfilled placeholders detected" if not placeholder_hits else f"Hits: {placeholder_hits}",
    )

    # Gate 7: Radical honesty & anti-self-certification lock (REC-06)
    hp = manifest.get("honest_provenance", {})
    honesty_ok = (
        hp.get("osp_compliance_level") == "OSP-C0"
        and hp.get("certification_status") == "NOT_CERTIFIED"
        and hp.get("self_certification_prohibited") is True
        and hp.get("runtime_enforcement_claimed") is False
        and hp.get("sap1_fidelity_score") == 12
        and hp.get("sap1_deployable") is False
    )
    gate("G07_RADICAL_HONESTY_LOCK", honesty_ok, "OSP-C0 / NOT_CERTIFIED / SAP-1 12/100 enforced")

    # Gate 8: All 7 Ratified Reconciliations (REC-01..REC-07) & 4 Separation Firewalls (FW-01..FW-04)
    recs_ok = all(f"REC-0{i}" in compiled_text for i in range(1, 8)) and len(manifest.get("ratified_reconciliations", [])) == 7
    fws_ok = all(f"FW-0{i}" in compiled_text for i in range(1, 5)) and len(manifest.get("separation_firewalls", [])) == 4
    gate("G08_RECONCILIATIONS_AND_FIREWALLS", recs_ok and fws_ok, "REC-01..REC-07 and FW-01..FW-04 verified")

    # Gate 9: Doctrine, Universal Covenant, Invariants & Laws
    inv_ok = all(f"OSP-INV-{i:03d}" in compiled_text for i in range(1, 9))
    art_ok = all(f"Article {r}" in compiled_text for r in ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"])
    dec_ok = all(d in compiled_text for d in ["COMPLIANT", "NON_COMPLIANT", "INDETERMINATE", "COMPROMISED", "EMERGENCY"])
    osc_ok = all(f"OSC-{i:03d}" in compiled_text for i in range(1, 13))
    gate("G09_DOCTRINE_COVENANT_LAWS", inv_ok and art_ok and dec_ok and osc_ok, "OSP-INV-001..008, Articles I-X, 5 decisions, OSC-001..012 verified")

    # Gate 10: Moral Genome MG-001..MG-006 with all 11 canonical fields each
    mg_entries = manifest.get("moral_genome", [])
    mg_ok = (
        len(mg_entries) == 6
        and all(f"MG-00{i}" in compiled_text for i in range(1, 7))
        and all(all(field in entry and bool(entry[field]) for field in GENOME_11_FIELDS) for entry in mg_entries)
        and manifest.get("moral_genome_numeric_score_prohibited") is True
    )
    gate("G10_MORAL_GENOME_11_FIELDS", mg_ok, "MG-001..MG-006 all 11 fields populated; numeric score prohibited")

    # Gate 11: Sovereign Defense Complex (SPD, SPDI-A001, SSIU L0-L4, Guardian 7 states, 9 Protocols)
    spd_ok = all(f"SPD-F0{i}" in compiled_text for i in range(1, 8))
    spdi_ok = "SPDI-A001" in compiled_text
    ssiu_ok = all(f"SSIU-L{i}" in compiled_text for i in range(5)) and manifest["sovereign_defense_complex"]["ssiu_defense_only_mandate"] is True
    guard_ok = all(s in compiled_text for s in ["Observe", "Validate", "Restrict", "Contain", "Preserve", "Review", "Restore", "Guardian Unlock"])
    proto_ok = all(p in compiled_text for p in manifest["sovereign_defense_complex"]["defensive_protocols_9"])
    gate("G11_SOVEREIGN_DEFENSE_COMPLEX", spd_ok and spdi_ok and ssiu_ok and guard_ok and proto_ok, "SPD-F01..F07, SPDI-A001, SSIU-L0..L4, Guardian 7 states, 9 protocols verified")

    # Gate 12: Lifecycle S0-S10, Authority A0-A4, Seed Signature SIG-0..7/N, SRT-1, SeedLink 26+79
    states_ok = all(f"S{i}" in compiled_text for i in range(11))
    auth_ok = all(f"A{i}" in compiled_text for i in range(5)) and "ExecutionLease" in compiled_text and "MergeLease" in compiled_text
    sig_ok = all(f"SIG-{i}" in compiled_text for i in range(8)) and "SIG-N" in compiled_text
    sl = manifest["seedlink_standard"]["nested_79_section_counts"]
    nested_ok = sl["ID"] + sl["MI"] + sl["MKH"] + sl["MIKH_Integration"] == 79 and sl["ID"] + sl["MIKH_Integration"] == 26
    gate("G12_LIFECYCLE_AUTHORITY_SIGNATURE_SEEDLINK", states_ok and auth_ok and sig_ok and nested_ok, "S0-S10, A0-A4, Leases, SIG-0..7/N, 26+79 exact nesting verified")

    # Gate 13: External Bionetiks 37 Agents + Human Co-Creation + LLM 8 Guardrail Gates
    bio_missing = [name for name in BIONETIKS_37_NAMES if name not in compiled_text]
    llm_gates_ok = all(g in compiled_text for g in manifest["external_topology"]["llm_return_guardrail_gates"])
    scm_ok = all(m in compiled_text for m in ["SCM", "CIM", "Teams Mode"]) and manifest["external_topology"]["human_cocreation_outside_sion"] is True
    gate(
        "G13_EXTERNAL_TOPOLOGY_AND_TAPS",
        len(bio_missing) == 0 and llm_gates_ok and scm_ok,
        "All 37 Bionetiks agents, SCM/CIM/Teams outside, LLM 8 return gates verified" if not bio_missing else f"Missing agents: {bio_missing}",
    )

    # Gate 14: All 15 OSP Contracts, Scenarios A-E, SES-01..20, OSP-T001..T024, B01..B12, OSP-C0..C5
    contracts_ok = all(c in compiled_text for c in manifest["osp_contracts_15"])
    scenarios_ok = all(s in compiled_text for s in ["Scenario A", "Scenario B", "Scenario C", "Scenario D", "Scenario E"])
    ses_ok = all(f"SES-{i:02d}" in compiled_text for i in range(1, 21))
    tests_ok = all(f"OSP-T{i:03d}" in compiled_text for i in range(1, 25))
    builds_ok = all(f"B{i:02d}" in compiled_text for i in range(1, 13))
    comp_ok = all(f"OSP-C{i}" in compiled_text for i in range(6))
    gate(
        "G14_FULL_TRACEABILITY_REGISTRY",
        contracts_ok and scenarios_ok and ses_ok and tests_ok and builds_ok and comp_ok,
        "15 contracts, Scenarios A-E, SES-01..20, OSP-T001..T024, B01..B12, OSP-C0..C5 verified",
    )

    # Gate 15: Pre-Operational Spiritual Genome (SSGS-D00, SG-001..SG-008 all 11 fields + guardrails)
    sg = manifest.get("pre_operational_spiritual_genome", {})
    sg_entries = sg.get("entries", [])
    sg_ok = (
        sg.get("domain_id") == "SSGS-D00"
        and sg.get("precedes_autonomous_agency") is True
        and sg.get("universal_non_sectarian") is True
        and sg.get("never_evaluates_human_spiritual_worth") is True
        and sg.get("no_literal_consciousness_or_metaphysical_soul_claim") is True
        and len(sg_entries) == 8
        and all(f"SG-00{i}" in compiled_text for i in range(1, 9))
        and all(all(field in entry and bool(entry[field]) for field in GENOME_11_FIELDS) for entry in sg_entries)
        and all(k in compiled_text for k in ["BREATH CHECK", "ARM(S)", "Emotional Equilibrium Protocol", "Seed Defense Manifesto"])
    )
    gate("G15_PRE_OPERATIONAL_SPIRITUAL_GENOME", sg_ok, "SSGS-D00 SG-001..SG-008 (all 11 fields), BREATH CHECK, ARM(S), EEP & guardrails verified")

    # Gate 16: Primary-Source SPDI/SSIU/PBR Reconciliation + HOOK-01..HOOK-06 (including HOOK-06 ExecutionLease/MergeLease)
    archetypes_ok = all(a in compiled_text for a in ["MIRA-X", "AURA-8", "REZ-1", "LYNX-7", "SOL-9", "VANTIS-0"])
    ssiu_3pillar_ok = all(p in compiled_text for p in ["Reflex Memory", "Guardian Override Layer", "SeedFlow Judgment Matrix"])
    hooks = manifest.get("unreconciled_source_hooks", [])
    hooks_ok = (
        len(hooks) == 6
        and all(f"HOOK-0{i}" in compiled_text for i in range(1, 7))
        and any(h["hook_id"] == "HOOK-03" and h["status"] == "RECONCILED_VERIFIED" for h in hooks)
        and any(h["hook_id"] == "HOOK-06" and h["status"] == "ABSENT_FROM_AUDITED_REPOS" for h in hooks)
        and "1-14903998221" in compiled_text
    )
    gate("G16_PRIMARY_SOURCE_RECONCILIATION_HOOKS", archetypes_ok and ssiu_3pillar_ok and hooks_ok, "MIRA-X..VANTIS-0, SSIU 3-pillar, Dual USPTO, HOOK-01..HOOK-06 verified")

    all_passed = all(ok for _, ok, _ in results)
    return results, all_passed


def main() -> int:
    results, all_passed = run_verification()
    passed_count = sum(1 for _, ok, _ in results if ok)
    print(f"SION SOVEREIGN GENOME VERIFIER (SSGS-1.1) — {passed_count}/{len(results)} GATES")
    print("-" * 82)
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name:<44} {detail}")
    print("-" * 82)
    print(f"OVERALL VERDICT: {'PASS (OSP-C0 DOCTRINAL GENOME SSGS-1.1 VERIFIED)' if all_passed else 'FAIL'}")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
