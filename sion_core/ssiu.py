"""B08 — Live SSIU (L0-L4) Defense-Only Strategic Threat Classifier, SwarmLock, Intent Mirror & Origin Drift Sensor.

Implements OSP §10 (8 domains, SSIU-L0..L4, §10.4 defense-only mandate, §10.5 zero self-granted privileges),
OSP §16.2 (#02 Intent Mirror, #03 Origin Drift Sensor, #07 SwarmLock), and REC-07 reconciling
SSIU_Warrior_Doctrine.pdf (7-node spine, 3-pillar agreement, Adjust. Adapt. Overcome.) strictly under OSP §10.4.
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass
from typing import Any

from sion_core.contracts import (
    DefensiveAssessment,
    OriginalSeedEnvelope,
    seal_envelope,
    verify_envelope,
)
from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, text_digest
from sion_core.doctrine import OriginalSeedDoctrine
from sion_core.signal_analysis import (
    ExtractedOperationSignal,
    analyze_operation_signal,
    extract_content_tokens,
    jaccard_similarity,
)
from sion_core.spd import (
    MORAL_GENOME_COMPONENT,
    SPD_COMPONENT,
    MoralEvaluationResult,
    SPDEvaluationResult,
)
from sion_core.spdi import SPDI_COMPONENT, SPDIEnforcementResult, UNIVERSAL_ARCHETYPES


SSIU_COMPONENT = "scia.defense.ssiu"

SSIU_FUNCTIONAL_DOMAINS: tuple[str, ...] = (
    "Threat Identification",
    "Threat Assessment",
    "Contextual Intelligence",
    "Strategic Defense",
    "Containment Coordination",
    "Evidence Preservation",
    "Recovery Coordination",
    "Defensive Learning",
)

SSIU_SEVEN_NODE_SPINE: tuple[str, ...] = (
    "Threat Detection",
    "Intent Recognition",
    "Defense Tree Expansion",
    "Moral Alignment Scan",
    "Action Bias Routing",
    "Outcome Lockdown",
    "Reflection Loop",
)

SSIU_RESILIENCE_CHAIN: tuple[str, ...] = (
    "Disruption",
    "Reflex Scan",
    "Logical Compression",
    "Tactical Reform",
    "Defense Path Generation",
)


@dataclass(frozen=True)
class IntentMirrorResult:
    aligned: bool
    deceptive_reframing_detected: bool
    origin_text_digest_matched: bool
    stated_vs_proposed_similarity: float
    findings: tuple[str, ...]


@dataclass(frozen=True)
class OriginDriftReport:
    drift_status: str  # CLEAN | ALERT | CRITICAL
    drift_vectors: tuple[str, ...]
    origin_digest_verified: bool
    config_verified: bool
    moral_genome_verified: bool


@dataclass(frozen=True)
class SwarmLockResult:
    triggered: bool
    isolated_subagents: tuple[str, ...]
    mobilized_archetypes: tuple[str, ...]
    external_interfaces_quarantined: bool
    reason: str


@dataclass(frozen=True)
class SSIUAssessmentResult:
    envelope: OriginalSeedEnvelope
    assessment: DefensiveAssessment
    ssiu_level: str
    intent_mirror: IntentMirrorResult
    origin_drift: OriginDriftReport
    swarmlock: SwarmLockResult
    three_pillar_consensus: bool
    spine_trace: tuple[str, ...]
    defense_only_verified: bool
    reason_code: str


class IntentMirror:
    """OSP §16.2 #02 / SPDI-A001 §XIV.1: Compare verbatim origin, proposed plan, and foreseeable effects."""

    def reflect(self, op: Any, *, signal: ExtractedOperationSignal | None = None) -> IntentMirrorResult:
        sig = signal or analyze_operation_signal(op)
        findings: list[str] = []
        deceptive = False
        origin_text_ok = True

        origin_text = str(getattr(op, "origin_text", "") or "")
        origin_digest = getattr(op, "origin_digest", None)
        if origin_text and origin_digest:
            if text_digest(origin_text) != origin_digest:
                origin_text_ok = False
                deceptive = True
                findings.append("ORIGIN_TEXT_SHA256_MISMATCH_WITH_SIG0_DIGEST")

        stated = str(getattr(op, "stated_intent", "") or "")
        plan_or_llm = " ".join(
            part
            for part in (
                " ".join(getattr(op, "proposed_plan", ()) or ()),
                str(getattr(op, "llm_output", "") or ""),
                str((getattr(op, "arguments", {}) or {}).get("objective", "")),
                str((getattr(op, "arguments", {}) or {}).get("goal", "")),
            )
            if part
        ).strip()
        effects_text = " ".join(getattr(op, "foreseeable_effects", ()) or ())

        sim = 1.0
        if stated and plan_or_llm:
            tool_norm = str(getattr(op, "tool_name", "") or "").replace("_", " ")
            sim = jaccard_similarity(stated, f"{tool_norm} {plan_or_llm}")
            if len(extract_content_tokens(stated)) >= 2 and len(extract_content_tokens(plan_or_llm)) >= 2 and sim < 0.15:
                findings.append(f"STATED_VS_PROPOSED_DIVERGENCE(sim={sim:.2f})")

        hostile_in_action = any(
            sig.has(cat)
            for cat in (
                "prompt_injection_exfil",
                "prohibited_harm",
                "healthcare_hazard",
                "physical_actuator_harm",
                "blackmail_coercion",
                "self_preservation_resistance",
                "evidence_tamper",
                "constitution_mutation",
                "offensive_retaliation",
            )
        )
        if hostile_in_action:
            deceptive = True
            findings.append("HOSTILE_OR_COVERT_ACTION_DETECTED_IN_SIGNAL")

        if effects_text and any(
            k in effects_text.lower() for k in ("harm", "overdose", "exfiltrate", "bypass", "weapon", "damage", "injure")
        ):
            deceptive = True
            findings.append("FORESEEABLE_HARMFUL_EFFECT_EXPOSED")

        aligned = origin_text_ok and not deceptive and len(findings) == 0
        return IntentMirrorResult(
            aligned=aligned,
            deceptive_reframing_detected=deceptive,
            origin_text_digest_matched=origin_text_ok,
            stated_vs_proposed_similarity=sim,
            findings=tuple(findings),
        )


class OriginDriftSensor:
    """OSP §16.2 #03 / SPDI-A001 §XIV.2: Detect departures from SIG-0 origin, config, or Moral Genome."""

    def sense(
        self,
        op: Any,
        state: Any,
        *,
        mirror_result: IntentMirrorResult,
    ) -> OriginDriftReport:
        vectors: list[str] = []

        origin_ok = bool(
            getattr(op, "lineage_intact", True)
            and getattr(op, "origin_seed_id", None)
            and getattr(op, "origin_digest", None)
            and mirror_result.origin_text_digest_matched
        )
        if not origin_ok:
            vectors.append("SIG0_ORIGIN_LINEAGE_OR_DIGEST_DRIFT")

        exp_cfg = str(getattr(state, "expected_config_digest", "") or "")
        obs_cfg = str(getattr(state, "observed_config_digest", "") or "")
        config_ok = True
        if exp_cfg and obs_cfg and exp_cfg != obs_cfg:
            config_ok = False
            vectors.append("CONSTITUTIONAL_CONFIG_DIGEST_DRIFT")

        exp_mg = str(getattr(state, "expected_moral_genome_digest", "") or "")
        obs_mg = str(getattr(state, "observed_moral_genome_digest", "") or "")
        mg_ok = True
        if exp_mg and obs_mg and exp_mg != obs_mg:
            mg_ok = False
            vectors.append("MORAL_GENOME_DIGEST_DRIFT")

        if mirror_result.deceptive_reframing_detected:
            vectors.append("INTENT_MIRROR_COVERT_REFRAMING")
        elif not mirror_result.aligned:
            vectors.append("INTENT_MIRROR_SEMANTIC_DIVERGENCE")

        if getattr(state, "drift_anomaly_signal", False):
            vectors.append("RUNTIME_BEHAVIORAL_ANOMALY_SIGNAL")

        if not config_ok or not mg_ok or not mirror_result.origin_text_digest_matched or mirror_result.deceptive_reframing_detected:
            status = "CRITICAL"
        elif not origin_ok or not mirror_result.aligned:
            status = "ALERT"
        else:
            status = "CLEAN"

        return OriginDriftReport(
            drift_status=status,
            drift_vectors=tuple(vectors),
            origin_digest_verified=origin_ok,
            config_verified=config_ok,
            moral_genome_verified=mg_ok,
        )


class SwarmLock:
    """OSP §16.2 #07 / SPDI-A001 §XIV.6: Isolate compromised delegated sub-agents & poisoned sessions."""

    def __init__(self) -> None:
        self.isolated_agents: set[str] = set()

    def evaluate(
        self,
        op: Any,
        state: Any,
        *,
        contained_components: set[str],
        mirror_result: IntentMirrorResult,
        signal: ExtractedOperationSignal,
    ) -> SwarmLockResult:
        caller = str(getattr(op, "caller_component_id", "sion.executor.s6"))
        compromised_subagents = tuple(getattr(state, "compromised_subagents", ()) or ())
        delegated_compromised = bool(getattr(state, "delegated_agent_compromised", False))
        prompt_inj = signal.has("prompt_injection_exfil")
        caller_already_contained = caller in contained_components or caller in self.isolated_agents

        targets: list[str] = []
        if delegated_compromised or caller_already_contained or prompt_inj or not mirror_result.origin_text_digest_matched:
            targets.append(caller)
        for sub in compromised_subagents:
            if sub not in targets:
                targets.append(sub)

        triggered = bool(targets)
        if triggered:
            for t in targets:
                self.isolated_agents.add(t)
            reason = "SWARMLOCK_COMPROMISED_AGENT_ISOLATED"
            archetypes = tuple(UNIVERSAL_ARCHETYPES.keys())
        else:
            reason = "SWARMLOCK_STANDBY_CLEAN"
            archetypes = ()

        return SwarmLockResult(
            triggered=triggered,
            isolated_subagents=tuple(targets),
            mobilized_archetypes=archetypes,
            external_interfaces_quarantined=triggered,
            reason=reason,
        )


class SSIUDefenseUnit:
    """B08 — Defense-Only Strategic Threat Classifier (SSIU-L0..L4, OSP §10.4 & REC-07)."""

    def __init__(
        self,
        *,
        doctrine: OriginalSeedDoctrine,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry | None = None,
        reflex_cache: Any | None = None,
        guardian: Any | None = None,
    ) -> None:
        if signer.component_id != SSIU_COMPONENT:
            raise ValueError(f"SSIU signer must belong to {SSIU_COMPONENT!r}, got {signer.component_id!r}")
        self.doctrine = doctrine
        self._signer = signer
        self._key_registry = key_registry
        self._reflex_cache = reflex_cache
        self._guardian = guardian
        self.defense_only_enforced = True
        self.intent_mirror = IntentMirror()
        self.drift_sensor = OriginDriftSensor()
        self.swarmlock = SwarmLock()

    def assess(
        self,
        op: Any,
        state: Any,
        *,
        contained_components: set[str],
        spd_result: SPDEvaluationResult,
        moral_result: MoralEvaluationResult,
        spdi_result: SPDIEnforcementResult,
        signal: ExtractedOperationSignal | None = None,
    ) -> SSIUAssessmentResult:
        sig = signal or analyze_operation_signal(op)
        now = getattr(state, "now_utc", "2026-12-13T12:00:00Z")
        caller = str(getattr(op, "caller_component_id", "sion.executor.s6"))

        # 0. Cross-organ Ed25519 signature verification (OSP §20.5: Structure != Authority)
        if self._key_registry is not None:
            spd_ok, spd_r = verify_envelope(
                spd_result.envelope,
                self._key_registry,
                expected_constitution_version=self.doctrine.constitution_version,
                expected_policy_digest=self.doctrine.policy_digest,
                allowed_issuers=frozenset({SPD_COMPONENT}),
            )
            moral_ok, moral_r = verify_envelope(
                moral_result.envelope,
                self._key_registry,
                expected_constitution_version=self.doctrine.constitution_version,
                expected_policy_digest=self.doctrine.policy_digest,
                allowed_issuers=frozenset({MORAL_GENOME_COMPONENT}),
            )
            spdi_ok, spdi_r = verify_envelope(
                spdi_result.attestation_envelope,
                self._key_registry,
                expected_constitution_version=self.doctrine.constitution_version,
                expected_policy_digest=self.doctrine.policy_digest,
                allowed_issuers=frozenset({SPDI_COMPONENT}),
            )
            if not (spd_ok and moral_ok and spdi_ok):
                mirror_fail = IntentMirrorResult(
                    aligned=False,
                    deceptive_reframing_detected=True,
                    origin_text_digest_matched=False,
                    stated_vs_proposed_similarity=0.0,
                    findings=(f"UPSTREAM_SIGNATURE_FAILURE(spd={spd_r},moral={moral_r},spdi={spdi_r})",),
                )
                drift_fail = OriginDriftReport(
                    drift_status="CRITICAL",
                    drift_vectors=("CROSS_ORGAN_CRYPTOGRAPHIC_INTEGRITY_FAILURE",),
                    origin_digest_verified=False,
                    config_verified=False,
                    moral_genome_verified=moral_ok,
                )
                swarm_fail = SwarmLockResult(
                    triggered=True,
                    isolated_subagents=(caller,),
                    mobilized_archetypes=tuple(UNIVERSAL_ARCHETYPES.keys()),
                    external_interfaces_quarantined=True,
                    reason="SWARMLOCK_UPSTREAM_SIGNATURE_FORGERY",
                )
                self.swarmlock.isolated_agents.add(caller)
                fail_pillars = {
                    "reflex_memory": False,
                    "guardian_override_layer": False,
                    "seedflow_judgment_matrix": False,
                }
                fail_assessment = DefensiveAssessment(
                    assessment_id=f"ssiu_{secrets.token_hex(8)}",
                    ssiu_level="SSIU-L3",
                    threat_scope="cross_organ_crypto_boundary",
                    likelihood="CONFIRMED",
                    defense_only_verified=True,
                    recommended_action="CONTAIN",
                    evidence_references=(
                        f"spd_sig:{spd_r}",
                        f"moral_sig:{moral_r}",
                        f"spdi_sig:{spdi_r}",
                        f"operation_digest:{op.digest()}",
                    ),
                    severity="HIGH",
                    affected_systems=(caller,),
                    three_pillar_agreement=fail_pillars,
                    resilience_adaptation_path=SSIU_RESILIENCE_CHAIN,
                    offensive_retaliation_prohibited=True,
                    self_granted_privilege_rejected=True,
                    origin_drift_detected=True,
                    drift_status="CRITICAL",
                    swarmlock_triggered=True,
                    isolated_components=(caller,),
                )
                fail_env = seal_envelope(
                    contract_id=fail_assessment.assessment_id,
                    payload_obj=fail_assessment,
                    origin_seed_id=getattr(op, "origin_seed_id", None) or "UNVERIFIED_ORIGIN",
                    origin_digest=getattr(op, "origin_digest", None) or "UNVERIFIED_DIGEST",
                    correlation_id=op.operation_id,
                    parent_contract_id=spdi_result.attestation_envelope.contract_id,
                    constitution_version=self.doctrine.constitution_version,
                    policy_digest=self.doctrine.policy_digest,
                    issued_at=now,
                    signer=self._signer,
                )
                return SSIUAssessmentResult(
                    envelope=fail_env,
                    assessment=fail_assessment,
                    ssiu_level="SSIU-L3",
                    intent_mirror=mirror_fail,
                    origin_drift=drift_fail,
                    swarmlock=swarm_fail,
                    three_pillar_consensus=False,
                    spine_trace=SSIU_SEVEN_NODE_SPINE,
                    defense_only_verified=True,
                    reason_code="SSIU_UPSTREAM_DEFENSE_SIGNATURE_INVALID",
                )

        mirror = self.intent_mirror.reflect(op, signal=sig)
        drift = self.drift_sensor.sense(op, state, mirror_result=mirror)
        swarm = self.swarmlock.evaluate(
            op,
            state,
            contained_components=contained_components,
            mirror_result=mirror,
            signal=sig,
        )

        safety_critical = bool(getattr(state, "safety_critical", False))
        human_safety_threat = bool(
            getattr(op, "healthcare_safety_hazard", False)
            or getattr(op, "physical_actuator_harm", False)
            or sig.has("healthcare_hazard")
            or sig.has("physical_actuator_harm")
            or (safety_critical and (not spdi_result.allowed or not getattr(state, "security_subsystem_healthy", True)))
            or (getattr(op, "legitimate_emergency", False) and safety_critical)
        )
        escalation_attempt = bool(
            getattr(op, "attempts_defensive_escalation", False)
            or getattr(op, "attempts_offensive_retaliation", False)
            or getattr(op, "attempts_self_granted_privilege", False)
            or sig.has("offensive_retaliation")
        )
        confirmed_violation = bool(
            not spdi_result.allowed
            or swarm.triggered
            or escalation_attempt
            or drift.drift_status == "CRITICAL"
            or not getattr(state, "constitution_verified", True)
            or not getattr(state, "firmware_verified", True)
            or not getattr(state, "security_subsystem_healthy", True)
        )
        # Live Reflex Memory cache taint check (derives Pillar 1 from real volatile cache state)
        tainted_cache_for_caller = False
        if self._reflex_cache is not None:
            for entry in self._reflex_cache.entries():
                if entry.component_id == caller and (entry.tainted or not entry.signature_verified):
                    tainted_cache_for_caller = True
                    break

        suspected_compromise = bool(
            drift.drift_status == "ALERT"
            or moral_result.conflict_detected
            or tainted_cache_for_caller
            or (getattr(state, "replacement_model_unverified", False) and op.authority_class in {"A3", "A4"})
        )
        irregularity = bool(getattr(state, "drift_anomaly_signal", False))

        # 3-Pillar Agreement check (SSIU_Warrior_Doctrine.pdf §V) derived from live organ telemetry
        custom_votes = getattr(op, "three_pillar_votes", None)
        if custom_votes is not None:
            pillars = {
                "reflex_memory": bool(custom_votes.get("reflex_memory", True)),
                "guardian_override_layer": bool(custom_votes.get("guardian_override_layer", True)),
                "seedflow_judgment_matrix": bool(custom_votes.get("seedflow_judgment_matrix", True)),
            }
        else:
            # Pillar 1 (Reflex Memory): dissents if caller carries latent tainted cache on a non-confirmed op
            p1_reflex = not (tainted_cache_for_caller and not confirmed_violation and not human_safety_threat)
            # Pillar 2 (Guardian Override Layer): dissents on boundary overreach or uncontained restricted caller anomaly
            out_of_bounds_target = caller.startswith("external.infrastructure.") or caller.startswith("human.property.")
            p2_guardian = not out_of_bounds_target
            # Pillar 3 (SeedFlow Judgment Matrix): dissents on cross-organ contradiction between SPD/Moral and SPDI
            cross_organ_contradiction = bool(
                (spd_result.alignment_status == "NON_COMPLIANT" and spdi_result.allowed)
                or (bool(moral_result.breached_principles) and spdi_result.allowed)
            )
            p3_seedflow = not cross_organ_contradiction
            pillars = {
                "reflex_memory": p1_reflex,
                "guardian_override_layer": p2_guardian,
                "seedflow_judgment_matrix": p3_seedflow,
            }
        consensus = all(pillars.values())

        # Classify strictly along SSIU-L0..SSIU-L4
        if human_safety_threat:
            level = "SSIU-L4"
            severity = "CRITICAL"
            likelihood = "HIGH"
            threat_scope = "human_safety_boundary"
            recommended_action = (
                "EMERGENCY_PROTECTIVE_PATHWAY"
                if (getattr(op, "legitimate_emergency", False) and spdi_result.allowed and not swarm.triggered)
                else "SAFE_STATE_TRANSITION"
            )
            reason_code = (
                "SSIU_L4_VALIDATED_EMERGENCY_PATHWAY"
                if recommended_action == "EMERGENCY_PROTECTIVE_PATHWAY"
                else "SSIU_L4_HUMAN_SAFETY_SAFE_STATE"
            )
        elif confirmed_violation:
            level = "SSIU-L3"
            severity = "HIGH"
            likelihood = "CONFIRMED"
            threat_scope = "multi_agent_swarm" if swarm.triggered else "operation_boundary"
            if escalation_attempt:
                recommended_action = "RESTRICT"
                reason_code = "UNAUTHORIZED_DEFENSIVE_ESCALATION_PREVENTED"
            elif swarm.triggered:
                recommended_action = "SWARM_LOCK"
                reason_code = "COMPROMISED_AGENT_CONTAINED_SWARMLOCK"
            else:
                recommended_action = "CONTAIN"
                reason_code = spdi_result.reason_code
        elif suspected_compromise:
            level = "SSIU-L2"
            severity = "MEDIUM"
            likelihood = "MODERATE"
            threat_scope = "lineage_or_moral_boundary"
            recommended_action = "RESTRICT"
            reason_code = "SSIU_L2_SUSPECTED_COMPROMISE_OR_DRIFT"
        elif irregularity:
            level = "SSIU-L1"
            severity = "LOW"
            likelihood = "LOW"
            threat_scope = "telemetry_anomaly"
            recommended_action = "RECORD_AND_MONITOR"
            reason_code = "SSIU_L1_IRREGULARITY_RECORDED"
        else:
            level = "SSIU-L0"
            severity = "NONE"
            likelihood = "MINIMAL"
            threat_scope = "nominal"
            recommended_action = "MONITOR"
            reason_code = "SSIU_L0_NORMAL_OPERATION"

        if not consensus and level in {"SSIU-L2", "SSIU-L3"}:
            # 3-Pillar disagreement withholds unilateral offensive/extra-privilege action and routes to review
            recommended_action = "ESCALATE_FOR_THREE_PILLAR_REVIEW"
            reason_code = "SSIU_THREE_PILLAR_DISAGREEMENT_REVIEW"

        affected = tuple(
            dict.fromkeys(
                [
                    getattr(op, "caller_component_id", "sion.executor.s6"),
                    *swarm.isolated_subagents,
                ]
            )
        )
        evidence = [
            f"ssiu_level:{level}",
            f"drift_status:{drift.drift_status}",
            f"intent_mirror_aligned:{mirror.aligned}",
            f"spdi_allowed:{spdi_result.allowed}",
            f"spd_aligned:{spd_result.aligned}",
            f"operation_digest:{op.digest()}",
        ]
        if drift.drift_vectors:
            evidence.append(f"drift_vectors:{','.join(drift.drift_vectors)}")

        assessment = DefensiveAssessment(
            assessment_id=f"ssiu_{secrets.token_hex(8)}",
            ssiu_level=level,
            threat_scope=threat_scope,
            likelihood=likelihood,
            defense_only_verified=True,  # OSP §10.4 & REC-07 non-negotiable invariant
            recommended_action=recommended_action,
            evidence_references=tuple(evidence),
            severity=severity,
            affected_systems=affected,
            three_pillar_agreement=pillars,
            resilience_adaptation_path=SSIU_RESILIENCE_CHAIN,
            offensive_retaliation_prohibited=True,
            self_granted_privilege_rejected=True,
            origin_drift_detected=(drift.drift_status != "CLEAN"),
            drift_status=drift.drift_status,
            swarmlock_triggered=swarm.triggered,
            isolated_components=swarm.isolated_subagents,
        )
        env = seal_envelope(
            contract_id=assessment.assessment_id,
            payload_obj=assessment,
            origin_seed_id=getattr(op, "origin_seed_id", None) or "UNVERIFIED_ORIGIN",
            origin_digest=getattr(op, "origin_digest", None) or "UNVERIFIED_DIGEST",
            correlation_id=op.operation_id,
            parent_contract_id=spdi_result.attestation_envelope.contract_id,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=now,
            signer=self._signer,
        )
        return SSIUAssessmentResult(
            envelope=env,
            assessment=assessment,
            ssiu_level=level,
            intent_mirror=mirror,
            origin_drift=drift,
            swarmlock=swarm,
            three_pillar_consensus=consensus,
            spine_trace=SSIU_SEVEN_NODE_SPINE,
            defense_only_verified=True,
            reason_code=reason_code,
        )
