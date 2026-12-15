"""FORGE Capability C5 — Red-First Tests for Phase 4 (B12):
Canonical `python -m sion_core` CLI across cold process restarts:
  - Multi-turn Greeter Q&A (`start` -> `answer`) preserving SIG-0 Original Seed Creator Attribution
  - A3/High human approval hold (`start` -> `approve` & `deny`)
  - Cryptographically verified `lineage` inspection (SIG-0..SIG-7)
  - Standalone Organ Mode (`organ seedflow`)
  - Honest `compliance` reporting (never self-certifies OSP-C2..C5)
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "sion_core", *args],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


class TestC5CanonicalCLIAndCompliance(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.tmp.name) / "cli_sion.db")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_01_cli_multi_turn_maria_journey_and_verified_lineage_across_cold_subprocesses(self) -> None:
        # Subprocess 1: start Maria's ambiguous mission -> pauses in WAITING_FOR_USER
        p1 = _run_cli(
            "start",
            "--db", self.db_path,
            "--creator-id", "CREATOR:MARIA",
            "--creator-name", "Maria Rodriguez",
            "--input", (
                "I want to create a wellness platform that helps people in my community "
                "access mental health resources, but I don't know where to start with the "
                "technology side or how to make it culturally relevant."
            ),
            "--json",
        )
        self.assertEqual(p1.returncode, 0, p1.stderr)
        d1 = json.loads(p1.stdout)
        self.assertEqual(d1["status"], "WAITING_FOR_USER")
        self.assertGreaterEqual(len(d1["pending_questions"]), 4)
        session_id = d1["session_id"]
        origin_seed_id = d1["creator_attribution"]["origin_seed_id"]
        self.assertTrue(origin_seed_id.startswith("SIG-0:"))

        # Subprocess 2 (COLD RESTART): answer Greeter Q&A -> completes mission!
        answers = json.dumps({
            "primary_goal": "Create a digital wellness platform for Latino/Hispanic communities with Spanish support.",
            "project_type": "Business or professional",
            "timeline": "Medium-term (this week)",
            "deliverable_needed": "Complete business plan with technical requirements and cultural considerations.",
        })
        p2 = _run_cli("answer", "--db", self.db_path, "--session", session_id, "--answers-json", answers, "--json")
        self.assertEqual(p2.returncode, 0, p2.stderr)
        d2 = json.loads(p2.stdout)
        self.assertEqual(d2["status"], "COMPLETED")
        self.assertEqual(d2["creator_attribution"]["origin_seed_id"], origin_seed_id)

        # Subprocess 3 (COLD RESTART): inspect cryptographically verified SIG-0..SIG-7 lineage!
        p3 = _run_cli("lineage", "--db", self.db_path, "--session", session_id, "--json")
        self.assertEqual(p3.returncode, 0, p3.stderr)
        d3 = json.loads(p3.stdout)
        self.assertTrue(d3["ledger_verified"])
        self.assertEqual(d3["creator_attribution"]["origin_seed_id"], origin_seed_id)
        sig_chain = d3["sig_chain"]
        self.assertTrue(any(s.startswith("SIG-0:") for s in sig_chain))
        self.assertTrue(any(s.startswith("SIG-7:") for s in sig_chain))

    def test_02_cli_a3_hold_approve_and_deny_across_cold_subprocesses(self) -> None:
        # Start A3/High hold
        p1 = _run_cli(
            "start",
            "--db", self.db_path,
            "--creator-id", "CREATOR:WDJ-IV",
            "--creator-name", "William Darnell Jernigan IV",
            "--input", "Audit security boundary and emit high-assurance governance report.",
            "--authority", "A3",
            "--risk", "High",
            "--json",
        )
        self.assertEqual(p1.returncode, 0, p1.stderr)
        d1 = json.loads(p1.stdout)
        self.assertEqual(d1["status"], "WAITING_FOR_APPROVAL")

        # Approve via cold subprocess
        p2 = _run_cli(
            "approve",
            "--db", self.db_path,
            "--session", d1["session_id"],
            "--approval-ref", "HUMAN_APPROVAL:CLI-2026-01",
            "--json",
        )
        self.assertEqual(p2.returncode, 0, p2.stderr)
        d2 = json.loads(p2.stdout)
        self.assertEqual(d2["status"], "COMPLETED")

        # Start second hold and DENY via cold subprocess
        p3 = _run_cli(
            "start",
            "--db", self.db_path,
            "--creator-id", "CREATOR:WDJ-IV",
            "--creator-name", "William Darnell Jernigan IV",
            "--input", "Execute elevated audit report.",
            "--authority", "A3",
            "--risk", "High",
            "--json",
        )
        self.assertEqual(p3.returncode, 0, p3.stderr)
        d3 = json.loads(p3.stdout)
        p4 = _run_cli("deny", "--db", self.db_path, "--session", d3["session_id"], "--reason", "Founder declined", "--json")
        self.assertEqual(p4.returncode, 0, p4.stderr)
        d4 = json.loads(p4.stdout)
        self.assertEqual(d4["status"], "HALTED")

    def test_03_cli_standalone_seedflow_organ_and_honest_compliance(self) -> None:
        p_sf = _run_cli(
            "organ", "seedflow",
            "--input", "I want to establish a business that creates employment opportunities for individuals returning from incarceration.",
            "--json",
        )
        self.assertEqual(p_sf.returncode, 0, p_sf.stderr)
        sf = json.loads(p_sf.stdout)
        self.assertFalse(sf["llm_invoked"])
        self.assertEqual(sf["sf_receipt_count"], 43)

        p_comp = _run_cli("compliance", "--json")
        self.assertEqual(p_comp.returncode, 0, p_comp.stderr)
        comp = json.loads(p_comp.stdout)
        # Radical honesty: never self-certifies OSP-C2..C5!
        self.assertEqual(comp["honest_compliance_standing"], "OSP-C1")
        self.assertTrue(comp["organism_integrity_verified"])


if __name__ == "__main__":
    unittest.main()
