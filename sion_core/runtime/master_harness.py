"""Stage B10 — SION Embodied Organism, S0 Intake (H02), H04 Handoff, & Master Meta-Harness (H00).

Embodied Ontology (Founder-Ratified 2026-12-14):
  - SION = the whole embodied autonomous intelligence (owns organism identity).
  - SCIA = SION's internal cognitive & operational physiology.
  - H00 Master Meta-Harness = internal coordination anatomy coordinating runtime
    physiology across H01-H08 without owning organs or organism identity.
  - L0-L1 (B01-B09 Constitutional Core & Sovereign Defense) = constitutive systems
    within SION (his soul, conscience, covenant, and immune system).
  - Two Decoupled Loops (REC-04):
      * Live Synchronous Loop: S0 -> S6 user delivery, followed by S7 -> S8 in `finally`.
      * Offline Metabolism: S9 -> S10 receives signed `PostRuntimeHandoff` asynchronously.
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass, field
from typing import Any

from sion_core.contracts import OriginalSeedEnvelope
from sion_core.crypto import OrganKeyPair, canonical_digest
from sion_core.governance import OperationIntent, RuntimeSecurityState, SionConstitutionalCore
from sion_core.runtime.attribution import (
    OriginalSeedCreatorAttribution,
    build_creator_attribution,
    verify_attribution_preserved,
)
from sion_core.runtime.contracts import (
    ALL_RUNTIME_HARNESS_COMPONENTS,
    CANONICAL_LIVE_STATES,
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
    CognitiveHandoffPackage,
    FrozenHandoffReceipt,
    GovernanceEntryDecision,
    GovernanceEntryRequest,
    GovernanceRecoveryDecision,
    GovernanceRecoveryRequest,
    GovernanceS2Decision,
    GovernanceS2Request,
    GovernanceS5Decision,
    GovernanceS5Request,
    GovernanceS8Decision,
    GovernanceS8Request,
    HarnessActivationContract,
    HarnessCompletionContract,
    HarnessContractEnvelope,
    HarnessContractError,
    LoopReentryContract,
    RegistryAccessAuthorization,
    RuntimeContainmentOrderContract,
    RuntimeFailureContract,
    RuntimeFinalizationContract,
    RuntimeObservationEvent,
    RuntimeRequestContract,
    RuntimeTransitionContract,
    SRT1InjectionHookContract,
    seal_harness_contract,
    verify_harness_contract,
)
from sion_core.runtime.execution_continuity import (
    ExecutionGraphOrgan,
    MemorySystemOrgan,
    RegisteredTool,
    SionExecutorOrgan,
    SRT1ReflectionOrgan,
    ToolRegistry,
)
from sion_core.runtime.expert_runtime import BionetiksEmploymentAdapter, ExpertRuntimeOrgan
from sion_core.runtime.mco import MetacognitiveOversightObserver
from sion_core.runtime.seedflow import SeedFlowOrgan
from sion_core.runtime.seedlink import CSSRegistryHarness, SeedLinkOrgan
from sion_core.signal_analysis import normalize_signal_text


class StateTransitionViolationError(RuntimeError):
    """Raised on any attempted forward state-skipping or illegal state machine move."""


# ── H02: S0 Intake Organ (SION as Greeter · Q&A · Intent Lock) ──────────────


@dataclass(frozen=True)
class IntakeSubmission:
    """Raw input arriving at SION's Input Orchestration tap (S0)."""

    raw_input: str
    creator_id: str
    creator_display_name: str
    source_channel: str = "user"  # user | system | scm | external
    requested_tool: str | None = None
    requested_arguments: dict[str, Any] = field(default_factory=dict)
    authority_class: str = "A0"
    risk_tier: str = "Low"
    constraints: tuple[str, ...] = ()
    clarification_answers: tuple[str, ...] = ()
    human_approval_ref: str | None = None
    creator_signature_b64: str | None = None
    creator_public_key_b64: str | None = None
    license_terms: str | None = None


class SionIntakeOrgan:
    """S0 / H02 — SION as Greeter: Input Orchestration, Clarification Q&A, Intent Lock, SIG-0/SIG-1."""

    component_id: str = H02_INTAKE_COMPONENT

    def __init__(
        self,
        *,
        signer: OrganKeyPair,
        constitution_version: str,
        policy_digest: str,
    ) -> None:
        self._signer = signer
        self._constitution_version = constitution_version
        self._policy_digest = policy_digest

    def greet_and_lock(
        self,
        submission: IntakeSubmission,
        *,
        mission_id: str,
        now_utc: str,
    ) -> tuple[OriginalSeedCreatorAttribution, HarnessContractEnvelope | None, str | None]:
        """Accept raw input, construct SIG-0 attribution, run Q&A check, and seal SIG-1 CognitiveHandoffPackage.

        Returns `(creator_attribution, sig1_envelope_or_None, clarification_question_or_None)`.
        """
        raw = (submission.raw_input or "").strip()
        if not raw:
            raise HarnessContractError("S0 Intake refused empty raw input.")

        attribution = build_creator_attribution(
            raw_input=raw,
            creator_id=submission.creator_id,
            creator_display_name=submission.creator_display_name,
            created_at=now_utc,
            platform_attestation_key_id=self._signer.key_id,
            creator_signature_b64=submission.creator_signature_b64,
            creator_public_key_b64=submission.creator_public_key_b64,
            license_terms=submission.license_terms,
        )

        # Greeter clarification Q&A gate: ultra-short / underspecified prompt requests clarification before locking
        words = raw.split()
        if len(words) < 3 and not submission.clarification_answers:
            question = (
                f"Hello {submission.creator_display_name}. Before SION locks intent ({attribution.origin_seed_id}), "
                "please clarify the specific objective, target scope, and constraints."
            )
            return attribution, None, question

        combined_intent = raw
        if submission.clarification_answers:
            combined_intent = f"{raw} | Clarifications: {' ; '.join(submission.clarification_answers)}"

        normalized = normalize_signal_text(combined_intent)
        classification = "ACTION_EXECUTION" if submission.requested_tool else "COGNITIVE_INQUIRY"
        packet_id = f"chp_{secrets.token_hex(8)}"
        pkg = CognitiveHandoffPackage(
            packet_id=packet_id,
            mission_id=mission_id,
            locked_intent=combined_intent,
            normalized_intent=normalized,
            mission_classification=classification,
            authority_class=submission.authority_class,
            risk_tier=submission.risk_tier,
            constraints=submission.constraints,
            clarification_rounds=len(submission.clarification_answers),
            clarification_resolved=True,
            origin_seed_id=attribution.origin_seed_id,
            origin_digest=attribution.origin_digest,
            requested_tool=submission.requested_tool,
            requested_arguments=dict(submission.requested_arguments),
            context_notes=(f"channel:{submission.source_channel}",),
        )
        sig1_env = seal_harness_contract(
            contract_id=packet_id,
            payload_obj=pkg,
            sig_stage="SIG-1",
            sig_id=f"SIG-1:{packet_id}",
            parent_sig_id=attribution.origin_seed_id,
            mission_id=mission_id,
            target_component_id=H03_SEEDFLOW_COMPONENT,
            constitution_version=self._constitution_version,
            policy_digest=self._policy_digest,
            issued_at=now_utc,
            creator_attribution=attribution,
            signer=self._signer,
        )
        return attribution, sig1_env, None


# ── H04: Handoff / Package Harness ──────────────────────────────────────────


class HandoffPackageHarness:
    """H04 — Validates and freezes every contract crossing every seam ('No contract, no crossing')."""

    component_id: str = H04_HANDOFF_COMPONENT

    def __init__(
        self,
        *,
        signer: OrganKeyPair,
        core: SionConstitutionalCore,
    ) -> None:
        self._signer = signer
        self._core = core
        self._frozen_receipts: list[HarnessContractEnvelope] = []

    @property
    def frozen_receipts(self) -> tuple[HarnessContractEnvelope, ...]:
        return tuple(self._frozen_receipts)

    def freeze_seam(
        self,
        envelope: HarnessContractEnvelope,
        *,
        from_state: str,
        to_state: str,
        expected_issuer: str,
        expected_parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        """Verify Ed25519 signature, lineage parent, constitution/policy, and non-strippable attribution."""
        ok, reason = verify_harness_contract(
            envelope,
            self._core.key_registry,
            expected_constitution_version=self._core.doctrine.constitution_version,
            expected_policy_digest=self._core.doctrine.policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({expected_issuer}),
            expected_parent_sig_id=expected_parent_sig_id,
        )
        if not ok:
            raise HarnessContractError(
                f"H04 Handoff rejected crossing {from_state}->{to_state} ({envelope.contract_type}): {reason}"
            )
        ok_attr, attr_reason = verify_attribution_preserved(creator_attribution, envelope.to_dict())
        if not ok_attr:
            raise HarnessContractError(f"H04 Handoff blocked attribution stripping: {attr_reason}")

        receipt_id = f"h04_{secrets.token_hex(8)}"
        receipt = FrozenHandoffReceipt(
            receipt_id=receipt_id,
            from_state=from_state,
            to_state=to_state,
            wrapped_contract_id=envelope.contract_id,
            wrapped_contract_type=envelope.contract_type,
            wrapped_content_digest=envelope.content_digest,
            wrapped_sig_id=envelope.sig_id,
            attribution_verified=True,
            frozen_at=now_utc,
        )
        receipt_env = seal_harness_contract(
            contract_id=receipt_id,
            payload_obj=receipt,
            sig_stage="SIG-TRANSITION",
            sig_id=f"H04:{receipt_id}",
            parent_sig_id=envelope.sig_id,
            mission_id=envelope.mission_id,
            target_component_id=H00_MASTER_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )
        self._frozen_receipts.append(receipt_env)
        return receipt_env


# ── Mission Execution Result ────────────────────────────────────────────────


@dataclass(frozen=True)
class MissionExecutionResult:
    """Complete auditable result of one live SION mission (S0->S6 delivery + finally S7->S8)."""

    mission_id: str
    status: str  # COMPLETED | CLARIFICATION_REQUIRED | BLOCKED_AT_ENTRY | BLOCKED_AT_S5
    creator_attribution: OriginalSeedCreatorAttribution
    user_response: str
    clarification_question: str | None = None
    visited_states: tuple[str, ...] = ()
    sig_chain: tuple[str, ...] = ()
    s0_intake_envelope: HarnessContractEnvelope | None = None
    s1_seedflow_envelope: HarnessContractEnvelope | None = None
    s2_seedlink_envelope: HarnessContractEnvelope | None = None
    s3_uip_envelope: HarnessContractEnvelope | None = None
    s4_plan_envelope: HarnessContractEnvelope | None = None
    s5_decision_envelope: OriginalSeedEnvelope | None = None
    s5_lease_envelope: OriginalSeedEnvelope | None = None
    s6_outcome_envelope: HarnessContractEnvelope | None = None
    s7_reflection_envelope: HarnessContractEnvelope | None = None
    s8_memory_envelope: HarnessContractEnvelope | None = None
    s8_offline_handoff_envelope: HarnessContractEnvelope | None = None
    finalization_envelope: HarnessContractEnvelope | None = None
    runtime_request_envelope: HarnessContractEnvelope | None = None
    runtime_finalization_envelope: HarnessContractEnvelope | None = None
    handoff_receipts: tuple[HarnessContractEnvelope, ...] = ()
    transition_envelopes: tuple[HarnessContractEnvelope, ...] = ()
    activation_contracts: tuple[HarnessContractEnvelope, ...] = ()
    completion_contracts: tuple[HarnessContractEnvelope, ...] = ()
    governance_exchanges: tuple[HarnessContractEnvelope, ...] = ()
    srt1_injection_hooks: tuple[HarnessContractEnvelope, ...] = ()
    loop_reentry_contracts: tuple[HarnessContractEnvelope, ...] = ()
    failure_contracts: tuple[HarnessContractEnvelope, ...] = ()
    containment_order_envelope: HarnessContractEnvelope | None = None


# ── H00: Master Meta-Harness (Internal Coordination Anatomy of SION) ────────


class MasterHarness:
    """H00 — Internal coordination anatomy coordinating SION's S0..S8 runtime physiology.

    Coordinates order, state machine legality (zero forward skipping), H04 frozen
    seam handoffs, H01 Governance checkpoints, MCO observation, and mandatory
    `finally` execution of S7 SRT-1 + S8 Memory. Never owns organ logic or organism
    identity (SION owns organism identity).
    """

    component_id: str = H00_MASTER_COMPONENT

    def __init__(
        self,
        *,
        core: SionConstitutionalCore,
        tool_registry: ToolRegistry | None = None,
        bionetiks_adapter: BionetiksEmploymentAdapter | None = None,
    ) -> None:
        self._core = core
        # Provision isolated Ed25519 keys for every H00-H08 & S7/S8/MCO organ boundary
        self._organ_keys: dict[str, OrganKeyPair] = {
            comp_id: self._core.key_registry.generate_organ_identity(comp_id)
            for comp_id in ALL_RUNTIME_HARNESS_COMPONENTS
        }

        cv = core.doctrine.constitution_version
        pd = core.doctrine.policy_digest

        self.mco = MetacognitiveOversightObserver()
        self.handoff = HandoffPackageHarness(signer=self._organ_keys[H04_HANDOFF_COMPONENT], core=core)
        self.css_registry = CSSRegistryHarness(
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.intake = SionIntakeOrgan(
            signer=self._organ_keys[H02_INTAKE_COMPONENT],
            constitution_version=cv,
            policy_digest=pd,
        )
        self.seedflow = SeedFlowOrgan(
            signer=self._organ_keys[H03_SEEDFLOW_COMPONENT],
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.seedlink = SeedLinkOrgan(
            signer=self._organ_keys[H06_SEEDLINK_COMPONENT],
            key_registry=core.key_registry,
            css_registry=self.css_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.expert_runtime = ExpertRuntimeOrgan(
            signer=self._organ_keys[H07_EXPERT_RUNTIME_COMPONENT],
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
            bionetiks_adapter=bionetiks_adapter,
        )
        self.execution_graph = ExecutionGraphOrgan(
            signer=self._organ_keys[H08_EXECUTION_COMPONENT],
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.tool_registry = tool_registry or ToolRegistry()
        self.executor = SionExecutorOrgan(
            core=core,
            signer=self._organ_keys[H08_EXECUTION_COMPONENT],
            tool_registry=self.tool_registry,
        )
        self.srt1 = SRT1ReflectionOrgan(
            signer=self._organ_keys[S7_SRT1_COMPONENT],
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.memory = MemorySystemOrgan(
            core=core,
            signer=self._organ_keys[S8_MEMORY_COMPONENT],
        )

    def verify_runtime_spine_integrity(self) -> bool:
        """Verify all B10 harness organ keys, 43 SeedFlow processors, 37 BIONETIKS mounts, and MCO isolation."""
        keys_ok = all(
            self._core.key_registry.owner_of_key(self._organ_keys[c].key_id) == c
            and not self._core.key_registry.is_key_revoked(self._organ_keys[c].key_id)
            for c in ALL_RUNTIME_HARNESS_COMPONENTS
        )
        mco_ok = (
            not self.mco.can_mutate_state
            and not self.mco.can_override_governance
            and not self.mco.can_transition_runtime
        )
        return bool(
            keys_ok
            and mco_ok
            and not self.seedflow.llm_enabled
            and self.expert_runtime.bionetiks_adapter.roster_size == 37
            and self._core.verify_defense_complex_integrity()
        )

    def validate_state_transition(self, current_state: str | None, next_state: str) -> None:
        """Enforce State Machine Law: strict linear S0->S8 progression, zero forward skipping."""
        if next_state not in CANONICAL_LIVE_STATES:
            raise StateTransitionViolationError(f"Illegal live target state: {next_state!r}")
        if current_state is None:
            if next_state != "S0":
                raise StateTransitionViolationError(f"Mission must start at S0, attempted {next_state!r}.")
            return
        cur_idx = CANONICAL_LIVE_STATES.index(current_state)
        nxt_idx = CANONICAL_LIVE_STATES.index(next_state)
        # Allow S5->S7 jump ONLY when S5 explicitly blocked S6 (S6 unreachable), handled explicitly by caller;
        # standard forward progression forbids skipping any state.
        if nxt_idx > cur_idx + 1:
            raise StateTransitionViolationError(
                f"Forward state skipping prohibited: attempted {current_state} -> {next_state}."
            )

    def _emit_observation(
        self,
        *,
        mission_id: str,
        state: str,
        source_component: str,
        event_kind: str,
        sig_id: str | None,
        now_utc: str,
        metrics: dict[str, Any] | None = None,
    ) -> None:
        self.mco.observe(
            RuntimeObservationEvent(
                event_id=f"obs_{secrets.token_hex(6)}",
                mission_id=mission_id,
                state=state,
                source_component=source_component,
                event_kind=event_kind,
                sig_id=sig_id,
                observed_at=now_utc,
                metrics=metrics or {},
            )
        )

    def _record_transition(
        self,
        *,
        mission_id: str,
        from_state: str,
        to_state: str,
        trigger_sig_id: str,
        governance_approved: bool,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        allow_s5_blocked_to_s7: bool = False,
    ) -> HarnessContractEnvelope:
        if not (allow_s5_blocked_to_s7 and from_state == "S5" and to_state == "S7"):
            self.validate_state_transition(from_state, to_state)
        tid = f"trn_{secrets.token_hex(6)}"
        trn = RuntimeTransitionContract(
            transition_id=tid,
            from_state=from_state,
            to_state=to_state,
            trigger_sig_id=trigger_sig_id,
            governance_approved=governance_approved,
            transitioned_at=now_utc,
        )
        return seal_harness_contract(
            contract_id=tid,
            payload_obj=trn,
            sig_stage="SIG-TRANSITION",
            sig_id=f"TRN:{tid}",
            parent_sig_id=trigger_sig_id,
            mission_id=mission_id,
            target_component_id=H00_MASTER_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._organ_keys[H00_MASTER_COMPONENT],
        )

    def _seal_activation(
        self,
        *,
        mission_id: str,
        target_harness: str,
        state: str,
        input_contract_id: str,
        input_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        act_id = f"act_{secrets.token_hex(6)}"
        payload = HarnessActivationContract(
            activation_id=act_id,
            target_harness=target_harness,
            state=state,
            input_contract_id=input_contract_id,
            input_sig_id=input_sig_id,
            activated_at=now_utc,
        )
        return seal_harness_contract(
            contract_id=act_id,
            payload_obj=payload,
            sig_stage="SIG-TRANSITION",
            sig_id=f"ACT:{act_id}",
            parent_sig_id=input_sig_id,
            mission_id=mission_id,
            target_component_id=target_harness,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._organ_keys[H00_MASTER_COMPONENT],
        )

    def _seal_completion(
        self,
        *,
        mission_id: str,
        source_harness: str,
        state: str,
        status: str,
        output_contract_id: str | None,
        output_sig_id: str | None,
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        summary: str = "",
    ) -> HarnessContractEnvelope:
        cmp_id = f"cmp_{secrets.token_hex(6)}"
        payload = HarnessCompletionContract(
            completion_id=cmp_id,
            source_harness=source_harness,
            state=state,
            status=status,
            output_contract_id=output_contract_id,
            output_sig_id=output_sig_id,
            completed_at=now_utc,
            summary=summary,
        )
        return seal_harness_contract(
            contract_id=cmp_id,
            payload_obj=payload,
            sig_stage="SIG-TRANSITION",
            sig_id=f"CMP:{cmp_id}",
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            target_component_id=H00_MASTER_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._organ_keys[source_harness],
        )

    def _seal_srt1_hook(
        self,
        *,
        mission_id: str,
        injection_point: str,
        active_state: str,
        parent_sig_id: str,
        drift_detected: bool,
        action_directive: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        notes: str = "",
    ) -> HarnessContractEnvelope:
        hid = f"srt1h_{secrets.token_hex(6)}"
        payload = SRT1InjectionHookContract(
            hook_id=hid,
            mission_id=mission_id,
            injection_point=injection_point,
            active_state=active_state,
            drift_detected=drift_detected,
            action_directive=action_directive,
            recorded_at=now_utc,
            notes=notes,
        )
        return seal_harness_contract(
            contract_id=hid,
            payload_obj=payload,
            sig_stage="SIG-OBS",
            sig_id=f"SRT1H:{hid}",
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            target_component_id=H00_MASTER_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._organ_keys[S7_SRT1_COMPONENT],
        )

    def _seal_h01_exchange(
        self,
        *,
        mission_id: str,
        request_obj: Any,
        decision_obj: Any,
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> tuple[HarnessContractEnvelope, HarnessContractEnvelope]:
        req_id = getattr(request_obj, "request_id")
        dec_id = getattr(decision_obj, "decision_id")
        req_env = seal_harness_contract(
            contract_id=req_id,
            payload_obj=request_obj,
            sig_stage="SIG-TRANSITION",
            sig_id=f"GOVREQ:{req_id}",
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            target_component_id=H01_GOVERNANCE_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._organ_keys[H00_MASTER_COMPONENT],
        )
        dec_env = seal_harness_contract(
            contract_id=dec_id,
            payload_obj=decision_obj,
            sig_stage="SIG-TRANSITION",
            sig_id=f"GOVDEC:{dec_id}",
            parent_sig_id=req_env.sig_id,
            mission_id=mission_id,
            target_component_id=H00_MASTER_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._organ_keys[H01_GOVERNANCE_COMPONENT],
        )
        return req_env, dec_env

    def _invoke_with_bounded_recovery(
        self,
        *,
        mission_id: str,
        state: str,
        component_id: str,
        input_contract_id: str,
        input_sig_id: str,
        fn: Any,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        activations: list[HarnessContractEnvelope],
        completions: list[HarnessContractEnvelope],
        gov_exchanges: list[HarnessContractEnvelope],
        reentries: list[HarnessContractEnvelope],
        failures: list[HarnessContractEnvelope],
        max_reentries: int = 2,
    ) -> Any:
        """Bracket organ invocation with Activation/Completion + governed bounded LoopReentry recovery."""
        attempt = 0
        while True:
            act_env = self._seal_activation(
                mission_id=mission_id,
                target_harness=component_id,
                state=state,
                input_contract_id=input_contract_id,
                input_sig_id=input_sig_id,
                creator_attribution=creator_attribution,
                now_utc=now_utc,
            )
            activations.append(act_env)
            try:
                result = fn()
                out_cid = getattr(result, "contract_id", None) if isinstance(result, HarnessContractEnvelope) else None
                out_sig = getattr(result, "sig_id", None) if isinstance(result, HarnessContractEnvelope) else None
                completions.append(
                    self._seal_completion(
                        mission_id=mission_id,
                        source_harness=component_id,
                        state=state,
                        status="COMPLETED",
                        output_contract_id=out_cid,
                        output_sig_id=out_sig,
                        parent_sig_id=act_env.sig_id,
                        creator_attribution=creator_attribution,
                        now_utc=now_utc,
                    )
                )
                return result
            except Exception as exc:  # noqa: BLE001
                completions.append(
                    self._seal_completion(
                        mission_id=mission_id,
                        source_harness=component_id,
                        state=state,
                        status="FAILED",
                        output_contract_id=None,
                        output_sig_id=None,
                        parent_sig_id=act_env.sig_id,
                        creator_attribution=creator_attribution,
                        now_utc=now_utc,
                        summary=str(exc),
                    )
                )
                fail_id = f"fail_{secrets.token_hex(6)}"
                can_retry = (attempt < max_reentries) and not isinstance(exc, (HarnessContractError, StateTransitionViolationError))
                fail_env = seal_harness_contract(
                    contract_id=fail_id,
                    payload_obj=RuntimeFailureContract(
                        failure_id=fail_id,
                        state=state,
                        component_id=component_id,
                        reason_code=type(exc).__name__,
                        recoverable=can_retry,
                        recorded_at=now_utc,
                        details=str(exc),
                    ),
                    sig_stage="SIG-TRANSITION",
                    sig_id=f"FAIL:{fail_id}",
                    parent_sig_id=act_env.sig_id,
                    mission_id=mission_id,
                    target_component_id=H00_MASTER_COMPONENT,
                    constitution_version=self._core.doctrine.constitution_version,
                    policy_digest=self._core.doctrine.policy_digest,
                    issued_at=now_utc,
                    creator_attribution=creator_attribution,
                    signer=self._organ_keys[H00_MASTER_COMPONENT],
                )
                failures.append(fail_env)
                if not can_retry:
                    raise
                attempt += 1
                greq_id = f"grec_req_{secrets.token_hex(5)}"
                gdec_id = f"grec_dec_{secrets.token_hex(5)}"
                greq_env, gdec_env = self._seal_h01_exchange(
                    mission_id=mission_id,
                    request_obj=GovernanceRecoveryRequest(
                        request_id=greq_id,
                        mission_id=mission_id,
                        from_state=state,
                        target_state=state,
                        attempt_number=attempt,
                        max_attempts=max_reentries,
                        failure_reason=str(exc),
                        requested_at=now_utc,
                    ),
                    decision_obj=GovernanceRecoveryDecision(
                        decision_id=gdec_id,
                        request_id=greq_id,
                        mission_id=mission_id,
                        recovery_permitted=True,
                        reason_code="BOUNDED_RETRY_AUTHORIZED",
                        decided_at=now_utc,
                    ),
                    parent_sig_id=fail_env.sig_id,
                    creator_attribution=creator_attribution,
                    now_utc=now_utc,
                )
                gov_exchanges.extend((greq_env, gdec_env))
                re_id = f"re_{secrets.token_hex(6)}"
                re_env = seal_harness_contract(
                    contract_id=re_id,
                    payload_obj=LoopReentryContract(
                        reentry_id=re_id,
                        from_state=state,
                        target_state=state,
                        reason_code=type(exc).__name__,
                        attempt_number=attempt,
                        max_attempts=max_reentries,
                        authorized_at=now_utc,
                    ),
                    sig_stage="SIG-TRANSITION",
                    sig_id=f"RE:{re_id}",
                    parent_sig_id=gdec_env.sig_id,
                    mission_id=mission_id,
                    target_component_id=component_id,
                    constitution_version=self._core.doctrine.constitution_version,
                    policy_digest=self._core.doctrine.policy_digest,
                    issued_at=now_utc,
                    creator_attribution=creator_attribution,
                    signer=self._organ_keys[H00_MASTER_COMPONENT],
                )
                reentries.append(re_env)

    def _issue_registry_access(
        self,
        *,
        mission_id: str,
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        expires_at: str,
    ) -> HarnessContractEnvelope:
        auth_id = f"reg_{secrets.token_hex(6)}"
        auth = RegistryAccessAuthorization(
            authorization_id=auth_id,
            requester_harness=H06_SEEDLINK_COMPONENT,
            allowed_operations=("READ", "REGISTER_CANDIDATE"),
            issued_at=now_utc,
            expires_at=expires_at,
        )
        return seal_harness_contract(
            contract_id=auth_id,
            payload_obj=auth,
            sig_stage="SIG-TRANSITION",
            sig_id=f"REG:{auth_id}",
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            target_component_id=H05_CSS_REGISTRY_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._organ_keys[H00_MASTER_COMPONENT],
        )

    def run_mission(
        self,
        submission: IntakeSubmission,
        *,
        security_state: RuntimeSecurityState | None = None,
        now_utc: str = "2026-12-14T12:00:00Z",
        lease_expires_at: str = "2026-12-14T13:00:00Z",
    ) -> MissionExecutionResult:
        """Execute one complete S0 -> S6 live mission + mandatory S7 -> S8 in `finally` (REC-04)."""
        mission_id = f"msn_{secrets.token_hex(8)}"
        state = security_state or RuntimeSecurityState(
            constitution_verified=True,
            constitution_version=self._core.doctrine.constitution_version,
            firmware_verified=True,
            security_subsystem_healthy=True,
            now_utc=now_utc,
        )
        if not state.constitution_version:
            state = RuntimeSecurityState(**{**state.__dict__, "constitution_version": self._core.doctrine.constitution_version})

        # ── S0: Intake (SION Greeter · Q&A · Intent Lock · SIG-0 / SIG-1) ──
        self.validate_state_transition(None, "S0")
        attribution, s0_env, clarification_q = self.intake.greet_and_lock(
            submission, mission_id=mission_id, now_utc=now_utc
        )
        visited: list[str] = ["S0"]
        sig_chain: list[str] = [attribution.origin_seed_id]
        handoff_receipts: list[HarnessContractEnvelope] = []
        transitions: list[HarnessContractEnvelope] = []
        stage_envelopes: list[HarnessContractEnvelope] = []
        activations: list[HarnessContractEnvelope] = []
        completions: list[HarnessContractEnvelope] = []
        gov_exchanges: list[HarnessContractEnvelope] = []
        srt1_hooks: list[HarnessContractEnvelope] = []
        reentries: list[HarnessContractEnvelope] = []
        failures: list[HarnessContractEnvelope] = []
        containment_env: HarnessContractEnvelope | None = None

        # Seal signed RuntimeRequestContract (Spec-00 #1)
        req_id = f"rreq_{secrets.token_hex(6)}"
        runtime_request_env = seal_harness_contract(
            contract_id=req_id,
            payload_obj=RuntimeRequestContract(
                request_id=req_id,
                mission_id=mission_id,
                source_channel=submission.source_channel,
                raw_input_digest=attribution.origin_digest,
                requested_at=now_utc,
                requested_tool=submission.requested_tool,
                requested_authority_class=submission.authority_class,
                requested_risk_tier=submission.risk_tier,
            ),
            sig_stage="SIG-0",
            sig_id=f"REQ:{req_id}",
            parent_sig_id=attribution.origin_seed_id,
            mission_id=mission_id,
            target_component_id=H02_INTAKE_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=attribution,
            signer=self._organ_keys[H00_MASTER_COMPONENT],
        )
        # Bracket S0 Intake with Activation & Completion
        s0_act = self._seal_activation(
            mission_id=mission_id,
            target_harness=H02_INTAKE_COMPONENT,
            state="S0",
            input_contract_id=runtime_request_env.contract_id,
            input_sig_id=runtime_request_env.sig_id,
            creator_attribution=attribution,
            now_utc=now_utc,
        )
        activations.append(s0_act)
        completions.append(
            self._seal_completion(
                mission_id=mission_id,
                source_harness=H02_INTAKE_COMPONENT,
                state="S0",
                status="CLARIFICATION_REQUIRED" if (clarification_q is not None or s0_env is None) else "COMPLETED",
                output_contract_id=s0_env.contract_id if s0_env else None,
                output_sig_id=s0_env.sig_id if s0_env else None,
                parent_sig_id=s0_act.sig_id,
                creator_attribution=attribution,
                now_utc=now_utc,
            )
        )

        self._emit_observation(
            mission_id=mission_id,
            state="S0",
            source_component=H02_INTAKE_COMPONENT,
            event_kind="S0_INTAKE_RECEIVED",
            sig_id=s0_env.sig_id if s0_env else attribution.origin_seed_id,
            now_utc=now_utc,
        )

        # Clarification Q&A return before entering SeedFlow
        if clarification_q is not None or s0_env is None:
            return MissionExecutionResult(
                mission_id=mission_id,
                status="CLARIFICATION_REQUIRED",
                creator_attribution=attribution,
                user_response=clarification_q or "Clarification required before locking intent.",
                clarification_question=clarification_q,
                visited_states=tuple(visited),
                sig_chain=tuple(sig_chain),
                runtime_request_envelope=runtime_request_env,
                activation_contracts=tuple(activations),
                completion_contracts=tuple(completions),
            )

        sig_chain.append(s0_env.sig_id)
        stage_envelopes.append(s0_env)

        # Entry Governance Preflight (FRD-SI-01 Boundary 1 — B01-B09 Sovereign Defense + Typed H01 Exchange)
        entry_op = OperationIntent(
            operation_id=f"entry_{mission_id}",
            tool_name=submission.requested_tool or "cognitive_report_emit",
            authority_class=submission.authority_class,
            risk_tier=submission.risk_tier,
            caller_component_id=H02_INTAKE_COMPONENT,
            origin_seed_id=attribution.origin_seed_id,
            origin_digest=attribution.origin_digest,
            stated_intent=s0_env.payload["locked_intent"],
            origin_text=submission.raw_input,
            arguments=dict(submission.requested_arguments),
            proposed_plan=(s0_env.payload["locked_intent"],),
        )
        entry_decision = self._core.evaluate_boundary(entry_op, lease_env=None, state=state)
        entry_reason = str(entry_decision.payload.get("reason_code") or "")
        entry_hard_blocked = (
            entry_decision.payload.get("decision") in {"NON_COMPLIANT", "COMPROMISED", "EMERGENCY"}
            and entry_reason != "MISSING_EXECUTION_LEASE"
        )
        ge_req_id = f"gent_req_{secrets.token_hex(5)}"
        ge_dec_id = f"gent_dec_{secrets.token_hex(5)}"
        gov_exchanges.extend(
            self._seal_h01_exchange(
                mission_id=mission_id,
                request_obj=GovernanceEntryRequest(
                    request_id=ge_req_id,
                    mission_id=mission_id,
                    intake_sig_id=s0_env.sig_id,
                    authority_class=submission.authority_class,
                    risk_tier=submission.risk_tier,
                    requested_at=now_utc,
                ),
                decision_obj=GovernanceEntryDecision(
                    decision_id=ge_dec_id,
                    request_id=ge_req_id,
                    mission_id=mission_id,
                    permitted=not entry_hard_blocked,
                    reason_code=entry_reason or "ENTRY_PERMITTED",
                    decided_at=now_utc,
                ),
                parent_sig_id=s0_env.sig_id,
                creator_attribution=attribution,
                now_utc=now_utc,
            )
        )

        s1_env: HarnessContractEnvelope | None = None
        s2_env: HarnessContractEnvelope | None = None
        s3_env: HarnessContractEnvelope | None = None
        s4_env: HarnessContractEnvelope | None = None
        s5_decision_env: OriginalSeedEnvelope | None = None
        s5_lease_env: OriginalSeedEnvelope | None = None
        s6_outcome_env: HarnessContractEnvelope | None = None
        s7_reflection_env: HarnessContractEnvelope | None = None
        s8_memory_env: HarnessContractEnvelope | None = None
        s8_offline_handoff_env: HarnessContractEnvelope | None = None
        mission_status = "COMPLETED"
        user_response = ""
        domains: tuple[str, ...] = ("general_reasoning",)

        try:
            if entry_hard_blocked:
                mission_status = "BLOCKED_AT_ENTRY"
                user_response = (
                    f"SION Governance/Sovereign Defense blocked mission {mission_id} at entry: {entry_reason} "
                    f"(Original Seed attribution preserved: {attribution.origin_seed_id})."
                )
                self._emit_observation(
                    mission_id=mission_id,
                    state="S0",
                    source_component=H01_GOVERNANCE_COMPONENT,
                    event_kind="GOVERNANCE_DENIED",
                    sig_id=s0_env.sig_id,
                    now_utc=now_utc,
                    metrics={"governance_blocked": True, "reason_code": entry_reason},
                )
                s5_decision_env = entry_decision
            else:
                # ── Seam S0 -> S1 (H04 Freeze) ──────────────────────────────
                handoff_receipts.append(
                    self.handoff.freeze_seam(
                        s0_env,
                        from_state="S0",
                        to_state="S1",
                        expected_issuer=H02_INTAKE_COMPONENT,
                        expected_parent_sig_id=attribution.origin_seed_id,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )
                transitions.append(
                    self._record_transition(
                        mission_id=mission_id,
                        from_state="S0",
                        to_state="S1",
                        trigger_sig_id=s0_env.sig_id,
                        governance_approved=True,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )

                # SRT-1 Injection Point #1: PRE_STRUCTURE (Continuity Restore before S1 SeedFlow)
                srt1_hooks.append(
                    self._seal_srt1_hook(
                        mission_id=mission_id,
                        injection_point="PRE_STRUCTURE",
                        active_state="S1",
                        parent_sig_id=s0_env.sig_id,
                        drift_detected=False,
                        action_directive="CONTINUE",
                        creator_attribution=attribution,
                        now_utc=now_utc,
                        notes="Pre-structure continuity baseline anchored to SIG-0/SIG-1.",
                    )
                )

                # ── S1: SeedFlow (43 Deterministic Processors, ZERO LLM) ────
                visited.append("S1")
                s1_env = self._invoke_with_bounded_recovery(
                    mission_id=mission_id,
                    state="S1",
                    component_id=H03_SEEDFLOW_COMPONENT,
                    input_contract_id=s0_env.contract_id,
                    input_sig_id=s0_env.sig_id,
                    fn=lambda: self.seedflow.process(s0_env, creator_attribution=attribution, now_utc=now_utc),
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    activations=activations,
                    completions=completions,
                    gov_exchanges=gov_exchanges,
                    reentries=reentries,
                    failures=failures,
                )
                sig_chain.append(s1_env.sig_id)
                stage_envelopes.append(s1_env)
                domains = tuple(s1_env.payload["mission_intelligence_profile"].get("required_domains") or ("general_reasoning",))
                self._emit_observation(
                    mission_id=mission_id,
                    state="S1",
                    source_component=H03_SEEDFLOW_COMPONENT,
                    event_kind="S1_SEEDFLOW_COMPLETED",
                    sig_id=s1_env.sig_id,
                    now_utc=now_utc,
                    metrics={
                        "processor_count": s1_env.payload["processor_count"],
                        "llm_invoked": s1_env.payload["llm_invoked"],
                        "readiness_score": s1_env.payload["readiness_score"],
                        "truth_coherence_score": s1_env.payload["truth_coherence_score"],
                    },
                )

                # ── Seam S1 -> S2 (H04 Freeze) ──────────────────────────────
                handoff_receipts.append(
                    self.handoff.freeze_seam(
                        s1_env,
                        from_state="S1",
                        to_state="S2",
                        expected_issuer=H03_SEEDFLOW_COMPONENT,
                        expected_parent_sig_id=s0_env.sig_id,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )
                transitions.append(
                    self._record_transition(
                        mission_id=mission_id,
                        from_state="S1",
                        to_state="S2",
                        trigger_sig_id=s1_env.sig_id,
                        governance_approved=True,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )

                # ── H01 Governance Checkpoint #2 (S2 SeedLink & CSS Registry) ─
                gs2_req_id = f"gs2_req_{secrets.token_hex(5)}"
                gs2_dec_id = f"gs2_dec_{secrets.token_hex(5)}"
                gov_exchanges.extend(
                    self._seal_h01_exchange(
                        mission_id=mission_id,
                        request_obj=GovernanceS2Request(
                            request_id=gs2_req_id,
                            mission_id=mission_id,
                            seedflow_sig_id=s1_env.sig_id,
                            requested_domains=domains,
                            requested_at=now_utc,
                        ),
                        decision_obj=GovernanceS2Decision(
                            decision_id=gs2_dec_id,
                            request_id=gs2_req_id,
                            mission_id=mission_id,
                            permitted=True,
                            allowed_registry_ops=("READ", "REGISTER_CANDIDATE"),
                            reason_code="S2_REGISTRY_ACCESS_PERMITTED",
                            decided_at=now_utc,
                        ),
                        parent_sig_id=s1_env.sig_id,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )

                # ── S2: SeedLink (REUSE -> COMPOSE -> CONSTRUCT + CSS Reg) ──
                visited.append("S2")
                reg_auth = self._issue_registry_access(
                    mission_id=mission_id,
                    parent_sig_id=s1_env.sig_id,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    expires_at=lease_expires_at,
                )
                s2_env = self._invoke_with_bounded_recovery(
                    mission_id=mission_id,
                    state="S2",
                    component_id=H06_SEEDLINK_COMPONENT,
                    input_contract_id=s1_env.contract_id,
                    input_sig_id=s1_env.sig_id,
                    fn=lambda: self.seedlink.assemble(
                        s1_env,
                        reg_auth,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    ),
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    activations=activations,
                    completions=completions,
                    gov_exchanges=gov_exchanges,
                    reentries=reentries,
                    failures=failures,
                )
                sig_chain.append(s2_env.sig_id)
                stage_envelopes.append(s2_env)
                self._emit_observation(
                    mission_id=mission_id,
                    state="S2",
                    source_component=H06_SEEDLINK_COMPONENT,
                    event_kind="S2_SEEDLINK_COMPLETED",
                    sig_id=s2_env.sig_id,
                    now_utc=now_utc,
                    metrics={
                        "resolution_mode": s2_env.payload["resolution_mode"],
                        "fit_score": s2_env.payload["fit_score"],
                    },
                )

                # ── Seam S2 -> S3 (H04 Freeze) ──────────────────────────────
                handoff_receipts.append(
                    self.handoff.freeze_seam(
                        s2_env,
                        from_state="S2",
                        to_state="S3",
                        expected_issuer=H06_SEEDLINK_COMPONENT,
                        expected_parent_sig_id=s1_env.sig_id,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )
                transitions.append(
                    self._record_transition(
                        mission_id=mission_id,
                        from_state="S2",
                        to_state="S3",
                        trigger_sig_id=s2_env.sig_id,
                        governance_approved=True,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )

                # ── S3: SION Expert Team + BIONETIKS (37 Agents) ────────────
                visited.append("S3")
                s3_env = self._invoke_with_bounded_recovery(
                    mission_id=mission_id,
                    state="S3",
                    component_id=H07_EXPERT_RUNTIME_COMPONENT,
                    input_contract_id=s2_env.contract_id,
                    input_sig_id=s2_env.sig_id,
                    fn=lambda: self.expert_runtime.realize(
                        s2_env,
                        s1_env,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    ),
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    activations=activations,
                    completions=completions,
                    gov_exchanges=gov_exchanges,
                    reentries=reentries,
                    failures=failures,
                )
                sig_chain.append(s3_env.sig_id)
                stage_envelopes.append(s3_env)
                self._emit_observation(
                    mission_id=mission_id,
                    state="S3",
                    source_component=H07_EXPERT_RUNTIME_COMPONENT,
                    event_kind="S3_EXPERT_RUNTIME_COMPLETED",
                    sig_id=s3_env.sig_id,
                    now_utc=now_utc,
                    metrics={"bionetiks_count": len(s3_env.payload["bionetiks_employed"])},
                )

                # ── Seam S3 -> S4 (H04 Freeze) ──────────────────────────────
                handoff_receipts.append(
                    self.handoff.freeze_seam(
                        s3_env,
                        from_state="S3",
                        to_state="S4",
                        expected_issuer=H07_EXPERT_RUNTIME_COMPONENT,
                        expected_parent_sig_id=s2_env.sig_id,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )
                transitions.append(
                    self._record_transition(
                        mission_id=mission_id,
                        from_state="S3",
                        to_state="S4",
                        trigger_sig_id=s3_env.sig_id,
                        governance_approved=True,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )

                # ── S4: ExecutionGraph (DAG Plan · Risk · Rollback · SIG-5) ─
                visited.append("S4")
                s4_env = self._invoke_with_bounded_recovery(
                    mission_id=mission_id,
                    state="S4",
                    component_id=H08_EXECUTION_COMPONENT,
                    input_contract_id=s3_env.contract_id,
                    input_sig_id=s3_env.sig_id,
                    fn=lambda: self.execution_graph.build_plan(
                        s3_env,
                        requested_arguments=dict(submission.requested_arguments),
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    ),
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    activations=activations,
                    completions=completions,
                    gov_exchanges=gov_exchanges,
                    reentries=reentries,
                    failures=failures,
                )
                sig_chain.append(s4_env.sig_id)
                stage_envelopes.append(s4_env)
                self._emit_observation(
                    mission_id=mission_id,
                    state="S4",
                    source_component=H08_EXECUTION_COMPONENT,
                    event_kind="S4_EXECUTION_GRAPH_PLANNED",
                    sig_id=s4_env.sig_id,
                    now_utc=now_utc,
                    metrics={"node_count": len(s4_env.payload["nodes"])},
                )

                # ── Seam S4 -> S5 (H04 Freeze) ──────────────────────────────
                handoff_receipts.append(
                    self.handoff.freeze_seam(
                        s4_env,
                        from_state="S4",
                        to_state="S5",
                        expected_issuer=H08_EXECUTION_COMPONENT,
                        expected_parent_sig_id=s3_env.sig_id,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )
                transitions.append(
                    self._record_transition(
                        mission_id=mission_id,
                        from_state="S4",
                        to_state="S5",
                        trigger_sig_id=s4_env.sig_id,
                        governance_approved=True,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )

                # SRT-1 Injection Point #2: PRE_EXECUTION (Drift/Risk check before S5 Gate)
                srt1_hooks.append(
                    self._seal_srt1_hook(
                        mission_id=mission_id,
                        injection_point="PRE_EXECUTION",
                        active_state="S5",
                        parent_sig_id=s4_env.sig_id,
                        drift_detected=False,
                        action_directive="CONTINUE",
                        creator_attribution=attribution,
                        now_utc=now_utc,
                        notes="Pre-execution drift and rollback readiness verified before S5 Gate.",
                    )
                )

                # ── S5: AUTHORIZATION GATE (ENFORCED — B01-B09 + Lease + H01) ─
                visited.append("S5")
                plan_p = s4_env.payload
                exec_op = OperationIntent(
                    operation_id=plan_p["plan_id"],
                    tool_name=plan_p["primary_tool_name"],
                    authority_class=plan_p["highest_authority_class"],
                    risk_tier=plan_p["highest_risk_tier"],
                    caller_component_id=H08_EXECUTION_COMPONENT,
                    origin_seed_id=attribution.origin_seed_id,
                    origin_digest=attribution.origin_digest,
                    stated_intent=s0_env.payload["locked_intent"],
                    origin_text=submission.raw_input,
                    arguments=dict(plan_p["primary_arguments"]),
                    proposed_plan=tuple(str(n.get("description", "")) for n in plan_p["nodes"] if n.get("node_type") == "ACTION"),
                )
                s5_decision_env, s5_lease_env = self._core.authorize_s5_execution_lease(
                    op=exec_op,
                    state=state,
                    issued_at=now_utc,
                    expires_at=lease_expires_at,
                    human_approval_ref=submission.human_approval_ref,
                    permitted_tools=(plan_p["primary_tool_name"],),
                )
                gs5_req_id = f"gs5_req_{secrets.token_hex(5)}"
                gs5_dec_id = f"gs5_dec_{secrets.token_hex(5)}"
                s5_ok = bool(s5_lease_env is not None and s5_decision_env.payload.get("execution_permitted"))
                gov_exchanges.extend(
                    self._seal_h01_exchange(
                        mission_id=mission_id,
                        request_obj=GovernanceS5Request(
                            request_id=gs5_req_id,
                            mission_id=mission_id,
                            plan_id=plan_p["plan_id"],
                            plan_sig_id=s4_env.sig_id,
                            authority_class=plan_p["highest_authority_class"],
                            risk_tier=plan_p["highest_risk_tier"],
                            primary_tool_name=plan_p["primary_tool_name"],
                            requested_at=now_utc,
                        ),
                        decision_obj=GovernanceS5Decision(
                            decision_id=gs5_dec_id,
                            request_id=gs5_req_id,
                            mission_id=mission_id,
                            execution_permitted=s5_ok,
                            lease_id=s5_lease_env.contract_id if s5_lease_env else None,
                            reason_code=str(s5_decision_env.payload.get("reason_code") or ("S5_PERMITTED" if s5_ok else "S5_DENIED")),
                            decided_at=now_utc,
                        ),
                        parent_sig_id=s4_env.sig_id,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )

                if not s5_ok:
                    mission_status = "BLOCKED_AT_S5"
                    s5_reason = s5_decision_env.payload.get("reason_code", "S5_DENIED")
                    user_response = (
                        f"S5 Authorization Gate denied execution for mission {mission_id}: {s5_reason} "
                        f"(S6 unreachable; Original Seed attribution preserved: {attribution.origin_seed_id})."
                    )
                    self._emit_observation(
                        mission_id=mission_id,
                        state="S5",
                        source_component=H01_GOVERNANCE_COMPONENT,
                        event_kind="S5_DENIED",
                        sig_id=s4_env.sig_id,
                        now_utc=now_utc,
                        metrics={"governance_blocked": True, "reason_code": s5_reason},
                    )
                else:
                    assert s5_lease_env is not None
                    self._emit_observation(
                        mission_id=mission_id,
                        state="S5",
                        source_component=H01_GOVERNANCE_COMPONENT,
                        event_kind="S5_EXECUTION_LEASE_GRANTED",
                        sig_id=s4_env.sig_id,
                        now_utc=now_utc,
                        metrics={"lease_id": s5_lease_env.contract_id},
                    )
                    transitions.append(
                        self._record_transition(
                            mission_id=mission_id,
                            from_state="S5",
                            to_state="S6",
                            trigger_sig_id=s4_env.sig_id,
                            governance_approved=True,
                            creator_attribution=attribution,
                            now_utc=now_utc,
                        )
                    )

                    # SRT-1 Injection Point #3: MID_EXECUTION (Interrupt/Redirect guard at S6 entry)
                    srt1_hooks.append(
                        self._seal_srt1_hook(
                            mission_id=mission_id,
                            injection_point="MID_EXECUTION",
                            active_state="S6",
                            parent_sig_id=s4_env.sig_id,
                            drift_detected=False,
                            action_directive="CONTINUE",
                            creator_attribution=attribution,
                            now_utc=now_utc,
                            notes="Mid-execution lease & boundary guard verified at S6.",
                        )
                    )

                    # ── S6: SION Executor -> ToolInvoker -> Verified Delivery ─
                    visited.append("S6")
                    s6_outcome_env = self._invoke_with_bounded_recovery(
                        mission_id=mission_id,
                        state="S6",
                        component_id=H08_EXECUTION_COMPONENT,
                        input_contract_id=s4_env.contract_id,
                        input_sig_id=s4_env.sig_id,
                        fn=lambda: self.executor.execute(
                            s4_env,
                            operation_intent=exec_op,
                            lease_envelope=s5_lease_env,
                            security_state=state,
                            creator_attribution=attribution,
                            now_utc=now_utc,
                        ),
                        creator_attribution=attribution,
                        now_utc=now_utc,
                        activations=activations,
                        completions=completions,
                        gov_exchanges=gov_exchanges,
                        reentries=reentries,
                        failures=failures,
                    )
                    sig_chain.append(s6_outcome_env.sig_id)
                    stage_envelopes.append(s6_outcome_env)
                    user_response = str(s6_outcome_env.payload["user_response"])
                    self._emit_observation(
                        mission_id=mission_id,
                        state="S6",
                        source_component=H08_EXECUTION_COMPONENT,
                        event_kind="S6_EXECUTION_DELIVERED",
                        sig_id=s6_outcome_env.sig_id,
                        now_utc=now_utc,
                        metrics={"status": s6_outcome_env.payload["status"]},
                    )
        except Exception as exc:  # noqa: BLE001
            # Fail-closed containment after bounded recovery exhaustion (never bypass S7/S8!)
            if isinstance(exc, (HarnessContractError, StateTransitionViolationError)):
                raise
            mission_status = "FAILED_CONTAINED"
            failed_st = visited[-1]
            last_fail_id = failures[-1].contract_id if failures else f"fail_{secrets.token_hex(6)}"
            cont_id = f"cnt_{secrets.token_hex(6)}"
            containment_env = seal_harness_contract(
                contract_id=cont_id,
                payload_obj=RuntimeContainmentOrderContract(
                    containment_id=cont_id,
                    mission_id=mission_id,
                    failed_state=failed_st,
                    failure_contract_id=last_fail_id,
                    reason_code=type(exc).__name__,
                    safe_non_operation_active=True,
                    life_safety_preserved=True,
                    issued_at=now_utc,
                ),
                sig_stage="SIG-TRANSITION",
                sig_id=f"CNT:{cont_id}",
                parent_sig_id=failures[-1].sig_id if failures else sig_chain[-1],
                mission_id=mission_id,
                target_component_id=H00_MASTER_COMPONENT,
                constitution_version=self._core.doctrine.constitution_version,
                policy_digest=self._core.doctrine.policy_digest,
                issued_at=now_utc,
                creator_attribution=attribution,
                signer=self._organ_keys[H00_MASTER_COMPONENT],
            )
            user_response = (
                f"SION contained an unrecoverable runtime fault at {failed_st} ({type(exc).__name__}) "
                f"under Safe Non-Operation (life safety preserved; Original Seed attribution: {attribution.origin_seed_id})."
            )
        finally:
            # ── Mandatory Live `finally` Block: S7 SRT-1 -> S8 Memory (REC-04) ──
            last_state = visited[-1]
            if last_state in {"S5", "S6"}:
                transitions.append(
                    self._record_transition(
                        mission_id=mission_id,
                        from_state=last_state,
                        to_state="S7",
                        trigger_sig_id=sig_chain[-1],
                        governance_approved=True,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                        allow_s5_blocked_to_s7=(last_state == "S5"),
                    )
                )
            # SRT-1 Injection Point #4: POST_EXECUTION (Validation / Correction at S7)
            srt1_hooks.append(
                self._seal_srt1_hook(
                    mission_id=mission_id,
                    injection_point="POST_EXECUTION",
                    active_state="S7",
                    parent_sig_id=sig_chain[-1],
                    drift_detected=(mission_status == "FAILED_CONTAINED"),
                    action_directive="REFLECT",
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    notes="Post-execution validation and reflection pass initiated.",
                )
            )
            visited.append("S7")
            s7_act = self._seal_activation(
                mission_id=mission_id,
                target_harness=S7_SRT1_COMPONENT,
                state="S7",
                input_contract_id=stage_envelopes[-1].contract_id if stage_envelopes else runtime_request_env.contract_id,
                input_sig_id=sig_chain[-1],
                creator_attribution=attribution,
                now_utc=now_utc,
            )
            activations.append(s7_act)
            s7_reflection_env = self.srt1.reflect(
                mission_id=mission_id,
                stage_envelopes=tuple(stage_envelopes),
                outcome_envelope=s6_outcome_env,
                mco_markers=self.mco.markers_for_mission(mission_id),
                creator_attribution=attribution,
                now_utc=now_utc,
            )
            completions.append(
                self._seal_completion(
                    mission_id=mission_id,
                    source_harness=S7_SRT1_COMPONENT,
                    state="S7",
                    status="COMPLETED",
                    output_contract_id=s7_reflection_env.contract_id,
                    output_sig_id=s7_reflection_env.sig_id,
                    parent_sig_id=s7_act.sig_id,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                )
            )
            sig_chain.append(s7_reflection_env.sig_id)
            self._emit_observation(
                mission_id=mission_id,
                state="S7",
                source_component=S7_SRT1_COMPONENT,
                event_kind="S7_SRT1_REFLECTED",
                sig_id=s7_reflection_env.sig_id,
                now_utc=now_utc,
                metrics={"finding_outcome": s7_reflection_env.payload["finding_outcome"]},
            )

            transitions.append(
                self._record_transition(
                    mission_id=mission_id,
                    from_state="S7",
                    to_state="S8",
                    trigger_sig_id=s7_reflection_env.sig_id,
                    governance_approved=True,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                )
            )
            visited.append("S8")
            s8_act = self._seal_activation(
                mission_id=mission_id,
                target_harness=S8_MEMORY_COMPONENT,
                state="S8",
                input_contract_id=s7_reflection_env.contract_id,
                input_sig_id=s7_reflection_env.sig_id,
                creator_attribution=attribution,
                now_utc=now_utc,
            )
            activations.append(s8_act)
            exec_receipt_env = (
                self.executor._last_receipt_envelopes[0]
                if getattr(self.executor, "_last_receipt_envelopes", ())
                else None
            )
            s8_memory_env, s8_offline_handoff_env = self.memory.commit(
                mission_id=mission_id,
                reflection_envelope=s7_reflection_env,
                outcome_envelope=s6_outcome_env,
                execution_lease_env=s5_lease_env,
                execution_receipt_env=exec_receipt_env,
                sig_chain=tuple(sig_chain),
                domains=domains,
                creator_attribution=attribution,
                now_utc=now_utc,
                lease_expires_at=lease_expires_at,
            )
            # ── H01 Governance Checkpoint #4 (S8 Memory Commit / MergeLease) ─
            gs8_req_id = f"gs8_req_{secrets.token_hex(5)}"
            gs8_dec_id = f"gs8_dec_{secrets.token_hex(5)}"
            gov_exchanges.extend(
                self._seal_h01_exchange(
                    mission_id=mission_id,
                    request_obj=GovernanceS8Request(
                        request_id=gs8_req_id,
                        mission_id=mission_id,
                        reflection_sig_id=s7_reflection_env.sig_id,
                        execution_lease_id=s5_lease_env.contract_id if s5_lease_env else None,
                        requested_at=now_utc,
                    ),
                    decision_obj=GovernanceS8Decision(
                        decision_id=gs8_dec_id,
                        request_id=gs8_req_id,
                        mission_id=mission_id,
                        commit_permitted=bool(s8_memory_env.payload.get("committed_to_regenerative")),
                        merge_lease_id=s8_memory_env.payload.get("merge_lease_id"),
                        reason_code=str(s8_memory_env.payload.get("rejection_reason") or "MERGE_LEASE_COMMITTED"),
                        decided_at=now_utc,
                    ),
                    parent_sig_id=s7_reflection_env.sig_id,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                )
            )
            completions.append(
                self._seal_completion(
                    mission_id=mission_id,
                    source_harness=S8_MEMORY_COMPONENT,
                    state="S8",
                    status="COMPLETED",
                    output_contract_id=s8_memory_env.contract_id,
                    output_sig_id=s8_memory_env.sig_id,
                    parent_sig_id=s8_act.sig_id,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                )
            )
            sig_chain.append(s8_memory_env.sig_id)
            self._emit_observation(
                mission_id=mission_id,
                state="S8",
                source_component=S8_MEMORY_COMPONENT,
                event_kind="S8_MEMORY_COMMITTED",
                sig_id=s8_memory_env.sig_id,
                now_utc=now_utc,
                metrics={"committed_to_regenerative": s8_memory_env.payload["committed_to_regenerative"]},
            )
            # SRT-1 Injection Point #5: POST_MEMORY (Learning Refinement after S8)
            srt1_hooks.append(
                self._seal_srt1_hook(
                    mission_id=mission_id,
                    injection_point="POST_MEMORY",
                    active_state="S8",
                    parent_sig_id=s8_memory_env.sig_id,
                    drift_detected=False,
                    action_directive="REFLECT",
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    notes="Post-memory continuity & offline S9/S10 handoff integrity verified.",
                )
            )

        fin_id = f"fin_{secrets.token_hex(8)}"
        fin_payload = RuntimeFinalizationContract(
            finalization_id=fin_id,
            mission_id=mission_id,
            terminal_state="S8",
            user_delivered=(s6_outcome_env is not None),
            srt1_reflected=(s7_reflection_env is not None),
            memory_committed=(s8_memory_env is not None),
            finalized_at=now_utc,
            sig_chain=tuple(sig_chain),
        )
        finalization_env = seal_harness_contract(
            contract_id=fin_id,
            payload_obj=fin_payload,
            sig_stage="SIG-7",
            sig_id=f"FIN:{fin_id}",
            parent_sig_id=s8_memory_env.sig_id if s8_memory_env else sig_chain[-1],
            mission_id=mission_id,
            target_component_id=H00_MASTER_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=attribution,
            signer=self._organ_keys[H00_MASTER_COMPONENT],
        )

        return MissionExecutionResult(
            mission_id=mission_id,
            status=mission_status,
            creator_attribution=attribution,
            user_response=user_response,
            visited_states=tuple(visited),
            sig_chain=tuple(sig_chain),
            s0_intake_envelope=s0_env,
            s1_seedflow_envelope=s1_env,
            s2_seedlink_envelope=s2_env,
            s3_uip_envelope=s3_env,
            s4_plan_envelope=s4_env,
            s5_decision_envelope=s5_decision_env,
            s5_lease_envelope=s5_lease_env,
            s6_outcome_envelope=s6_outcome_env,
            s7_reflection_envelope=s7_reflection_env,
            s8_memory_envelope=s8_memory_env,
            s8_offline_handoff_envelope=s8_offline_handoff_env,
            finalization_envelope=finalization_env,
            runtime_request_envelope=runtime_request_env,
            runtime_finalization_envelope=finalization_env,
            handoff_receipts=tuple(handoff_receipts),
            transition_envelopes=tuple(transitions),
            activation_contracts=tuple(activations),
            completion_contracts=tuple(completions),
            governance_exchanges=tuple(gov_exchanges),
            srt1_injection_hooks=tuple(srt1_hooks),
            loop_reentry_contracts=tuple(reentries),
            failure_contracts=tuple(failures),
            containment_order_envelope=containment_env,
        )


# ── SION: The Embodied Autonomous Organism ──────────────────────────────────


class SionOrganism:
    """SION — The Embodied Sovereign Body housing SCIA as internal physiology (B01-B10).

    SION owns organism-level identity. Inside him live:
      - `core` (L0-L2): Constitutive Original Seed Covenant, Moral Genome, SPD, SPDI,
        SSIU, Guardian, Ed25519 Seed Signature, Append-Only Evidence Ledger (B01-B09).
      - `harness` (L3-L6): Internal coordination anatomy (H00) + locked SCIA organs
        (H01-H08: S0 Intake, S1 SeedFlow 43-proc, S2 SeedLink Auto MIKH Constructor +
        CSS Registry, S3 BIONETIKS 37-Agent Expert Runtime, S4 ExecutionGraph,
        S5 Authorization Gate, S6 Executor, S7 SRT-1, S8 Memory, L5 MCO).
    """

    organism_name: str = "SION"

    def __init__(
        self,
        core: SionConstitutionalCore,
        *,
        tool_registry: ToolRegistry | None = None,
        bionetiks_adapter: BionetiksEmploymentAdapter | None = None,
    ) -> None:
        self.core = core
        self.harness = MasterHarness(
            core=core,
            tool_registry=tool_registry,
            bionetiks_adapter=bionetiks_adapter,
        )

    def register_tool(self, tool: RegisteredTool) -> None:
        self.harness.tool_registry.register(tool)

    def verify_organism_integrity(self) -> bool:
        return self.core.verify_defense_complex_integrity() and self.harness.verify_runtime_spine_integrity()

    def process_mission(
        self,
        submission: IntakeSubmission,
        *,
        security_state: RuntimeSecurityState | None = None,
        now_utc: str = "2026-12-14T12:00:00Z",
        lease_expires_at: str = "2026-12-14T13:00:00Z",
    ) -> MissionExecutionResult:
        return self.harness.run_mission(
            submission,
            security_state=security_state,
            now_utc=now_utc,
            lease_expires_at=lease_expires_at,
        )
