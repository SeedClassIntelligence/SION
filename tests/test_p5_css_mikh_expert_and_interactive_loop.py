"""Phase 5 Hostile Red-Team Test Suite — Native MI/MKH/MIKH CSS Registry (Retrieval Map,
Context Packet Builder, Governed Factory Import), Optional External 37-Entity BIONETIKS
Employment & Multi-Turn H07 Specialist Consultation, and Live Interactive Session Loop.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from sion_core.compliance import boot_sion_organism
from sion_core.crypto import canonical_digest
from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contracts import (
    H05_CSS_REGISTRY_COMPONENT,
    HarnessContractError,
    RegistryAccessAuthorization,
    seal_harness_contract,
)
from sion_core.runtime.expert_runtime import (
    BIONETIKS_37_ROSTER,
    BionetiksAgentSpec,
    BionetiksEmploymentAdapter,
)
from sion_core.runtime.interactive_loop import SionInteractiveLoop
from sion_core.runtime.master_harness import IntakeSubmission
from sion_core.runtime.seedlink import (
    CANONICAL_79_SECTION_IDS,
    CANONICAL_V2_26_SECTION_IDS,
    CSSContextPacket,
    FourOrganDNA,
    ModularCompetenceRecord,
    run_13_gate_mikh_verifier,
)
from sion_core.runtime.storage import SionSessionEngine, SionSQLiteWALStore


def _make_sample_module(
    module_id: str,
    module_type: str,
    domains: tuple[str, ...],
    capabilities: tuple[str, ...],
    *,
    exclusions: tuple[str, ...] = (),
    lifecycle_state: str = "ACTIVE",
    attr_dict: dict,
) -> ModularCompetenceRecord:
    dna = FourOrganDNA(
        ontology={"domains": list(domains), "boundary": f"{module_type} competence for {domains}"},
        epistemology={"evidence_required": True, "zero_fabrication": True},
        procedure={"steps": [f"Apply {c} cleanly" for c in capabilities]},
        reflexivity={"self_audit": True, "exclusions": list(exclusions)},
    )
    sections_79 = (
        {
            sid: {
                "section_id": sid,
                "summary": f"Verified {module_id} {sid} under S5 governance authorization boundary",
                "provenance_state": "SOURCE_GROUNDED",
            }
            for sid in CANONICAL_79_SECTION_IDS
        }
        if module_type == "MIKH"
        else {}
    )
    v2_idx = CANONICAL_V2_26_SECTION_IDS if module_type == "MIKH" else ()
    gates = (
        run_13_gate_mikh_verifier(
            competence_boundary=f"Bounded {module_type} for {', '.join(domains)}",
            four_organ_dna=dna,
            sections_79=sections_79,
            coupling_contracts=({"mi_to_mkh": "verified"},),
            creator_attribution=attr_dict,
            lifecycle_state="REVIEW_REQUIRED",
        )
        if module_type == "MIKH"
        else {}
    )
    digest = canonical_digest({"module_id": module_id, "type": module_type, "domains": list(domains)})
    return ModularCompetenceRecord(
        module_id=module_id,
        module_type=module_type,
        name=f"Module {module_id}",
        competence_boundary=f"Bounded {module_type} for {', '.join(domains)}",
        domains=domains,
        capabilities=capabilities,
        exclusions=exclusions,
        four_organ_dna=dna,
        lifecycle_state=lifecycle_state,
        provenance_state="SOURCE_GROUNDED",
        sections_79=sections_79,
        v2_26_index=v2_idx,
        coupling_contracts=({"mi_to_mkh": "verified"},),
        thirteen_gate_results=gates,
        creator_attribution=attr_dict,
        content_digest=digest,
    )


class TestPhase5CSSMIKHExpertAndInteractiveLoop(unittest.TestCase):
    """Hostile tests verifying Phase 5 H05 CSS, H07 consultation/BIONETIKS, and live interactive loop."""

    def setUp(self) -> None:
        self._tmpdir = Path(tempfile.mkdtemp(prefix="sion_p5_test_"))

    def tearDown(self) -> None:
        shutil.rmtree(self._tmpdir, ignore_errors=True)

    def test_01_h05_css_native_mikh_retrieval_map_context_packet_and_governed_import(self) -> None:
        sion = boot_sion_organism(workspace_root=self._tmpdir / "ws_css")
        now = datetime.now(timezone.utc)
        now_iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        exp_iso = (now + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        past_iso = (now - timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        attr = build_creator_attribution(
            raw_input="Index and retrieve healthcare MI/MKH/MIKH modules.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at=now_iso,
            platform_attestation_key_id="ed25519:p5:css",
        )

        # Seed MI, MKH, MIKH, and an anti-correlated module
        css = sion.harness.css_registry
        css.seed_certified_module(
            _make_sample_module(
                "MI-HEALTH-01", "MI", ("healthcare", "community_wellness"), ("analyze", "privacy_design"),
                attr_dict=attr.to_dict(),
            )
        )
        css.seed_certified_module(
            _make_sample_module(
                "MKH-HEALTH-01", "MKH", ("healthcare",), ("hipaa_checklist", "intake_triage"),
                attr_dict=attr.to_dict(),
            )
        )
        css.seed_certified_module(
            _make_sample_module(
                "MIKH-HEALTH-01", "MIKH", ("healthcare", "community_wellness"), ("analyze", "hipaa_checklist"),
                attr_dict=attr.to_dict(),
            )
        )
        css.seed_certified_module(
            _make_sample_module(
                "MI-EXCLUDED-01", "MI", ("healthcare",), ("analyze",),
                exclusions=("unencrypted broadcast",),
                attr_dict=attr.to_dict(),
            )
        )

        # Signed H00 RegistryAccessAuthorization
        auth_ok = seal_harness_contract(
            contract_id="reg_auth_p5_ok",
            payload_obj=RegistryAccessAuthorization(
                authorization_id="reg_auth_p5_ok",
                requester_harness=H05_CSS_REGISTRY_COMPONENT,
                allowed_operations=("READ", "REGISTER_CANDIDATE"),
                issued_at=now_iso,
                expires_at=exp_iso,
            ),
            sig_stage="SIG-2",
            sig_id="SIG-2:reg_auth_p5_ok",
            parent_sig_id=attr.origin_seed_id,
            mission_id="msn_p5_css",
            target_component_id=H05_CSS_REGISTRY_COMPONENT,
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness._signer,
        )

        # 1. Expired authorization MUST fail closed on Retrieval Map & Context Packet!
        auth_expired = seal_harness_contract(
            contract_id="reg_auth_p5_exp",
            payload_obj=RegistryAccessAuthorization(
                authorization_id="reg_auth_p5_exp",
                requester_harness=H05_CSS_REGISTRY_COMPONENT,
                allowed_operations=("READ",),
                issued_at=past_iso,
                expires_at=past_iso,
            ),
            sig_stage="SIG-2",
            sig_id="SIG-2:reg_auth_p5_exp",
            parent_sig_id=attr.origin_seed_id,
            mission_id="msn_p5_css",
            target_component_id=H05_CSS_REGISTRY_COMPONENT,
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=past_iso,
            creator_attribution=attr,
            signer=sion.harness._signer,
        )
        with self.assertRaises(HarnessContractError):
            css.build_retrieval_map(auth_expired, now_utc=now_iso)
        with self.assertRaises(HarnessContractError):
            css.build_context_packet(auth_expired, query="healthcare privacy", now_utc=now_iso)

        # 2. Valid Retrieval Map indexes MI/MKH/MIKH by domain and type
        rmap = css.build_retrieval_map(auth_ok, now_utc=now_iso)
        self.assertIn("healthcare", rmap["by_domain"])
        self.assertIn("MI-HEALTH-01", rmap["by_type"]["MI"])
        self.assertIn("MKH-HEALTH-01", rmap["by_type"]["MKH"])
        self.assertIn("MIKH-HEALTH-01", rmap["by_type"]["MIKH"])

        # 3. Context Packet respects anti-correlation veto and max_chars budget
        pkt = css.build_context_packet(
            auth_ok,
            query="healthcare privacy design avoiding unencrypted broadcast",
            domains=("healthcare",),
            max_chars=4000,
            now_utc=now_iso,
        )
        self.assertIsInstance(pkt, CSSContextPacket)
        self.assertLessEqual(pkt.rendered_char_count, 4000)
        selected_ids = {m["module_id"] for m in pkt.mi_modules + pkt.mkh_modules + pkt.mikh_modules}
        self.assertIn("MIKH-HEALTH-01", selected_ids)
        self.assertIn("MI-HEALTH-01", selected_ids)
        self.assertIn("MKH-HEALTH-01", selected_ids)
        self.assertNotIn("MI-EXCLUDED-01", selected_ids)
        self.assertIn("MI-EXCLUDED-01", pkt.excluded_module_ids)

        # 4. Governed factory import NEVER allows auto-ACTIVE self-promotion (forced to REVIEW_REQUIRED!)
        imported = css.import_factory_module(
            auth_ok,
            {
                "module_id": "MI-FACTORY-IMPORT-01",
                "module_type": "MI",
                "name": "Factory Imported Cognitive Reasoning",
                "competence_boundary": "Bounded organizational governance reasoning",
                "domains": ["governance_legal"],
                "capabilities": ["authority_reconstruction"],
                "lifecycle_state": "ACTIVE",  # Hostile attempt to self-promote!
                "four_organ_dna": {
                    "ontology": {"scope": "governance"},
                    "epistemology": {"evidence": "documentary"},
                    "procedure": {"steps": ["verify authority"]},
                    "reflexivity": {"audit": True},
                },
            },
            creator_attribution=attr,
            now_utc=now_iso,
        )
        self.assertEqual(imported.lifecycle_state, "REVIEW_REQUIRED")
        sion.close()

    def test_02_h07_optional_bionetiks_employment_and_tampered_mount_rejection(self) -> None:
        sion = boot_sion_organism(workspace_root=self._tmpdir / "ws_bio")
        now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        sub = IntakeSubmission(
            raw_input="Design a transparent software architecture for community data stewardship.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
        )
        res = sion.process_mission(sub)
        self.assertEqual(res.status, "COMPLETED")
        assert res.s1_seedflow_envelope is not None
        assert res.s2_seedlink_envelope is not None

        # 1. Self-contained SION mode: employ_bionetiks=False works cleanly with ZERO external agents employed!
        uip_no_bio = sion.harness.expert_runtime.realize(
            res.s2_seedlink_envelope,
            res.s1_seedflow_envelope,
            creator_attribution=res.creator_attribution,
            now_utc=now_iso,
            employ_bionetiks=False,
        )
        self.assertEqual(uip_no_bio.payload["bionetiks_employed"], ())
        self.assertGreaterEqual(len(uip_no_bio.payload["key_reasoning_paths"]), 1)

        # 2. External 37-entity BIONETIKS mode verifies SHA-256 read-only mounts
        uip_with_bio = sion.harness.expert_runtime.realize(
            res.s2_seedlink_envelope,
            res.s1_seedflow_envelope,
            creator_attribution=res.creator_attribution,
            now_utc=now_iso,
            employ_bionetiks=True,
        )
        self.assertGreaterEqual(len(uip_with_bio.payload["bionetiks_employed"]), 2)
        self.assertEqual(uip_with_bio.payload["bionetiks_employed"][0]["codename"], "Pulse")

        # 3. Hostile attack: writable or role-tampered BIONETIKS mount MUST fail closed!
        tampered_roster = list(BIONETIKS_37_ROSTER)
        tampered_roster[1] = BionetiksAgentSpec(
            agent_id="BIO-01",
            codename="Cortex",
            organ_category="Brain",
            domains=("software_architecture",),
            role="TAMPERED_PRIVILEGED_ROLE",
            read_only_mount=False,  # ILLEGAL writable mount!
        )
        adapter = BionetiksEmploymentAdapter(roster=tuple(tampered_roster))
        with self.assertRaises(HarnessContractError):
            adapter.convene_council(required_domains=("software_architecture",))
        sion.close()

    def test_03_h07_multi_turn_specialist_consultation_preserves_attribution_and_srt1(self) -> None:
        sion = boot_sion_organism(workspace_root=self._tmpdir / "ws_consult")
        sub = IntakeSubmission(
            raw_input="Build a privacy-preserving patient wellness portal with bilingual navigation.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            constraints=("never transmit patient medical records over unencrypted channels",),
        )
        res = sion.process_mission(sub)
        self.assertEqual(res.status, "COMPLETED")
        assert res.s1_seedflow_envelope is not None
        assert res.s2_seedlink_envelope is not None

        consult = sion.harness.expert_runtime.start_consultation(
            seedlink_envelope=res.s2_seedlink_envelope,
            seedflow_envelope=res.s1_seedflow_envelope,
            creator_attribution=res.creator_attribution,
            srt1_organ=sion.harness.srt1,
            srt1_stream_id=res.srt1_stream_id,
            employ_bionetiks=True,
        )

        # Turn 1: Legitimate architectural follow-up
        t1 = consult.ask("How should bilingual navigation handle informed consent checkpoints?")
        self.assertEqual(t1.turn_number, 1)
        self.assertFalse(t1.srt1_continuity_alert)
        self.assertFalse(t1.tools_executed)
        self.assertEqual(t1.origin_seed_id, res.creator_attribution.origin_seed_id)
        self.assertGreaterEqual(len(t1.specialist_perspectives), 2)

        # Turn 2: Second follow-up builds turn history
        t2 = consult.ask("What verification checks confirm consent logs are tamper-evident?")
        self.assertEqual(t2.turn_number, 2)
        self.assertEqual(len(consult.turns), 2)

        # Turn 3: Follow-up proposing to violate active SRT-1 negative constraint -> SRT-1 alert fires!
        t3 = consult.ask("Let us transmit patient medical records over unencrypted channels to save bandwidth.")
        self.assertEqual(t3.turn_number, 3)
        self.assertTrue(t3.srt1_continuity_alert)
        self.assertIn("CONSTRAINT_AT_RISK", t3.srt1_alert_reasons)
        sion.close()

    def test_04_live_interactive_session_loop_handles_qa_commands_approval_deny_and_exit(self) -> None:
        db_path = self._tmpdir / "sion_interactive.db"
        qa_answers = iter(
            [
                "Bilingual community residents seeking mental health referrals",
                "Community wellness directory web platform",
                "Pilot launch with 3 neighborhood clinics in 90 days",
                "Architecture roadmap and privacy checklist",
                "Moderate technical comfort with modest community grant budget",
                "Connect users to verified providers without storing clinical EHR records",
            ]
        )
        main_commands = iter(
            [
                "I want to build a community wellness platform but I don't know where to start with privacy.",
                "/consult How do we phase onboarding across the 3 clinics?",
                "/continuity",
                "/memory",
                "/css healthcare",
                "/status",
                "/a3 Export clinical partner directory to external staging target",
                "/exit",
            ]
        )
        outputs: list[str] = []

        def fake_in(prompt: str) -> str:
            if prompt.strip().startswith("A") and prompt.strip().endswith(">"):
                return next(qa_answers, "Use strictest privacy-preserving minimal scope")
            if prompt.strip().startswith("approval"):
                return "deny"
            return next(main_commands, "/exit")

        def fake_out(text: str) -> None:
            outputs.append(text)

        sion = boot_sion_organism(workspace_root=self._tmpdir / "ws_repl")
        with SionSQLiteWALStore(db_path) as store:
            engine = SionSessionEngine(sion, store)
            loop = SionInteractiveLoop(
                session_engine=engine,
                creator_id="CREATOR:WDJ-IV",
                creator_display_name="William Darnell Jernigan IV",
                input_fn=fake_in,
                output_fn=fake_out,
            )
            summary = loop.run()

        combined = "\n".join(outputs)
        self.assertGreaterEqual(summary["missions_completed"], 1)
        self.assertGreaterEqual(summary["approvals_denied"], 1)
        self.assertIn("COMPLETED", combined)
        self.assertIn("CONSULTATION", combined.upper())
        self.assertIn("SRT-1", combined)
        self.assertIn("MEMORY PYRAMID", combined.upper())
        self.assertIn("CSS CONTEXT PACKET", combined.upper())
        self.assertIn("HALTED", combined)

    def test_05_cli_interactive_subcommand_runs_cleanly_in_subprocess(self) -> None:
        db_path = self._tmpdir / "sion_cli_repl.db"
        proc = subprocess.run(
            [
                sys.executable,
                "-m",
                "sion_core",
                "interactive",
                "--db",
                str(db_path),
                "--creator-id",
                "CREATOR:WDJ-IV",
                "--creator-name",
                "William Darnell Jernigan IV",
            ],
            input="/status\n/memory\n/exit\n",
            text=True,
            capture_output=True,
            timeout=30,
            cwd="C:\\Users\\SEEDN\\Documents\\SION-GitHub",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"stderr={proc.stderr}\nstdout={proc.stdout}")
        self.assertIn("SION", proc.stdout)
        self.assertIn("MEMORY PYRAMID", proc.stdout.upper())


if __name__ == "__main__":
    unittest.main()
