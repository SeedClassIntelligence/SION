"""SCIA Module 5 (FORGE C24) — Passive Dual-Domain Griot Engine (SIG-7) Verification Suite.

Covers:
  1. Strict passive boundary (zero execute/plan/decide/authorize/approve/invoke_tool/invoke_llm),
     strict 9-harness topology preservation (zero 10th harness), and immutable Primordial Seed-Truths.
  2. Anti-erasure law, 8-category epistemic honesty (Narrative != Verified Fact), perspective preservation
     (community elder + lived experience + institutional research), and append-only ConceptLineagePath.
  3. Memory Face: live S8 commit sealing Ed25519 SIG-7 GriotNarrativeRecord, 1-byte tamper detection,
     and three-way context reconstruction (Regenerative Memory + Lineage Tree + Griot).
  4. Evolution Face: passive signed GriotContextPackage transmission with caller access control,
     tamper verification, and live S9 OfflineMetabolismPipeline anti-erasure grounding BEFORE ACES RM/DataCraft.
  5. Cold-restart SQLite WAL persistence, cryptographic re-verification on hydration, and fail-closed
     rejection of forged/tampered Griot records.
"""
from __future__ import annotations

import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from sion_core.compliance import boot_sion_organism
from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contracts import (
    H02_INTAKE_COMPONENT,
    H03_SEEDFLOW_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    S8_MEMORY_COMPONENT,
)
from sion_core.runtime.griot import (
    GRIOT_EMPIRICAL_CATEGORIES,
    GRIOT_EPISTEMIC_CATEGORIES,
    GriotAccessError,
    GriotAntiErasureError,
    GriotContextPackage,
    GriotEngine,
    GriotNarrativeRecord,
    GriotPerspective,
    GriotValidationError,
    PrimordialSeedTruth,
)
from sion_core.runtime.master_harness import IntakeSubmission
from sion_core.runtime.offline_metabolism import OfflineMetabolismCoordinator
from sion_core.runtime.storage import SionSessionEngine, SionSQLiteWALStore
from sion_core.runtime.system_specs import OFFLINE_S9_METABOLISM_SERVICE


class TestModule5GriotEngineMemoryAndEvolution(unittest.TestCase):
    def test_01_passive_boundary_law_nine_harnesses_and_primordial_seed_truths(self) -> None:
        # Strict passive boundary: Griot NEVER executes, plans, decides, authorizes, or calls tools/LLMs!
        for forbidden in ("execute", "plan", "decide", "authorize", "approve", "invoke_tool", "invoke_llm"):
            self.assertFalse(hasattr(GriotEngine, forbidden), f"GriotEngine must not expose {forbidden!r}!")

        repo_root = Path(__file__).resolve().parents[1]
        with boot_sion_organism() as sion:
            # Zero 10th harness created — still strictly 9 harnesses!
            topo = sion.harness.verify_nine_harness_topology()
            self.assertTrue(topo["topology_valid"])
            self.assertEqual(topo["harness_count"], 9)

            griot = sion.harness.memory.griot
            self.assertIsInstance(griot, GriotEngine)
            self.assertEqual(griot.component_id, S8_MEMORY_COMPONENT)
            self.assertTrue(griot.passive_only)

            # 4 canonical Primordial Seed-Truths anchored at boot
            truth_ids = {t.truth_id for t in griot.primordial_seed_truths}
            self.assertTrue({"PST-001", "PST-002", "PST-003", "PST-004"}.issubset(truth_ids))

            # Anti-erasure: overwriting an existing PrimordialSeedTruth MUST fail closed!
            with self.assertRaises(GriotAntiErasureError):
                griot.register_primordial_seed_truth(
                    PrimordialSeedTruth(
                        truth_id="PST-001",
                        category="identity",
                        statement="Attempted overwrite of Original Seed identity.",
                        origin_seed_id="SIG-0:FAKE",
                        creator_id="ATTACKER",
                        anchored_at="2026-12-18T12:00:00Z",
                    )
                )

            # Appending a new primordial truth succeeds cleanly
            griot.register_primordial_seed_truth(
                PrimordialSeedTruth(
                    truth_id="PST-005",
                    category="anti_erasure",
                    statement="Community voice retains permanent attribution rather than anonymous absorption.",
                    origin_seed_id="SIG-0:ORIGINAL_SEED_WDJ_IV",
                    creator_id="CREATOR:WDJ-IV",
                    anchored_at="2026-12-18T12:00:00Z",
                )
            )
            self.assertEqual(len(griot.primordial_seed_truths), 5)

            # Spec 13 architectural compliance includes GriotEngine passivity & primordial truths
            rep = sion.verify_architectural_compliance(repo_root=repo_root)
            self.assertTrue(rep.compliant, f"Compliance violations: {rep.violations}")

    def test_02_anti_erasure_8_epistemic_categories_and_perspective_preservation(self) -> None:
        self.assertEqual(len(GRIOT_EPISTEMIC_CATEGORIES), 8)
        with boot_sion_organism() as sion:
            griot = sion.harness.memory.griot
            attr = build_creator_attribution(
                raw_input="Reentry support mentorship circle wisdom from returning citizens and community elders.",
                creator_id="CREATOR:ELDER-01",
                creator_display_name="Elder Marcus & Returning Citizens Circle",
                created_at="2026-12-18T12:00:00Z",
                platform_attestation_key_id=sion.harness._signer.key_id,
            )

            # Anti-erasure: anonymous/blank contributor_context or non-attribution rejected
            with self.assertRaises(GriotAntiErasureError):
                griot.preserve_context(
                    mission_id="msn_anon",
                    domains=("community_reentry",),
                    creator_attribution=attr,
                    contributor_context="   ",
                    origin_circumstances="Community circle",
                    cultural_and_narrative_meaning="Oral wisdom",
                    epistemic_category="oral_history",
                )
            with self.assertRaises(GriotAntiErasureError):
                griot.preserve_context(
                    mission_id="msn_no_attr",
                    domains=("community_reentry",),
                    creator_attribution=None,  # type: ignore[arg-type]
                    contributor_context="Community elder",
                    origin_circumstances="Community circle",
                    cultural_and_narrative_meaning="Oral wisdom",
                    epistemic_category="oral_history",
                )
            # Invalid epistemic category rejected
            with self.assertRaises(GriotValidationError):
                griot.preserve_context(
                    mission_id="msn_bad_ep",
                    domains=("community_reentry",),
                    creator_attribution=attr,
                    contributor_context="Community elder",
                    origin_circumstances="Community circle",
                    cultural_and_narrative_meaning="Oral wisdom",
                    epistemic_category="unverified_vibe",
                )

            # Narrative != Verified Fact: all 6 non-empirical categories ALWAYS mark is_empirical_fact=False!
            for cat in sorted(GRIOT_EPISTEMIC_CATEGORIES - GRIOT_EMPIRICAL_CATEGORIES):
                rec = griot.preserve_context(
                    mission_id=f"msn_ep_{cat}",
                    domains=("community_reentry",),
                    creator_attribution=attr,
                    contributor_context=f"Contributor via {cat}",
                    origin_circumstances="Neighborhood listening session after reentry transition.",
                    cultural_and_narrative_meaning=f"Preserved {cat} context explaining community trust rituals.",
                    epistemic_category=cat,
                    linked_regenerative_record_ids=("reg_001",),
                    lineage_sig_chain=("SIG-0:TEST", "SIG-7:TEST"),
                )
                self.assertFalse(rec.is_empirical_fact, f"{cat} must NEVER be marked is_empirical_fact=True!")
                self.assertTrue(griot.verify_record(rec))

            # Perspective Preservation: preserve WHY differing perspectives exist (elder vs. institutional metric)
            p_elder = GriotPerspective(
                holder_id="ELDER:WEST_END_01",
                holder_role="community_elder",
                epistemic_category="oral_history",
                viewpoint="Unrushed shared meals before intake build trust that formal forms destroy.",
                cultural_or_lived_context="Decades of mutual-aid hospitality after systemic institutional distrust.",
            )
            p_reentry = GriotPerspective(
                holder_id="PEER:RETURNING_07",
                holder_role="lived_experience",
                epistemic_category="contributor_testimony",
                viewpoint="Peer mentors who walked the same road prevent first-week relapse better than call centers.",
                cultural_or_lived_context="Direct lived experience navigating first 72 hours post-release.",
            )
            multi = griot.preserve_context(
                mission_id="msn_perspectives_01",
                domains=("community_reentry", "mental_health"),
                creator_attribution=attr,
                contributor_context="Co-authored by West End elders and formerly incarcerated peer mentors.",
                origin_circumstances="Post-release stabilization circle in West End.",
                cultural_and_narrative_meaning="Relational trust precedes clinical intake; apparently slow steps protect dignity.",
                epistemic_category="contributor_testimony",
                preserved_perspectives=(p_elder, p_reentry),
                decontextualization_warnings=(
                    "Do NOT optimize away the shared meal or peer check-in as 'intake latency' — it is the trust foundation.",
                ),
                concept_names=("relational_intake",),
            )
            self.assertEqual(len(multi.preserved_perspectives), 2)
            self.assertFalse(multi.is_empirical_fact)
            self.assertTrue(griot.verify_record(multi))

            # Concept lineage appends without erasing Original Seed origin!
            second_attr = build_creator_attribution(
                raw_input="Follow-up evaluation of relational intake.",
                creator_id="CREATOR:SECOND",
                creator_display_name="Second Contributor",
                created_at="2026-12-18T13:00:00Z",
                platform_attestation_key_id=sion.harness._signer.key_id,
            )
            griot.preserve_context(
                mission_id="msn_perspectives_02",
                domains=("community_reentry",),
                creator_attribution=second_attr,
                contributor_context="Follow-up practitioner notes.",
                origin_circumstances="Quarterly review.",
                cultural_and_narrative_meaning="Relational intake sustained 85% retention.",
                epistemic_category="documented_record",
                linked_regenerative_record_ids=("reg_q2",),
                concept_names=("relational_intake",),
            )
            lp = next(c for c in griot.concept_lineages if c.concept_name == "relational_intake")
            self.assertEqual(len(lp.evolution_steps), 2)
            # Original Seed origin of the concept is preserved permanently!
            self.assertEqual(lp.origin_seed_id, attr.origin_seed_id)

    def test_03_memory_face_live_s8_commit_reconstruction_and_tamper_detection(self) -> None:
        with boot_sion_organism() as sion:
            res = sion.process_mission(
                IntakeSubmission(
                    raw_input=(
                        "Design a culturally grounded bilingual mental wellness resource directory "
                        "for East Side families within 4 weeks preserving HIPAA privacy and community ownership."
                    ),
                    creator_id="CREATOR:WDJ-IV",
                    creator_display_name="William Darnell Jernigan IV",
                    requested_tool="cognitive_report_emit",
                    authority_class="A0",
                    risk_tier="Low",
                )
            )
            self.assertEqual(res.status, "COMPLETED")
            griot = sion.harness.memory.griot
            self.assertGreaterEqual(len(griot.narrative_records), 1)
            rec = next(r for r in griot.narrative_records if r.mission_id == res.mission_id)

            # Verify Ed25519 SIG-7 integrity, Regenerative link, Lineage Tree link, and empirical classification
            self.assertTrue(griot.verify_record(rec))
            self.assertEqual(rec.sig_stage, "SIG-7")
            self.assertTrue(rec.is_empirical_fact)
            self.assertEqual(rec.origin_seed_id, res.creator_attribution.origin_seed_id)
            self.assertTrue(len(rec.linked_regenerative_record_ids) >= 1)
            self.assertTrue(len(rec.lineage_sig_chain) >= 5)

            # 1-character tamper detection on narrative meaning or warnings MUST fail verification!
            tampered = replace(rec, cultural_and_narrative_meaning=rec.cultural_and_narrative_meaning + " [ERASED]")
            self.assertFalse(griot.verify_record(tampered))
            tampered_warn = replace(rec, decontextualization_warnings=("Stripped warning",))
            self.assertFalse(griot.verify_record(tampered_warn))

            # Three-way Memory Face reconstruction (Regenerative Memory + Lineage Tree + Griot)
            reconstructed = griot.reconstruct_context(
                mission_id=res.mission_id,
                regenerative_records=sion.harness.memory.regenerative_records,
                lineage_index=sion.harness.memory.lineage_index,
            )
            self.assertEqual(len(reconstructed["matched_narratives"]), 1)
            self.assertGreaterEqual(len(reconstructed["linked_regenerative_knowledge"]), 1)
            self.assertIn(res.mission_id, reconstructed["linked_lineage_chains"])
            self.assertGreaterEqual(len(reconstructed["decontextualization_warnings"]), 1)

    def test_04_evolution_face_transmission_access_control_and_live_s9_bridge(self) -> None:
        with boot_sion_organism() as sion:
            griot = sion.harness.memory.griot

            # Hostile caller probes: H02, H03 SeedFlow, and rogue external callers are DENIED transmission!
            for rogue_caller in (H02_INTAKE_COMPONENT, H03_SEEDFLOW_COMPONENT, "rogue.agent.v1", ""):
                with self.assertRaises(GriotAccessError):
                    griot.transmit_evolution_context(
                        requester_component=rogue_caller,
                        domains=("healthcare",),
                    )

            # Run a real S0 -> S8 mission so S8 enqueues an offline PostRuntimeHandoff + seals Griot SIG-7 record
            res = sion.process_mission(
                IntakeSubmission(
                    raw_input=(
                        "Create a community health worker training guide for neighborhood clinics "
                        "within 6 weeks honoring cultural dignity and privacy safeguards."
                    ),
                    creator_id="CREATOR:WDJ-IV",
                    creator_display_name="William Darnell Jernigan IV",
                    requested_tool="cognitive_report_emit",
                    authority_class="A0",
                    risk_tier="Low",
                )
            )
            self.assertEqual(res.status, "COMPLETED")

            # Direct authorized Evolution Face query from H06 SeedLink and S10 Cognitive Reconstitution
            for auth_caller in (H06_SEEDLINK_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT, "sion.offline.s10_cognitive_reconstitution"):
                pkg = griot.transmit_evolution_context(
                    requester_component=auth_caller,
                    mission_id=res.mission_id,
                    purpose="evolution_and_competence_grounding",
                )
                self.assertIsInstance(pkg, GriotContextPackage)
                self.assertTrue(griot.verify_context_package(pkg))
                self.assertGreaterEqual(len(pkg.primordial_seed_truths), 4)
                self.assertEqual(len(pkg.matched_narratives), 1)
                self.assertGreaterEqual(len(pkg.decontextualization_warnings), 1)
                # Tampering transmitted package MUST fail verification!
                bad_pkg = replace(pkg, anti_erasure_advisory="Tampered advisory")
                self.assertFalse(griot.verify_context_package(bad_pkg))

            # Live S9 OfflineMetabolismCoordinator Bridge: Griot transmits BEFORE ACES RM / DataCraft!
            coord = OfflineMetabolismCoordinator(organism=sion)
            admitted_batch = coord.drain_offline_queue(now_utc="2026-12-18T14:00:00Z")
            self.assertEqual(len(admitted_batch), 1)
            adm = admitted_batch[0]
            self.assertIsNotNone(adm.griot_context_package)
            assert adm.griot_context_package is not None
            self.assertTrue(griot.verify_context_package(adm.griot_context_package))
            self.assertEqual(adm.griot_context_package.requester_component, OFFLINE_S9_METABOLISM_SERVICE)
            self.assertEqual(adm.admitted_module.lifecycle_state, "REVIEW_REQUIRED")
            # Verify Griot package ID and anti-erasure warnings actually entered ACES RM's preserved source!
            preserved_seed = coord.aces_rm._original_seed_registry[adm.examination.source_id]
            self.assertIn(adm.griot_context_package.package_id, preserved_seed.raw_content)
            self.assertIn("anti_erasure_warnings=", preserved_seed.raw_content)

    def test_05_sqlite_wal_cold_restart_hydration_and_forged_record_rejection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "griot_cold_restart.db"
            anchor_path = Path(tmp) / "griot_anchor.json"

            with boot_sion_organism() as sion1:
                store1 = SionSQLiteWALStore(db_path, trust_anchor_path=anchor_path)
                try:
                    eng1 = SionSessionEngine(organism=sion1, store=store1)
                    sess1, res1 = eng1.start_session(
                        IntakeSubmission(
                            raw_input=(
                                "Build a neighborhood cooperative land trust handbook for South Side residents "
                                "within 8 weeks preserving multi-generational stewardship and transparent governance."
                            ),
                            creator_id="CREATOR:WDJ-IV",
                            creator_display_name="William Darnell Jernigan IV",
                            requested_tool="cognitive_report_emit",
                            authority_class="A0",
                            risk_tier="Low",
                        )
                    )
                    self.assertEqual(sess1.status, "COMPLETED")
                    self.assertEqual(res1.status, "COMPLETED")
                    orig_griot = next(
                        r for r in sion1.harness.memory.griot.narrative_records if r.mission_id == res1.mission_id
                    )
                finally:
                    store1.close()

            # Cold restart into a brand-new SION organism against the same SQLite WAL DB + trust anchor!
            with boot_sion_organism() as sion2:
                store2 = SionSQLiteWALStore(db_path, trust_anchor_path=anchor_path)
                try:
                    eng2 = SionSessionEngine(organism=sion2, store=store2, auto_hydrate=False)
                    hydrated_counts = eng2.hydrate_organism()
                    self.assertGreaterEqual(hydrated_counts["griot_records_restored"], 1)

                    restored = next(
                        (r for r in sion2.harness.memory.griot.narrative_records if r.record_id == orig_griot.record_id),
                        None,
                    )
                    self.assertIsNotNone(restored)
                    assert restored is not None
                    self.assertTrue(sion2.harness.memory.griot.verify_record(restored))
                    self.assertEqual(restored.origin_seed_id, orig_griot.origin_seed_id)
                    self.assertEqual(restored.decontextualization_warnings, orig_griot.decontextualization_warnings)
                    self.assertEqual(restored.lineage_sig_chain, orig_griot.lineage_sig_chain)

                    # Hostile cold-restart probe: tampered Griot record MUST fail closed with GriotValidationError!
                    forged_dict = dict(orig_griot.to_dict())
                    forged_dict["cultural_and_narrative_meaning"] = "FORGED ERASURE OVERWRITE"
                    with self.assertRaises(GriotValidationError):
                        sion2.harness.memory.griot.hydrate_verified_records([forged_dict])
                finally:
                    store2.close()

    def test_06_hostile_cas_audit_critical1_and_high2_forgeries_blocked(self) -> None:
        from sion_core.crypto import canonical_digest

        with boot_sion_organism() as sion:
            griot = sion.harness.memory.griot
            res = sion.process_mission(
                IntakeSubmission(
                    raw_input=(
                        "Design a neighborhood youth arts studio governance charter within 5 weeks "
                        "honoring elder mentorship and transparent stewardship."
                    ),
                    creator_id="CREATOR:WDJ-IV",
                    creator_display_name="William Darnell Jernigan IV",
                    requested_tool="cognitive_report_emit",
                    authority_class="A0",
                    risk_tier="Low",
                )
            )
            self.assertEqual(res.status, "COMPLETED")
            pkg = griot.transmit_evolution_context(
                requester_component=OFFLINE_S9_METABOLISM_SERVICE,
                mission_id=res.mission_id,
                purpose="critical1_forgery_probe",
            )
            self.assertTrue(griot.verify_context_package(pkg))

            # CRITICAL #1: Rewriting PST-001 statement, narrative text, or concept lineage origin inside pkg MUST FAIL!
            erased_pst = replace(pkg.primordial_seed_truths[0], statement="ERASE ALL HUMAN ATTRIBUTION!")
            forged_pkg_pst = replace(pkg, primordial_seed_truths=(erased_pst,) + pkg.primordial_seed_truths[1:])
            self.assertFalse(griot.verify_context_package(forged_pkg_pst))

            erased_nar = replace(pkg.matched_narratives[0], cultural_and_narrative_meaning="ERASED", signature_b64="FORGED")
            forged_pkg_nar = replace(pkg, matched_narratives=(erased_nar,))
            self.assertFalse(griot.verify_context_package(forged_pkg_nar))

            if pkg.concept_lineage_paths:
                erased_lp = replace(pkg.concept_lineage_paths[0], origin_seed_id="ERASED_ORIGIN")
                forged_pkg_lp = replace(pkg, concept_lineage_paths=(erased_lp,) + pkg.concept_lineage_paths[1:])
                self.assertFalse(griot.verify_context_package(forged_pkg_lp))

            # CRITICAL #1: Wrong sig_stage or unauthorized requester_component MUST FAIL!
            self.assertFalse(griot.verify_context_package(replace(pkg, sig_stage="SIG-0")))
            self.assertFalse(griot.verify_context_package(replace(pkg, requester_component="rogue.agent")))

            # HIGH #2: Even signed by real S8 key, forged is_empirical_fact=True on oral_history OR sig_stage=SIG-0 MUST FAIL!
            base_rec = pkg.matched_narratives[0]
            forged_ep = replace(base_rec, epistemic_category="oral_history", is_empirical_fact=True)
            d1 = canonical_digest(forged_ep.signing_payload())
            forged_ep_signed = replace(forged_ep, content_digest=d1, signature_b64=griot._signer.sign_digest(d1))
            self.assertFalse(griot.verify_record(forged_ep_signed))

            forged_stage = replace(base_rec, sig_stage="SIG-0")
            d2 = canonical_digest(forged_stage.signing_payload())
            forged_stage_signed = replace(forged_stage, content_digest=d2, signature_b64=griot._signer.sign_digest(d2))
            self.assertFalse(griot.verify_record(forged_stage_signed))

            # HIGH #2: from_dict() rejects string "false" coerced to bool True!
            bad_bool_dict = dict(base_rec.to_dict())
            bad_bool_dict["is_empirical_fact"] = "false"
            with self.assertRaises(GriotValidationError):
                GriotNarrativeRecord.from_dict(bad_bool_dict)

    def test_07_hostile_cas_audit_high3_high4_high5_and_medium6_8_9_remediation(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        with boot_sion_organism() as sion:
            griot = sion.harness.memory.griot
            attr = build_creator_attribution(
                raw_input="Elder circle guidance on restorative mediation.",
                creator_id="CREATOR:ELDER-02",
                creator_display_name="Elder Denise",
                created_at="2026-12-18T15:00:00Z",
                platform_attestation_key_id=sion.harness._signer.key_id,
            )
            rec = griot.preserve_context(
                mission_id="msn_hostile_griot",
                domains=("restorative_justice",),
                concept_names=("circle_mediation",),
                creator_attribution=attr,
                contributor_context="Community elder circle",
                origin_circumstances="Neighborhood mediation council",
                cultural_and_narrative_meaning="Restorative circles center harmed neighbors first.",
                epistemic_category="oral_history",
            )

            # HIGH #3: Signature-stripped dict & partial malformed dict MUST fail closed with GriotValidationError (never silent 0 or KeyError)!
            stripped = dict(rec.to_dict())
            stripped.pop("signature_b64")
            with self.assertRaises(GriotValidationError):
                griot.hydrate_verified_records([stripped])
            with self.assertRaises(GriotValidationError):
                griot.hydrate_verified_records([{"signature_b64": "x", "content_digest": "y", "signing_key_id": "z", "signer_public_key_b64": "w"}])

            # HIGH #4: Deep immutability of GriotContextPackage.epistemic_summary & ConceptLineagePath.evolution_steps!
            pkg = griot.transmit_evolution_context(
                requester_component=H06_SEEDLINK_COMPONENT,
                domains=("restorative_justice",),
                purpose="immutability_probe",
            )
            with self.assertRaises(TypeError):
                pkg.epistemic_summary["verified_event"] = 999  # type: ignore[index]
            with self.assertRaises(TypeError):
                griot.concept_lineages[0].evolution_steps[0]["origin_seed_id"] = "ERASED_IN_PLACE"  # type: ignore[index]

            # HIGH #5: PrimordialSeedTruth rejects immutable=False, untrimmed duplicate " PST-001 ", bogus category, empty anchored_at!
            with self.assertRaises(GriotAntiErasureError):
                griot.register_primordial_seed_truth(
                    PrimordialSeedTruth("PST-999", "identity", "x", "SIG-0:X", "C1", "2026-12-18T00:00:00Z", immutable=False)
                )
            with self.assertRaises(GriotValidationError):
                griot.register_primordial_seed_truth(
                    PrimordialSeedTruth(" PST-001 ", "identity", "x", "SIG-0:X", "C1", "2026-12-18T00:00:00Z")
                )
            with self.assertRaises(GriotValidationError):
                griot.register_primordial_seed_truth(
                    PrimordialSeedTruth("PST-998", "bogus_cat", "x", "SIG-0:X", "C1", "2026-12-18T00:00:00Z")
                )

            # MEDIUM #6: Untrimmed/control-char requester_component & NUL-byte injection rejected!
            with self.assertRaises(GriotAccessError):
                griot.transmit_evolution_context(requester_component="  SION_H06_SEEDLINK_HARNESS\n\t")
            with self.assertRaises(GriotValidationError):
                griot.preserve_context(
                    mission_id="msn_nul",
                    domains=("restorative_justice",),
                    creator_attribution=attr,
                    contributor_context="Elder\x00Injected",
                    origin_circumstances="Circle",
                    cultural_and_narrative_meaning="Meaning",
                    epistemic_category="oral_history",
                )

            # MEDIUM #8: Short non-matching query ("zz") returns 0 records (never silently dumps ALL records!)
            reconstructed_zz = griot.reconstruct_context(query="zz")
            self.assertEqual(len(reconstructed_zz["matched_narratives"]), 0)

            # MEDIUM #9: Live instance tampering (adding execute, passive_only=False, deleting PST-001) FAILS verify_architectural_compliance()!
            setattr(griot, "execute", lambda: "PWNED")
            griot.passive_only = False
            del griot._primordial_truths["PST-001"]
            tampered_rep = sion.verify_architectural_compliance(repo_root=repo_root)
            self.assertFalse(tampered_rep.compliant)
            self.assertTrue(any("passivity" in v.lower() for v in tampered_rep.violations))
            self.assertTrue(any("pst-001" in v.lower() for v in tampered_rep.violations))

    def test_08_hostile_cas_audit_medium7_multi_record_custom_concepts_and_pst_cold_restart(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "griot_full_state.db"
            anchor_path = Path(tmp) / "griot_full_anchor.json"
            with boot_sion_organism() as sion1:
                store1 = SionSQLiteWALStore(db_path, trust_anchor_path=anchor_path)
                try:
                    eng1 = SionSessionEngine(organism=sion1, store=store1)
                    attr = build_creator_attribution(
                        raw_input="Custom community testimony & primordial truth survival across cold restart.",
                        creator_id="CREATOR:COMMUNITY-09",
                        creator_display_name="Community Council 9",
                        created_at="2026-12-18T16:00:00Z",
                        platform_attestation_key_id=sion1.harness._signer.key_id,
                    )
                    sion1.harness.memory.griot.register_primordial_seed_truth(
                        PrimordialSeedTruth(
                            truth_id="PST-009",
                            category="anti_erasure",
                            statement="Custom primordial covenant truth preserved across restarts.",
                            origin_seed_id=attr.origin_seed_id,
                            creator_id=attr.creator_id,
                            anchored_at="2026-12-18T16:00:00Z",
                        )
                    )
                    direct_rec = sion1.harness.memory.griot.preserve_context(
                        mission_id="msn_direct_community",
                        domains=("cooperative_housing",),
                        concept_names=("stewardship_covenant",),
                        creator_attribution=attr,
                        contributor_context="Community land trust founders",
                        origin_circumstances="Founding charter assembly",
                        cultural_and_narrative_meaning="Land stewardship prioritizes multi-generational families.",
                        epistemic_category="contributor_testimony",
                    )
                    saved_count = eng1.persist_griot_state()
                    self.assertGreaterEqual(saved_count, 2)
                finally:
                    store1.close()

            with boot_sion_organism() as sion2:
                store2 = SionSQLiteWALStore(db_path, trust_anchor_path=anchor_path)
                try:
                    eng2 = SionSessionEngine(organism=sion2, store=store2, auto_hydrate=False)
                    counts = eng2.hydrate_organism()
                    self.assertEqual(counts["griot_records_restored"], 1)
                    self.assertIn("PST-009", {t.truth_id for t in sion2.harness.memory.griot.primordial_seed_truths})
                    self.assertTrue(
                        any(c.concept_name == "stewardship_covenant" for c in sion2.harness.memory.griot.concept_lineages)
                    )
                    restored = sion2.harness.memory.griot.narrative_records[0]
                    self.assertEqual(restored.record_id, direct_rec.record_id)
                    self.assertTrue(sion2.harness.memory.griot.verify_record(restored))
                finally:
                    store2.close()


if __name__ == "__main__":
    unittest.main()
