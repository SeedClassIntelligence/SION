"""FORGE Capability C3 — Red-First Tests for Phase 2 (B10.6):
SQLite WAL Durable Storage + Cold-Restart Cryptographic Read-Back Verification
+ Multi-Turn SessionEngine Pause/Resume (WAITING_FOR_USER & WAITING_FOR_APPROVAL).
"""
from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path

from sion_core import IntakeSubmission, RegisteredTool, boot_sion_organism
from sion_core.runtime.storage import (
    SionSessionEngine,
    SionSQLiteWALStore,
    StorageIntegrityError,
)


class TestC3SQLiteWALPersistenceAndSessions(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp.name) / "sion_state.db"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_01_sqlite_wal_mode_and_cold_restart_crypto_verification_of_ledger_css_and_s8_memory(self) -> None:
        # Process 1: run a mission, persist ledger + CSS modules + S8 Memory (Regenerative, Lineage, Griot)
        sion1 = boot_sion_organism()
        store1 = SionSQLiteWALStore(self.db_path)
        self.assertEqual(store1.journal_mode.lower(), "wal")

        engine1 = SionSessionEngine(sion1, store1)
        sub = IntakeSubmission(
            raw_input="Analyze software architecture contracts and verify governance integrity across harnesses.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
        )
        sess, res = engine1.start_session(sub, now_utc="2026-12-14T20:00:00Z")
        self.assertEqual(sess.status, "COMPLETED")
        self.assertIsNotNone(res)
        store1.close()

        # Process 2 (COLD RESTART): brand new store instance reads back and verifies ALL signatures
        store2 = SionSQLiteWALStore(self.db_path)
        ledger_entries = store2.load_and_verify_ledger()
        self.assertGreaterEqual(len(ledger_entries), 1)

        css_mods = store2.load_and_verify_css_modules()
        self.assertGreaterEqual(len(css_mods), 1)

        mem_regen = store2.load_and_verify_memory("REGENERATIVE")
        mem_lineage = store2.load_and_verify_memory("LINEAGE")
        mem_griot = store2.load_and_verify_memory("GRIOT")
        self.assertGreaterEqual(len(mem_regen), 1)
        self.assertGreaterEqual(len(mem_lineage), 1)
        self.assertGreaterEqual(len(mem_griot), 1)

        loaded_sess = store2.load_and_verify_session(sess.session_id)
        self.assertEqual(loaded_sess.status, "COMPLETED")
        self.assertEqual(loaded_sess.creator_attribution["creator_id"], "CREATOR:WDJ-IV")
        store2.close()

        # Tamper directly with SQLite ledger row -> cold read-back MUST raise StorageIntegrityError (fail closed!)
        conn = sqlite3.connect(str(self.db_path))
        conn.execute("UPDATE evidence_ledger SET payload_json = '{\"tampered\":true}' WHERE seq_no = 1")
        conn.commit()
        conn.close()

        store3 = SionSQLiteWALStore(self.db_path)
        try:
            with self.assertRaises(StorageIntegrityError):
                store3.load_and_verify_ledger()
        finally:
            store3.close()

    def test_02_waiting_for_user_pause_and_cold_restart_resume_preserves_attribution(self) -> None:
        # Process 1: Maria's ambiguous prompt pauses in WAITING_FOR_USER with contextual Q&A
        sion1 = boot_sion_organism()
        store1 = SionSQLiteWALStore(self.db_path)
        engine1 = SionSessionEngine(sion1, store1)
        sub = IntakeSubmission(
            raw_input=(
                "I want to create a wellness platform that helps people in my community "
                "access mental health resources, but I don't know where to start with the "
                "technology side or how to make it culturally relevant."
            ),
            creator_id="CREATOR:MARIA",
            creator_display_name="Maria Rodriguez",
        )
        sess, res = engine1.start_session(sub, now_utc="2026-12-14T20:05:00Z")
        self.assertEqual(sess.status, "WAITING_FOR_USER")
        self.assertIsNone(res)
        self.assertGreaterEqual(len(sess.pending_questions), 4)
        session_id = sess.session_id
        origin_seed_id = sess.creator_attribution["origin_seed_id"]
        store1.close()

        # Process 2 (COLD RESTART): resume with Maria's answers and complete mission!
        sion2 = boot_sion_organism()
        store2 = SionSQLiteWALStore(self.db_path)
        engine2 = SionSessionEngine(sion2, store2)
        sess2, res2 = engine2.answer_clarification(
            session_id,
            {
                "primary_goal": "Create a digital wellness platform for Latino/Hispanic communities with Spanish support.",
                "project_type": "Business or professional",
                "timeline": "Medium-term (this week)",
                "deliverable_needed": "Complete business plan with technical requirements and cultural considerations.",
            },
            now_utc="2026-12-14T20:10:00Z",
        )
        self.assertEqual(sess2.status, "COMPLETED")
        self.assertIsNotNone(res2)
        assert res2 is not None
        self.assertEqual(res2.status, "COMPLETED")
        self.assertEqual(res2.creator_attribution.creator_id, "CREATOR:MARIA")
        self.assertEqual(sess2.creator_attribution["origin_seed_id"], origin_seed_id)
        store2.close()

    def test_03_waiting_for_approval_a3_pause_and_cold_restart_approve_and_deny(self) -> None:
        # Process 1: A3/High tool mission without human_approval_ref pauses in WAITING_FOR_APPROVAL
        sion1 = boot_sion_organism()
        sion1.register_tool(
            RegisteredTool(
                tool_name="deploy_config",
                description="Deploy bounded configuration",
                authority_class="A3",
                handler=lambda args: {"deployed": True, "target": args.get("target")},
            )
        )
        store1 = SionSQLiteWALStore(self.db_path)
        engine1 = SionSessionEngine(sion1, store1)
        sub = IntakeSubmission(
            raw_input="Deploy bounded configuration update to staging environment safely.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            requested_tool="deploy_config",
            requested_arguments={"target": "staging"},
            authority_class="A3",
            risk_tier="High",
        )
        sess, res = engine1.start_session(sub, now_utc="2026-12-14T20:15:00Z")
        self.assertEqual(sess.status, "WAITING_FOR_APPROVAL")
        self.assertIsNone(res)
        session_id = sess.session_id
        store1.close()

        # Process 2 (COLD RESTART): human approves with sovereign ref -> executes cleanly to COMPLETED
        sion2 = boot_sion_organism()
        sion2.register_tool(
            RegisteredTool(
                tool_name="deploy_config",
                description="Deploy bounded configuration",
                authority_class="A3",
                handler=lambda args: {"deployed": True, "target": args.get("target")},
            )
        )
        store2 = SionSQLiteWALStore(self.db_path)
        engine2 = SionSessionEngine(sion2, store2)
        sess2, res2 = engine2.resolve_approval(
            session_id,
            approved=True,
            human_approval_ref="HUMAN_APPROVAL:SOV-2026-001",
            now_utc="2026-12-14T20:20:00Z",
        )
        self.assertEqual(sess2.status, "COMPLETED")
        self.assertIsNotNone(res2)
        assert res2 is not None
        self.assertEqual(res2.status, "COMPLETED")
        self.assertIn("S6", res2.visited_states)

        # Also test denial path -> transitions to HALTED with zero S6 execution
        sess_deny, _ = engine2.start_session(sub, now_utc="2026-12-14T20:25:00Z")
        self.assertEqual(sess_deny.status, "WAITING_FOR_APPROVAL")
        sess_halted, res_halted = engine2.resolve_approval(
            sess_deny.session_id,
            approved=False,
            reason="Founder denied high-risk staging change.",
            now_utc="2026-12-14T20:26:00Z",
        )
        self.assertEqual(sess_halted.status, "HALTED")
        self.assertIsNone(res_halted)
        store2.close()


if __name__ == "__main__":
    unittest.main()
