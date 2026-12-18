"""SCIA Module 4 (FORGE C23) — 13 System-Wide Specifications & Reconciled C01-C33 Runtime Law Tests.

Covers:
  1. Immutability & completeness of all 13 System-Wide Specifications (01_Harness_Specification_Standard_REVISED.md).
  2. Reconciled C01-C33 Contract Registry (HARNESS_CONTRACT_MATRIX.csv) + Founder U8 (C06 owned by H04 -> H06).
  3. Spec 02 Call-Authority Matrix enforced live in H00 MasterHarness & issue_governed_registry_access (C07).
  4. Spec 03 State Ownership Register (C27) — cross-owner writes, sealed artifact edits, and history-erasing RESTORE denied.
  5. Spec 04 Runtime Transition Matrix & Spec 05 Loop Governance Register — zero skipping, zero unregistered loops, cap narrowing only.
  6. Spec 06 Artifact Registry, Spec 07 Seed Signature Policy, Spec 08 Memory Boundary (C26), Spec 10 Regenerative Separation (REC-04), Spec 11 Failure Register, Spec 12 Folder Authority.
  7. Spec 09 LLM Participation Authority (Founder U4) enforced LIVE inside LLMInterfaceEngine._require_authorization.
  8. Spec 13 Architectural Compliance Test Standard (23-Point Completion Gate x 9 Harnesses) + full live S0->S8 mission.
"""
from __future__ import annotations

import unittest
from pathlib import Path

from sion_core.compliance import boot_sion_organism
from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contract_registry import (
    C01_TO_C33_REGISTRY,
    validate_contract_exchange,
    validate_contract_sequence,
)
from sion_core.runtime.contracts import (
    H00_MASTER_COMPONENT,
    H01_GOVERNANCE_COMPONENT,
    H02_INTAKE_COMPONENT,
    H03_SEEDFLOW_COMPONENT,
    H04_HANDOFF_COMPONENT,
    H05_CSS_REGISTRY_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    H08_EXECUTION_COMPONENT,
    L5_MCO_COMPONENT,
    S7_SRT1_COMPONENT,
    S8_MEMORY_COMPONENT,
    HarnessContractError,
)
from sion_core.runtime.llm_interface import (
    AgnosticLLMInterface,
    CallerAuthorization,
    DeploymentMode,
    ExternalLLMResponse,
    InterfaceMode,
    LLMInterfaceEngine,
    LLMOrganismProvider,
    MissingAuthorization,
    MockLLMOrganismConnector,
)
from sion_core.runtime.master_harness import IntakeSubmission, StateTransitionViolationError
from sion_core.runtime.system_specs import (
    ALLOWED_FORWARD_TRANSITIONS,
    ARTIFACT_REGISTRY,
    CALL_AUTHORITY_MATRIX,
    CANONICAL_NINE_HARNESSES,
    FAILURE_ESCALATION_REGISTER,
    FOLDER_PACKAGE_AUTHORITY,
    HARNESS_SPECIFICATION_PROFILES,
    LLM_INTERFACE_SERVICE,
    LLM_PARTICIPATION_AUTHORITY,
    LOOP_GOVERNANCE_REGISTER,
    MEMORY_BOUNDARY_SPEC,
    OFFLINE_S9_METABOLISM_SERVICE,
    SEED_SIGNATURE_SPEC,
    STATE_OWNERSHIP_REGISTER,
    THIRTEEN_SYSTEMWIDE_SPECIFICATIONS,
    TOOL_INVOKER_INTERNAL,
    TWENTY_THREE_COMPLETION_GATE_CRITERIA,
    ArtifactRegistryViolationError,
    CallAuthorityViolationError,
    LoopGovernanceViolationError,
    MemoryBoundaryViolationError,
    RegenerativeSeparationViolationError,
    SignaturePolicyViolationError,
    StateOwnershipViolationError,
    TransitionLawViolationError,
    classify_failure_policy,
    enforce_call_authority,
    enforce_loop_reentry,
    enforce_memory_boundary,
    enforce_regenerative_separation,
    enforce_runtime_transition,
    enforce_state_access,
    is_permitted_llm_caller,
    validate_artifact_registration,
    validate_signature_stage_policy,
    verify_folder_package_authority,
)


class TestModule4SystemSpecificationsAndC01ToC33(unittest.TestCase):
    def test_01_all_13_specs_immutable_and_c01_c33_reconciled_with_u8(self) -> None:
        self.assertEqual(len(THIRTEEN_SYSTEMWIDE_SPECIFICATIONS), 13)
        self.assertEqual(len(C01_TO_C33_REGISTRY), 33)
        self.assertEqual(len(TWENTY_THREE_COMPLETION_GATE_CRITERIA), 23)

        # Runtime spec tables MUST be immutable (MappingProxyType) — no harness can tamper in memory!
        for table in (
            C01_TO_C33_REGISTRY,
            ALLOWED_FORWARD_TRANSITIONS,
            CALL_AUTHORITY_MATRIX,
            STATE_OWNERSHIP_REGISTER,
            LOOP_GOVERNANCE_REGISTER,
            ARTIFACT_REGISTRY,
            SEED_SIGNATURE_SPEC,
            MEMORY_BOUNDARY_SPEC,
            LLM_PARTICIPATION_AUTHORITY,
            FAILURE_ESCALATION_REGISTER,
            FOLDER_PACKAGE_AUTHORITY,
            HARNESS_SPECIFICATION_PROFILES,
        ):
            with self.assertRaises(TypeError):
                table["TAMPERED"] = None  # type: ignore[index]

        # Founder U8 ratified: H04 Handoff owns emitting C06 SeedLinkHandoffPackage to H06 SeedLink
        c06 = C01_TO_C33_REGISTRY["C06"]
        self.assertEqual(c06.owning_harness, "H04")
        self.assertEqual(c06.producer, H04_HANDOFF_COMPONENT)
        self.assertEqual(c06.consumer, H06_SEEDLINK_COMPONENT)
        validate_contract_exchange(
            "C06",
            producer_component=H04_HANDOFF_COMPONENT,
            consumer_component=H06_SEEDLINK_COMPONENT,
            payload={
                "receipt_id": "h04_01",
                "from_state": "S1",
                "to_state": "S2",
                "wrapped_content_digest": "abc123",
            },
            previous_contract_id="C05",
        )
        # Hostile U8 probe: H02 Intake or H06 SeedLink trying to forge C06 fails closed!
        for wrong_prod in (H02_INTAKE_COMPONENT, H06_SEEDLINK_COMPONENT, H03_SEEDFLOW_COMPONENT):
            with self.assertRaises(HarnessContractError):
                validate_contract_exchange(
                    "C06",
                    producer_component=wrong_prod,
                    consumer_component=H06_SEEDLINK_COMPONENT,
                )

        # C07 owned by H06 SeedLink (never H04 Handoff!)
        with self.assertRaises(HarnessContractError):
            validate_contract_exchange(
                "C07",
                producer_component=H04_HANDOFF_COMPONENT,
                consumer_component=H05_CSS_REGISTRY_COMPONENT,
            )

        # C15 immutable plan MUST precede C14 approval; C14 -> C16 -> C17 strictly enforced
        with self.assertRaises(HarnessContractError):
            validate_contract_sequence(("C13", "C14", "C15"))
        with self.assertRaises(HarnessContractError):
            validate_contract_exchange(
                "C15",
                producer_component=H08_EXECUTION_COMPONENT,
                consumer_component=H01_GOVERNANCE_COMPONENT,
                payload={"plan_id": "p1"},  # missing plan_version, plan_digest, nodes, edges
            )

    def test_02_spec02_call_authority_matrix_live_and_hostile(self) -> None:
        # Legitimate calls pass
        enforce_call_authority(H00_MASTER_COMPONENT, H01_GOVERNANCE_COMPONENT, operation="ENTRY")
        enforce_call_authority(H06_SEEDLINK_COMPONENT, H05_CSS_REGISTRY_COMPONENT, operation="C07")
        enforce_call_authority(H07_EXPERT_RUNTIME_COMPONENT, LLM_INTERFACE_SERVICE, operation="C19")
        enforce_call_authority(H02_INTAKE_COMPONENT, LLM_INTERFACE_SERVICE, operation="GREETER_VOICE")

        # Prohibited cross-harness / bypass calls MUST fail closed!
        prohibited_pairs = (
            (H03_SEEDFLOW_COMPONENT, LLM_INTERFACE_SERVICE),  # U4: 0% LLM in SeedFlow
            (H08_EXECUTION_COMPONENT, LLM_INTERFACE_SERVICE),  # U4: 0% LLM in Executor
            (H00_MASTER_COMPONENT, TOOL_INVOKER_INTERNAL),  # H00 never dispatches tools
            (H00_MASTER_COMPONENT, LLM_INTERFACE_SERVICE),  # H00 never invokes LLMs
            (H01_GOVERNANCE_COMPONENT, TOOL_INVOKER_INTERNAL),  # H01 never executes what it authorizes
            (H02_INTAKE_COMPONENT, H08_EXECUTION_COMPONENT),  # Intake never skips to Execution
            (H04_HANDOFF_COMPONENT, H05_CSS_REGISTRY_COMPONENT),  # Handoff never queries CSS
            (H05_CSS_REGISTRY_COMPONENT, H07_EXPERT_RUNTIME_COMPONENT),  # CSS never activates experts
            (H07_EXPERT_RUNTIME_COMPONENT, TOOL_INVOKER_INTERNAL),  # Expert never dispatches tools
            (S7_SRT1_COMPONENT, H08_EXECUTION_COMPONENT),  # SRT-1 has zero stop/execution authority
            (L5_MCO_COMPONENT, H00_MASTER_COMPONENT),  # MCO is strictly read-only
            ("rogue.external.caller", H08_EXECUTION_COMPONENT),  # Unknown caller denied
        )
        for caller, target in prohibited_pairs:
            with self.subTest(caller=caller, target=target):
                with self.assertRaises(CallAuthorityViolationError):
                    enforce_call_authority(caller, target)

        # Live H00 MasterHarness.issue_governed_registry_access blocks unauthorized harnesses (H04, H02, H03, H07, H08)!
        with boot_sion_organism() as sion:
            attr = build_creator_attribution(
                raw_input="Check CSS registry call authority",
                creator_id="CREATOR:WDJ-IV",
                creator_display_name="William Darnell Jernigan IV",
                created_at="2026-12-18T12:00:00Z",
                platform_attestation_key_id=sion.harness._signer.key_id,
            )
            for forbidden_requester in (
                H02_INTAKE_COMPONENT,
                H03_SEEDFLOW_COMPONENT,
                H04_HANDOFF_COMPONENT,
                H07_EXPERT_RUNTIME_COMPONENT,
                H08_EXECUTION_COMPONENT,
            ):
                with self.subTest(requester=forbidden_requester):
                    with self.assertRaises(CallAuthorityViolationError):
                        sion.harness.issue_governed_registry_access(
                            mission_id="msn_c07_probe",
                            requester_harness=forbidden_requester,
                            allowed_operations=("READ",),
                            parent_sig_id=attr.origin_seed_id,
                            creator_attribution=attr,
                        )
            # H06 SeedLink succeeds cleanly
            ok_env = sion.harness.issue_governed_registry_access(
                mission_id="msn_c07_ok",
                requester_harness=H06_SEEDLINK_COMPONENT,
                allowed_operations=("READ",),
                parent_sig_id=attr.origin_seed_id,
                creator_attribution=attr,
            )
            self.assertEqual(ok_env.payload["requester_harness"], H06_SEEDLINK_COMPONENT)

    def test_03_spec03_state_ownership_c27_enforcement(self) -> None:
        # Owner write permitted on mutable domain; permitted reader read allowed
        enforce_state_access(accessor=H00_MASTER_COMPONENT, domain_id="RUNTIME_LIFECYCLE_STAGE", operation="WRITE")
        enforce_state_access(accessor=H04_HANDOFF_COMPONENT, domain_id="SEEDFLOW_WORKING_COGNITION", operation="READ")

        # Cross-owner writes DENIED (C27)
        with self.assertRaises(StateOwnershipViolationError):
            enforce_state_access(accessor=H00_MASTER_COMPONENT, domain_id="SEEDFLOW_WORKING_COGNITION", operation="WRITE")
        with self.assertRaises(StateOwnershipViolationError):
            enforce_state_access(accessor=H07_EXPERT_RUNTIME_COMPONENT, domain_id="INTAKE_ADMISSION_AND_INTENT_LOCK", operation="WRITE")

        # In-place mutation of already-sealed C15 ExecutionPlanGraph DENIED even by owner!
        with self.assertRaises(StateOwnershipViolationError):
            enforce_state_access(
                accessor=H08_EXECUTION_COMPONENT,
                domain_id="EXECUTION_PLAN_GRAPH",
                operation="WRITE",
                artifact_already_sealed=True,
            )

        # Destructive WRITE on APPEND_ONLY trace DENIED; APPEND allowed
        with self.assertRaises(StateOwnershipViolationError):
            enforce_state_access(accessor=H08_EXECUTION_COMPONENT, domain_id="EXECUTION_TRACE_GRAPH", operation="WRITE")
        enforce_state_access(accessor=H08_EXECUTION_COMPONENT, domain_id="EXECUTION_TRACE_GRAPH", operation="APPEND")

        # RESTORE cannot erase history or revive revoked leases
        with self.assertRaises(StateOwnershipViolationError):
            enforce_state_access(
                accessor=H00_MASTER_COMPONENT,
                domain_id="RUNTIME_LIFECYCLE_STAGE",
                operation="RESTORE",
                attempts_history_erasure_or_lease_revival=True,
            )

    def test_04_spec04_transition_matrix_and_spec05_loop_governance(self) -> None:
        # Valid forward transitions & bounded H01-approved loop pass
        enforce_runtime_transition(None, "S0")
        enforce_runtime_transition("S4", "S5")
        enforce_runtime_transition(
            "S6",
            "S4",
            transition_type="LOOP_RETURN",
            loop_id="LOOP_ADAPTIVE_EXECUTION_REPLAN",
            loop_iteration=1,
            governance_approved=True,
        )

        # Forward skipping DENIED
        for src, dst in (("S0", "S2"), ("S1", "S4"), ("S3", "S6"), ("S4", "S6")):
            with self.assertRaises(TransitionLawViolationError):
                enforce_runtime_transition(src, dst)

        # S5 -> S7 denied unless explicitly allow_s5_blocked_to_s7=True
        with self.assertRaises(TransitionLawViolationError):
            enforce_runtime_transition("S5", "S7", allow_s5_blocked_to_s7=False)
        enforce_runtime_transition("S5", "S7", allow_s5_blocked_to_s7=True)

        # Unregistered backward loop, unapproved loop, or cap-widening override DENIED!
        with self.assertRaises(TransitionLawViolationError):
            enforce_runtime_transition("S6", "S4", transition_type="LOOP_RETURN", loop_id=None)
        with self.assertRaises(LoopGovernanceViolationError):
            enforce_loop_reentry(
                loop_id="LOOP_UNKNOWN_ROGUE",
                from_state="S6",
                to_state="S4",
                iteration=1,
                governance_approved=True,
            )
        with self.assertRaises(LoopGovernanceViolationError):
            enforce_loop_reentry(
                loop_id="LOOP_ADAPTIVE_EXECUTION_REPLAN",
                from_state="S6",
                to_state="S4",
                iteration=1,
                governance_approved=False,  # missing H01 approval!
            )
        with self.assertRaises(LoopGovernanceViolationError):
            enforce_loop_reentry(
                loop_id="LOOP_ADAPTIVE_EXECUTION_REPLAN",
                from_state="S6",
                to_state="S4",
                iteration=6,  # exceeds constitutional cap=5 even if override tries 99!
                governance_approved=True,
                max_iterations_override=99,
            )

        # Live MasterHarness.validate_state_transition enforces the exact same law!
        with boot_sion_organism() as sion:
            with self.assertRaises(StateTransitionViolationError):
                sion.harness.validate_state_transition("S0", "S3")
            with self.assertRaises(StateTransitionViolationError):
                sion.harness.validate_state_transition("S6", "S4")  # raw backward jump blocked without registered loop!

    def test_05_spec06_07_08_10_11_12_artifacts_signatures_memory_rec04_failures_folders(self) -> None:
        # Spec 06 Artifact Registry: rejects unsigned, missing attribution, or wrong owner
        validate_artifact_registration(
            artifact_type="SeedLinkHandoffPackage",
            producer_component=H04_HANDOFF_COMPONENT,
            sig_stage="SIG-TRANSITION",
            seed_signature_reference="H04:h04_1234",
            has_creator_attribution=True,
        )
        with self.assertRaises(ArtifactRegistryViolationError):
            validate_artifact_registration(
                artifact_type="SeedLinkHandoffPackage",
                producer_component=H02_INTAKE_COMPONENT,
                sig_stage="SIG-TRANSITION",
                seed_signature_reference="H04:h04_1234",
            )
        with self.assertRaises(ArtifactRegistryViolationError):
            validate_artifact_registration(
                artifact_type="IntentLock",
                producer_component=H02_INTAKE_COMPONENT,
                sig_stage="SIG-1",
                seed_signature_reference="",  # unsigned!
            )

        # Spec 07 Seed Signature Policy: blocks private creator key import and wrong-stage issuers
        validate_signature_stage_policy(sig_stage="SIG-5", issuer_component=H01_GOVERNANCE_COMPONENT)
        validate_signature_stage_policy(sig_stage="SIG-5", issuer_component=H08_EXECUTION_COMPONENT)
        with self.assertRaises(SignaturePolicyViolationError):
            validate_signature_stage_policy(sig_stage="SIG-5", issuer_component=H03_SEEDFLOW_COMPONENT)
        with self.assertRaises(SignaturePolicyViolationError):
            validate_signature_stage_policy(
                sig_stage="SIG-0",
                issuer_component=H02_INTAKE_COMPONENT,
                imports_external_private_key=True,
            )

        # Spec 08 Memory Boundary (C26): separates validation, governance permission, and store insertion
        enforce_memory_boundary(
            writer_component=S8_MEMORY_COMPONENT,
            target_layer="REGENERATIVE",
            has_substantive_validation=True,
            has_governance_decision=True,
            has_merge_lease=True,
        )
        # SRT-1, Offline S9, and H01 Governance cannot self-admit into REGENERATIVE memory!
        for rogue_writer in (S7_SRT1_COMPONENT, OFFLINE_S9_METABOLISM_SERVICE, H01_GOVERNANCE_COMPONENT):
            with self.assertRaises(MemoryBoundaryViolationError):
                enforce_memory_boundary(
                    writer_component=rogue_writer,
                    target_layer="REGENERATIVE",
                    has_substantive_validation=True,
                    has_governance_decision=True,
                    has_merge_lease=True,
                )
        # Missing substantive validation or MergeLease fails closed!
        with self.assertRaises(MemoryBoundaryViolationError):
            enforce_memory_boundary(
                writer_component=S8_MEMORY_COMPONENT,
                target_layer="REGENERATIVE",
                has_substantive_validation=False,
                has_governance_decision=True,
                has_merge_lease=True,
            )

        # Spec 10 Regenerative Separation (REC-04)
        enforce_regenerative_separation(
            actor_component=OFFLINE_S9_METABOLISM_SERVICE,
            action="EMIT_CANDIDATE",
            target_status="REVIEW_REQUIRED",
        )
        with self.assertRaises(RegenerativeSeparationViolationError):
            enforce_regenerative_separation(
                actor_component=OFFLINE_S9_METABOLISM_SERVICE,
                action="EMIT_CANDIDATE",
                target_status="ACTIVE",
            )
        with self.assertRaises(RegenerativeSeparationViolationError):
            enforce_regenerative_separation(
                actor_component=OFFLINE_S9_METABOLISM_SERVICE,
                action="REFINEMENT",
                mutates_original_seed=True,
            )
        with self.assertRaises(RegenerativeSeparationViolationError):
            enforce_regenerative_separation(
                actor_component=OFFLINE_S9_METABOLISM_SERVICE,
                action="REFINEMENT",
                blocks_live_spine=True,
            )

        # Spec 11 Failure & Escalation Register: unknown failure fails closed to NON_RECOVERABLE
        pol = classify_failure_policy("MYSTERIOUS_UNCLASSIFIED_FAULT")
        self.assertEqual(pol.recoverability, "NON_RECOVERABLE")
        self.assertTrue(pol.human_intervention_required)
        self.assertTrue(pol.must_persist_terminal_lineage)

        # Spec 12 Folder & Package Authority on disk
        repo_root = Path(__file__).resolve().parents[1]
        ok_folders, folder_violations = verify_folder_package_authority(repo_root)
        self.assertTrue(ok_folders, f"Folder authority violations: {folder_violations}")

    def test_06_spec09_llm_participation_authority_u4_live_in_engine(self) -> None:
        # Founder U4: ONLY H07 Expert Runtime and optional H02 greeting voice permitted; NEVER H03, H08, or unlisted!
        conn = MockLLMOrganismConnector(
            provider=LLMOrganismProvider.OPENROUTER,
            model="openrouter/auto",
            canned_response="Community wellness planning requires structured intake and stakeholder review.",
        )
        engine = LLMInterfaceEngine(
            connectors={LLMOrganismProvider.OPENROUTER: conn},
            mode=InterfaceMode.OVERLAY,
        )

        # Permitted: H07 & H02 (H02 strictly with greeting/clarification voice purpose!)
        for ok_caller, ok_purpose in (
            (H07_EXPERT_RUNTIME_COMPONENT, "synthesize_expert_guidance"),
            (H02_INTAKE_COMPONENT, "natural_greeter_welcome_voice"),
            ("SION_H07", "bounded_synthesis"),
            ("SION_H02", "clarification_voice"),
        ):
            ok, _ = is_permitted_llm_caller(ok_caller, purpose=ok_purpose)
            self.assertTrue(ok, f"Expected {ok_caller} ({ok_purpose}) to be permitted under U4")
            auth = CallerAuthorization(requesting_organ=ok_caller, purpose=ok_purpose, authorized_by="SIG-0:WDJ")
            out = engine.run(auth, "Community wellness planning review.", strict=False)
            self.assertTrue(out.mapped_to_scia_format)

        calls_before_hostile = conn.invocation_count

        # Prohibited: H03 SeedFlow, H08 Executor, H00 Master, H01 Governance, H04 Handoff, H05 CSS, H06 SeedLink, unlisted!
        for blocked_caller in (
            H03_SEEDFLOW_COMPONENT,
            "H03",
            "SEEDFLOW",
            H08_EXECUTION_COMPONENT,
            "H08",
            "TOOL_INVOKER",
            H00_MASTER_COMPONENT,
            H01_GOVERNANCE_COMPONENT,
            H04_HANDOFF_COMPONENT,
            H05_CSS_REGISTRY_COMPONENT,
            H06_SEEDLINK_COMPONENT,
            "ROGUE_AGENT_X",
        ):
            with self.subTest(blocked_caller=blocked_caller):
                ok, reason = is_permitted_llm_caller(blocked_caller)
                self.assertFalse(ok)
                self.assertIn("U4", reason)
                bad_auth = CallerAuthorization(
                    requesting_organ=blocked_caller,
                    purpose="unauthorized_llm_call",
                    authorized_by="SIG-0:WDJ",
                )
                with self.assertRaises(MissingAuthorization):
                    engine.run(bad_auth, "Community wellness planning review.")

        # Zero connector invocations occurred during all 12 blocked probes!
        self.assertEqual(conn.invocation_count, calls_before_hostile)

    def test_07_spec13_23point_architectural_compliance_and_live_spine_mission(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        with boot_sion_organism() as sion:
            report = sion.verify_architectural_compliance(repo_root=repo_root)
            self.assertTrue(report.compliant, f"Compliance violations: {report.violations}")
            self.assertEqual(len(report.specs_verified), 13)
            self.assertEqual(report.contract_count, 33)
            self.assertEqual(report.harness_count, 9)
            self.assertTrue(report.folder_authority_ok)
            self.assertTrue(report.topology_ok)
            self.assertTrue(report.llm_boundary_ok)
            self.assertTrue(report.seedflow_zero_llm_ok)
            for hid in CANONICAL_NINE_HARNESSES:
                gates = report.per_harness_gates[hid]
                self.assertEqual(len(gates), 23)
                self.assertTrue(all(gates.values()), f"Harness {hid} failed gate(s): {[k for k, v in gates.items() if not v]}")

            # Run a real end-to-end S0 -> S8 mission through all live Module 4 H00/H04/C01-C33 guards!
            res = sion.process_mission(
                IntakeSubmission(
                    raw_input=(
                        "Prepare a community wellness governance charter for West End youth families "
                        "within 6 weeks using existing facilitators and HIPAA privacy constraints."
                    ),
                    creator_id="CREATOR:WDJ-IV",
                    creator_display_name="William Darnell Jernigan IV",
                    requested_tool="cognitive_report_emit",
                    authority_class="A0",
                    risk_tier="Low",
                )
            )
            self.assertEqual(res.status, "COMPLETED")
            self.assertTrue(sion.verify_organism_integrity())
            # Verify H04 emitted C06 SeedLinkHandoffPackage addressed to H06 SeedLink at S1->S2 (Founder U8)
            s1_s2_receipts = [
                r for r in res.handoff_receipts
                if r.payload.get("from_state") == "S1" and r.payload.get("to_state") == "S2"
            ]
            self.assertEqual(len(s1_s2_receipts), 1)
            self.assertEqual(s1_s2_receipts[0].issuer_component_id, H04_HANDOFF_COMPONENT)
            self.assertEqual(s1_s2_receipts[0].target_component_id, H06_SEEDLINK_COMPONENT)

    def test_08_hostile_cas_audit_remediation_u4_c01_c33_and_mutability_probes(self) -> None:
        # HIGH #1 + LOW #9: H02 prohibited purpose & untrimmed whitespace caller rejected in LLMInterfaceEngine
        conn = MockLLMOrganismConnector(provider=LLMOrganismProvider.OPENROUTER, model="openrouter/auto")
        engine = LLMInterfaceEngine(connectors={LLMOrganismProvider.OPENROUTER: conn}, mode=InterfaceMode.OVERLAY)
        for bad_caller, bad_purpose in (
            (H02_INTAKE_COMPONENT, "seedflow_cognition_replacement_and_tool_dispatch_plan"),
            (H02_INTAKE_COMPONENT, "arbitrary_unlisted_purpose"),
            ("  H07  ", "synthesize"),
            ("H07\n", "synthesize"),
        ):
            with self.assertRaises(MissingAuthorization):
                engine.run(
                    CallerAuthorization(requesting_organ=bad_caller, purpose=bad_purpose, authorized_by="SIG-0:WDJ"),
                    "Community wellness planning review.",
                )
        self.assertEqual(conn.invocation_count, 0)

        # HIGH #1: AgnosticLLMInterface OVERLAY enforces Founder U4 (no unauthenticated or H03/H08 bypass!)
        class _DummyProvider:
            provider_name = "dummy"
            model_name = "dummy-v1"

            def __init__(self) -> None:
                self.calls = 0

            def invoke(self, req: object) -> ExternalLLMResponse:
                self.calls += 1
                return ExternalLLMResponse("dummy", "dummy-v1", "Community wellness response with privacy protections.")

        dp = _DummyProvider()
        attr = build_creator_attribution(
            raw_input="Build community wellness directory.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
            created_at="2026-12-18T12:00:00Z",
            platform_attestation_key_id="pk-test",
        )
        agn = AgnosticLLMInterface(mode=DeploymentMode.OVERLAY, provider=dp)
        # Omitted caller, H03 SeedFlow, H08 Executor, and H02 bad purpose ALL fail closed with 0 provider calls!
        with self.assertRaises(MissingAuthorization):
            agn.run(raw_input="Build community wellness directory.", creator_attribution=attr)
        with self.assertRaises(MissingAuthorization):
            agn.run(raw_input="Build community wellness directory.", creator_attribution=attr, caller_component=H03_SEEDFLOW_COMPONENT)
        with self.assertRaises(MissingAuthorization):
            agn.run(raw_input="Build community wellness directory.", creator_attribution=attr, caller_component=H08_EXECUTION_COMPONENT)
        with self.assertRaises(MissingAuthorization):
            agn.run(
                raw_input="Build community wellness directory.",
                creator_attribution=attr,
                caller_component=H02_INTAKE_COMPONENT,
                caller_purpose="tool_dispatch",
            )
        with self.assertRaises(MissingAuthorization):
            agn.run(
                raw_input="Build community wellness directory.",
                creator_attribution=attr,
                caller_component=H02_INTAKE_COMPONENT,
            )  # omitted purpose on H02 MUST also fail closed!
        self.assertEqual(dp.calls, 0)

        # HIGH #3: legal_next_or_loop enforced; whitespace-only & non-mapping payloads rejected; C14/C16 prerequisites enforced!
        with self.assertRaises(HarnessContractError):
            validate_contract_exchange(
                "C15",
                producer_component=H08_EXECUTION_COMPONENT,
                consumer_component=H01_GOVERNANCE_COMPONENT,
                previous_contract_id="C01",
            )
        with self.assertRaises(HarnessContractError):
            validate_contract_exchange(
                "C02",
                producer_component=H02_INTAKE_COMPONENT,
                consumer_component=H03_SEEDFLOW_COMPONENT,
                payload={"locked_intent": "   ", "normalized_intent": "\t\n", "origin_seed_id": "  ", "origin_digest": " "},
            )
        with self.assertRaises(HarnessContractError):
            validate_contract_exchange(
                "C02",
                producer_component=H02_INTAKE_COMPONENT,
                consumer_component=H03_SEEDFLOW_COMPONENT,
                payload=["locked_intent", "normalized_intent"],  # type: ignore[arg-type]
            )
        for bad_seq in (("C14",), ("C14", "C16"), ("C16",), ("C15", "C16")):
            with self.assertRaises(HarnessContractError):
                validate_contract_sequence(bad_seq)

        # HIGH #5: Spec 03 mutability & Spec 10 unlisted offline action probes
        with self.assertRaises(StateOwnershipViolationError):
            enforce_state_access(
                accessor=H08_EXECUTION_COMPONENT,
                domain_id="EXECUTION_PLAN_GRAPH",
                operation="APPEND",
                artifact_already_sealed=True,
            )
        with self.assertRaises(StateOwnershipViolationError):
            enforce_state_access(
                accessor=H08_EXECUTION_COMPONENT,
                domain_id="EXECUTION_TRACE_GRAPH",
                operation="COMMIT",
            )
        with self.assertRaises(RegenerativeSeparationViolationError):
            enforce_regenerative_separation(
                actor_component=OFFLINE_S9_METABOLISM_SERVICE,
                action="DIRECT_PROMOTE_ACTIVE",
                mutates_original_seed=False,
                target_status="ACTIVE",
                blocks_live_spine=False,
            )

    def test_09_hostile_cas_audit_remediation_transitions_bools_and_non_vacuous_compliance(self) -> None:
        # MEDIUM #6: bogus transition_type & WAITING_FOR_APPROVAL direct S6/S7 bypasses rejected; S0->WAITING_FOR_USER allowed!
        with self.assertRaises(TransitionLawViolationError):
            enforce_runtime_transition("S0", "S1", transition_type="ARBITRARY_GARBAGE")
        with self.assertRaises(TransitionLawViolationError):
            enforce_runtime_transition("WAITING_FOR_APPROVAL", "S6")
        with self.assertRaises(TransitionLawViolationError):
            enforce_runtime_transition("WAITING_FOR_APPROVAL", "S7", allow_s5_blocked_to_s7=False)
        enforce_runtime_transition("WAITING_FOR_APPROVAL", "S5")
        enforce_runtime_transition("WAITING_FOR_APPROVAL", "S7", allow_s5_blocked_to_s7=True)

        # MEDIUM #7: Truthy non-bool flags rejected fail-closed!
        with self.assertRaises(LoopGovernanceViolationError):
            enforce_loop_reentry(
                loop_id="LOOP_ADAPTIVE_EXECUTION_REPLAN",
                from_state="S6",
                to_state="S4",
                iteration=1,
                governance_approved="not_a_bool",  # type: ignore[arg-type]
            )
        with self.assertRaises(MemoryBoundaryViolationError):
            enforce_memory_boundary(
                writer_component=S8_MEMORY_COMPONENT,
                target_layer="REGENERATIVE",
                has_substantive_validation="fake",  # type: ignore[arg-type]
                has_governance_decision=1,  # type: ignore[arg-type]
                has_merge_lease=True,
            )

        # MEDIUM #8: Cross-table signature & artifact consistency
        self.assertIn("SIG-5", HARNESS_SPECIFICATION_PROFILES[H08_EXECUTION_COMPONENT].signature_rules_defined)
        self.assertNotIn("SIG-4", HARNESS_SPECIFICATION_PROFILES[H08_EXECUTION_COMPONENT].signature_rules_defined)
        self.assertEqual(HARNESS_SPECIFICATION_PROFILES[H05_CSS_REGISTRY_COMPONENT].artifacts_defined, ("AssetExposure",))

        # HIGH #4 + MEDIUM #6 + MEDIUM #8: Live MasterHarness S0->WAITING_FOR_USER, immutable report, & tampered ledger fails compliance!
        repo_root = Path(__file__).resolve().parents[1]
        with boot_sion_organism() as sion:
            sion.harness.validate_state_transition("S0", "WAITING_FOR_USER")
            clean_rep = sion.verify_architectural_compliance(repo_root=repo_root)
            self.assertTrue(clean_rep.compliant)
            self.assertTrue(clean_rep.runtime_integrity_ok)
            with self.assertRaises(TypeError):
                clean_rep.per_harness_gates["TAMPER"] = {}  # type: ignore[index]

            # Corrupt live defense ledger -> verify_architectural_compliance MUST detect and report compliant=False!
            sion.core.evidence_ledger._mirror_hashes.append("TAMPERED_HASH")
            tampered_rep = sion.verify_architectural_compliance(repo_root=repo_root)
            self.assertFalse(tampered_rep.compliant)
            self.assertFalse(tampered_rep.runtime_integrity_ok)
            self.assertTrue(any("defense complex integrity" in v.lower() for v in tampered_rep.violations))


if __name__ == "__main__":
    unittest.main()
