"""Phase 2 Hostile Red-Team Test Suite — 9-Harness Separation, C01-C33 Contracts,
SeamValidator, Pluggable H03 SeedFlow Socket, 7-Step ExecutionGraph (C15),
Exact-Version C14 Approval Binding, C16 Tool Eligibility, and Append-Only Trace.
"""
from __future__ import annotations

import copy
import unittest
from datetime import datetime, timedelta, timezone

from sion_core.compliance import boot_sion_organism
from sion_core.crypto import canonical_digest
from sion_core.governance import OperationIntent, RuntimeSecurityState
from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contract_registry import (
    C01_TO_C33_REGISTRY,
    CANONICAL_LIVE_CONTRACT_SEQUENCE,
    SeamValidator,
    SeedFlowSocket,
    evaluate_tool_eligibility,
    validate_contract_sequence,
)
from sion_core.runtime.contracts import (
    H03_SEEDFLOW_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    H08_EXECUTION_COMPONENT,
    EpistemologicalPackage,
    ExecutionPlanPackage,
    HarnessContractError,
    UnifiedIntelligencePackage,
    seal_harness_contract,
)
from sion_core.runtime.execution_continuity import RegisteredTool
from sion_core.runtime.master_harness import IntakeSubmission, SionOrganism


class TestPhase2HarnessesContractsAndExecutionGraph(unittest.TestCase):
    """Hostile tests verifying Phase 2 architecture, separation, and C15->C14->C16->C17 enforcement."""

    def test_01_c01_to_c33_registry_complete_and_enforces_c15_before_c14(self) -> None:
        # All 33 contracts C01..C33 present
        expected_ids = {f"C{i:02d}" for i in range(1, 34)}
        self.assertEqual(set(C01_TO_C33_REGISTRY.keys()), expected_ids)

        # Fresh acceptance counts match 00_FRESH_ACCEPTANCE_REPORT.md: 20 ACCEPT_FULL, 12 ACCEPT_CLARIFY, 1 HOLD_LITERAL_SEQUENCE (C15)
        verdicts = [spec.acceptance_verdict for spec in C01_TO_C33_REGISTRY.values()]
        self.assertEqual(verdicts.count("ACCEPT_FULL"), 20)
        self.assertEqual(verdicts.count("ACCEPT_CLARIFY"), 12)
        self.assertEqual(verdicts.count("HOLD_LITERAL_SEQUENCE"), 1)
        self.assertEqual(C01_TO_C33_REGISTRY["C15"].acceptance_verdict, "HOLD_LITERAL_SEQUENCE")

        # Normative sequence MUST put C15 strictly BEFORE C14, then C16, then C17
        idx_c13 = CANONICAL_LIVE_CONTRACT_SEQUENCE.index("C13")
        idx_c15 = CANONICAL_LIVE_CONTRACT_SEQUENCE.index("C15")
        idx_c14 = CANONICAL_LIVE_CONTRACT_SEQUENCE.index("C14")
        idx_c16 = CANONICAL_LIVE_CONTRACT_SEQUENCE.index("C16")
        idx_c17 = CANONICAL_LIVE_CONTRACT_SEQUENCE.index("C17")
        self.assertTrue(idx_c13 < idx_c15 < idx_c14 < idx_c16 < idx_c17)

        # Valid sequence passes
        validate_contract_sequence(("C01", "C02", "C03", "C05", "C06", "C13", "C15", "C14", "C16", "C17"))

        # Legacy invalid sequence (C14 approval BEFORE C15 plan) MUST fail closed!
        with self.assertRaises(HarnessContractError):
            validate_contract_sequence(("C01", "C02", "C05", "C06", "C13", "C14", "C15", "C16", "C17"))

        # Skipping C16 per-action eligibility before C17 dispatch MUST fail closed!
        with self.assertRaises(HarnessContractError):
            validate_contract_sequence(("C13", "C15", "C14", "C17"))

    def test_02_seam_validator_rejects_duplicate_receipts_empty_reasoning_and_tampered_plan(self) -> None:
        sion = boot_sion_organism()
        now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        attr = build_creator_attribution(
            raw_input="Build a culturally relevant mental health directory with privacy.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at=now_iso,
            platform_attestation_key_id="ed25519:p2:seam",
        )

        # Attack A: Validly signed EpistemologicalPackage with 43 DUPLICATE SF-01 receipts (fake count!)
        dup_receipts = tuple(
            {"processor_id": "SF-01", "phase": "P1", "receipt_digest": f"d{i}"} for i in range(43)
        )
        fake_epi = EpistemologicalPackage(
            package_id="epi_dup_1",
            mission_id="msn_seam_1",
            llm_invoked=False,
            processor_count=43,
            phase1_count=13,
            phase2_count=17,
            phase3_count=13,
            ucs={"detected_domains": ["healthcare"]},
            vrm={"recommended_option": "opt1"},
            eri={"feasibility_status": "FEASIBLE"},
            mission_intelligence_profile={"required_domains": ["healthcare"]},
            processor_receipts=dup_receipts,
            receipt_chain_head="a" * 64,
            readiness_score=0.85,
            truth_coherence_score=0.90,
            ambiguity_score=0.10,
            risk_score=0.20,
        )
        epi_env = seal_harness_contract(
            contract_id="epi_dup_1",
            payload_obj=fake_epi,
            sig_stage="SIG-2",
            sig_id="SIG-2:epi_dup_1",
            parent_sig_id="SIG-1:chp_1",
            mission_id="msn_seam_1",
            target_component_id="SION_H06_SEEDLINK",
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness.seedflow._signer,
        )
        with self.assertRaises(HarnessContractError):
            sion.harness.handoff.freeze_seam(
                epi_env,
                from_state="S1",
                to_state="S2",
                expected_issuer=H03_SEEDFLOW_COMPONENT,
                expected_parent_sig_id="SIG-1:chp_1",
                creator_attribution=attr,
                now_utc=now_iso,
            )

        # Attack B: Validly signed UnifiedIntelligencePackage with EMPTY key_reasoning_paths (placeholder shell!)
        empty_uip = UnifiedIntelligencePackage(
            uip_id="uip_empty_1",
            mission_id="msn_seam_1",
            integrated_solution="Placeholder summary only",
            key_reasoning_paths=(),
            evidence_and_sources=(),
            confidence_basis="LOW",
            identified_risks=(),
            recommended_steps=({"description": "Run report", "tool_name": "cognitive_report_emit"},),
            open_questions=(),
            bionetiks_employed=(),
            mikh_module_ids=(),
            conflicts_surfaced=(),
        )
        uip_env = seal_harness_contract(
            contract_id="uip_empty_1",
            payload_obj=empty_uip,
            sig_stage="SIG-4",
            sig_id="SIG-4:uip_empty_1",
            parent_sig_id="SIG-3:stk_1",
            mission_id="msn_seam_1",
            target_component_id=H08_EXECUTION_COMPONENT,
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness.expert_runtime._signer,
        )
        with self.assertRaises(HarnessContractError):
            sion.harness.handoff.freeze_seam(
                uip_env,
                from_state="S3",
                to_state="S4",
                expected_issuer=H07_EXPERT_RUNTIME_COMPONENT,
                expected_parent_sig_id="SIG-3:stk_1",
                creator_attribution=attr,
                now_utc=now_iso,
            )

        # Attack C: SeamValidator catches tampered plan_digest on C15 ExecutionPlanPackage
        bad_plan = ExecutionPlanPackage(
            plan_id="plan_bad_dig",
            mission_id="msn_seam_1",
            nodes=(
                {"node_id": "START", "node_type": "START", "risk_tier": "Low", "authority_class": "A0"},
                {"node_id": "A1", "node_type": "ACTION", "tool_name": "cognitive_report_emit", "risk_tier": "Low", "authority_class": "A0"},
                {"node_id": "V1", "node_type": "VERIFICATION", "risk_tier": "Low", "authority_class": "A0"},
                {"node_id": "END", "node_type": "END", "risk_tier": "Low", "authority_class": "A0"},
            ),
            edges=(
                {"from": "START", "to": "A1", "edge_type": "CRITICAL_PATH"},
                {"from": "A1", "to": "V1", "edge_type": "CRITICAL_PATH"},
                {"from": "V1", "to": "END", "edge_type": "CRITICAL_PATH"},
            ),
            topological_order=("START", "A1", "V1", "END"),
            critical_path=("START", "A1", "V1", "END"),
            rollback_map={},
            highest_authority_class="A0",
            highest_risk_tier="Low",
            primary_tool_name="cognitive_report_emit",
            primary_arguments={},
            plan_digest="f" * 64,  # Wrong digest!
        )
        plan_env = seal_harness_contract(
            contract_id="plan_bad_dig",
            payload_obj=bad_plan,
            sig_stage="SIG-5",
            sig_id="SIG-5:plan_bad_dig",
            parent_sig_id="SIG-4:uip_1",
            mission_id="msn_seam_1",
            target_component_id=H08_EXECUTION_COMPONENT,
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness.execution_graph._signer,
        )
        with self.assertRaises(HarnessContractError):
            SeamValidator.validate_seam("S4", "S5", plan_env)

    def test_03_h03_seedflow_pluggable_socket_accepts_conforming_plugin_and_blocks_rogue_plugin(self) -> None:
        # 1. Conforming custom SeedFlow plugin plugs cleanly into H03 socket without touching SION internals!
        calls: list[str] = []

        def custom_seedflow_fn(s0_envelope, *, creator_attribution, now_utc):
            calls.append(s0_envelope.payload["locked_intent"])
            receipts = tuple(
                {
                    "processor_id": f"SF-{i:02d}",
                    "phase": "P1" if i <= 13 else ("P2" if i <= 30 else "P3"),
                    "receipt_digest": canonical_digest({"sf": i, "intent": s0_envelope.payload["locked_intent"]}),
                }
                for i in range(1, 44)
            )
            return EpistemologicalPackage(
                package_id="epi_custom_sf_vnext",
                mission_id=s0_envelope.mission_id,
                llm_invoked=False,
                processor_count=43,
                phase1_count=13,
                phase2_count=17,
                phase3_count=13,
                ucs={
                    "primary_intent": s0_envelope.payload["locked_intent"],
                    "detected_domains": ["healthcare", "community_wellness"],
                    "custom_engine": "vNext",
                },
                vrm={"recommended_option": "cultural_first_pilot", "causal_drivers": ["stigma", "language"]},
                eri={"feasibility_status": "FEASIBLE", "deep_engines": {"P3-E2": {"feasibility_status": "FEASIBLE"}}},
                mission_intelligence_profile={"required_domains": ["healthcare", "community_wellness"]},
                processor_receipts=receipts,
                receipt_chain_head=canonical_digest({"head": receipts[-1]["receipt_digest"]}),
                readiness_score=0.92,
                truth_coherence_score=0.94,
                ambiguity_score=0.08,
                risk_score=0.18,
            )

        sion_custom = boot_sion_organism()
        sion_custom.plug_seedflow_processor(custom_seedflow_fn)
        self.assertIsInstance(sion_custom.harness.seedflow, SeedFlowSocket)

        sub = IntakeSubmission(
            raw_input="Design a bilingual Latino community wellness program with cultural trust and HIPAA compliance.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
        )
        res = sion_custom.process_mission(sub)
        self.assertEqual(res.status, "COMPLETED")
        self.assertEqual(len(calls), 1)
        assert res.s1_seedflow_envelope is not None
        self.assertEqual(res.s1_seedflow_envelope.payload["ucs"]["custom_engine"], "vNext")

        # 2. Rogue plugin attempting to smuggle llm_invoked=True or <43 processors MUST fail closed!
        def rogue_llm_plugin(s0_envelope, *, creator_attribution, now_utc):
            return EpistemologicalPackage(
                package_id="epi_rogue",
                mission_id=s0_envelope.mission_id,
                llm_invoked=True,  # ILLEGAL!
                processor_count=43,
                phase1_count=13,
                phase2_count=17,
                phase3_count=13,
                ucs={"x": 1},
                vrm={"y": 2},
                eri={"z": 3},
                mission_intelligence_profile={"required_domains": ["healthcare"]},
                processor_receipts=tuple({"processor_id": f"SF-{i:02d}"} for i in range(1, 44)),
                receipt_chain_head="b" * 64,
                readiness_score=0.9,
                truth_coherence_score=0.9,
                ambiguity_score=0.1,
                risk_score=0.1,
            )

        sion_rogue = boot_sion_organism()
        sion_rogue.plug_seedflow_processor(rogue_llm_plugin)
        with self.assertRaises(HarnessContractError):
            sion_rogue.process_mission(sub)

    def test_04_execution_graph_7_step_dag_kahn_sort_cycle_detection_critical_path_and_rollback(self) -> None:
        sion = boot_sion_organism()
        now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        attr = build_creator_attribution(
            raw_input="Execute multi-branch deployment plan with verification and rollback.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at=now_iso,
            platform_attestation_key_id="ed25519:p2:dag",
        )

        # 1. Valid branching DAG with explicit depends_on and a High-risk step
        dag_uip = UnifiedIntelligencePackage(
            uip_id="uip_dag_1",
            mission_id="msn_dag_1",
            integrated_solution="Deploy verified configuration after parallel audits.",
            key_reasoning_paths=("Audit schema and security in parallel before applying high-risk config.",),
            evidence_and_sources=("architecture_spec",),
            confidence_basis="HIGH",
            identified_risks=("High-risk production config change requires rollback.",),
            recommended_steps=(
                {
                    "step_id": "audit_schema",
                    "description": "Audit schema compliance",
                    "tool_name": "cognitive_report_emit",
                    "authority_class": "A0",
                    "risk_tier": "Low",
                    "depends_on": [],
                },
                {
                    "step_id": "audit_security",
                    "description": "Audit security posture",
                    "tool_name": "cognitive_report_emit",
                    "authority_class": "A0",
                    "risk_tier": "Low",
                    "depends_on": [],
                },
                {
                    "step_id": "apply_release",
                    "description": "Apply verified release configuration",
                    "tool_name": "cognitive_report_emit",
                    "authority_class": "A2",
                    "risk_tier": "High",
                    "depends_on": ["audit_schema", "audit_security"],
                },
            ),
            open_questions=(),
            bionetiks_employed=(),
            mikh_module_ids=(),
            conflicts_surfaced=(),
        )
        uip_env = seal_harness_contract(
            contract_id="uip_dag_1",
            payload_obj=dag_uip,
            sig_stage="SIG-4",
            sig_id="SIG-4:uip_dag_1",
            parent_sig_id="SIG-3:stk_dag",
            mission_id="msn_dag_1",
            target_component_id=H08_EXECUTION_COMPONENT,
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness.expert_runtime._signer,
        )
        plan_env = sion.harness.execution_graph.build_plan(
            uip_env,
            requested_arguments={"env": "staging"},
            creator_attribution=attr,
            now_utc=now_iso,
        )
        p = plan_env.payload
        self.assertEqual(p["plan_version"], "1.0.0")
        node_types = {n["node_type"] for n in p["nodes"]}
        self.assertIn("DATA", node_types)
        self.assertIn("ROLLBACK", node_types)
        self.assertIn("VERIFICATION", node_types)
        # Apply step must appear AFTER both parallel audit steps in topological_order
        topo = list(p["topological_order"])
        self.assertLess(topo.index("A1"), topo.index("A3"))
        self.assertLess(topo.index("A2"), topo.index("A3"))
        self.assertIn("A3", p["rollback_map"])
        self.assertGreater(len(p["verification_checkpoints"]), 0)
        self.assertGreater(len(p["srt1_checkpoints"]), 0)

        # 2. Cyclic depends_on (s1 -> s2 -> s1) MUST raise HarnessContractError!
        cyclic_uip = UnifiedIntelligencePackage(
            uip_id="uip_cycle_1",
            mission_id="msn_cycle_1",
            integrated_solution="Cyclic invalid plan.",
            key_reasoning_paths=("Cycle test",),
            evidence_and_sources=("test",),
            confidence_basis="LOW",
            identified_risks=(),
            recommended_steps=(
                {"step_id": "s1", "description": "Step 1", "tool_name": "cognitive_report_emit", "depends_on": ["s2"]},
                {"step_id": "s2", "description": "Step 2", "tool_name": "cognitive_report_emit", "depends_on": ["s1"]},
            ),
            open_questions=(),
            bionetiks_employed=(),
            mikh_module_ids=(),
            conflicts_surfaced=(),
        )
        cyc_env = seal_harness_contract(
            contract_id="uip_cycle_1",
            payload_obj=cyclic_uip,
            sig_stage="SIG-4",
            sig_id="SIG-4:uip_cycle_1",
            parent_sig_id="SIG-3:stk_cyc",
            mission_id="msn_cycle_1",
            target_component_id=H08_EXECUTION_COMPONENT,
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness.expert_runtime._signer,
        )
        with self.assertRaises(HarnessContractError):
            sion.harness.execution_graph.build_plan(
                cyc_env,
                requested_arguments={},
                creator_attribution=attr,
                now_utc=now_iso,
            )

    def test_05_post_approval_plan_tampering_and_replan_version_invalidate_c14_lease(self) -> None:
        sion = boot_sion_organism()
        now = datetime.now(timezone.utc)
        now_iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        exp_iso = (now + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        attr = build_creator_attribution(
            raw_input="Generate bounded architecture summary report.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at=now_iso,
            platform_attestation_key_id="ed25519:p2:replan",
        )
        uip = UnifiedIntelligencePackage(
            uip_id="uip_v1",
            mission_id="msn_replan",
            integrated_solution="Emit verified report.",
            key_reasoning_paths=("Verified single-step report.",),
            evidence_and_sources=("doc",),
            confidence_basis="HIGH",
            identified_risks=(),
            recommended_steps=(
                {
                    "step_id": "emit_v1",
                    "description": "Emit v1 report",
                    "tool_name": "cognitive_report_emit",
                    "authority_class": "A0",
                    "risk_tier": "Low",
                },
            ),
            open_questions=(),
            bionetiks_employed=(),
            mikh_module_ids=(),
            conflicts_surfaced=(),
        )
        uip_env = seal_harness_contract(
            contract_id="uip_v1",
            payload_obj=uip,
            sig_stage="SIG-4",
            sig_id="SIG-4:uip_v1",
            parent_sig_id="SIG-3:stk_v1",
            mission_id="msn_replan",
            target_component_id=H08_EXECUTION_COMPONENT,
            constitution_version=sion.core.doctrine.constitution_version,
            policy_digest=sion.core.doctrine.policy_digest,
            issued_at=now_iso,
            creator_attribution=attr,
            signer=sion.harness.expert_runtime._signer,
        )
        plan_v1_env = sion.harness.execution_graph.build_plan(
            uip_env,
            requested_arguments={"summary": "v1"},
            creator_attribution=attr,
            now_utc=now_iso,
        )
        plan_v1_snapshot = copy.deepcopy(plan_v1_env.payload)

        # Mint C14 ExecutionLease bound strictly to plan_v1's plan_digest!
        op_v1 = OperationIntent(
            operation_id=plan_v1_env.payload["plan_id"],
            tool_name="cognitive_report_emit",
            authority_class="A0",
            risk_tier="Low",
            caller_component_id=H08_EXECUTION_COMPONENT,
            origin_seed_id=attr.origin_seed_id,
            origin_digest=attr.origin_digest,
            stated_intent="Generate bounded architecture summary report.",
            origin_text="Generate bounded architecture summary report.",
            arguments={"summary": "v1", "__plan_digest__": plan_v1_env.payload["plan_digest"]},
            proposed_plan=(f"plan_digest:{plan_v1_env.payload['plan_digest']}", "Emit v1 report"),
        )
        sec_state = RuntimeSecurityState(
            constitution_verified=True,
            constitution_version=sion.core.doctrine.constitution_version,
            firmware_verified=True,
            security_subsystem_healthy=True,
            now_utc=now_iso,
        )
        _, lease_v1 = sion.core.authorize_s5_execution_lease(
            op=op_v1,
            state=sec_state,
            issued_at=now_iso,
            expires_at=exp_iso,
            permitted_tools=("cognitive_report_emit",),
        )
        assert lease_v1 is not None

        # Replan -> produces NEW immutable plan_v1.1.0 with NEW plan_digest!
        plan_v2_env = sion.harness.execution_graph.replan_subgraph(
            plan_v1_env,
            updated_steps=(
                {
                    "step_id": "emit_v2",
                    "description": "Emit MODIFIED v2 report with extra step",
                    "tool_name": "cognitive_report_emit",
                    "authority_class": "A0",
                    "risk_tier": "Low",
                },
            ),
            requested_arguments={"summary": "v1"},
            creator_attribution=attr,
            now_utc=now_iso,
            reason="Post-approval scope modification",
        )
        self.assertEqual(plan_v2_env.payload["plan_version"], "1.1.0")
        self.assertNotEqual(plan_v2_env.payload["plan_digest"], plan_v1_env.payload["plan_digest"])

        # Attack: Attempting to execute plan_v2 using lease_v1 (approved for v1.0.0) MUST FAIL CLOSED!
        with self.assertRaises(HarnessContractError):
            sion.harness.executor.execute(
                plan_v2_env,
                operation_intent=op_v1,
                lease_envelope=lease_v1,
                security_state=sec_state,
                creator_attribution=attr,
                now_utc=now_iso,
            )

        # Control: Original unaltered v1.0.0 plan executes cleanly AND leaves plan_v1 byte-identical!
        out_env, receipts = sion.harness.executor.execute(
            plan_v1_env,
            operation_intent=op_v1,
            lease_envelope=lease_v1,
            security_state=sec_state,
            creator_attribution=attr,
            now_utc=now_iso,
        )
        self.assertEqual(out_env.payload["status"], "SUCCESS")
        self.assertGreaterEqual(len(receipts), 1)
        self.assertEqual(plan_v1_env.payload, plan_v1_snapshot, "Immutable C15 plan was mutated during execution!")

    def test_06_c16_tool_eligibility_enforces_availability_is_not_permission(self) -> None:
        sion = boot_sion_organism()
        sion.register_tool(
            RegisteredTool(
                tool_name="send_partner_email",
                description="Send outreach email (A2)",
                authority_class="A2",
                handler=lambda args: {"sent": True},
            )
        )
        now = datetime.now(timezone.utc)
        now_iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        exp_iso = (now + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        attr = build_creator_attribution(
            raw_input="Check C16 eligibility.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at=now_iso,
            platform_attestation_key_id="ed25519:p2:c16",
        )

        # 1. Registered healthy tool with NO lease -> availability != permission -> DENIED!
        rec_no_lease = evaluate_tool_eligibility(
            tool_name="send_partner_email",
            plan_id="plan_c16",
            plan_version="1.0.0",
            plan_digest="a" * 64,
            node_id="A1",
            node_authority_class="A2",
            tool_registry=sion.harness.tool_registry,
            lease_envelope=None,
            revoked_leases=sion.core.revoked_leases,
            now_utc=now_iso,
        )
        self.assertTrue(rec_no_lease.tool_available)
        self.assertFalse(rec_no_lease.eligible_to_execute)
        self.assertEqual(rec_no_lease.reason_code, "AVAILABILITY_IS_NOT_PERMISSION")

        # 2. Valid lease scoped to a DIFFERENT tool -> DENIED!
        op_other = OperationIntent(
            operation_id="plan_c16",
            tool_name="cognitive_report_emit",
            authority_class="A2",
            risk_tier="Low",
            caller_component_id=H08_EXECUTION_COMPONENT,
            origin_seed_id=attr.origin_seed_id,
            origin_digest=attr.origin_digest,
            stated_intent="Check C16",
            origin_text="Check C16",
            arguments={},
        )
        lease_other = sion.core.issue_execution_lease(
            op=op_other,
            issued_at=now_iso,
            expires_at=exp_iso,
            permitted_tools=("cognitive_report_emit",),
        )
        rec_wrong_tool = evaluate_tool_eligibility(
            tool_name="send_partner_email",
            plan_id="plan_c16",
            plan_version="1.0.0",
            plan_digest="a" * 64,
            node_id="A1",
            node_authority_class="A2",
            tool_registry=sion.harness.tool_registry,
            lease_envelope=lease_other,
            revoked_leases=sion.core.revoked_leases,
            now_utc=now_iso,
        )
        self.assertFalse(rec_wrong_tool.eligible_to_execute)
        self.assertEqual(rec_wrong_tool.reason_code, "TOOL_NOT_IN_APPROVED_LEASE")

        # 3. Valid lease permitting send_partner_email at A2 -> ELIGIBLE_AND_AUTHORIZED!
        lease_ok = sion.core.issue_execution_lease(
            op=op_other,
            issued_at=now_iso,
            expires_at=exp_iso,
            permitted_tools=("send_partner_email",),
        )
        rec_ok = evaluate_tool_eligibility(
            tool_name="send_partner_email",
            plan_id="plan_c16",
            plan_version="1.0.0",
            plan_digest="a" * 64,
            node_id="A1",
            node_authority_class="A2",
            tool_registry=sion.harness.tool_registry,
            lease_envelope=lease_ok,
            revoked_leases=sion.core.revoked_leases,
            now_utc=now_iso,
        )
        self.assertTrue(rec_ok.eligible_to_execute)
        self.assertEqual(rec_ok.reason_code, "ELIGIBLE_AND_AUTHORIZED")

    def test_07_nine_harness_topology_and_end_to_end_c15_c14_c16_trace_separation(self) -> None:
        sion = boot_sion_organism()
        topo_report = sion.harness.verify_nine_harness_topology()
        self.assertTrue(topo_report["topology_valid"])
        self.assertEqual(topo_report["harness_count"], 9)  # 1 Master (H00) + 8 Subordinates (H01..H08)
        self.assertEqual(len(set(topo_report["key_ids"].values())), 9)

        sub = IntakeSubmission(
            raw_input="Build a verified community wellness outreach roadmap with transparent privacy.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
        )
        res = sion.process_mission(sub)
        self.assertEqual(res.status, "COMPLETED")

        # S4 (C15) strictly precedes S5 (C14) which strictly precedes S6 (C16/C17)
        states = list(res.visited_states)
        self.assertLess(states.index("S4"), states.index("S5"))
        self.assertLess(states.index("S5"), states.index("S6"))

        # C16 eligibility records and separate append-only execution_trace emitted!
        self.assertGreaterEqual(len(res.c16_eligibility_records), 1)
        self.assertTrue(all(r["eligible_to_execute"] for r in res.c16_eligibility_records))
        self.assertIsNotNone(res.execution_trace)
        assert res.execution_trace is not None
        assert res.s4_plan_envelope is not None
        self.assertEqual(res.execution_trace["plan_id"], res.s4_plan_envelope.payload["plan_id"])
        self.assertEqual(res.execution_trace["plan_digest"], res.s4_plan_envelope.payload["plan_digest"])
        self.assertGreaterEqual(len(res.execution_trace["events"]), 2)


if __name__ == "__main__":
    unittest.main()
