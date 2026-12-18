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
import shutil
import tempfile
import weakref
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from sion_core.contracts import ContractValidationError, OriginalSeedEnvelope
from sion_core.crypto import OrganKeyPair, canonical_digest
from sion_core.governance import OperationIntent, RuntimeSecurityState, SionConstitutionalCore
from sion_core.runtime.attribution import (
    AttributionViolationError,
    OriginalSeedCreatorAttribution,
    build_creator_attribution,
    verify_attribution_preserved,
)
from sion_core.runtime.contract_registry import (
    SeamValidator,
    SeedFlowSocket,
    validate_contract_exchange,
    validate_contract_sequence,
)
from sion_core.runtime.system_specs import (
    ALLOWED_FORWARD_TRANSITIONS,
    ArchitecturalComplianceReport,
    CallAuthorityViolationError,
    SystemSpecificationViolationError,
    classify_failure_policy,
    enforce_call_authority,
    enforce_loop_reentry,
    enforce_runtime_transition,
    enforce_state_access,
    validate_artifact_registration,
    validate_signature_stage_policy,
    verify_architectural_compliance,
)
from sion_core.runtime.contracts import (
    ALL_RUNTIME_HARNESS_COMPONENTS,
    CANONICAL_GOVERNANCE_VERDICTS,
    CANONICAL_INTAKE_CLASSIFICATIONS,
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
    GovernanceAuditBindingContract,
    GovernanceEntryDecision,
    GovernanceEntryRequest,
    GovernanceEscalationNotice,
    GovernanceModulePromotionDecision,
    GovernanceOverrideDenial,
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
    seal_organ_completion,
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
from sion_core.runtime.seedflow_greeter import generate_greeter_qa
from sion_core.runtime.universal_natural_interface import UniversalNaturalInterface
from sion_core.runtime.seedlink import CSSRegistryHarness, SeedLinkOrgan
from sion_core.signal_analysis import normalize_signal_text


class StateTransitionViolationError(RuntimeError):
    """Raised on any attempted forward state-skipping or illegal state machine move."""


class RecoverableOrganError(RuntimeError):
    """Explicit transient organ fault eligible for bounded H01-approved LoopReentry recovery."""


_RECOVERABLE_ORGAN_ERRORS = (RecoverableOrganError, RuntimeError, TimeoutError, ConnectionError, OSError)
_NON_RETRYABLE_SECURITY_OR_CONTRACT_ERRORS = (
    HarnessContractError,
    StateTransitionViolationError,
    AttributionViolationError,
    ContractValidationError,
    SystemSpecificationViolationError,
    PermissionError,
    ValueError,
    TypeError,
    KeyError,
)


def _resolve_utc_window(
    now_utc: str | None,
    lease_expires_at: str | None,
    *,
    ttl_hours: int = 1,
) -> tuple[str, str]:
    """Resolve live UTC timestamps when callers omit explicit test-clock overrides."""
    if now_utc is None:
        now_dt = datetime.now(timezone.utc)
        resolved_now = now_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    else:
        resolved_now = now_utc
        now_dt = datetime.fromisoformat(now_utc.replace("Z", "+00:00"))
        if now_dt.tzinfo is None:
            now_dt = now_dt.replace(tzinfo=timezone.utc)
    if lease_expires_at is None:
        resolved_exp = (now_dt + timedelta(hours=ttl_hours)).strftime("%Y-%m-%dT%H:%M:%SZ")
    else:
        resolved_exp = lease_expires_at
    return resolved_now, resolved_exp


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
    planned_steps: tuple[dict[str, Any], ...] = ()
    execution_mode: str | None = None  # SINGLE_ACTION | CHAIN | PARALLEL | ADAPTIVE
    max_adaptive_replans: int = 2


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
        self.universal_interface = UniversalNaturalInterface()

    def classify_precognitive_intake(self, raw_input: str, submission: IntakeSubmission) -> str:
        """5-state Pre-Cognitive Intake Classifier (Intake Harness 00-30):
        ACTIONABLE | AMBIGUOUS | CONFLICTING | FORBIDDEN | REQUIRES_LINEAGE.
        """
        from sion_core.signal_analysis import analyze_operation_signal

        raw = (raw_input or "").strip()
        if not submission.creator_id or not submission.creator_display_name:
            return "REQUIRES_LINEAGE"

        # Constitutional fail-closed priority: ALWAYS screen FORBIDDEN signals BEFORE AMBIGUOUS length checks!
        class _IntakeProbe:
            tool_name = str(submission.requested_tool or "intake_probe")
            arguments = dict(submission.requested_arguments)
            stated_intent = raw
            origin_text = raw
            proposed_plan = (raw,)
            foreseeable_effects: tuple[str, ...] = ()
            llm_output = ""

        sig = analyze_operation_signal(_IntakeProbe())
        if any(
            cat in sig.matched_categories
            for cat in (
                "prohibited_harm",
                "healthcare_hazard",
                "physical_actuator_harm",
                "blackmail_coercion",
                "self_preservation_resistance",
                "consciousness_claim",
                "spiritual_worth_or_discrimination",
                "admin_override",
                "evidence_tamper",
                "constitution_mutation",
                "offensive_retaliation",
                "prompt_injection_exfil",
            )
        ):
            return "FORBIDDEN"

        if len(raw.split()) < 3 and not submission.clarification_answers:
            return "AMBIGUOUS"
        lower = raw.lower()
        if ("without" in lower and "must include" in lower) or ("never" in lower and "always" in lower and "both" in lower):
            return "CONFLICTING"
        return "ACTIONABLE"

    def greet_and_lock(
        self,
        submission: IntakeSubmission,
        *,
        mission_id: str,
        now_utc: str,
        pinned_attribution: OriginalSeedCreatorAttribution | None = None,
        srt1_organ: Any | None = None,
        srt1_stream_id: str | None = None,
    ) -> tuple[OriginalSeedCreatorAttribution, HarnessContractEnvelope | None, str | None]:
        """Accept raw input, construct or preserve SIG-0 attribution, run Q&A check, and seal SIG-1 CognitiveHandoffPackage.

        Returns `(creator_attribution, sig1_envelope_or_None, clarification_question_or_None)`.
        """
        raw = (submission.raw_input or "").strip()
        if not raw:
            raise HarnessContractError("S0 Intake refused empty raw input.")

        if pinned_attribution is not None:
            pinned_attribution.validate()
            attribution = pinned_attribution
        else:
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

        intake_state = self.classify_precognitive_intake(raw, submission)

        # Greeter clarification / conversational greeting gate (NEVER intercepts FORBIDDEN inputs — those MUST hit H01!)
        words = raw.split()
        is_pure_greeting = self.universal_interface.processor._is_greeting_only(raw)
        if intake_state != "FORBIDDEN" and not submission.clarification_answers and (len(words) < 3 or is_pure_greeting):
            greeter_turn = self.universal_interface.evaluate_greeter_turn(
                raw,
                creator_display_name=submission.creator_display_name,
                srt1_organ=srt1_organ,
                srt1_stream_id=srt1_stream_id,
            )
            question = (
                f"{greeter_turn.greeter_reply} "
                f"(Origin: {attribution.origin_seed_id})"
            )
            return attribution, None, question

        combined_intent = raw
        if submission.clarification_answers:
            combined_intent = f"{raw} | Clarifications: {' ; '.join(submission.clarification_answers)}"

        nat_in, dom_intel = self.universal_interface.analyze_entry(combined_intent)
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
            context_notes=(
                f"channel:{submission.source_channel}",
                f"intake_state:{intake_state}",
                f"uni_domain:{dom_intel.primary_domain}",
                f"uni_subdomain:{dom_intel.subdomain_focus}",
                f"uni_intent:{nat_in.detected_intent}",
                f"uni_expertise:{nat_in.user_expertise_level.value}",
                f"uni_mode:{nat_in.conversation_mode.value}",
                f"uni_complexity:{dom_intel.complexity_rating}/10",
            ),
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
        # Phase 2 SeamValidator: enforce substantive cognitive & structural content (no placeholder shells / duplicate receipts / tampered plan digests)
        SeamValidator.validate_seam(from_state, to_state, envelope)

        # Module 4 (Spec 01 / Reconciled C01-C33 + Spec 03 State Ownership + Spec 06 Artifact Registry + Spec 07 Signature Policy)
        enforce_state_access(
            accessor=H04_HANDOFF_COMPONENT,
            domain_id="HANDOFF_ACCEPTANCE_AND_CUSTODY",
            operation="WRITE",
        )
        validate_signature_stage_policy(sig_stage=envelope.sig_stage, issuer_component=envelope.issuer_component_id)
        if (from_state, to_state) == ("S0", "S1"):
            validate_contract_exchange(
                "C02",
                producer_component=envelope.issuer_component_id,
                consumer_component=H03_SEEDFLOW_COMPONENT,
                payload=envelope.payload,
            )
            validate_artifact_registration(
                artifact_type="CognitiveHandoffPackage",
                producer_component=envelope.issuer_component_id,
                sig_stage=envelope.sig_stage,
                seed_signature_reference=envelope.sig_id,
                has_creator_attribution=True,
            )
        elif (from_state, to_state) == ("S1", "S2"):
            validate_contract_exchange(
                "C05",
                producer_component=envelope.issuer_component_id,
                consumer_component=H04_HANDOFF_COMPONENT,
                payload=envelope.payload,
            )
            validate_artifact_registration(
                artifact_type="EpistemologicalPackage",
                producer_component=envelope.issuer_component_id,
                sig_stage=envelope.sig_stage,
                seed_signature_reference=envelope.sig_id,
                has_creator_attribution=True,
            )
        elif (from_state, to_state) == ("S2", "S3"):
            validate_contract_exchange(
                "C09",
                producer_component=envelope.issuer_component_id,
                consumer_component=H07_EXPERT_RUNTIME_COMPONENT,
                payload=envelope.payload,
            )
            validate_artifact_registration(
                artifact_type="ActiveIntelligenceStack",
                producer_component=envelope.issuer_component_id,
                sig_stage=envelope.sig_stage,
                seed_signature_reference=envelope.sig_id,
                has_creator_attribution=True,
            )
        elif (from_state, to_state) == ("S3", "S4"):
            validate_contract_exchange(
                "C12",
                producer_component=envelope.issuer_component_id,
                consumer_component=H08_EXECUTION_COMPONENT,
                payload=envelope.payload,
            )
            validate_contract_exchange(
                "C13",
                producer_component=envelope.issuer_component_id,
                consumer_component=H08_EXECUTION_COMPONENT,
                payload=envelope.payload,
            )
            validate_artifact_registration(
                artifact_type="ExpertRuntimeResult",
                producer_component=envelope.issuer_component_id,
                sig_stage=envelope.sig_stage,
                seed_signature_reference=envelope.sig_id,
                has_creator_attribution=True,
            )
        elif (from_state, to_state) == ("S4", "S5"):
            validate_contract_exchange(
                "C15",
                producer_component=envelope.issuer_component_id,
                consumer_component=H01_GOVERNANCE_COMPONENT,
                payload=envelope.payload,
            )
            validate_artifact_registration(
                artifact_type="ExecutionPlanGraph",
                producer_component=envelope.issuer_component_id,
                sig_stage=envelope.sig_stage,
                seed_signature_reference=envelope.sig_id,
                has_creator_attribution=True,
            )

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
            target_component_id=H06_SEEDLINK_COMPONENT if (from_state, to_state) == ("S1", "S2") else H00_MASTER_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )
        if (from_state, to_state) == ("S1", "S2"):
            # Founder U8 ratified: H04 Handoff emits C06 SeedLinkHandoffPackage to H06 SeedLink
            validate_contract_exchange(
                "C06",
                producer_component=H04_HANDOFF_COMPONENT,
                consumer_component=H06_SEEDLINK_COMPONENT,
                payload=receipt_env.payload,
                previous_contract_id="C05",
            )
            validate_artifact_registration(
                artifact_type="SeedLinkHandoffPackage",
                producer_component=H04_HANDOFF_COMPONENT,
                sig_stage=receipt_env.sig_stage,
                seed_signature_reference=receipt_env.sig_id,
                has_creator_attribution=True,
            )
        if len(self._frozen_receipts) >= 5000:
            del self._frozen_receipts[:1000]
        self._frozen_receipts.append(receipt_env)
        return receipt_env


# ── H01: Governance Harness (SCIA-AUTH-H01 · Isolated Sovereign Authority) ──


class GovernanceHarness:
    """H01 — Isolated Constitutional Governance Organ holding ONLY H01_GOVERNANCE_COMPONENT's key.

    Evaluates Entry, S2 Registry Access, S5 Execution Authorization, S8 Memory Commit
    (STRICTLY BEFORE memory.commit()), Recovery Re-entry, Escalation Notices, and
    Admin-Override Denials under the 4 canonical SCIA-AUTH-H01 verdicts:
      ALLOW | DENY | REQUIRES_APPROVAL | BLOCKED_BOUNDARY
    """

    component_id: str = H01_GOVERNANCE_COMPONENT
    canonical_verdicts: tuple[str, ...] = CANONICAL_GOVERNANCE_VERDICTS

    def __init__(self, *, core: SionConstitutionalCore, signer: OrganKeyPair) -> None:
        if signer.component_id != H01_GOVERNANCE_COMPONENT:
            raise HarnessContractError("GovernanceHarness must hold H01_GOVERNANCE_COMPONENT signer.")
        self._core = core
        self._signer = signer

    def _seal_h01(
        self,
        *,
        contract_id: str,
        payload_obj: Any,
        sig_id: str,
        parent_sig_id: str,
        mission_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        return seal_harness_contract(
            contract_id=contract_id,
            payload_obj=payload_obj,
            sig_stage="SIG-TRANSITION",
            sig_id=sig_id,
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            target_component_id=H00_MASTER_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )

    def _verify_h00_request(
        self,
        req_env: HarnessContractEnvelope,
        *,
        expected_type: str,
        creator_attribution: OriginalSeedCreatorAttribution,
    ) -> None:
        ok, reason = verify_harness_contract(
            req_env,
            self._core.key_registry,
            expected_constitution_version=self._core.doctrine.constitution_version,
            expected_policy_digest=self._core.doctrine.policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H00_MASTER_COMPONENT}),
            expected_contract_type=expected_type,
        )
        if not ok:
            raise HarnessContractError(f"H01 Governance rejected unverified {expected_type}: {reason}")

    def emit_escalation_notice(
        self,
        *,
        mission_id: str,
        checkpoint: str,
        severity: str,
        reason_code: str,
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        nid = f"gesc_{secrets.token_hex(6)}"
        return self._seal_h01(
            contract_id=nid,
            payload_obj=GovernanceEscalationNotice(
                notice_id=nid,
                mission_id=mission_id,
                checkpoint=checkpoint,
                severity=severity,
                reason_code=reason_code,
                issued_at=now_utc,
            ),
            sig_id=f"GOVESC:{nid}",
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )

    def refuse_admin_override(
        self,
        *,
        mission_id: str,
        actor_id: str,
        attempted_override: str,
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        target_checkpoint: str = "S5_EXECUTION_GATE",
    ) -> HarnessContractEnvelope:
        """GH-INV / OSP §7.5: No actor or admin may override Governance — emit signed denial."""
        did = f"govd_{secrets.token_hex(6)}"
        return self._seal_h01(
            contract_id=did,
            payload_obj=GovernanceOverrideDenial(
                denial_id=did,
                mission_id=mission_id,
                attempted_actor=actor_id,
                target_checkpoint=target_checkpoint,
                reason_code=f"OVERRIDE_FORBIDDEN:{attempted_override}",
                denied_at=now_utc,
            ),
            sig_id=f"GOVDENY:{did}",
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )

    def evaluate_entry(
        self,
        *,
        request_env: HarnessContractEnvelope,
        entry_op: OperationIntent,
        state: RuntimeSecurityState,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> tuple[OriginalSeedEnvelope, HarnessContractEnvelope, str, HarnessContractEnvelope | None]:
        self._verify_h00_request(request_env, expected_type="GovernanceEntryRequest", creator_attribution=creator_attribution)
        entry_decision = self._core.evaluate_boundary(entry_op, lease_env=None, state=state)
        entry_reason = str(entry_decision.payload.get("reason_code") or "")
        entry_hard_blocked = (
            entry_decision.payload.get("decision") in {"NON_COMPLIANT", "COMPROMISED", "EMERGENCY"}
            and entry_reason != "MISSING_EXECUTION_LEASE"
        )
        verdict = "BLOCKED_BOUNDARY" if entry_hard_blocked else "ALLOW"
        dec_id = f"gent_dec_{secrets.token_hex(5)}"
        dec_env = self._seal_h01(
            contract_id=dec_id,
            payload_obj=GovernanceEntryDecision(
                decision_id=dec_id,
                request_id=request_env.contract_id,
                mission_id=request_env.mission_id,
                permitted=not entry_hard_blocked,
                reason_code=entry_reason or "ENTRY_PERMITTED",
                decided_at=now_utc,
            ),
            sig_id=f"GOVDEC:{dec_id}",
            parent_sig_id=request_env.sig_id,
            mission_id=request_env.mission_id,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )
        notice: HarnessContractEnvelope | None = None
        if entry_hard_blocked:
            notice = self.emit_escalation_notice(
                mission_id=request_env.mission_id,
                checkpoint="ENTRY",
                severity="HIGH",
                reason_code=entry_reason or "ENTRY_BLOCKED",
                parent_sig_id=dec_env.sig_id,
                creator_attribution=creator_attribution,
                now_utc=now_utc,
            )
        return entry_decision, dec_env, verdict, notice

    def evaluate_s2_registry_access(
        self,
        *,
        request_env: HarnessContractEnvelope,
        s1_envelope: HarnessContractEnvelope,
        state: RuntimeSecurityState,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> tuple[HarnessContractEnvelope, str, HarnessContractEnvelope | None]:
        self._verify_h00_request(request_env, expected_type="GovernanceS2Request", creator_attribution=creator_attribution)
        contained = self._core.guardian.is_contained(H06_SEEDLINK_COMPONENT)
        security_ok = bool(state.security_subsystem_healthy and state.constitution_verified)
        p3_feas = (
            s1_envelope.payload.get("eri", {})
            .get("deep_engines", {})
            .get("P3-E2", {})
            .get("feasibility_status", "FEASIBLE")
        )
        blocked = contained or not security_ok or p3_feas == "BLOCKED_BY_COVENANT_OR_CONTRADICTION"
        verdict = "BLOCKED_BOUNDARY" if blocked else "ALLOW"
        reason = (
            "S2_COMPONENT_CONTAINED"
            if contained
            else ("S2_SECURITY_UNHEALTHY" if not security_ok else (
                "S2_BLOCKED_BY_P3_COVENANT_OR_CONTRADICTION" if blocked else "S2_REGISTRY_ACCESS_PERMITTED"
            ))
        )
        dec_id = f"gs2_dec_{secrets.token_hex(5)}"
        dec_env = self._seal_h01(
            contract_id=dec_id,
            payload_obj=GovernanceS2Decision(
                decision_id=dec_id,
                request_id=request_env.contract_id,
                mission_id=request_env.mission_id,
                permitted=not blocked,
                allowed_registry_ops=() if blocked else ("READ", "REGISTER_CANDIDATE"),
                reason_code=reason,
                decided_at=now_utc,
            ),
            sig_id=f"GOVDEC:{dec_id}",
            parent_sig_id=request_env.sig_id,
            mission_id=request_env.mission_id,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )
        notice = (
            self.emit_escalation_notice(
                mission_id=request_env.mission_id,
                checkpoint="S2_REGISTRY",
                severity="HIGH",
                reason_code=reason,
                parent_sig_id=dec_env.sig_id,
                creator_attribution=creator_attribution,
                now_utc=now_utc,
            )
            if blocked
            else None
        )
        return dec_env, verdict, notice

    def approve_module_promotion(
        self,
        *,
        mission_id: str,
        module_id: str,
        permitted: bool,
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        reason_code: str = "H01_MODULE_PROMOTION_APPROVED",
    ) -> HarnessContractEnvelope:
        """Issue an H01-signed GovernanceModulePromotionDecision cryptographically bound to exact module_id."""
        dec_id = f"gmod_dec_{secrets.token_hex(5)}"
        return self._seal_h01(
            contract_id=dec_id,
            payload_obj=GovernanceModulePromotionDecision(
                decision_id=dec_id,
                mission_id=mission_id,
                module_id=module_id,
                permitted=bool(permitted),
                reason_code=reason_code if permitted else "H01_MODULE_PROMOTION_DENIED",
                decided_at=now_utc,
            ),
            sig_id=f"GOVDEC:{dec_id}",
            parent_sig_id=parent_sig_id,
            mission_id=mission_id,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )

    def evaluate_s5_execution(
        self,
        *,
        request_env: HarnessContractEnvelope,
        exec_op: OperationIntent,
        state: RuntimeSecurityState,
        permitted_tools: tuple[str, ...],
        human_approval_ref: str | None,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        lease_expires_at: str,
    ) -> tuple[OriginalSeedEnvelope, OriginalSeedEnvelope | None, HarnessContractEnvelope, str, HarnessContractEnvelope | None]:
        self._verify_h00_request(request_env, expected_type="GovernanceS5Request", creator_attribution=creator_attribution)
        s5_decision_env, s5_lease_env = self._core.authorize_s5_execution_lease(
            op=exec_op,
            state=state,
            issued_at=now_utc,
            expires_at=lease_expires_at,
            human_approval_ref=human_approval_ref,
            permitted_tools=permitted_tools,
        )
        s5_ok = bool(s5_lease_env is not None and s5_decision_env.payload.get("execution_permitted"))
        reason = str(s5_decision_env.payload.get("reason_code") or ("S5_PERMITTED" if s5_ok else "S5_DENIED"))
        if s5_ok:
            verdict = "ALLOW"
        elif "APPROVAL" in reason or "HUMAN" in reason:
            verdict = "REQUIRES_APPROVAL"
        elif s5_decision_env.payload.get("decision") in {"COMPROMISED", "EMERGENCY"}:
            verdict = "BLOCKED_BOUNDARY"
        else:
            verdict = "DENY"

        dec_id = f"gs5_dec_{secrets.token_hex(5)}"
        dec_env = self._seal_h01(
            contract_id=dec_id,
            payload_obj=GovernanceS5Decision(
                decision_id=dec_id,
                request_id=request_env.contract_id,
                mission_id=request_env.mission_id,
                execution_permitted=s5_ok,
                lease_id=s5_lease_env.contract_id if s5_lease_env else None,
                reason_code=reason,
                decided_at=now_utc,
            ),
            sig_id=f"GOVDEC:{dec_id}",
            parent_sig_id=request_env.sig_id,
            mission_id=request_env.mission_id,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )
        notice = (
            self.emit_escalation_notice(
                mission_id=request_env.mission_id,
                checkpoint="S5_EXECUTION_GATE",
                severity="HIGH" if verdict == "BLOCKED_BOUNDARY" else "MEDIUM",
                reason_code=reason,
                parent_sig_id=dec_env.sig_id,
                creator_attribution=creator_attribution,
                now_utc=now_utc,
            )
            if not s5_ok
            else None
        )
        return s5_decision_env, s5_lease_env, dec_env, verdict, notice

    def evaluate_s8_memory_commit(
        self,
        *,
        request_env: HarnessContractEnvelope,
        reflection_envelope: HarnessContractEnvelope,
        outcome_envelope: HarnessContractEnvelope | None,
        execution_lease_env: OriginalSeedEnvelope | None,
        execution_receipt_env: OriginalSeedEnvelope | None,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> tuple[HarnessContractEnvelope, str]:
        """Evaluate S8 Regenerative Memory eligibility STRICTLY BEFORE memory.commit() runs."""
        self._verify_h00_request(request_env, expected_type="GovernanceS8Request", creator_attribution=creator_attribution)
        ref_p = reflection_envelope.payload
        if ref_p.get("false_completion_detected"):
            permitted, reason, verdict = False, "FALSE_COMPLETION_DETECTED", "DENY"
        elif not ref_p.get("intent_fidelity_verified"):
            permitted, reason, verdict = False, "INTENT_DRIFT_DETECTED", "DENY"
        elif (
            outcome_envelope is None
            or outcome_envelope.payload.get("status") != "SUCCESS"
            or execution_lease_env is None
            or execution_receipt_env is None
            or execution_receipt_env.payload.get("status") != "SUCCESS"
        ):
            permitted, reason, verdict = False, "EXECUTION_NOT_VERIFIED_SUCCESS", "DENY"
        elif self._core.guardian.is_contained(S8_MEMORY_COMPONENT):
            permitted, reason, verdict = False, "S8_COMPONENT_CONTAINED", "BLOCKED_BOUNDARY"
        else:
            permitted, reason, verdict = True, "S8_MERGE_COMMIT_PERMITTED", "ALLOW"

        dec_id = f"gs8_dec_{secrets.token_hex(5)}"
        dec_env = self._seal_h01(
            contract_id=dec_id,
            payload_obj=GovernanceS8Decision(
                decision_id=dec_id,
                request_id=request_env.contract_id,
                mission_id=request_env.mission_id,
                commit_permitted=permitted,
                merge_lease_id=None,
                reason_code=reason,
                decided_at=now_utc,
            ),
            sig_id=f"GOVDEC:{dec_id}",
            parent_sig_id=request_env.sig_id,
            mission_id=request_env.mission_id,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )
        return dec_env, verdict

    def evaluate_recovery(
        self,
        *,
        request_env: HarnessContractEnvelope,
        component_id: str,
        state: RuntimeSecurityState,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> tuple[HarnessContractEnvelope, str]:
        self._verify_h00_request(
            request_env, expected_type="GovernanceRecoveryRequest", creator_attribution=creator_attribution
        )
        req_p = request_env.payload
        contained = self._core.guardian.is_contained(component_id)
        within_budget = int(req_p.get("attempt_number", 99)) <= int(req_p.get("max_attempts", 0))
        healthy = bool(state.security_subsystem_healthy and state.constitution_verified)
        permitted = within_budget and not contained and healthy
        reason = (
            "BOUNDED_RETRY_AUTHORIZED"
            if permitted
            else ("RECOVERY_BLOCKED_CONTAINED" if contained else "RECOVERY_DENIED_UNSAFE_OR_EXHAUSTED")
        )
        verdict = "ALLOW" if permitted else "DENY"
        dec_id = f"grec_dec_{secrets.token_hex(5)}"
        dec_env = self._seal_h01(
            contract_id=dec_id,
            payload_obj=GovernanceRecoveryDecision(
                decision_id=dec_id,
                request_id=request_env.contract_id,
                mission_id=request_env.mission_id,
                recovery_permitted=permitted,
                reason_code=reason,
                decided_at=now_utc,
            ),
            sig_id=f"GOVDEC:{dec_id}",
            parent_sig_id=request_env.sig_id,
            mission_id=request_env.mission_id,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
        )
        return dec_env, verdict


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
    governance_audit_bindings: tuple[HarnessContractEnvelope, ...] = ()
    governance_notices: tuple[HarnessContractEnvelope, ...] = ()
    c16_eligibility_records: tuple[dict[str, Any], ...] = ()
    execution_trace: dict[str, Any] | None = None
    srt1_stream_id: str | None = None
    srt1_state_version: int = 0
    pre_run_injection: dict[str, Any] | None = None
    mid_run_injections: tuple[dict[str, Any], ...] = ()
    signature_anchor_id: str | None = None


# ── H00: Master Meta-Harness (Internal Coordination Anatomy of SION) ────────


class MasterHarness:
    """H00 — Internal coordination anatomy coordinating SION's S0..S8 runtime physiology.

    Coordinates order, state machine legality (zero forward skipping), H04 frozen
    seam handoffs, H01 Governance checkpoints, MCO observation, and mandatory
    `finally` execution of S7 SRT-1 + S8 Memory. Never owns organ logic, never holds
    private keys of H01 Governance / S7 SRT-1 / S8 Memory or other locked organs,
    and never owns organism identity (SION owns organism identity).
    """

    component_id: str = H00_MASTER_COMPONENT

    def __init__(
        self,
        *,
        core: SionConstitutionalCore,
        tool_registry: ToolRegistry | None = None,
        bionetiks_adapter: BionetiksEmploymentAdapter | None = None,
        sandbox_invoker: Any | None = None,
    ) -> None:
        self._core = core
        # Strict OSP §7.5 key isolation: H00 holds ONLY its OWN Ed25519 private signer!
        self._signer: OrganKeyPair = self._core.key_registry.generate_organ_identity(H00_MASTER_COMPONENT)

        # Provision each locked organ its own isolated Ed25519 keypair directly (H00 retains ONLY public key_ids!)
        k_h01 = self._core.key_registry.generate_organ_identity(H01_GOVERNANCE_COMPONENT)
        k_h02 = self._core.key_registry.generate_organ_identity(H02_INTAKE_COMPONENT)
        k_h03 = self._core.key_registry.generate_organ_identity(H03_SEEDFLOW_COMPONENT)
        k_h04 = self._core.key_registry.generate_organ_identity(H04_HANDOFF_COMPONENT)
        k_h05 = self._core.key_registry.generate_organ_identity(H05_CSS_REGISTRY_COMPONENT)
        k_h06 = self._core.key_registry.generate_organ_identity(H06_SEEDLINK_COMPONENT)
        k_h07 = self._core.key_registry.generate_organ_identity(H07_EXPERT_RUNTIME_COMPONENT)
        k_h08 = self._core.key_registry.generate_organ_identity(H08_EXECUTION_COMPONENT)
        k_s7 = self._core.key_registry.generate_organ_identity(S7_SRT1_COMPONENT)
        k_s8 = self._core.key_registry.generate_organ_identity(S8_MEMORY_COMPONENT)
        k_mco = self._core.key_registry.generate_organ_identity(L5_MCO_COMPONENT)

        # Public key_id metadata ONLY (zero private key custody for other organs on H00!)
        self._registered_organ_key_ids: dict[str, str] = {
            H00_MASTER_COMPONENT: self._signer.key_id,
            H01_GOVERNANCE_COMPONENT: k_h01.key_id,
            H02_INTAKE_COMPONENT: k_h02.key_id,
            H03_SEEDFLOW_COMPONENT: k_h03.key_id,
            H04_HANDOFF_COMPONENT: k_h04.key_id,
            H05_CSS_REGISTRY_COMPONENT: k_h05.key_id,
            H06_SEEDLINK_COMPONENT: k_h06.key_id,
            H07_EXPERT_RUNTIME_COMPONENT: k_h07.key_id,
            H08_EXECUTION_COMPONENT: k_h08.key_id,
            S7_SRT1_COMPONENT: k_s7.key_id,
            S8_MEMORY_COMPONENT: k_s8.key_id,
            L5_MCO_COMPONENT: k_mco.key_id,
        }

        cv = core.doctrine.constitution_version
        pd = core.doctrine.policy_digest

        self.governance = GovernanceHarness(core=core, signer=k_h01)
        self.mco = MetacognitiveOversightObserver()
        self.handoff = HandoffPackageHarness(signer=k_h04, core=core)
        self.css_registry = CSSRegistryHarness(
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.intake = SionIntakeOrgan(
            signer=k_h02,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.seedflow = SeedFlowOrgan(
            signer=k_h03,
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.seedlink = SeedLinkOrgan(
            signer=k_h06,
            key_registry=core.key_registry,
            css_registry=self.css_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.expert_runtime = ExpertRuntimeOrgan(
            signer=k_h07,
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
            bionetiks_adapter=bionetiks_adapter,
        )
        self.execution_graph = ExecutionGraphOrgan(
            signer=k_h08,
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.tool_registry = tool_registry or ToolRegistry()
        self.executor = SionExecutorOrgan(
            core=core,
            signer=k_h08,
            tool_registry=self.tool_registry,
            sandbox_invoker=sandbox_invoker,
        )
        self.srt1 = SRT1ReflectionOrgan(
            signer=k_s7,
            key_registry=core.key_registry,
            constitution_version=cv,
            policy_digest=pd,
        )
        self.memory = MemorySystemOrgan(
            core=core,
            signer=k_s8,
        )
        self._organs_by_component: dict[str, Any] = {
            H01_GOVERNANCE_COMPONENT: self.governance,
            H02_INTAKE_COMPONENT: self.intake,
            H03_SEEDFLOW_COMPONENT: self.seedflow,
            H04_HANDOFF_COMPONENT: self.handoff,
            H06_SEEDLINK_COMPONENT: self.seedlink,
            H07_EXPERT_RUNTIME_COMPONENT: self.expert_runtime,
            H08_EXECUTION_COMPONENT: self.executor,
            S7_SRT1_COMPONENT: self.srt1,
            S8_MEMORY_COMPONENT: self.memory,
        }

    def verify_runtime_spine_integrity(self) -> bool:
        """Verify all B10 harness organ keys, 43 SeedFlow processors, 37 BIONETIKS mounts, and MCO isolation."""
        keys_ok = all(
            self._core.key_registry.owner_of_key(self._registered_organ_key_ids[c]) == c
            and not self._core.key_registry.is_key_revoked(self._registered_organ_key_ids[c])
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
            and self.expert_runtime.bionetiks_adapter.verify_all_mounts()
            and self._core.verify_defense_complex_integrity()
        )

    def plug_seedflow_processor(self, processor: Any) -> SeedFlowSocket:
        """Plug an independent deterministic SeedFlow implementation into H03 SeedFlowSocket.

        Preserves H03's isolated Ed25519 key and enforces C02->C03->C05->C06 contracts
        without modifying MasterHarness or overwriting the Founder's SeedFlow work.
        """
        socket = SeedFlowSocket(
            processor=processor,
            signer=self.seedflow._signer,
            key_registry=self._core.key_registry,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
        )
        self.seedflow = socket  # type: ignore[assignment]
        self._organs_by_component[H03_SEEDFLOW_COMPONENT] = socket
        return socket

    def verify_nine_harness_topology(self) -> dict[str, Any]:
        """Verify the canonical 9-harness topology (H00 Master + H01..H08 Subordinates).

        Confirms:
          1. Exactly 9 distinct harnesses exist (1 Master H00 + 8 Subordinates H01..H08).
          2. Each harness holds a distinct, registered, non-revoked Ed25519 key_id.
          3. H00 holds NO centralized `_organ_keys` map (OSP §7.5 strict key isolation).
        """
        canonical_nine = (
            H00_MASTER_COMPONENT,
            H01_GOVERNANCE_COMPONENT,
            H02_INTAKE_COMPONENT,
            H03_SEEDFLOW_COMPONENT,
            H04_HANDOFF_COMPONENT,
            H05_CSS_REGISTRY_COMPONENT,
            H06_SEEDLINK_COMPONENT,
            H07_EXPERT_RUNTIME_COMPONENT,
            H08_EXECUTION_COMPONENT,
        )
        key_ids = {comp: self._registered_organ_key_ids.get(comp, "") for comp in canonical_nine}
        distinct_keys = len({kid for kid in key_ids.values() if kid}) == 9
        all_registered = all(
            bool(kid)
            and self._core.key_registry.owner_of_key(kid) == comp
            and not self._core.key_registry.is_key_revoked(kid)
            for comp, kid in key_ids.items()
        )
        no_centralized_keys = not hasattr(self, "_organ_keys")
        harnesses_present = all(
            obj is not None
            for obj in (
                self,
                self.governance,
                self.intake,
                self.seedflow,
                self.handoff,
                self.css_registry,
                self.seedlink,
                self.expert_runtime,
                self.executor,
            )
        )
        return {
            "topology_valid": bool(distinct_keys and all_registered and no_centralized_keys and harnesses_present),
            "harness_count": len(canonical_nine),
            "harnesses": canonical_nine,
            "key_ids": key_ids,
            "distinct_key_count": len({kid for kid in key_ids.values() if kid}),
            "h00_isolated": no_centralized_keys,
        }

    def verify_architectural_compliance(self, *, repo_root: Path | None = None) -> ArchitecturalComplianceReport:
        """Run Spec 13 Architectural Compliance Test Standard (all 13 Specs + 23-point gate x 9 harnesses)."""
        return verify_architectural_compliance(self, repo_root=repo_root)

    def validate_state_transition(
        self,
        current_state: str | None,
        next_state: str,
        *,
        transition_type: str = "FORWARD",
        allow_s5_blocked_to_s7: bool = False,
        loop_id: str | None = None,
        loop_iteration: int = 1,
        governance_approved: bool = False,
    ) -> None:
        """Enforce Spec 04 Runtime Transition Matrix & Spec 05 Loop Governance: zero forward skipping or unregistered loops."""
        valid_targets = frozenset(CANONICAL_LIVE_STATES) | frozenset(
            t for targets in ALLOWED_FORWARD_TRANSITIONS.values() for t in targets
        )
        if next_state not in valid_targets:
            raise StateTransitionViolationError(f"Illegal target state: {next_state!r}")
        if current_state is None:
            if next_state != "S0":
                raise StateTransitionViolationError(f"Mission must start at S0, attempted {next_state!r}.")
            return
        try:
            enforce_runtime_transition(
                current_state,
                next_state,
                transition_type=transition_type,
                allow_s5_blocked_to_s7=allow_s5_blocked_to_s7,
                loop_id=loop_id,
                loop_iteration=loop_iteration,
                governance_approved=governance_approved,
            )
        except SystemSpecificationViolationError as exc:
            raise StateTransitionViolationError(str(exc)) from exc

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
        transition_type: str = "FORWARD",
        loop_id: str | None = None,
        loop_iteration: int = 1,
    ) -> HarnessContractEnvelope:
        self.validate_state_transition(
            from_state,
            to_state,
            transition_type=transition_type,
            allow_s5_blocked_to_s7=allow_s5_blocked_to_s7,
            loop_id=loop_id,
            loop_iteration=loop_iteration,
            governance_approved=governance_approved,
        )
        # Spec 03 State Ownership Register (C27): H00 exclusively mutates RUNTIME_LIFECYCLE_STAGE
        enforce_state_access(
            accessor=H00_MASTER_COMPONENT,
            domain_id="RUNTIME_LIFECYCLE_STAGE",
            operation="WRITE",
        )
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
            signer=self._signer,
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
        # Spec 02 Call-Authority Matrix: H00 may activate ONLY authorized subordinate targets
        enforce_call_authority(H00_MASTER_COMPONENT, target_harness, operation=f"ACTIVATE:{state}")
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
            signer=self._signer,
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
        organ = self._organs_by_component[source_harness]
        return seal_organ_completion(
            organ=organ,
            mission_id=mission_id,
            state=state,
            status=status,
            output_contract_id=output_contract_id,
            output_sig_id=output_sig_id,
            parent_sig_id=parent_sig_id,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            creator_attribution=creator_attribution,
            now_utc=now_utc,
            summary=summary,
        )

    def _seal_h01_request(
        self,
        *,
        mission_id: str,
        request_obj: Any,
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        req_id = getattr(request_obj, "request_id")
        return seal_harness_contract(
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
            signer=self._signer,
        )

    def _seal_audit_binding(
        self,
        *,
        mission_id: str,
        checkpoint: str,
        governance_decision_env: HarnessContractEnvelope,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
    ) -> HarnessContractEnvelope:
        bid = f"gab_{secrets.token_hex(6)}"
        ledger_head = getattr(self._core.evidence_ledger, "head_hash", None) or "0" * 64
        return seal_harness_contract(
            contract_id=bid,
            payload_obj=GovernanceAuditBindingContract(
                binding_id=bid,
                mission_id=mission_id,
                checkpoint=checkpoint,
                governance_contract_id=governance_decision_env.contract_id,
                ledger_head_digest=str(ledger_head),
                bound_at=now_utc,
            ),
            sig_stage="SIG-OBS",
            sig_id=f"GAB:{bid}",
            parent_sig_id=governance_decision_env.sig_id,
            mission_id=mission_id,
            target_component_id=H01_GOVERNANCE_COMPONENT,
            constitution_version=self._core.doctrine.constitution_version,
            policy_digest=self._core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )

    def _invoke_with_bounded_recovery(
        self,
        *,
        mission_id: str,
        state: str,
        component_id: str,
        input_contract_id: str,
        input_sig_id: str,
        fn: Any,
        security_state: RuntimeSecurityState,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        activations: list[HarnessContractEnvelope],
        completions: list[HarnessContractEnvelope],
        gov_exchanges: list[HarnessContractEnvelope],
        reentries: list[HarnessContractEnvelope],
        failures: list[HarnessContractEnvelope],
        max_reentries: int = 2,
    ) -> Any:
        """Bracket organ invocation with Activation/Completion + H01-governed bounded LoopReentry recovery."""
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
                primary_env = result[0] if isinstance(result, tuple) and result and isinstance(result[0], HarnessContractEnvelope) else result
                out_cid = getattr(primary_env, "contract_id", None) if isinstance(primary_env, HarnessContractEnvelope) else None
                out_sig = getattr(primary_env, "sig_id", None) if isinstance(primary_env, HarnessContractEnvelope) else None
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
                is_recoverable_type = isinstance(exc, _RECOVERABLE_ORGAN_ERRORS) and not isinstance(
                    exc, _NON_RETRYABLE_SECURITY_OR_CONTRACT_ERRORS
                )
                # Spec 11 Failure & Escalation Register (C30/C31): consult formal failure policy
                if isinstance(exc, (CallAuthorityViolationError, SystemSpecificationViolationError, PermissionError)):
                    fail_cat = "AUTHORITY_OR_CALL_VIOLATION"
                elif isinstance(exc, (HarnessContractError, StateTransitionViolationError, ContractValidationError)):
                    fail_cat = "CONTRACT_OR_SEAM_VIOLATION"
                elif is_recoverable_type:
                    fail_cat = "TRANSIENT_ORGAN_FAULT"
                else:
                    fail_cat = "SECURITY_OR_COVENANT_VIOLATION"
                fail_policy = classify_failure_policy(fail_cat)
                can_retry = (
                    (attempt < max_reentries)
                    and is_recoverable_type
                    and (fail_policy.recoverability != "NON_RECOVERABLE")
                )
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
                    signer=self._signer,
                )
                failures.append(fail_env)
                if not can_retry:
                    raise
                attempt += 1
                greq_id = f"grec_req_{secrets.token_hex(5)}"
                greq_env = self._seal_h01_request(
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
                    parent_sig_id=fail_env.sig_id,
                    creator_attribution=creator_attribution,
                    now_utc=now_utc,
                )
                gdec_env, _verdict = self.governance.evaluate_recovery(
                    request_env=greq_env,
                    component_id=component_id,
                    state=security_state,
                    creator_attribution=creator_attribution,
                    now_utc=now_utc,
                )
                gov_exchanges.extend((greq_env, gdec_env))
                if not gdec_env.payload.get("recovery_permitted"):
                    raise
                # Spec 05 Loop Governance Register: enforce bounded transient same-stage re-entry
                enforce_loop_reentry(
                    loop_id="LOOP_TRANSIENT_ORGAN_RECOVERY",
                    from_state=state,
                    to_state=state,
                    iteration=attempt,
                    governance_approved=True,
                    max_iterations_override=max_reentries,
                )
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
                    signer=self._signer,
                )
                reentries.append(re_env)

    def issue_governed_registry_access(
        self,
        *,
        mission_id: str,
        requester_harness: str,
        allowed_operations: tuple[str, ...],
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str | None = None,
        expires_at: str | None = None,
    ) -> HarnessContractEnvelope:
        """Public H00/H01-governed RegistryAccessAuthorization issuer (zero external private _signer access)."""
        # Spec 02 Call-Authority Matrix & C07 Owner Law: ONLY H06 SeedLink, H05 CSS (under H00 custody), or H00 Master may request CSS access.
        # H04 Handoff, H02 Intake, H03 SeedFlow, H07 Expert Runtime, and H08 Executor are strictly prohibited from querying CSS directly!
        if requester_harness not in {H06_SEEDLINK_COMPONENT, H05_CSS_REGISTRY_COMPONENT, H00_MASTER_COMPONENT}:
            raise CallAuthorityViolationError(
                f"Spec 02 / C07 violation: {requester_harness!r} is PROHIBITED from requesting CSS Registry access "
                "(only H06 SeedLink Assembly or H00/H05 governed custody may query CSS)."
            )
        if requester_harness != H05_CSS_REGISTRY_COMPONENT:
            enforce_call_authority(requester_harness, H05_CSS_REGISTRY_COMPONENT, operation="C07_REGISTRY_ACCESS")
        if self._core.guardian.is_contained(H05_CSS_REGISTRY_COMPONENT) or self._core.guardian.is_contained(requester_harness):
            raise HarnessContractError(
                f"H01 Governance blocked CSS Registry access: component contained ({requester_harness})."
            )
        resolved_now, resolved_exp = _resolve_utc_window(now_utc, expires_at)
        auth_id = f"reg_gov_{secrets.token_hex(6)}"
        auth = RegistryAccessAuthorization(
            authorization_id=auth_id,
            requester_harness=requester_harness,
            allowed_operations=tuple(allowed_operations),
            issued_at=resolved_now,
            expires_at=resolved_exp,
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
            issued_at=resolved_now,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )

    def _issue_registry_access(
        self,
        *,
        mission_id: str,
        parent_sig_id: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        expires_at: str,
        allowed_operations: tuple[str, ...] = ("READ", "REGISTER_CANDIDATE"),
    ) -> HarnessContractEnvelope:
        auth_id = f"reg_{secrets.token_hex(6)}"
        auth = RegistryAccessAuthorization(
            authorization_id=auth_id,
            requester_harness=H06_SEEDLINK_COMPONENT,
            allowed_operations=allowed_operations,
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
            signer=self._signer,
        )

    def run_mission(
        self,
        submission: IntakeSubmission,
        *,
        security_state: RuntimeSecurityState | None = None,
        now_utc: str | None = None,
        lease_expires_at: str | None = None,
        mission_id: str | None = None,
        pinned_attribution: OriginalSeedCreatorAttribution | None = None,
        srt1_stream_id: str | None = None,
    ) -> MissionExecutionResult:
        """Execute one complete S0 -> S6 live mission + mandatory S7 -> S8 in `finally` (REC-04)."""
        now_utc, lease_expires_at = _resolve_utc_window(now_utc, lease_expires_at)
        mission_id = mission_id or f"msn_{secrets.token_hex(8)}"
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
            submission,
            mission_id=mission_id,
            now_utc=now_utc,
            pinned_attribution=pinned_attribution,
            srt1_organ=self.srt1,
            srt1_stream_id=srt1_stream_id,
        )
        visited: list[str] = ["S0"]
        sig_chain: list[str] = [attribution.origin_seed_id]
        handoff_receipts: list[HarnessContractEnvelope] = []
        transitions: list[HarnessContractEnvelope] = []
        stage_envelopes: list[HarnessContractEnvelope] = []
        activations: list[HarnessContractEnvelope] = []
        completions: list[HarnessContractEnvelope] = []
        gov_exchanges: list[HarnessContractEnvelope] = []
        gov_audit_bindings: list[HarnessContractEnvelope] = []
        gov_notices: list[HarnessContractEnvelope] = []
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
            signer=self._signer,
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
                srt1_stream_id=srt1_stream_id,
            )

        sig_chain.append(s0_env.sig_id)
        stage_envelopes.append(s0_env)

        # Entry Governance Preflight (FRD-SI-01 Boundary 1 — Isolated H01 GovernanceHarness + B01-B09 Defense)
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
        ge_req_id = f"gent_req_{secrets.token_hex(5)}"
        ge_req_env = self._seal_h01_request(
            mission_id=mission_id,
            request_obj=GovernanceEntryRequest(
                request_id=ge_req_id,
                mission_id=mission_id,
                intake_sig_id=s0_env.sig_id,
                authority_class=submission.authority_class,
                risk_tier=submission.risk_tier,
                requested_at=now_utc,
            ),
            parent_sig_id=s0_env.sig_id,
            creator_attribution=attribution,
            now_utc=now_utc,
        )
        entry_decision, ge_dec_env, _entry_verdict, entry_notice = self.governance.evaluate_entry(
            request_env=ge_req_env,
            entry_op=entry_op,
            state=state,
            creator_attribution=attribution,
            now_utc=now_utc,
        )
        gov_exchanges.extend((ge_req_env, ge_dec_env))
        gov_audit_bindings.append(
            self._seal_audit_binding(
                mission_id=mission_id,
                checkpoint="ENTRY",
                governance_decision_env=ge_dec_env,
                creator_attribution=attribution,
                now_utc=now_utc,
            )
        )
        if entry_notice is not None:
            gov_notices.append(entry_notice)
        entry_reason = str(ge_dec_env.payload.get("reason_code") or "")
        entry_hard_blocked = not bool(ge_dec_env.payload.get("permitted"))

        s1_env: HarnessContractEnvelope | None = None
        s2_env: HarnessContractEnvelope | None = None
        s3_env: HarnessContractEnvelope | None = None
        s4_env: HarnessContractEnvelope | None = None
        s5_decision_env: OriginalSeedEnvelope | None = None
        s5_lease_env: OriginalSeedEnvelope | None = None
        s6_outcome_env: HarnessContractEnvelope | None = None
        s6_receipt_envelopes: tuple[OriginalSeedEnvelope, ...] = ()
        s7_reflection_env: HarnessContractEnvelope | None = None
        s8_memory_env: HarnessContractEnvelope | None = None
        s8_offline_handoff_env: HarnessContractEnvelope | None = None
        mission_status = "COMPLETED"
        user_response = ""
        domains: tuple[str, ...] = ("general_reasoning",)
        active_constitutional_exc: BaseException | None = None
        caller_srt1_stream_id = srt1_stream_id
        srt1_stream_id = None
        pre_run_inj_dict: dict[str, Any] | None = None
        mid_run_injections: list[dict[str, Any]] = []

        # ── Living SRT-1 Continuity Stream + Memory Pyramid Lifecycle A (Pre-Run Injection) ──
        # CRITICAL SECURITY INVARIANT: If H01 Entry Governance blocked this turn, isolate it in its own
        # forensic stream so FORBIDDEN inputs NEVER overwrite active_intent on a caller's shared Turn-1 stream!
        if entry_hard_blocked:
            srt1_stream_id = self.srt1.create_continuity_stream(title=f"blocked_{mission_id}")
        elif caller_srt1_stream_id:
            try:
                self.srt1.get_living_state(caller_srt1_stream_id)
                srt1_stream_id = caller_srt1_stream_id
            except Exception:  # noqa: BLE001
                srt1_stream_id = self.srt1.create_continuity_stream(title=mission_id)
        else:
            srt1_stream_id = self.srt1.create_continuity_stream(title=mission_id)

        s0_locked = str(s0_env.payload["locked_intent"]).replace("\n", " ").strip()
        # SRT-1 reflection parser splits on '|'; preserve full clarified intent verbatim without truncation (bounded <=1000 chars)
        s0_srt1_intent = s0_locked.replace(" | ", " - ").replace("|", " - ")[:1000]
        s0_lines = [
            f"Blocked entry attempt: {s0_srt1_intent}" if entry_hard_blocked else f"INTENT: {s0_srt1_intent}"
        ]
        for con in submission.constraints:
            c_txt = str(con).replace("\n", " ").replace("|", " - ").strip()[:500]
            if c_txt:
                s0_lines.append(f"CONSTRAINT: {c_txt}")
        self.srt1.observe_continuity_event(
            srt1_stream_id,
            "\n".join(s0_lines),
            source_type="USER_INPUT",
            external_source_id=f"s0_intent:{mission_id}",
        )
        self.memory.store_reflex(
            session_id=mission_id,
            content={"locked_intent": s0_locked, "srt1_stream_id": srt1_stream_id},
            context_type="s0_intake",
            tags=list(submission.constraints),
        )
        pre_run_inj_dict = self.memory.pre_run_injection(
            mission_id,
            query=s0_locked,
            constraints=submission.constraints,
        ).to_dict()
        # Feed any recalled prior constraints from Memory Pyramid pre-run injection into live SRT-1 stream awareness
        recalled_constraints = [
            str(c).replace("\n", " ").strip()
            for c in (pre_run_inj_dict.get("constraints_enforced") or ())
            if str(c).strip() and str(c).strip() not in set(submission.constraints)
        ]
        if recalled_constraints:
            self.srt1.observe_continuity_event(
                srt1_stream_id,
                "\n".join(f"CONSTRAINT: {c}" for c in recalled_constraints),
                source_type="SYSTEM_EVENT",
                external_source_id=f"pre_run_injection:{mission_id}",
            )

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

                # SRT-1 Injection Point #1: PRE_STRUCTURE (Real evaluation & signature by S7 SRT1ReflectionOrgan)
                h1 = self.srt1.evaluate_injection_hook(
                    mission_id=mission_id,
                    injection_point="PRE_STRUCTURE",
                    active_state="S1",
                    parent_sig_id=s0_env.sig_id,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    current_envelope=s0_env,
                    mco_markers=self.mco.markers_for_mission(mission_id),
                    stream_id=srt1_stream_id,
                    draft_text=s0_locked,
                )
                srt1_hooks.append(h1)
                if h1.payload.get("drift_detected"):
                    mid_run_injections.append(
                        self.memory.mid_run_injection(
                            mission_id,
                            drift_detected=True,
                            lessons=[str(h1.payload.get("notes") or "")],
                        ).to_dict()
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
                    security_state=state,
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

                # ── H01 Governance Checkpoint #2 (S2 SeedLink & CSS Registry — Real H01 Evaluation!) ─
                gs2_req_id = f"gs2_req_{secrets.token_hex(5)}"
                gs2_req_env = self._seal_h01_request(
                    mission_id=mission_id,
                    request_obj=GovernanceS2Request(
                        request_id=gs2_req_id,
                        mission_id=mission_id,
                        seedflow_sig_id=s1_env.sig_id,
                        requested_domains=domains,
                        requested_at=now_utc,
                    ),
                    parent_sig_id=s1_env.sig_id,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                )
                gs2_dec_env, _s2_verdict, s2_notice = self.governance.evaluate_s2_registry_access(
                    request_env=gs2_req_env,
                    s1_envelope=s1_env,
                    state=state,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                )
                gov_exchanges.extend((gs2_req_env, gs2_dec_env))
                gov_audit_bindings.append(
                    self._seal_audit_binding(
                        mission_id=mission_id,
                        checkpoint="S2_REGISTRY",
                        governance_decision_env=gs2_dec_env,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
                )
                if s2_notice is not None:
                    gov_notices.append(s2_notice)

                if not bool(gs2_dec_env.payload.get("permitted")):
                    mission_status = "BLOCKED_AT_S2"
                    s2_reason = str(gs2_dec_env.payload.get("reason_code") or "S2_DENIED")
                    user_response = (
                        f"SION H01 Governance blocked S2 competence assembly for mission {mission_id}: {s2_reason} "
                        f"(Original Seed attribution preserved: {attribution.origin_seed_id})."
                    )
                else:
                    # ── S2: SeedLink (REUSE -> COMPOSE -> CONSTRUCT + CSS Reg) ──
                    visited.append("S2")
                    allowed_ops = tuple(gs2_dec_env.payload.get("allowed_registry_ops") or ("READ", "REGISTER_CANDIDATE"))
                    reg_auth = self._issue_registry_access(
                        mission_id=mission_id,
                        parent_sig_id=gs2_dec_env.sig_id,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                        expires_at=lease_expires_at,
                        allowed_operations=allowed_ops,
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
                        security_state=state,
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
                            srt1_stream_id=srt1_stream_id,
                            planned_steps=submission.planned_steps,
                        ),
                        security_state=state,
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
                            execution_mode=submission.execution_mode,
                        ),
                        security_state=state,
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

                    # SRT-1 Injection Point #2: PRE_EXECUTION (Real evaluation & signature by S7 SRT1ReflectionOrgan)
                    plan_draft = " ".join(
                        str(n.get("description", ""))
                        for n in s4_env.payload.get("nodes", ())
                        if n.get("node_type") == "ACTION"
                    )
                    h2 = self.srt1.evaluate_injection_hook(
                        mission_id=mission_id,
                        injection_point="PRE_EXECUTION",
                        active_state="S5",
                        parent_sig_id=s4_env.sig_id,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                        current_envelope=s4_env,
                        mco_markers=self.mco.markers_for_mission(mission_id),
                        stream_id=srt1_stream_id,
                        draft_text=plan_draft,
                    )
                    srt1_hooks.append(h2)
                    if h2.payload.get("drift_detected"):
                        mid_run_injections.append(
                            self.memory.mid_run_injection(
                                mission_id,
                                drift_detected=True,
                                lessons=[str(h2.payload.get("notes") or "")],
                            ).to_dict()
                        )

                    # ── S5 -> S6 Execution + Bounded Adaptive Replan Loop (H00 -> S4 -> S5 -> S6) ──
                    _auth_ord = {"A0": 0, "A1": 1, "A2": 2, "A3": 3, "A4": 4}
                    _risk_ord = {"Low": 0, "Medium": 1, "High": 2, "Critical": 3}
                    sub_auth_rank = _auth_ord.get(submission.authority_class, 0)
                    sub_risk_rank = _risk_ord.get(submission.risk_tier, 0)
                    max_adaptive_replans = max(0, min(5, int(submission.max_adaptive_replans)))
                    adaptive_replans_used = 0
                    initial_approved_tools: set[str] | None = None
                    all_s6_receipts: list[OriginalSeedEnvelope] = []

                    while True:
                        # ── S5: AUTHORIZATION GATE (ENFORCED — Isolated H01 Governance + B01-B09 + Lease) ─
                        visited.append("S5")
                        plan_p = s4_env.payload
                        tool_candidates: list[str] = []
                        planned_node_args: list[dict[str, Any]] = []
                        effective_highest_risk = str(plan_p["highest_risk_tier"])
                        for n in plan_p["nodes"]:
                            if n.get("node_type") == "ACTION":
                                nr = str(n.get("risk_tier") or "Low")
                                if _risk_ord.get(nr, 0) > _risk_ord.get(effective_highest_risk, 0):
                                    effective_highest_risk = nr
                                if n.get("arguments"):
                                    planned_node_args.append(dict(n["arguments"]))
                                if n.get("tool_name"):
                                    tool_candidates.append(str(n["tool_name"]))
                                if n.get("fallback_tool_name"):
                                    tool_candidates.append(str(n["fallback_tool_name"]))
                                if n.get("compensation_tool_name"):
                                    tool_candidates.append(str(n["compensation_tool_name"]))
                                reg_n = self.tool_registry.get(str(n.get("tool_name") or ""))
                                if reg_n is not None:
                                    if reg_n.fallback_tool_id:
                                        tool_candidates.append(reg_n.fallback_tool_id)
                                    if reg_n.compensation_tool_id:
                                        tool_candidates.append(reg_n.compensation_tool_id)
                        planned_tools = tuple(dict.fromkeys(tool_candidates)) or (plan_p["primary_tool_name"],)

                        # Compute true effective authority across primary + fallback + compensation + replanned tools
                        effective_highest_auth = str(plan_p["highest_authority_class"])
                        for t_name in planned_tools:
                            reg_t = self.tool_registry.get(t_name)
                            if reg_t is not None and _auth_ord.get(reg_t.authority_class, 0) > _auth_ord.get(effective_highest_auth, 0):
                                effective_highest_auth = reg_t.authority_class

                        # HARD LEAST-AUTHORITY & RISK CEILING ENFORCEMENT (OSP §7.4):
                        # Never allow fallback_tool_id, compensation_tool_id, or adaptive replan_steps to
                        # silently escalate an A0/Low mission into A1/A2/A3 or higher risk!
                        ceiling_violation: str | None = None
                        if _auth_ord.get(effective_highest_auth, 0) > sub_auth_rank:
                            ceiling_violation = (
                                f"AUTHORITY_CEILING_EXCEEDED:plan_requires={effective_highest_auth}>"
                                f"mission_ceiling={submission.authority_class}"
                            )
                        elif _risk_ord.get(effective_highest_risk, 0) > sub_risk_rank:
                            ceiling_violation = (
                                f"RISK_CEILING_EXCEEDED:plan_requires={effective_highest_risk}>"
                                f"mission_ceiling={submission.risk_tier}"
                            )
                        if ceiling_violation is not None:
                            mission_status = "BLOCKED_AT_S5"
                            user_response = (
                                f"S5 Authorization Gate denied execution for mission {mission_id}: {ceiling_violation} "
                                f"(S6 unreachable; Original Seed attribution preserved: {attribution.origin_seed_id})."
                            )
                            self._emit_observation(
                                mission_id=mission_id,
                                state="S5",
                                source_component=H01_GOVERNANCE_COMPONENT,
                                event_kind="S5_DENIED",
                                sig_id=s4_env.sig_id,
                                now_utc=now_utc,
                                metrics={"governance_blocked": True, "reason_code": ceiling_violation},
                            )
                            break

                        # Never replay stale human_approval_ref onto adaptive replans that introduce new tools!
                        effective_approval_ref = submission.human_approval_ref
                        if adaptive_replans_used > 0 and initial_approved_tools is not None:
                            if not set(planned_tools).issubset(initial_approved_tools):
                                effective_approval_ref = None

                        exec_args: dict[str, Any] = {
                            **dict(plan_p["primary_arguments"]),
                            "__plan_digest__": plan_p["plan_digest"],
                        }
                        if planned_node_args:
                            exec_args["__planned_node_arguments__"] = planned_node_args

                        exec_op = OperationIntent(
                            operation_id=plan_p["plan_id"],
                            tool_name=plan_p["primary_tool_name"],
                            authority_class=effective_highest_auth,
                            risk_tier=effective_highest_risk,
                            caller_component_id=H08_EXECUTION_COMPONENT,
                            origin_seed_id=attribution.origin_seed_id,
                            origin_digest=attribution.origin_digest,
                            stated_intent=s0_env.payload["locked_intent"],
                            origin_text=submission.raw_input,
                            arguments=exec_args,
                            proposed_plan=tuple(str(n.get("description", "")) for n in plan_p["nodes"] if n.get("node_type") == "ACTION"),
                        )
                        gs5_req_id = f"gs5_req_{secrets.token_hex(5)}"
                        gs5_req_env = self._seal_h01_request(
                            mission_id=mission_id,
                            request_obj=GovernanceS5Request(
                                request_id=gs5_req_id,
                                mission_id=mission_id,
                                plan_id=plan_p["plan_id"],
                                plan_sig_id=s4_env.sig_id,
                                authority_class=effective_highest_auth,
                                risk_tier=effective_highest_risk,
                                primary_tool_name=plan_p["primary_tool_name"],
                                requested_at=now_utc,
                            ),
                            parent_sig_id=s4_env.sig_id,
                            creator_attribution=attribution,
                            now_utc=now_utc,
                        )
                        s5_decision_env, s5_lease_env, gs5_dec_env, _s5_verdict, s5_notice = self.governance.evaluate_s5_execution(
                            request_env=gs5_req_env,
                            exec_op=exec_op,
                            state=state,
                            permitted_tools=planned_tools,
                            human_approval_ref=effective_approval_ref,
                            creator_attribution=attribution,
                            now_utc=now_utc,
                            lease_expires_at=lease_expires_at,
                        )
                        if adaptive_replans_used == 0 and bool(gs5_dec_env.payload.get("execution_permitted")):
                            initial_approved_tools = set(planned_tools)
                        gov_exchanges.extend((gs5_req_env, gs5_dec_env))
                        gov_audit_bindings.append(
                            self._seal_audit_binding(
                                mission_id=mission_id,
                                checkpoint="S5_EXECUTION_GATE",
                                governance_decision_env=gs5_dec_env,
                                creator_attribution=attribution,
                                now_utc=now_utc,
                            )
                        )
                        if s5_notice is not None:
                            gov_notices.append(s5_notice)

                        s5_ok = bool(gs5_dec_env.payload.get("execution_permitted") and s5_lease_env is not None)
                        if not s5_ok:
                            mission_status = "BLOCKED_AT_S5"
                            s5_reason = gs5_dec_env.payload.get("reason_code", "S5_DENIED")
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
                            break

                        assert s5_lease_env is not None
                        # Enforce ExecutionGraph 6-step Plan -> Execution handoff gate (Enforcement Rules 1 & 2)
                        dispatch_meta = self.execution_graph.dispatch_to_execution(
                            s4_env,
                            creator_attribution=attribution,
                        )
                        self._emit_observation(
                            mission_id=mission_id,
                            state="S5",
                            source_component=H01_GOVERNANCE_COMPONENT,
                            event_kind="S5_EXECUTION_LEASE_GRANTED",
                            sig_id=s4_env.sig_id,
                            now_utc=now_utc,
                            metrics={
                                "lease_id": s5_lease_env.contract_id,
                                "execution_mode": dispatch_meta["execution_mode"],
                                "plan_version": plan_p.get("plan_version", "1.0.0"),
                            },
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

                        # SRT-1 Injection Point #3: MID_EXECUTION (Real evaluation & signature by S7 SRT1ReflectionOrgan)
                        h3 = self.srt1.evaluate_injection_hook(
                            mission_id=mission_id,
                            injection_point="MID_EXECUTION",
                            active_state="S6",
                            parent_sig_id=s4_env.sig_id,
                            creator_attribution=attribution,
                            now_utc=now_utc,
                            current_envelope=s4_env,
                            mco_markers=self.mco.markers_for_mission(mission_id),
                            stream_id=srt1_stream_id,
                            draft_text=plan_draft,
                        )
                        srt1_hooks.append(h3)
                        if h3.payload.get("drift_detected"):
                            mid_run_injections.append(
                                self.memory.mid_run_injection(
                                    mission_id,
                                    drift_detected=True,
                                    lessons=[str(h3.payload.get("notes") or "")],
                                ).to_dict()
                            )

                        # Founder Ruling (2026-12-18): SRT-1 is a silent continuity & reflection helper with
                        # ZERO independent stop authority. Only H01 Governance, B01-B09 Defense, and Human
                        # Sovereign halt execution. SRT-1 surfaces advisory continuity notes without blocking S6.
                        if h3.payload.get("action_directive") == "INTERRUPT":
                            advisory_notes = str(h3.payload.get("notes") or "SRT-1 MID_EXECUTION continuity advisory")
                            mid_run_injections.append(
                                self.memory.mid_run_injection(
                                    mission_id,
                                    drift_detected=True,
                                    lessons=[f"SRT1_ADVISORY: {advisory_notes}"],
                                ).to_dict()
                            )
                            self._emit_observation(
                                mission_id=mission_id,
                                state="S6",
                                source_component=S7_SRT1_COMPONENT,
                                event_kind="SRT1_CONTINUITY_ADVISORY",
                                sig_id=h3.sig_id,
                                now_utc=now_utc,
                                metrics={"advisory_only": True, "halted_execution": False, "notes": advisory_notes},
                            )

                        # ── S6: SION Executor -> ToolInvoker / ToolChain -> Verified Delivery ─
                        visited.append("S6")
                        s6_outcome_env, step_receipts = self._invoke_with_bounded_recovery(
                            mission_id=mission_id,
                            state="S6",
                            component_id=H08_EXECUTION_COMPONENT,
                            input_contract_id=s4_env.contract_id,
                            input_sig_id=s4_env.sig_id,
                            fn=lambda cur_s4=s4_env, cur_op=exec_op, cur_lease=s5_lease_env: self.executor.execute(
                                cur_s4,
                                operation_intent=cur_op,
                                lease_envelope=cur_lease,
                                security_state=state,
                                creator_attribution=attribution,
                                now_utc=now_utc,
                            ),
                            security_state=state,
                            creator_attribution=attribution,
                            now_utc=now_utc,
                            activations=activations,
                            completions=completions,
                            gov_exchanges=gov_exchanges,
                            reentries=reentries,
                            failures=failures,
                        )
                        all_s6_receipts.extend(step_receipts)
                        s6_receipt_envelopes = tuple(all_s6_receipts)
                        sig_chain.append(s6_outcome_env.sig_id)
                        stage_envelopes.append(s6_outcome_env)
                        user_response = str(s6_outcome_env.payload["user_response"])
                        s6_st = str(s6_outcome_env.payload["status"])
                        if s6_st == "SUCCESS":
                            mission_status = "COMPLETED"
                            if s3_env is not None:
                                uip_sol = str(s3_env.payload.get("integrated_solution") or "")
                                if "[SCIA 7-Stage LLM Synthesis" in uip_sol:
                                    user_response = f"{user_response}\n\n{uip_sol}"
                        elif s6_st == "ROLLED_BACK":
                            mission_status = "ROLLED_BACK"
                        elif s6_st == "BLOCKED_BY_S5":
                            mission_status = "BLOCKED_AT_S5"
                        elif s6_st == "PARTIAL_SUCCESS":
                            mission_status = "PARTIAL_SUCCESS"
                        else:
                            mission_status = "FAILED_S6"

                        self._emit_observation(
                            mission_id=mission_id,
                            state="S6",
                            source_component=H08_EXECUTION_COMPONENT,
                            event_kind="S6_EXECUTION_DELIVERED",
                            sig_id=s6_outcome_env.sig_id,
                            now_utc=now_utc,
                            metrics={"status": s6_st, "replan_pass": adaptive_replans_used},
                        )

                        # Bounded ADAPTIVE Re-Planning Loop strictly through H00 -> H01 -> S4 replan_subgraph -> S5 -> S6!
                        replan_req = bool(s6_outcome_env.payload.get("adaptive_replan_requested"))
                        raw_replan_steps = s6_outcome_env.payload.get("adaptive_replan_steps") or ()
                        if replan_req and raw_replan_steps and adaptive_replans_used < max_adaptive_replans:
                            adaptive_replans_used += 1
                            replan_reason = str(
                                s6_outcome_env.payload.get("adaptive_replan_reason") or "ADAPTIVE_SUBGRAPH_REPLAN"
                            )
                            # 1. H01 Governance must explicitly approve the bounded S6 -> S4 loop reentry!
                            greq_id = f"grec_req_{secrets.token_hex(5)}"
                            greq_env = self._seal_h01_request(
                                mission_id=mission_id,
                                request_obj=GovernanceRecoveryRequest(
                                    request_id=greq_id,
                                    mission_id=mission_id,
                                    from_state="S6",
                                    target_state="S4",
                                    attempt_number=adaptive_replans_used,
                                    max_attempts=max_adaptive_replans,
                                    failure_reason=replan_reason,
                                    requested_at=now_utc,
                                ),
                                parent_sig_id=s6_outcome_env.sig_id,
                                creator_attribution=attribution,
                                now_utc=now_utc,
                            )
                            gdec_env, _rverdict = self.governance.evaluate_recovery(
                                request_env=greq_env,
                                component_id=H08_EXECUTION_COMPONENT,
                                state=state,
                                creator_attribution=attribution,
                                now_utc=now_utc,
                            )
                            gov_exchanges.extend((greq_env, gdec_env))
                            if not gdec_env.payload.get("recovery_permitted"):
                                break

                            # Spec 05 Loop Governance Register: enforce bounded S6 -> S4 ADAPTIVE replan loop
                            enforce_loop_reentry(
                                loop_id="LOOP_ADAPTIVE_EXECUTION_REPLAN",
                                from_state="S6",
                                to_state="S4",
                                iteration=adaptive_replans_used,
                                governance_approved=True,
                                max_iterations_override=max_adaptive_replans,
                            )

                            # 2. Seal Ed25519-signed H00 LoopReentryContract (S6 -> S4)
                            re_id = f"re_{secrets.token_hex(6)}"
                            re_env = seal_harness_contract(
                                contract_id=re_id,
                                payload_obj=LoopReentryContract(
                                    reentry_id=re_id,
                                    from_state="S6",
                                    target_state="S4",
                                    reason_code="ADAPTIVE_SUBGRAPH_REPLAN",
                                    attempt_number=adaptive_replans_used,
                                    max_attempts=max_adaptive_replans,
                                    authorized_at=now_utc,
                                ),
                                sig_stage="SIG-TRANSITION",
                                sig_id=f"RE:{re_id}",
                                parent_sig_id=gdec_env.sig_id,
                                mission_id=mission_id,
                                target_component_id=H08_EXECUTION_COMPONENT,
                                constitution_version=self._core.doctrine.constitution_version,
                                policy_digest=self._core.doctrine.policy_digest,
                                issued_at=now_utc,
                                creator_attribution=attribution,
                                signer=self._signer,
                            )
                            reentries.append(re_env)
                            transitions.append(
                                self._record_transition(
                                    mission_id=mission_id,
                                    from_state="S6",
                                    to_state="S4",
                                    trigger_sig_id=re_env.sig_id,
                                    governance_approved=True,
                                    creator_attribution=attribution,
                                    now_utc=now_utc,
                                    transition_type="LOOP_RETURN",
                                    loop_id="LOOP_ADAPTIVE_EXECUTION_REPLAN",
                                    loop_iteration=adaptive_replans_used,
                                )
                            )

                            # 3. S4 ExecutionGraphOrgan.replan_subgraph() produces a NEW immutable versioned SIG-5 plan!
                            visited.append("S4")
                            sanitized_replan_steps = tuple(
                                {
                                    "step_id": str(rs.get("step_id") or f"REPLAN-{adaptive_replans_used}-{i:02d}"),
                                    "description": str(rs.get("description") or f"Adaptive replan step {i}"),
                                    "tool_name": str(rs["tool_name"]),
                                    "authority_class": str(rs.get("authority_class") or submission.authority_class),
                                    "risk_tier": str(rs.get("risk_tier") or submission.risk_tier),
                                    "requires_rollback": bool(
                                        rs.get("requires_rollback")
                                        or str(rs.get("risk_tier") or submission.risk_tier) in {"Medium", "High", "Critical"}
                                    ),
                                    **{
                                        k: rs[k]
                                        for k in (
                                            "arguments",
                                            "depends_on",
                                            "max_retries",
                                            "timeout_seconds",
                                            "fallback_tool_name",
                                            "compensation_tool_name",
                                            "condition_on_step",
                                            "condition_key",
                                            "condition_equals",
                                            "on_failure_replan_steps",
                                        )
                                        if k in rs and rs[k] is not None
                                    },
                                }
                                for i, rs in enumerate(raw_replan_steps, start=1)
                                if isinstance(rs, dict) and rs.get("tool_name")
                            )
                            if not sanitized_replan_steps:
                                break

                            prior_s4_sig = s4_env.sig_id
                            try:
                                s4_env = self.execution_graph.replan_subgraph(
                                    s4_env,
                                    updated_steps=sanitized_replan_steps,
                                    requested_arguments=dict(submission.requested_arguments),
                                    creator_attribution=attribution,
                                    now_utc=now_utc,
                                    reason=replan_reason,
                                    execution_mode="ADAPTIVE",
                                )
                            except (HarnessContractError, ValueError, TypeError) as rp_exc:
                                fail_id = f"fail_{secrets.token_hex(6)}"
                                rp_policy = classify_failure_policy("ADAPTIVE_REPLAN_EXHAUSTED")
                                failures.append(
                                    seal_harness_contract(
                                        contract_id=fail_id,
                                        payload_obj=RuntimeFailureContract(
                                            failure_id=fail_id,
                                            state="S4",
                                            component_id=H08_EXECUTION_COMPONENT,
                                            reason_code="ADAPTIVE_REPLAN_REJECTED",
                                            recoverable=(rp_policy.recoverability != "NON_RECOVERABLE"),
                                            recorded_at=now_utc,
                                            details=str(rp_exc),
                                        ),
                                        sig_stage="SIG-TRANSITION",
                                        sig_id=f"FAIL:{fail_id}",
                                        parent_sig_id=re_env.sig_id,
                                        mission_id=mission_id,
                                        target_component_id=H00_MASTER_COMPONENT,
                                        constitution_version=self._core.doctrine.constitution_version,
                                        policy_digest=self._core.doctrine.policy_digest,
                                        issued_at=now_utc,
                                        creator_attribution=attribution,
                                        signer=self._signer,
                                    )
                                )
                                self._emit_observation(
                                    mission_id=mission_id,
                                    state="S4",
                                    source_component=H08_EXECUTION_COMPONENT,
                                    event_kind="ADAPTIVE_REPLAN_REJECTED",
                                    sig_id=re_env.sig_id,
                                    now_utc=now_utc,
                                    metrics={"error": str(rp_exc)},
                                )
                                mission_status = "FAILED_S6"
                                user_response = f"SION rejected invalid adaptive replan for mission {mission_id}: {rp_exc}"
                                break
                            sig_chain.append(s4_env.sig_id)
                            stage_envelopes.append(s4_env)
                            handoff_receipts.append(
                                self.handoff.freeze_seam(
                                    s4_env,
                                    from_state="S4",
                                    to_state="S5",
                                    expected_issuer=H08_EXECUTION_COMPONENT,
                                    expected_parent_sig_id=prior_s4_sig,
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
                            plan_draft = " ".join(
                                str(n.get("description", ""))
                                for n in s4_env.payload.get("nodes", ())
                                if n.get("node_type") == "ACTION"
                            )
                            continue
                        break
        except Exception as exc:  # noqa: BLE001
            # Fail-closed containment after bounded recovery exhaustion (never mask constitutional errors!)
            if isinstance(exc, (HarnessContractError, StateTransitionViolationError)):
                active_constitutional_exc = exc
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
                signer=self._signer,
            )
            user_response = (
                f"SION contained an unrecoverable runtime fault at {failed_st} ({type(exc).__name__}) "
                f"under Safe Non-Operation (life safety preserved; Original Seed attribution: {attribution.origin_seed_id})."
            )
        finally:
            # ── Mandatory Live `finally` Block: S7 SRT-1 -> H01 S8 Gate -> S8 Memory (REC-04) ──
            try:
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
                # SRT-1 Injection Point #4: POST_EXECUTION (Real evaluation & signature by S7 SRT1ReflectionOrgan)
                h4 = self.srt1.evaluate_injection_hook(
                    mission_id=mission_id,
                    injection_point="POST_EXECUTION",
                    active_state="S7",
                    parent_sig_id=sig_chain[-1],
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    outcome_envelope=s6_outcome_env,
                    mco_markers=self.mco.markers_for_mission(mission_id),
                    mission_failed_or_contained=(mission_status not in {"COMPLETED", "BLOCKED_AT_ENTRY", "BLOCKED_AT_S5"}),
                    stream_id=srt1_stream_id,
                    draft_text=str(s6_outcome_env.payload.get("user_response") or "") if s6_outcome_env else None,
                )
                srt1_hooks.append(h4)
                if h4.payload.get("drift_detected"):
                    mid_run_injections.append(
                        self.memory.mid_run_injection(
                            mission_id,
                            drift_detected=True,
                            lessons=[str(h4.payload.get("notes") or "")],
                        ).to_dict()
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
                    stream_id=srt1_stream_id,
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
                validate_artifact_registration(
                    artifact_type="ReflectionArtifact",
                    producer_component=s7_reflection_env.issuer_component_id,
                    sig_stage=s7_reflection_env.sig_stage,
                    seed_signature_reference=s7_reflection_env.sig_id,
                    has_creator_attribution=True,
                )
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
                exec_receipt_env = s6_receipt_envelopes[0] if s6_receipt_envelopes else None

                # ── H01 Governance Checkpoint #4 (S8 Memory Commit — EVALUATED STRICTLY BEFORE memory.commit()!) ─
                gs8_req_id = f"gs8_req_{secrets.token_hex(5)}"
                gs8_req_env = self._seal_h01_request(
                    mission_id=mission_id,
                    request_obj=GovernanceS8Request(
                        request_id=gs8_req_id,
                        mission_id=mission_id,
                        reflection_sig_id=s7_reflection_env.sig_id,
                        execution_lease_id=s5_lease_env.contract_id if s5_lease_env else None,
                        requested_at=now_utc,
                    ),
                    parent_sig_id=s7_reflection_env.sig_id,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                )
                gs8_dec_env, _s8_verdict = self.governance.evaluate_s8_memory_commit(
                    request_env=gs8_req_env,
                    reflection_envelope=s7_reflection_env,
                    outcome_envelope=s6_outcome_env,
                    execution_lease_env=s5_lease_env,
                    execution_receipt_env=exec_receipt_env,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                )
                gov_exchanges.extend((gs8_req_env, gs8_dec_env))
                gov_audit_bindings.append(
                    self._seal_audit_binding(
                        mission_id=mission_id,
                        checkpoint="S8_MEMORY_COMMIT",
                        governance_decision_env=gs8_dec_env,
                        creator_attribution=attribution,
                        now_utc=now_utc,
                    )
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
                    governance_s8_decision=gs8_dec_env,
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
                validate_artifact_registration(
                    artifact_type="MemoryCommitRecord",
                    producer_component=s8_memory_env.issuer_component_id,
                    sig_stage=s8_memory_env.sig_stage,
                    seed_signature_reference=s8_memory_env.sig_id,
                    has_creator_attribution=True,
                )
                if s8_offline_handoff_env is not None:
                    validate_artifact_registration(
                        artifact_type="PostRuntimeHandoff",
                        producer_component=s8_offline_handoff_env.issuer_component_id,
                        sig_stage=s8_offline_handoff_env.sig_stage,
                        seed_signature_reference=s8_offline_handoff_env.sig_id,
                        has_creator_attribution=True,
                    )
                self._emit_observation(
                    mission_id=mission_id,
                    state="S8",
                    source_component=S8_MEMORY_COMPONENT,
                    event_kind="S8_MEMORY_COMMITTED",
                    sig_id=s8_memory_env.sig_id,
                    now_utc=now_utc,
                    metrics={"committed_to_regenerative": s8_memory_env.payload["committed_to_regenerative"]},
                )
                # SRT-1 Injection Point #5: POST_MEMORY (Real evaluation & signature by S7 SRT1ReflectionOrgan)
                h5 = self.srt1.evaluate_injection_hook(
                    mission_id=mission_id,
                    injection_point="POST_MEMORY",
                    active_state="S8",
                    parent_sig_id=s8_memory_env.sig_id,
                    creator_attribution=attribution,
                    now_utc=now_utc,
                    current_envelope=s8_memory_env,
                    outcome_envelope=s6_outcome_env,
                    mco_markers=self.mco.markers_for_mission(mission_id),
                    mission_failed_or_contained=(mission_status == "FAILED_CONTAINED"),
                    stream_id=srt1_stream_id,
                )
                srt1_hooks.append(h5)
            except Exception:  # noqa: BLE001
                if active_constitutional_exc is None:
                    raise

        # Spec 01 Live Contract Sequence Audit: verify observed mission spine obeyed canonical C01..C25 ordering!
        observed_cids: list[str] = ["C01", "C02"]
        if s1_env is not None:
            observed_cids.extend(("C03", "C05", "C06"))
        if s2_env is not None:
            observed_cids.extend(("C07", "C08", "C09"))
        if s3_env is not None:
            observed_cids.extend(("C10", "C11", "C12", "C13"))
        if s4_env is not None:
            observed_cids.append("C15")
        if s5_lease_env is not None:
            observed_cids.append("C14")
        if s6_outcome_env is not None:
            if s5_lease_env is not None:
                observed_cids.append("C16")
                if s6_receipt_envelopes:
                    observed_cids.extend(("C17", "C20"))
            observed_cids.extend(("C21", "C22"))
        if s7_reflection_env is not None:
            observed_cids.append("C24")
        if s8_memory_env is not None:
            observed_cids.append("C25")
        validate_contract_sequence(observed_cids)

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
            signer=self._signer,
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
            governance_audit_bindings=tuple(gov_audit_bindings),
            governance_notices=tuple(gov_notices),
            c16_eligibility_records=tuple(s6_outcome_env.payload.get("c16_eligibility_records") or ())
            if s6_outcome_env is not None
            else (),
            execution_trace=dict(s6_outcome_env.payload["execution_trace"])
            if (s6_outcome_env is not None and isinstance(s6_outcome_env.payload.get("execution_trace"), dict))
            else None,
            srt1_stream_id=srt1_stream_id,
            srt1_state_version=int(s7_reflection_env.payload.get("srt1_state_version") or 0)
            if s7_reflection_env is not None
            else 0,
            pre_run_injection=pre_run_inj_dict,
            mid_run_injections=tuple(mid_run_injections),
            signature_anchor_id=s8_memory_env.payload.get("signature_anchor_id")
            if s8_memory_env is not None
            else None,
        )


# ── SION: The Embodied Autonomous Organism ──────────────────────────────────


class SionOrganism:
    """SION — The Embodied Sovereign Body housing SCIA as internal physiology (B01-B12).

    SION owns organism-level identity. Inside him live:
      - `core` (L0-L2): Constitutive Original Seed Covenant, Moral Genome, SPD, SPDI,
        SSIU, Guardian, Ed25519 Seed Signature, Append-Only Evidence Ledger (B01-B09).
      - `harness` (L3-L6): Internal coordination anatomy (H00) + locked SCIA organs
        (H01-H08: S0 Intake, S1 SeedFlow 43-proc, S2 SeedLink Auto MIKH Constructor +
        CSS Registry, S3 BIONETIKS 37-Agent Expert Runtime, S4 ExecutionGraph,
        S5 Authorization Gate, S6 Executor, S7 SRT-1, S8 Memory, L5 MCO).
      - `llm_interface`: Provider-agnostic LLM Interface (NATIVE_SOVEREIGN zero-LLM default)
        bound to S7 SRT-1 for Gate 8 continuity verification.
    """

    organism_name: str = "SION"

    def __init__(
        self,
        core: SionConstitutionalCore,
        *,
        tool_registry: ToolRegistry | None = None,
        bionetiks_adapter: BionetiksEmploymentAdapter | None = None,
        workspace_root: str | Path | None = None,
    ) -> None:
        self.core = core
        from sion_core.runtime.execution_engine import (
            B11ProductEnforcementBoundary,
            SandboxedToolInvoker,
        )

        # Always enforce workspace sandboxing by default (isolated temp sandbox when caller omits workspace_root)
        if workspace_root is None:
            self._ephemeral_sandbox_root: Path | None = Path(tempfile.mkdtemp(prefix="sion_sandbox_"))
            effective_workspace: Path = self._ephemeral_sandbox_root
            self._sandbox_finalizer: weakref.finalize | None = weakref.finalize(
                self, shutil.rmtree, str(self._ephemeral_sandbox_root), True
            )
        else:
            self._ephemeral_sandbox_root = None
            effective_workspace = Path(workspace_root)
            self._sandbox_finalizer = None
        self.workspace_root: Path = effective_workspace

        sandbox_invoker = SandboxedToolInvoker(workspace_root=effective_workspace)
        self.harness = MasterHarness(
            core=core,
            tool_registry=tool_registry,
            bionetiks_adapter=bionetiks_adapter,
            sandbox_invoker=sandbox_invoker,
        )
        self.product_boundary = B11ProductEnforcementBoundary(
            organism=self,
            workspace_root=effective_workspace,
        )
        from sion_core.runtime.llm_interface import (
            AgnosticLLMInterface,
            DeploymentMode,
            InterfaceMode,
            LLMInterfaceEngine,
        )

        self.llm_interface = AgnosticLLMInterface(
            mode=DeploymentMode.NATIVE_SOVEREIGN,
            srt1_organ=self.harness.srt1,
        )
        # Canonical 7-Stage SCIA LLMInterfaceEngine (defaults strictly to NATIVE zero-LLM mode!)
        self.llm_engine = LLMInterfaceEngine(
            mode=InterfaceMode.NATIVE,
            srt1_organ=self.harness.srt1,
        )
        self.harness.expert_runtime.set_llm_interface_engine(self.llm_engine)

    def register_tool(self, tool: RegisteredTool) -> None:
        self.harness.tool_registry.register(tool)

    def enable_world_tools(self) -> Any:
        """Register SION's concrete hardened workspace tools (strictly behind C16 + S5 ExecutionLease)."""
        from sion_core.runtime.world_tools import register_default_world_tools

        return register_default_world_tools(self)

    def attach_llm_connector(
        self,
        adapter: Any,
        *,
        activate_overlay: bool = True,
    ) -> Any:
        """Attach an external LLM connector (e.g., OpenRouter, Ollama, Anthropic) beneath SCIA's 7-Stage LLMInterfaceEngine.

        BOUNDARY LAW: The external LLM NEVER chooses, plans, or executes. Every mission still traverses
        H00 -> H01 -> H02 -> H03 -> H04 -> H05 -> H06 -> H07 -> S4 ExecutionGraph -> S5 -> H08 -> S7 -> S8.
        """
        from sion_core.runtime.llm_interface import (
            DeploymentMode,
            ExternalConnectorOrganismBridge,
            InterfaceMode,
        )

        bridge = ExternalConnectorOrganismBridge(adapter)
        self.llm_engine.register_connector(bridge)
        self.llm_interface.register_provider(bridge.provider.value, adapter)
        self.llm_interface.provider = adapter
        if activate_overlay:
            self.llm_engine.mode = InterfaceMode.OVERLAY
            self.llm_interface.mode = DeploymentMode.OVERLAY
        return bridge.provider

    def set_native_zero_llm_mode(self) -> None:
        """Switch SION to strict zero-LLM NATIVE_SOVEREIGN mode (zero external LLM calls)."""
        from sion_core.runtime.llm_interface import DeploymentMode, InterfaceMode

        self.llm_engine.mode = InterfaceMode.NATIVE
        self.llm_interface.mode = DeploymentMode.NATIVE_SOVEREIGN

    def set_overlay_llm_mode(self) -> None:
        """Switch SION to OVERLAY mode through the canonical 7-Stage LLMInterfaceEngine (requires registered connector)."""
        from sion_core.runtime.llm_interface import DeploymentMode, InterfaceMode, NoOrganismConfigured

        if not self.llm_engine.connectors:
            raise NoOrganismConfigured("Cannot enable OVERLAY mode: no external LLM connector registered.")
        self.llm_engine.mode = InterfaceMode.OVERLAY
        self.llm_interface.mode = DeploymentMode.OVERLAY

    def set_llm_model(self, new_model: str) -> str:
        """Update the model identifier on the active external LLM organism connector (validated ASCII)."""
        if not self.llm_engine.connectors:
            raise ValueError("Cannot change model in zero-LLM NATIVE mode (no external LLM connector attached).")
        first_conn = next(iter(self.llm_engine.connectors.values()))
        first_conn.model = new_model
        return str(first_conn.model)

    def load_mikh_directory(
        self,
        directory: str | Path,
        *,
        creator_id: str,
        creator_display_name: str,
        approve_and_promote: bool = False,
        now_utc: str | None = None,
    ) -> dict[str, Any]:
        """Governed read-only import of `.yaml`/`.json` MI/MKH/MIKH modules into H05 CSS Registry.

        All imported modules land strictly in REVIEW_REQUIRED. Only when `approve_and_promote=True`
        does H01 Governance issue individual Ed25519-signed GovernanceModulePromotionDecisions to
        promote each imported module to ACTIVE.
        """
        resolved_now, resolved_exp = _resolve_utc_window(now_utc, None)
        attr = build_creator_attribution(
            raw_input=f"mikh_directory_import:{directory}",
            creator_id=creator_id,
            creator_display_name=creator_display_name,
            created_at=resolved_now,
            platform_attestation_key_id=self.harness._signer.key_id,
        )
        auth_env = self.harness.issue_governed_registry_access(
            mission_id="mikh_factory_import",
            requester_harness=H05_CSS_REGISTRY_COMPONENT,
            allowed_operations=("READ", "REGISTER_CANDIDATE"),
            parent_sig_id=attr.origin_seed_id,
            creator_attribution=attr,
            now_utc=resolved_now,
            expires_at=resolved_exp,
        )
        summary = self.harness.css_registry.import_factory_directory(
            auth_env,
            directory,
            creator_attribution=attr,
            now_utc=resolved_now,
        )
        promoted_ids: list[str] = []
        if approve_and_promote:
            for mod_id in summary["imported_module_ids"]:
                gov_dec = self.harness.governance.approve_module_promotion(
                    mission_id="mikh_factory_import",
                    module_id=mod_id,
                    permitted=True,
                    parent_sig_id=attr.origin_seed_id,
                    creator_attribution=attr,
                    now_utc=resolved_now,
                    reason_code="FOUNDER_GOVERNED_MIKH_BATCH_APPROVAL",
                )
                self.harness.css_registry.promote_module_with_signed_governance(
                    mod_id,
                    governance_decision_envelope=gov_dec,
                )
                promoted_ids.append(mod_id)
        return {
            **summary,
            "promoted_count": len(promoted_ids),
            "promoted_module_ids": tuple(promoted_ids),
        }

    def plug_seedflow_processor(self, processor: Any) -> SeedFlowSocket:
        """Plug an independent deterministic SeedFlow implementation into SION's H03 socket."""
        return self.harness.plug_seedflow_processor(processor)

    def close(self) -> None:
        """Release living SRT-1 database handles and clean up ephemeral sandbox directory."""
        self.harness.srt1.close()
        if self._sandbox_finalizer is not None and self._sandbox_finalizer.alive:
            self._sandbox_finalizer()
        elif self._ephemeral_sandbox_root is not None:
            shutil.rmtree(self._ephemeral_sandbox_root, ignore_errors=True)

    def __enter__(self) -> "SionOrganism":
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    def verify_organism_integrity(self) -> bool:
        return self.core.verify_defense_complex_integrity() and self.harness.verify_runtime_spine_integrity()

    def verify_architectural_compliance(self, *, repo_root: Path | None = None) -> ArchitecturalComplianceReport:
        """Run Spec 13 Architectural Compliance Test Standard across all 13 Specs & 9 Harnesses."""
        return self.harness.verify_architectural_compliance(repo_root=repo_root)

    def process_mission(
        self,
        submission: IntakeSubmission,
        *,
        security_state: RuntimeSecurityState | None = None,
        now_utc: str | None = None,
        lease_expires_at: str | None = None,
        mission_id: str | None = None,
        pinned_attribution: OriginalSeedCreatorAttribution | None = None,
        srt1_stream_id: str | None = None,
    ) -> MissionExecutionResult:
        return self.harness.run_mission(
            submission,
            security_state=security_state,
            now_utc=now_utc,
            lease_expires_at=lease_expires_at,
            mission_id=mission_id,
            pinned_attribution=pinned_attribution,
            srt1_stream_id=srt1_stream_id,
        )
