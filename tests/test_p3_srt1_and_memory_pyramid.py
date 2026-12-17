"""Phase 3 Hostile Red-Team Test Suite — Real Living SRT-1 Continuity Engine
+ 4-Layer Memory Pyramid (Reflex, Regenerative, Lineage Index, Ed25519 Signature Anchor)
+ 6-Gate Enforcement + Active Loop & SQLite WAL Cold-Restart Persistence.
"""
from __future__ import annotations

import shutil
import sqlite3
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from sion_core.compliance import boot_sion_organism
from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.master_harness import IntakeSubmission
from sion_core.runtime.memory_pyramid import (
    GatekeeperRefusal,
    LineageIndexEntry,
    MemoryRefusal,
    MidRunInjection,
    PreRunInjection,
    ReflexMemoryEntry,
    RegenerativeMemoryRecord,
    SignatureAnchorEntry,
    UnstructuredContentError,
    UnvalidatedExecutionError,
    ValidationFailed,
)
from sion_core.runtime.srt1 import SRT1, SourceEvent, StateDelta
from sion_core.runtime.storage import SionSessionEngine, SionSQLiteWALStore, StorageIntegrityError


class TestPhase3LivingSRT1AndMemoryPyramid(unittest.TestCase):
    """Hostile tests verifying real transplanted SRT-1 + 4-Layer Memory Pyramid + WAL cold-restart."""

    def setUp(self) -> None:
        self._tmpdir = Path(tempfile.mkdtemp(prefix="sion_p3_test_"))

    def tearDown(self) -> None:
        shutil.rmtree(self._tmpdir, ignore_errors=True)

    def test_01_living_srt1_invariants_corrections_seeds_branches_and_reclaim(self) -> None:
        sion = boot_sion_organism()
        srt1 = sion.harness.srt1

        sid = srt1.create_continuity_stream("Phase 3 Continuity Invariants Test")
        r1 = srt1.observe_continuity_event(
            sid,
            "INTENT: Build a privacy-preserving community wellness platform.\n"
            "DECISION: Use MongoDB for user records | initial prototype idea\n"
            "CONSTRAINT: never expose personal health data without explicit consent",
            source_type="USER_INPUT",
        )
        self.assertEqual(r1.status, "COMMITTED")

        # SRT1-INV-006: Seed capture must NOT alter active_intent or trajectory
        st_before_seed = srt1.get_living_state(sid)
        r_seed = srt1.observe_continuity_event(
            sid,
            "SEED: Add bilingual SMS wellness check-ins | future community outreach channel",
            source_type="USER_INPUT",
        )
        self.assertEqual(r_seed.status, "COMMITTED")
        st_after_seed = srt1.get_living_state(sid)
        self.assertEqual(st_before_seed["active_intent"]["item_id"], st_after_seed["active_intent"]["item_id"])
        self.assertEqual(len(st_after_seed["seeds"]), 1)
        seed_id = st_after_seed["seeds"][0]["item_id"]

        # SRT1-INV-004: Explicit user CORRECTION rejects old MongoDB decision and establishes SQLite WAL
        r_corr = srt1.observe_continuity_event(
            sid,
            "CORRECTION: MongoDB => Use encrypted SQLite WAL with Ed25519 signatures instead of MongoDB",
            source_type="USER_INPUT",
        )
        self.assertEqual(r_corr.status, "COMMITTED")
        st_corr = srt1.get_living_state(sid)
        self.assertGreaterEqual(len(st_corr["applicable_corrections"]), 1)

        # SRT1-INV-005: Superseded/rejected MongoDB item CANNOT silently regain CURRENT authority via non-user delta!
        model = srt1.engine.load(sid)
        rejected_mongo = next(
            it for it in model.items.values()
            if it["authority_status"] == "REJECTED" and "MongoDB" in str(it["content"].get("text", ""))
        )
        src_row, _ = srt1.engine.store.add_source_event(
            SourceEvent(
                content="auto-promote mongodb",
                source_type="ASSISTANT_OUTPUT",
                stream_id=sid,
            )
        )
        bad_delta = StateDelta(
            stream_id=sid,
            expected_state_version=model.version,
            source_event_ids=[src_row["source_event_id"]],
            primary_classification="CONTINUATION",
            confidence="EXPLICIT",
            authority_changes=[{"item_id": rejected_mongo["item_id"], "to_status": "CURRENT", "lifecycle": "ACTIVE"}],
        )
        bad_res = srt1.engine.submit_delta(bad_delta)
        self.assertEqual(bad_res.status, "INVALID")
        self.assertTrue(any(r.get("code") == "SILENT_PROMOTION" for r in bad_res.reasons))

        # SRT1-INV-022: Branch open + close restores parent return point, and reclaim() restores preserved seed
        srt1.observe_continuity_event(sid, "POSITION: Step 2 database architecture", source_type="USER_INPUT")
        srt1.observe_continuity_event(sid, "BRANCH: Explore SMS vendor compliance", source_type="USER_INPUT")
        srt1.observe_continuity_event(sid, "POSITION: Vendor HIPAA BAA comparison", source_type="USER_INPUT")
        srt1.observe_continuity_event(sid, "END BRANCH: Deferred SMS vendor review", source_type="USER_INPUT")
        st_returned = srt1.get_living_state(sid)
        self.assertEqual(st_returned["current_position"], "Step 2 database architecture")

        reclaimed = srt1.reclaim_continuity_target(sid, seed_id)
        self.assertEqual(reclaimed["reclaimed_object"]["item_id"], seed_id)
        self.assertEqual(reclaimed["commit"]["status"], "COMMITTED")

        # Full replay equivalence verification
        ver = srt1.verify_continuity(sid)
        self.assertTrue(ver["ok"], f"SRT-1 replay verification failed: {ver['problems']}")

    def test_02_srt1_push_continuity_catches_superseded_resurfacing_constraint_breach_and_llm_drift(self) -> None:
        sion = boot_sion_organism()
        srt1 = sion.harness.srt1
        now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        attr = build_creator_attribution(
            raw_input="Design a privacy-preserving patient wellness portal.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at=now_iso,
            platform_attestation_key_id="ed25519:p3:push",
        )

        sid = srt1.create_continuity_stream("Push Continuity Test")
        srt1.observe_continuity_event(
            sid,
            "INTENT: Design a privacy-preserving patient wellness portal.\n"
            "DECISION: Store patient profiles in unencrypted MongoDB clusters\n"
            "CONSTRAINT: never transmit patient medical records over unencrypted channels",
            source_type="USER_INPUT",
        )
        srt1.observe_continuity_event(
            sid,
            "CORRECTION: Store patient profiles in unencrypted MongoDB clusters => "
            "Store patient profiles in encrypted SQLite WAL vaults",
            source_type="USER_INPUT",
        )

        # 1. Resurfacing rejected decision triggers SUPERSEDED_RESURFACED
        pkt_sup = srt1.check_push_continuity(
            sid,
            "Let us store patient profiles in unencrypted MongoDB clusters for fast onboarding.",
        )
        self.assertIsNotNone(pkt_sup)
        assert pkt_sup is not None
        self.assertIn("SUPERSEDED_RESURFACED", pkt_sup["reasons"])

        # 2. Ignoring governing negative constraint triggers CONSTRAINT_AT_RISK
        pkt_con = srt1.check_push_continuity(
            sid,
            "We will transmit patient medical records over unencrypted channels to speed up sync.",
        )
        self.assertIsNotNone(pkt_con)
        assert pkt_con is not None
        self.assertIn("CONSTRAINT_AT_RISK", pkt_con["reasons"])

        # 3. Clean compliant draft -> conservative silence (None!)
        pkt_clean = srt1.check_push_continuity(
            sid,
            "We will store patient profiles in encrypted SQLite WAL vaults with strict consent.",
        )
        self.assertIsNone(pkt_clean)

        # 4. Gate 8 LLM output continuity check catches external LLM violating active SRT-1 constraint!
        ok_llm, reason_llm = srt1.verify_llm_output_continuity(
            raw_input="Design a privacy-preserving patient wellness portal.",
            llm_output="For this privacy-preserving patient wellness portal, transmit patient medical records over unencrypted channels.",
            creator_attribution=attr,
            stream_id=sid,
        )
        self.assertFalse(ok_llm)
        self.assertIn("CONSTRAINT_AT_RISK", reason_llm)

    def test_03_srt1_corrupted_projection_heals_deterministically_from_event_log(self) -> None:
        db_file = self._tmpdir / "srt1_heal.db"
        engine = SRT1(db_path=str(db_file), snapshot_every=2)
        sid = engine.create_stream("Healing Test")
        engine.observe("INTENT: Preserve living continuity across crash recovery.", sid)
        engine.observe("DECISION: Use deterministic event replay for self-healing.", sid)
        engine.observe("CONSTRAINT: never discard verified provenance events", sid)

        expected_state = engine.get_state(sid)
        engine.close()

        # Hostile corruption: tamper directly with the cached living_state checksum in SQLite!
        conn = sqlite3.connect(str(db_file))
        conn.execute("UPDATE living_state SET checksum = ? WHERE stream_id = ?", ("deadbeef" * 8, sid))
        conn.commit()
        conn.close()

        # Re-open fresh engine and load -> MUST detect ProjectionCorrupt, recover from snapshot+events, and match!
        with SRT1(db_path=str(db_file), snapshot_every=2) as engine2:
            healed_state = engine2.get_state(sid)
            self.assertEqual(healed_state["state_version"], expected_state["state_version"])
            self.assertEqual(healed_state["active_intent"]["text"], expected_state["active_intent"]["text"])
            self.assertEqual(len(healed_state["active_constraints"]), 1)
            self.assertTrue(engine2.verify(sid)["ok"])
            self.assertGreaterEqual(engine2.metrics(sid)["recovery_operations"], 1)

    def test_04_four_layer_memory_pyramid_and_six_gates_enforce_real_ed25519_anchors(self) -> None:
        sion = boot_sion_organism()
        mem = sion.harness.memory

        # Layer 1: Reflex Memory is in-memory volatile and isolated from Regenerative Memory
        rfx = mem.store_reflex(
            session_id="ses_pyr_1",
            content={"working_step": "evaluating intake constraints"},
            context_type="working_memory",
            tags=["intake", "healthcare"],
        )
        self.assertIsInstance(rfx, ReflexMemoryEntry)
        self.assertEqual(len(mem.get_reflex("ses_pyr_1")), 1)
        self.assertEqual(len(mem.regenerative_records), 0)
        cleared = mem.clear_reflex("ses_pyr_1")
        self.assertEqual(cleared, 1)
        self.assertEqual(len(mem.get_reflex("ses_pyr_1")), 0)

        # 6-Gate enforcement: Gate 1 Gatekeeper (no session/author)
        with self.assertRaises(GatekeeperRefusal):
            mem.commit_pyramid_record(
                session_id="",
                content={"lesson": "x"},
                author="CREATOR:WDJ-IV",
                validated=True,
                sig_chain=("SIG-0:abc",),
            )

        # Memory principle: unverified execution != memory
        with self.assertRaises(UnvalidatedExecutionError):
            mem.commit_pyramid_record(
                session_id="ses_pyr_1",
                content={"lesson": "x"},
                author="CREATOR:WDJ-IV",
                validated=False,
                sig_chain=("SIG-0:abc",),
            )

        # Gate 2 Validate: empty content refused
        with self.assertRaises(ValidationFailed):
            mem.commit_pyramid_record(
                session_id="ses_pyr_1",
                content={},
                author="CREATOR:WDJ-IV",
                validated=True,
                sig_chain=("SIG-0:abc",),
            )

        # Gate 4 Structure: raw unstructured string refused
        with self.assertRaises(UnstructuredContentError):
            mem.commit_pyramid_record(
                session_id="ses_pyr_1",
                content="raw unstructured string",  # type: ignore[arg-type]
                author="CREATOR:WDJ-IV",
                validated=True,
                sig_chain=("SIG-0:abc",),
            )

        # Valid structured commit passes all 6 gates, strips noise, and signs Layer 4 with real Ed25519!
        regen, lineage, anchor, gates = mem.commit_pyramid_record(
            session_id="ses_pyr_1",
            content={"pattern": "bilingual_community_trust", "noise_none": None, "noise_empty": ""},
            author="CREATOR:WDJ-IV",
            validated=True,
            pattern_tags=["healthcare", "community_wellness"],
            origin="mission_execution",
            related_ids=["msn_pyr_1"],
            sig_chain=("SIG-0:origin_1", "SIG-7:mem_1"),
        )
        self.assertIsInstance(regen, RegenerativeMemoryRecord)
        self.assertIsInstance(lineage, LineageIndexEntry)
        self.assertIsInstance(anchor, SignatureAnchorEntry)
        self.assertEqual(gates, ("gatekeeper", "validate", "sanitize", "structure", "sign", "lock"))
        self.assertNotIn("noise_none", regen.content)
        self.assertNotIn("noise_empty", regen.content)
        # Layer 4 SignatureAnchor MUST use real Ed25519 (NEVER sha256-fallback!)
        self.assertEqual(anchor.signature_algorithm, "Ed25519")
        self.assertTrue(anchor.signature_b64)
        self.assertTrue(mem.verify_signature_anchor(anchor))

    def test_05_live_mission_wires_srt1_living_stream_pre_run_mid_run_and_signature_anchor(self) -> None:
        sion = boot_sion_organism()
        sub1 = IntakeSubmission(
            raw_input="Build a culturally relevant community wellness directory with strict privacy safeguards.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            constraints=("never expose personal health data without explicit consent",),
        )
        res1 = sion.process_mission(sub1)
        self.assertEqual(res1.status, "COMPLETED")
        self.assertIsNotNone(res1.srt1_stream_id)
        self.assertGreaterEqual(res1.srt1_state_version, 1)
        self.assertIsNotNone(res1.pre_run_injection)
        self.assertIsNotNone(res1.signature_anchor_id)
        self.assertGreaterEqual(len(sion.harness.memory.signature_anchors), 1)
        self.assertTrue(sion.harness.memory.verify_signature_anchor(sion.harness.memory.signature_anchors[-1]))

        # Mission 2 in the same domain automatically receives Mission 1's validated Regenerative Memory in Pre-Run Injection!
        sub2 = IntakeSubmission(
            raw_input="Expand our community wellness directory with verified multilingual navigation.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
        )
        res2 = sion.process_mission(sub2)
        self.assertEqual(res2.status, "COMPLETED")
        assert res2.pre_run_injection is not None
        self.assertTrue(res2.pre_run_injection["context_assembled"])
        self.assertGreaterEqual(len(res2.pre_run_injection["retrieved_regenerative"]), 1)

        # Mid-Run Injection fires course correction ONLY when drift is detected
        mid_clean = sion.harness.memory.mid_run_injection("ses_mid", drift_detected=False, lessons=["unused"])
        self.assertIsInstance(mid_clean, MidRunInjection)
        self.assertFalse(mid_clean.course_corrected)
        self.assertEqual(mid_clean.lessons_injected, [])

        mid_drift = sion.harness.memory.mid_run_injection(
            "ses_mid",
            drift_detected=True,
            lessons=["CONSTRAINT_AT_RISK: uphold explicit consent requirement"],
        )
        self.assertTrue(mid_drift.course_corrected)
        self.assertEqual(len(mid_drift.lessons_injected), 1)

    def test_06_cold_restart_hydrates_living_srt1_and_all_four_memory_layers_from_sqlite_wal(self) -> None:
        db_path = self._tmpdir / "sion_p3.db"
        sub = IntakeSubmission(
            raw_input="Build a verified community wellness resource guide with clear data stewardship.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            constraints=("never sell user data",),
        )

        # Boot 1: Execute mission and persist everything to SQLite WAL + SRT-1 WAL DB
        org1 = boot_sion_organism(workspace_root=self._tmpdir / "ws1")
        with SionSQLiteWALStore(db_path) as store1:
            eng1 = SionSessionEngine(org1, store1)
            session, res1 = eng1.start_session(sub)
            self.assertEqual(session.status, "COMPLETED")
            assert res1 is not None
            self.assertIsNotNone(res1.srt1_stream_id)
            self.assertIsNotNone(res1.signature_anchor_id)
            saved_stream_id = res1.srt1_stream_id
            saved_anchor_id = res1.signature_anchor_id

        # Boot 2: Cold-restart a brand-new organism pointing at the SAME SQLite WAL store
        org2 = boot_sion_organism(workspace_root=self._tmpdir / "ws2")
        with SionSQLiteWALStore(db_path) as store2:
            eng2 = SionSessionEngine(org2, store2)
            # Layer 4 Signature Anchors hydrated and present!
            anchor_ids = {a.anchor_id for a in org2.harness.memory.signature_anchors}
            self.assertIn(saved_anchor_id, anchor_ids)
            self.assertGreaterEqual(len(org2.harness.memory.regenerative_records), 1)
            self.assertGreaterEqual(len(org2.harness.memory.lineage_entries), 1)

            # Living SRT-1 DB persisted & verified across cold restart!
            assert saved_stream_id is not None
            ver = org2.harness.srt1.verify_continuity(saved_stream_id)
            self.assertTrue(ver["ok"])
            st2 = org2.harness.srt1.get_living_state(saved_stream_id)
            self.assertIn("community wellness", st2["active_intent"]["text"].lower())

        # Hostile tamper test: corrupt persisted SIGNATURE_ANCHOR record in SQLite -> MUST fail closed!
        conn = sqlite3.connect(str(db_path))
        conn.execute(
            "UPDATE s8_memory SET record_json = ? WHERE store_kind = 'SIGNATURE_ANCHOR'",
            ('{"tampered": true}',),
        )
        conn.commit()
        conn.close()

        org3 = boot_sion_organism(workspace_root=self._tmpdir / "ws3")
        with SionSQLiteWALStore(db_path) as store3:
            with self.assertRaises(StorageIntegrityError):
                SionSessionEngine(org3, store3)


if __name__ == "__main__":
    unittest.main()
