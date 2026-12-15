"""FORGE Capability C2 — Red-First Tests for Phase 1 (B10.5):
Master Harness (13 Spec-00) + H01 Governance (12 Checkpoint) Ed25519-Signed Contracts,
Organ Activation/Completion Bracketing, SRT-1 5 Injection Hooks, Bounded LoopReentry Recovery,
and RuntimeFailureContract Fail-Closed Containment.
"""
from __future__ import annotations

import unittest

from sion_core import IntakeSubmission, boot_sion_organism
from sion_core.runtime.contracts import (
    ALL_H01_GOVERNANCE_CONTRACT_TYPES,
    ALL_SPEC00_MASTER_CONTRACT_TYPES,
    CANONICAL_HARNESS_CONTRACT_TYPES,
    H00_MASTER_COMPONENT,
    H01_GOVERNANCE_COMPONENT,
    SRT1_INJECTION_POINTS,
    verify_harness_contract,
)


class TestC2MasterAndGovernanceContracts(unittest.TestCase):
    def setUp(self) -> None:
        self.sion = boot_sion_organism()

    def test_01_all_13_spec00_and_12_h01_contracts_registered(self) -> None:
        self.assertEqual(len(ALL_SPEC00_MASTER_CONTRACT_TYPES), 13)
        self.assertEqual(len(ALL_H01_GOVERNANCE_CONTRACT_TYPES), 12)
        self.assertTrue(ALL_SPEC00_MASTER_CONTRACT_TYPES.issubset(CANONICAL_HARNESS_CONTRACT_TYPES))
        self.assertTrue(ALL_H01_GOVERNANCE_CONTRACT_TYPES.issubset(CANONICAL_HARNESS_CONTRACT_TYPES))
        self.assertEqual(
            SRT1_INJECTION_POINTS,
            ("PRE_STRUCTURE", "PRE_EXECUTION", "MID_EXECUTION", "POST_EXECUTION", "POST_MEMORY"),
        )

    def test_02_every_organ_bracketed_by_signed_activation_and_completion_and_4_h01_checkpoints(self) -> None:
        sub = IntakeSubmission(
            raw_input="Analyze software architecture contracts and verify governance integrity across harnesses.",
            creator_id="CREATOR:WDJ-IV",
            creator_display_name="William Darnell Jernigan IV",
        )
        res = self.sion.process_mission(sub)
        self.assertEqual(res.status, "COMPLETED")

        # Signed RuntimeRequestContract and RuntimeFinalizationContract present and verified
        self.assertIsNotNone(res.runtime_request_envelope)
        self.assertIsNotNone(res.runtime_finalization_envelope)
        assert res.runtime_request_envelope is not None
        assert res.runtime_finalization_envelope is not None

        ok_req, r_req = verify_harness_contract(
            res.runtime_request_envelope,
            self.sion.core.key_registry,
            expected_constitution_version=self.sion.core.doctrine.constitution_version,
            expected_policy_digest=self.sion.core.doctrine.policy_digest,
            expected_attribution=res.creator_attribution,
            allowed_issuers=frozenset({H00_MASTER_COMPONENT}),
            expected_contract_type="RuntimeRequestContract",
        )
        self.assertTrue(ok_req, r_req)

        ok_fin, r_fin = verify_harness_contract(
            res.runtime_finalization_envelope,
            self.sion.core.key_registry,
            expected_constitution_version=self.sion.core.doctrine.constitution_version,
            expected_policy_digest=self.sion.core.doctrine.policy_digest,
            expected_attribution=res.creator_attribution,
            allowed_issuers=frozenset({H00_MASTER_COMPONENT}),
            expected_contract_type="RuntimeFinalizationContract",
        )
        self.assertTrue(ok_fin, r_fin)

        # Every live organ state (S0, S1, S2, S3, S4, S6, S7, S8) bracketed by signed Activation & Completion
        act_states = [e.payload["state"] for e in res.activation_contracts]
        comp_states = [e.payload["state"] for e in res.completion_contracts]
        for st in ("S0", "S1", "S2", "S3", "S4", "S6", "S7", "S8"):
            self.assertIn(st, act_states, f"Missing HarnessActivationContract for {st}")
            self.assertIn(st, comp_states, f"Missing HarnessCompletionContract for {st}")

        for env in res.activation_contracts:
            ok, reason = verify_harness_contract(
                env,
                self.sion.core.key_registry,
                expected_constitution_version=self.sion.core.doctrine.constitution_version,
                expected_policy_digest=self.sion.core.doctrine.policy_digest,
                expected_attribution=res.creator_attribution,
                allowed_issuers=frozenset({H00_MASTER_COMPONENT}),
                expected_contract_type="HarnessActivationContract",
            )
            self.assertTrue(ok, f"Invalid activation envelope: {reason}")

        for env in res.completion_contracts:
            ok, reason = verify_harness_contract(
                env,
                self.sion.core.key_registry,
                expected_constitution_version=self.sion.core.doctrine.constitution_version,
                expected_policy_digest=self.sion.core.doctrine.policy_digest,
                expected_attribution=res.creator_attribution,
                expected_contract_type="HarnessCompletionContract",
            )
            self.assertTrue(ok, f"Invalid completion envelope: {reason}")

        # All 4 H01 Governance Checkpoints (Entry, S2, S5, S8) exchanged typed Request + Decision contracts
        gov_types = [e.contract_type for e in res.governance_exchanges]
        for required_gov in (
            "GovernanceEntryRequest",
            "GovernanceEntryDecision",
            "GovernanceS2Request",
            "GovernanceS2Decision",
            "GovernanceS5Request",
            "GovernanceS5Decision",
            "GovernanceS8Request",
            "GovernanceS8Decision",
        ):
            self.assertIn(required_gov, gov_types, f"Missing H01 contract {required_gov}")

        for env in res.governance_exchanges:
            expected_issuer = H01_GOVERNANCE_COMPONENT if env.contract_type.endswith("Decision") else H00_MASTER_COMPONENT
            ok, reason = verify_harness_contract(
                env,
                self.sion.core.key_registry,
                expected_constitution_version=self.sion.core.doctrine.constitution_version,
                expected_policy_digest=self.sion.core.doctrine.policy_digest,
                expected_attribution=res.creator_attribution,
                allowed_issuers=frozenset({expected_issuer}),
            )
            self.assertTrue(ok, f"Invalid H01 governance contract {env.contract_type}: {reason}")

        # All 5 SRT-1 Injection Points fired with signed contracts
        hook_points = tuple(e.payload["injection_point"] for e in res.srt1_injection_hooks)
        self.assertEqual(hook_points, SRT1_INJECTION_POINTS)

    def test_03_bounded_loop_reentry_recovery_and_runtime_failure_containment(self) -> None:
        # 1. Transient recoverable failure at S1 triggers governed LoopReentryContract and succeeds on retry
        orig_process = self.sion.harness.seedflow.process
        attempts = {"count": 0}

        def flaky_seedflow(*args, **kwargs):
            attempts["count"] += 1
            if attempts["count"] == 1:
                raise RuntimeError("TRANSIENT_SEEDFLOW_GLITCH")
            return orig_process(*args, **kwargs)

        self.sion.harness.seedflow.process = flaky_seedflow  # type: ignore[method-assign]
        try:
            sub = IntakeSubmission(
                raw_input="Analyze software architecture contracts and verify governance integrity.",
                creator_id="CREATOR:WDJ-IV",
                creator_display_name="William Darnell Jernigan IV",
            )
            res = self.sion.process_mission(sub)
        finally:
            self.sion.harness.seedflow.process = orig_process  # type: ignore[method-assign]

        self.assertEqual(res.status, "COMPLETED")
        self.assertEqual(attempts["count"], 2)
        self.assertEqual(len(res.loop_reentry_contracts), 1)
        self.assertEqual(res.loop_reentry_contracts[0].payload["target_state"], "S1")
        gov_types = [e.contract_type for e in res.governance_exchanges]
        self.assertIn("GovernanceRecoveryRequest", gov_types)
        self.assertIn("GovernanceRecoveryDecision", gov_types)

        # 2. Persistent failure exhausts bounded LoopReentry max_attempts and triggers RuntimeFailureContract + containment
        def always_fail(*args, **kwargs):
            raise RuntimeError("PERSISTENT_ORGAN_FAULT")

        self.sion.harness.seedflow.process = always_fail  # type: ignore[method-assign]
        try:
            res_fail = self.sion.process_mission(sub)
        finally:
            self.sion.harness.seedflow.process = orig_process  # type: ignore[method-assign]

        self.assertEqual(res_fail.status, "FAILED_CONTAINED")
        self.assertEqual(len(res_fail.loop_reentry_contracts), 2)  # Strictly bounded max_attempts=2
        self.assertGreaterEqual(len(res_fail.failure_contracts), 1)
        self.assertEqual(res_fail.failure_contracts[-1].contract_type, "RuntimeFailureContract")
        self.assertIsNotNone(res_fail.containment_order_envelope)
        assert res_fail.containment_order_envelope is not None
        self.assertEqual(res_fail.containment_order_envelope.contract_type, "RuntimeContainmentOrderContract")
        # Mandatory S7 SRT-1 & S8 Memory still ran in finally!
        self.assertIn("S7", res_fail.visited_states)
        self.assertIn("S8", res_fail.visited_states)


if __name__ == "__main__":
    unittest.main()
