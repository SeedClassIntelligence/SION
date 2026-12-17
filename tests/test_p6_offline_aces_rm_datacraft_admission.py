"""Phase 6 Hostile Red-Team Test Suite — Strictly Separated Offline System B
(S9 ACES RM Master Spec v1.0 + DataCraft Governed Packaging & H05 Admission).
"""
from __future__ import annotations

import shutil
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from sion_core.compliance import boot_sion_organism
from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contracts import (
    H00_MASTER_COMPONENT,
    H05_CSS_REGISTRY_COMPONENT,
    S8_MEMORY_COMPONENT,
    HarnessContractError,
    PostRuntimeHandoff,
    RegistryAccessAuthorization,
    seal_harness_contract,
)
from sion_core.runtime.master_harness import IntakeSubmission
from sion_core.runtime.offline_metabolism import (
    ACES_DISTINCT_SYSTEMS_BOUNDARY,
    ACES_RM_12_LAWS,
    ACES_RM_16_LENSES,
    ACES_RM_6_MODES,
    ACESRMEngine,
    DataCraftPipeline,
    OfflineMetabolismCoordinator,
)


class TestPhase6OfflineACESRMAndDataCraft(unittest.TestCase):
    """Hostile tests verifying REC-04 Law of Separation, ACES RM v1.0, DataCraft, and governed admission."""

    def setUp(self) -> None:
        self._tmpdir = Path(tempfile.mkdtemp(prefix="sion_p6_test_"))

    def tearDown(self) -> None:
        shutil.rmtree(self._tmpdir, ignore_errors=True)

    def test_01_aces_rm_canonical_spec_constants_and_strict_aces_distinction(self) -> None:
        # 12 Constitutional Intellectual Laws, 16 Intellectual Lenses, 6 combinable modes
        self.assertEqual(len(ACES_RM_12_LAWS), 12)
        self.assertEqual(len(ACES_RM_16_LENSES), 16)
        self.assertEqual(len(ACES_RM_6_MODES), 6)
        self.assertIn("reflexive", ACES_RM_16_LENSES)
        self.assertIn("ontological", ACES_RM_16_LENSES)
        self.assertIn("epistemological", ACES_RM_16_LENSES)

        # ACES, ACES RN, and ACES RM remain strictly distinct (never fabricating unbundled specs!)
        self.assertEqual(set(ACES_DISTINCT_SYSTEMS_BOUNDARY.keys()), {"ACES", "ACES_RN", "ACES_RM"})
        self.assertEqual(ACES_DISTINCT_SYSTEMS_BOUNDARY["ACES_RM"]["spec_status"], "SPECIFIED_V1_0")
        self.assertEqual(ACES_DISTINCT_SYSTEMS_BOUNDARY["ACES"]["spec_status"], "UNBUNDLED_DISTINCT_SYSTEM")
        self.assertEqual(ACES_DISTINCT_SYSTEMS_BOUNDARY["ACES_RN"]["spec_status"], "UNBUNDLED_DISTINCT_SYSTEM")

    def test_02_aces_rm_preserves_original_seed_examines_multi_lens_and_qualifies_epistemics(self) -> None:
        now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        attr = build_creator_attribution(
            raw_input="OODA loop adaptive cognition under uncertainty for community crisis response.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at=now_iso,
            platform_attestation_key_id="ed25519:p6:aces",
        )
        engine = ACESRMEngine()
        orig_text = (
            "The OODA Loop (Observe, Orient, Decide, Act) governs continuous interaction between cognition, "
            "action, and environmental change under uncertainty; incorrect orientation systematically produces "
            "incorrect decisions."
        )
        exam = engine.examine_source(
            source_id="src_ooda_01",
            source_title="OODA Loop Adaptive Cognition",
            raw_content=orig_text,
            domains=("operations_execution", "general_reasoning"),
            creator_attribution=attr,
            lenses=("functional", "mechanistic", "epistemological", "systemic", "reflexive"),
            operating_mode="directed_investigation",
        )

        # Law 1 (Original Seed Preservation): verbatim original content & digest immutable!
        seed_rec = engine.original_seed_registry["src_ooda_01"]
        self.assertEqual(seed_rec.raw_content, orig_text)
        self.assertEqual(seed_rec.origin_seed_id, attr.origin_seed_id)

        # Law 3 & 4 (Intellectual Depth & Multidimensionality): multiple distinct lenses populated
        self.assertGreaterEqual(len(exam.lens_discoveries), 5)
        self.assertIn("reflexive", {d.lens for d in exam.lens_discoveries})

        # Law 7 (Intellectual Integrity): discoveries explicitly distinguish epistemic status!
        statuses = {d.epistemic_status for d in exam.lens_discoveries}
        self.assertTrue(statuses.issubset({"SOURCE_ASSERTION", "VERIFIED_KNOWLEDGE", "INFERENCE", "ABSTRACTION", "REFLEXIVE_GAP"}))
        self.assertIn("REFLEXIVE_GAP", statuses)

        # Law 2 (Intellectual Continuity): lineage graph links discoveries back to original seed
        self.assertGreaterEqual(len(engine.lineage_graph), len(exam.lens_discoveries))
        self.assertTrue(all(edge["origin_seed_id"] == attr.origin_seed_id for edge in engine.lineage_graph))

        # Open Intellectual Knowledge Base exposes discoveries independently without requiring module packaging
        open_hits = engine.query_open_knowledge_base("orientation")
        self.assertGreaterEqual(len(open_hits), 1)

    def test_03_offline_coordinator_rejects_forged_or_non_offline_handoff_fail_closed(self) -> None:
        sion = boot_sion_organism(workspace_root=self._tmpdir / "ws_forged")
        now = datetime.now(timezone.utc)
        now_iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        exp_iso = (now + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        attr = build_creator_attribution(
            raw_input="Forged handoff test.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at=now_iso,
            platform_attestation_key_id="ed25519:p6:forged",
        )

        coord = OfflineMetabolismCoordinator(organism=sion)
        auth_env = seal_harness_contract(
            contract_id="reg_auth_p6_forged",
            payload_obj=RegistryAccessAuthorization(
                authorization_id="reg_auth_p6_forged",
                requester_harness=H05_CSS_REGISTRY_COMPONENT,
                allowed_operations=("READ", "REGISTER_CANDIDATE"),
                issued_at=now_iso,
                expires_at=exp_iso,
            ),
            sig_stage="SIG-2",
            sig_id="SIG-2:reg_auth_p6_forged",
            parent_sig_id=attr.origin_seed_id,
            mission_id="msn_forged",
            target_component_id=H05_CSS_REGISTRY_COMPONENT,
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness._signer,
        )

        # Attack A: Handoff signed by H00 instead of S8_MEMORY_COMPONENT -> MUST fail closed!
        forged_issuer = seal_harness_contract(
            contract_id="prh_bad_issuer",
            payload_obj=PostRuntimeHandoff(
                handoff_id="prh_bad_issuer",
                mission_id="msn_forged",
                source_commit_id="mem_1",
                reflection_id="srt1_1",
                eligible_for_s9_regeneration=True,
                candidate_module_ids=(),
                queued_at=now_iso,
                offline_only=True,
            ),
            sig_stage="SIG-7",
            sig_id="SIG-7:OFFLINE:prh_bad_issuer",
            parent_sig_id=attr.origin_seed_id,
            mission_id="msn_forged",
            target_component_id="SION_SYSTEM_B_OFFLINE_S9_S10",
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness._signer,  # Wrong signer (H00 instead of S8)!
        )
        with self.assertRaises(HarnessContractError):
            coord.process_handoff(
                forged_issuer,
                registry_auth_envelope=auth_env,
                creator_attribution=attr,
                now_utc=now_iso,
            )

        # Attack B: Handoff claiming offline_only=False MUST fail closed at contract seal!
        with self.assertRaises(HarnessContractError):
            seal_harness_contract(
                contract_id="prh_live_leak",
                payload_obj=PostRuntimeHandoff(
                    handoff_id="prh_live_leak",
                    mission_id="msn_forged",
                    source_commit_id="mem_1",
                    reflection_id="srt1_1",
                    eligible_for_s9_regeneration=True,
                    candidate_module_ids=(),
                    queued_at=now_iso,
                    offline_only=False,  # ILLEGAL!
                ),
                sig_stage="SIG-7",
                sig_id="SIG-7:OFFLINE:prh_live_leak",
                parent_sig_id=attr.origin_seed_id,
                mission_id="msn_forged",
                target_component_id="SION_SYSTEM_B_OFFLINE_S9_S10",
                constitution_version=sion.core.doctrine.constitution_version,
                policy_digest=sion.core.doctrine.policy_digest,
                issued_at=now_iso,
                creator_attribution=attr,
                signer=sion.harness.memory._signer,
            )

        # Attack C: Validly signed S8 handoff with eligible_for_s9_regeneration=False -> rejected by System B!
        ineligible = seal_harness_contract(
            contract_id="prh_ineligible",
            payload_obj=PostRuntimeHandoff(
                handoff_id="prh_ineligible",
                mission_id="msn_forged",
                source_commit_id="mem_1",
                reflection_id="srt1_1",
                eligible_for_s9_regeneration=False,
                candidate_module_ids=(),
                queued_at=now_iso,
                offline_only=True,
            ),
            sig_stage="SIG-7",
            sig_id="SIG-7:OFFLINE:prh_ineligible",
            parent_sig_id=attr.origin_seed_id,
            mission_id="msn_forged",
            target_component_id="SION_SYSTEM_B_OFFLINE_S9_S10",
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness.memory._signer,
        )
        with self.assertRaises(HarnessContractError):
            coord.process_handoff(
                ineligible,
                registry_auth_envelope=auth_env,
                creator_attribution=attr,
                now_utc=now_iso,
            )
        sion.close()

    def test_04_end_to_end_live_mission_to_offline_s9_aces_rm_datacraft_and_review_required_admission(self) -> None:
        sion = boot_sion_organism(workspace_root=self._tmpdir / "ws_e2e")
        sub = IntakeSubmission(
            raw_input="Build a culturally grounded community wellness navigation roadmap with strict HIPAA privacy.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
        )
        res = sion.process_mission(sub)
        self.assertEqual(res.status, "COMPLETED")
        self.assertIsNotNone(res.s8_offline_handoff_envelope)

        # Live loop MUST NOT have run S9/S10 synchronously (REC-04 Law of Separation!)
        self.assertNotIn("S9", res.visited_states)
        self.assertNotIn("S10", res.visited_states)

        # Now drain offline System B asynchronously via OfflineMetabolismCoordinator
        coord = OfflineMetabolismCoordinator(organism=sion)
        batch = coord.drain_offline_queue()
        self.assertEqual(len(batch), 1)
        item = batch[0]
        self.assertEqual(item.mission_id, res.mission_id)
        self.assertEqual(item.admitted_module.lifecycle_state, "REVIEW_REQUIRED")  # NEVER auto-ACTIVE!
        self.assertEqual(item.admitted_module.module_type, "MIKH")
        self.assertEqual(len(item.admitted_module.sections_79), 79)
        self.assertEqual(len(item.admitted_module.v2_26_index), 26)
        self.assertTrue(all(item.admitted_module.thirteen_gate_results.values()))

        # DataCraft produced a verifiable, SHA-256 sealed dataset package preserving Original Seed attribution!
        self.assertTrue(item.datacraft_package.package_digest)
        self.assertEqual(item.datacraft_package.origin_seed_id, res.creator_attribution.origin_seed_id)
        self.assertGreaterEqual(len(item.datacraft_package.records), 5)

        # Verify module exists in H05 CSS Registry strictly in REVIEW_REQUIRED (not auto-ACTIVE!)
        stored = sion.harness.css_registry.get_module(item.admitted_module.module_id)
        self.assertIsNotNone(stored)
        assert stored is not None
        self.assertEqual(stored.lifecycle_state, "REVIEW_REQUIRED")
        sion.close()


if __name__ == "__main__":
    unittest.main()
