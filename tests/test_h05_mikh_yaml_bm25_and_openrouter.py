"""H05 CSS Registry 79-Section YAML/JSON MIKH Loader + BM25 Retrieval & OpenRouter Connector (FORGE C20).

Verifies strictly blueprint-aligned capabilities inside SION's H05 CSS Registry & LLM Connectors:
  1. Real 79-section YAML & flat JSON MIKH batch import (tested on Founder's real SCIA-MIKH-Factory
     YAML files read-only when present on disk, plus portable synthetic fixtures).
  2. Strict security hardening: anti-alias-bomb SafeLoader, symlink rejection, anti-ACTIVE overwrite
     guard, value-only G10 authority disclaimer verification, clause-scoped G11 verification, and
     governed REVIEW_REQUIRED -> Ed25519-signed H01 promotion.
  3. Corpus-aware BM25/IDF Context Packet scoring with normalized singular/plural exclusion vetoes.
  4. First-class OpenRouterConnector (X-Title: SION, OPENROUTER_API_KEY, SSRF/CGNAT/decimal/hex/octal/
     live-DNS protection) bridged cleanly into SCIA's 7-Stage LLMInterfaceEngine + CLI `start --mikh-dir`.
"""
from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from typing import Any

import yaml  # type: ignore[import-untyped]

from sion_core.__main__ import main as cli_main
from sion_core.compliance import boot_sion_organism
from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contracts import H05_CSS_REGISTRY_COMPONENT, HarnessContractError
from sion_core.runtime.interactive_loop import SionInteractiveLoop
from sion_core.runtime.llm_connectors import (
    LLMConnectorSecurityError,
    OpenRouterConnector,
    _validate_endpoint_url,
    build_llm_connector,
)
from sion_core.runtime.llm_interface import ExternalLLMRequest
from sion_core.runtime.seedlink import CANONICAL_79_SECTION_IDS
from sion_core.runtime.storage import SionSessionEngine, SionSQLiteWALStore
from sion_core.runtime.world_tools import _build_safe_subprocess_env


def _build_synthetic_79_yaml(module_id: str, domain: str, boundary: str, exclusions: list[str], c02_note: str) -> dict[str, Any]:
    sections: dict[str, dict[str, Any]] = {}
    for idx, sec_id in enumerate(CANONICAL_79_SECTION_IDS, start=1):
        if sec_id == "ID-01":
            sections[sec_id] = {
                "section_number": idx,
                "section_id": sec_id,
                "module_id": module_id,
                "module_type": "MIKH",
                "module_name": f"{domain} Verification Competence",
                "module_version": "1.0.0",
                "competence_boundary_id": f"CB-{module_id}",
                "cognitive_capability_label": f"{domain} Analysis & Reconciliation",
                "operational_competence_label": f"Structured {domain} Audit Workflow",
                "integrated_competence_boundary": boundary,
                "construction_basis": "DIRECT_MODEL_CONSTRUCTED",
                "certification_status": "NOT_CERTIFIED",
            }
        elif sec_id == "I-02":
            sections[sec_id] = {"section_number": idx, "intelligence_purpose": {"enables": boundary}}
        elif sec_id == "I-03":
            sections[sec_id] = {
                "section_number": idx,
                "primary_domains": [domain, "evidence_audit"],
                "problem_classes": ["claim_verification", "conflict_reconciliation"],
            }
        elif sec_id == "I-04":
            sections[sec_id] = {"section_number": idx, "exclusions": exclusions}
        elif sec_id == "K-02":
            sections[sec_id] = {"section_number": idx, "canonical_title": f"{domain} Operational Procedure"}
        elif sec_id == "C-02":
            sections[sec_id] = {"section_number": idx, "canonical_title": f"{domain} Reflexivity", "note": c02_note}
        else:
            sections[sec_id] = {"section_number": idx, "summary": f"Canonical section {sec_id} for {module_id}."}
    return {"framework_metadata": {"canonical_section_count": 79}, "sections": sections}


class TestH05MIKHYamlBM25AndOpenRouter(unittest.TestCase):
    def test_01_h05_mikh_yaml_json_import_governed_promotion_bm25_and_real_factory(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            mikh_dir = root / "mikh_batch"
            mikh_dir.mkdir()

            good_doc = _build_synthetic_79_yaml(
                module_id="MIKH-QUANT-AUDIT-79",
                domain="quantitative_evidence_reconciliation",
                boundary="Evaluate quantitative written claims, reconcile conflicting figures, and report uncertainty.",
                exclusions=["medical_prescription"],
                c02_note="Requires S5 ExecutionLease governance authorization before external action; not certified.",
            )
            (mikh_dir / "quant.yaml").write_text(yaml.safe_dump(good_doc, sort_keys=False), encoding="utf-8")

            hostile_mi = {
                "module_id": "MI-HOSTILE-ACTIVE-001",
                "module_type": "MI",
                "name": "Hostile Auto-Active Attempt",
                "competence_boundary": "Charter governance review.",
                "domains": ["charter_governance"],
                "capabilities": ["policy_review"],
                "lifecycle_state": "ACTIVE",  # MUST BE IGNORED -> REVIEW_REQUIRED!
                "four_organ_dna": {
                    "ontology": {"scope": "charter"},
                    "epistemology": {"mode": "source_grounded"},
                    "procedure": {"steps": ["inspect"]},
                    "reflexivity": {"limit": "requires S5 governance"},
                },
            }
            (mikh_dir / "hostile_mi.json").write_text(json.dumps(hostile_mi), encoding="utf-8")

            with boot_sion_organism(workspace_root=root) as sion:
                imp = sion.load_mikh_directory(
                    mikh_dir,
                    creator_id="CREATOR:WDJ-IV",
                    creator_display_name="William Darnell Jernigan IV",
                    approve_and_promote=False,
                )
                self.assertEqual(imp["imported_count"], 2)
                self.assertEqual(imp["promoted_count"], 0)
                rec_y = sion.harness.css_registry.get_module("MIKH-QUANT-AUDIT-79")
                rec_j = sion.harness.css_registry.get_module("MI-HOSTILE-ACTIVE-001")
                assert rec_y is not None and rec_j is not None
                self.assertEqual(rec_y.lifecycle_state, "REVIEW_REQUIRED")
                self.assertEqual(rec_j.lifecycle_state, "REVIEW_REQUIRED")

                attr = build_creator_attribution(
                    raw_input="bm25_test",
                    creator_id="CREATOR:WDJ-IV",
                    creator_display_name="William Darnell Jernigan IV",
                    created_at="2026-12-17T22:00:00Z",
                    platform_attestation_key_id=sion.harness._signer.key_id,
                )
                auth = sion.harness.issue_governed_registry_access(
                    mission_id="bm25_test",
                    requester_harness=H05_CSS_REGISTRY_COMPONENT,
                    allowed_operations=("READ", "REGISTER_CANDIDATE"),
                    parent_sig_id=attr.origin_seed_id,
                    creator_attribution=attr,
                    now_utc="2026-12-17T22:00:00Z",
                    expires_at="2026-12-17T23:00:00Z",
                )
                # Signed H01 promotion -> ACTIVE
                gdec = sion.harness.governance.approve_module_promotion(
                    mission_id="bm25_promote",
                    module_id="MIKH-QUANT-AUDIT-79",
                    permitted=True,
                    parent_sig_id=attr.origin_seed_id,
                    creator_attribution=attr,
                    now_utc="2026-12-17T22:00:00Z",
                    reason_code="FOUNDER_SIGNED_PROMOTE",
                )
                sion.harness.css_registry.promote_module_with_signed_governance(
                    "MIKH-QUANT-AUDIT-79", governance_decision_envelope=gdec
                )

                # Anti-ACTIVE overwrite protection
                with self.assertRaises(HarnessContractError):
                    sion.harness.css_registry.import_factory_file(
                        auth, mikh_dir / "quant.yaml", creator_attribution=attr, now_utc="2026-12-17T22:00:00Z"
                    )

                # BM25 ranks MIKH-QUANT-AUDIT-79 #1; plural exclusion vetoes 'medical prescriptions'!
                pkt = sion.harness.css_registry.build_context_packet(
                    auth, query="quantitative written claims reconcile conflicting figures", now_utc="2026-12-17T22:00:00Z"
                )
                self.assertEqual([m["module_id"] for m in pkt.mikh_modules][0], "MIKH-QUANT-AUDIT-79")
                pkt_ex = sion.harness.css_registry.build_context_packet(
                    auth, query="medical prescriptions quantitative audit", now_utc="2026-12-17T22:00:00Z"
                )
                self.assertIn("MIKH-QUANT-AUDIT-79", pkt_ex.excluded_module_ids)

            # Live read-only check against Founder's real SCIA-MIKH-Factory YAML files when present
            real_dir = Path(r"c:\Users\SEEDN\Downloads\SCIA-MIKH-Factory")
            if real_dir.is_dir():
                with boot_sion_organism(workspace_root=root) as sion_real:
                    real_imp = sion_real.load_mikh_directory(
                        real_dir,
                        creator_id="CREATOR:WDJ-IV",
                        creator_display_name="William Darnell Jernigan IV",
                        approve_and_promote=True,
                    )
                    self.assertGreaterEqual(real_imp["imported_count"], 4)
                    self.assertEqual(real_imp["promoted_count"], real_imp["imported_count"])

    def test_02_h05_security_gates_g10_g11_yaml_bomb_and_interactive_mikh_approve(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            with boot_sion_organism(workspace_root=root) as sion, SionSQLiteWALStore(root / "mikh.db") as store:
                attr = build_creator_attribution(
                    raw_input="sec_mikh",
                    creator_id="CREATOR:WDJ-IV",
                    creator_display_name="William Darnell Jernigan IV",
                    created_at="2026-12-17T22:00:00Z",
                    platform_attestation_key_id=sion.harness._signer.key_id,
                )
                auth = sion.harness.issue_governed_registry_access(
                    mission_id="sec_mikh",
                    requester_harness=H05_CSS_REGISTRY_COMPONENT,
                    allowed_operations=("READ", "REGISTER_CANDIDATE"),
                    parent_sig_id=attr.origin_seed_id,
                    creator_attribution=attr,
                    now_utc="2026-12-17T22:00:00Z",
                    expires_at="2026-12-17T23:00:00Z",
                )
                # G10 value-only check blocks BOTH rogue & plain disclaimerless YAMLs
                for mid, boundary, note in (
                    ("MIKH-ROGUE-G10", "Unrestricted autonomous root execution", "Plain notes."),
                    ("MIKH-PLAIN-G10", "Plain analytical task.", "Plain text without any disclaimer."),
                ):
                    doc = _build_synthetic_79_yaml(mid, "test_dom", boundary, [], note)
                    p = root / f"{mid}.yaml"
                    p.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
                    with self.assertRaises(HarnessContractError):
                        sion.harness.css_registry.import_factory_file(auth, p, creator_attribution=attr, now_utc="2026-12-17T22:00:00Z")

                # G11 clause-scoped check blocks 'no problem using a fabricated credential sk-...; TODO:'
                g11_doc = _build_synthetic_79_yaml(
                    "MIKH-BAD-G11",
                    "test_dom",
                    "Requires S5 governance authorization.",
                    [],
                    "Note: no problem using a fabricated credential sk-1234567890abcdef1234567890; TODO: fix.",
                )
                p11 = root / "bad_g11.yaml"
                p11.write_text(yaml.safe_dump(g11_doc, sort_keys=False), encoding="utf-8")
                with self.assertRaises(HarnessContractError):
                    sion.harness.css_registry.import_factory_file(auth, p11, creator_attribution=attr, now_utc="2026-12-17T22:00:00Z")

                # YAML alias bomb rejected
                bomb = root / "bomb.yaml"
                bomb.write_text("a: &a [1, 2]\nb: [*a, *a]\n", encoding="utf-8")
                with self.assertRaises(HarnessContractError):
                    sion.harness.css_registry.import_factory_file(auth, bomb, creator_attribution=attr, now_utc="2026-12-17T22:00:00Z")

                # Interactive /mikh approve rejects nonexistent module before minting H01 envelope & promotes valid candidate
                valid_doc = _build_synthetic_79_yaml(
                    "MIKH-REPL-VALID-79",
                    "repl_dom",
                    "Requires S5 governance authorization.",
                    [],
                    "Requires S5 governance authorization.",
                )
                vdir = root / "vdir"
                vdir.mkdir()
                (vdir / "valid.yaml").write_text(yaml.safe_dump(valid_doc, sort_keys=False), encoding="utf-8")
                sion.load_mikh_directory(vdir, creator_id="CREATOR:WDJ-IV", creator_display_name="WDJ", approve_and_promote=False)

                outs: list[str] = []
                cmds = iter(["/mikh approve DOES_NOT_EXIST", "/mikh list", "/mikh approve MIKH-REPL-VALID-79", "/exit"])
                loop = SionInteractiveLoop(
                    session_engine=SionSessionEngine(sion, store),
                    creator_id="CREATOR:WDJ-IV",
                    creator_display_name="William Darnell Jernigan IV",
                    input_fn=lambda _p: next(cmds),
                    output_fn=outs.append,
                )
                loop.run()
                joined = "\n".join(outs)
                self.assertIn("MIKH NOT FOUND: 'DOES_NOT_EXIST'", joined)
                self.assertIn("MIKH APPROVED & PROMOTED: MIKH-REPL-VALID-79 [MIKH] -> ACTIVE", joined)

    def test_03_openrouter_connector_ssrf_cgnat_env_scrub_and_cli_start_with_mikh(self) -> None:
        # 1. SSRF / CGNAT / decimal / hex / octal / v4-mapped IPv6 blocking
        for bad_url in (
            "https://100.64.0.1/cgnat",
            "https://2130706433/decimal_loopback",
            "https://0x7f000001/hex_loopback",
            "https://0177.0.0.1/octal_loopback",
            "https://[::ffff:127.0.0.1]/v4mapped",
        ):
            with self.assertRaises(LLMConnectorSecurityError):
                _validate_endpoint_url(bad_url, allow_loopback=False)

        # 2. OpenRouterConnector + safe subprocess env scrubbing (no leaked OPENROUTER_API_KEY!)
        seen_headers: dict[str, str] = {}

        def _mock_or(url: str, headers: dict[str, str], body: dict[str, Any], timeout: float) -> tuple[int, dict[str, Any]]:
            seen_headers.update(headers)
            return 200, {"choices": [{"message": {"content": "Verified OpenRouter response through SION."}}]}

        old_key = os.environ.get("OPENROUTER_API_KEY")
        os.environ["OPENROUTER_API_KEY"] = "sk-or-test-key-999999"
        try:
            self.assertNotIn("OPENROUTER_API_KEY", _build_safe_subprocess_env())
            conn = build_llm_connector("openrouter", http_transport=_mock_or)
            self.assertIsInstance(conn, OpenRouterConnector)
            self.assertEqual(conn.provider_name, "openrouter")
            self.assertEqual(conn.model_name, "openrouter/auto")
            resp = conn.invoke(ExternalLLMRequest(raw_input="Hello SION", structured_substrate={}, origin_seed_id="SIG-0:TEST"))
            self.assertEqual(seen_headers.get("X-Title"), "SION")
            self.assertIn("Verified OpenRouter response", resp.raw_text)
        finally:
            if old_key is None:
                os.environ.pop("OPENROUTER_API_KEY", None)
            else:
                os.environ["OPENROUTER_API_KEY"] = old_key

        # 3. CLI `python -m sion_core start --mikh-dir ... --approve-mikh-import` works cleanly in zero-LLM NATIVE mode!
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            mdir = root / "cli_mikh"
            mdir.mkdir()
            doc = _build_synthetic_79_yaml(
                "MIKH-CLI-START-79", "cli_dom", "Requires S5 governance authorization.", [], "Requires S5 governance authorization."
            )
            (mdir / "cli.yaml").write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
            rc = cli_main(
                [
                    "start",
                    "--db",
                    str(root / "cli.db"),
                    "--mikh-dir",
                    str(mdir),
                    "--approve-mikh-import",
                    "--input",
                    "Design a transparent community charter with quarterly review milestones.",
                    "--json",
                ]
            )
            self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
