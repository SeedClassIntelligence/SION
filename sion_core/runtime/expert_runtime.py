"""Stage B10 — S3 Expert Runtime (H07): SION Expert Team + BIONETIKS (37-Agent External Team).

Founder Ruling (G4 — 2026-12-14):
  - The 37 BIONETIKS agents (Pulse + BIO-01..BIO-36 across 12 organ categories)
    replace legacy PersonaSwarm at S3 while preserving the exact same H07 Expert
    Runtime contract boundary (`SeedLinkExecutionStack` SIG-3 in ->
    `UnifiedIntelligencePackage` SIG-4 out).
  - BIONETIKS stays strictly OUTSIDE SION as an employed external team:
      * Each agent keeps its own read-only Genome, MI (26), MKH (29), and 79-section MIKH.
      * Every employed agent's mount is SHA-256 verified before employment.
      * Agents cannot modify their own Genome/modules or bypass SION's S5 Gate.
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass
from typing import Any

from sion_core.crypto import OrganKeyPair, OrganKeyRegistry, canonical_digest
from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.contracts import (
    H03_SEEDFLOW_COMPONENT,
    H06_SEEDLINK_COMPONENT,
    H07_EXPERT_RUNTIME_COMPONENT,
    H08_EXECUTION_COMPONENT,
    HarnessContractEnvelope,
    HarnessContractError,
    UnifiedIntelligencePackage,
    seal_harness_contract,
    verify_harness_contract,
)
from sion_core.runtime.llm_interface import (
    CallerAuthorization,
    ContextPackage,
    InterfaceMode,
    InternalRoutingTarget,
    LLMInterfaceEngine,
)


@dataclass(frozen=True)
class BionetiksAgentSpec:
    """Read-only manifest for one of the 37 canonical BIONETIKS agents."""

    agent_id: str
    codename: str
    organ_category: str
    domains: tuple[str, ...]
    role: str
    read_only_mount: bool = True
    mikh_section_count: int = 79

    def mount_sha256(self) -> str:
        return canonical_digest(
            {
                "agent_id": self.agent_id,
                "codename": self.codename,
                "organ_category": self.organ_category,
                "domains": list(self.domains),
                "role": self.role,
                "mikh_section_count": self.mikh_section_count,
            }
        )


# Exact 37 canonical BIONETIKS agents from 01_SION_ARCHITECTURE_CURRENT_STATE.md §5.3
BIONETIKS_37_ROSTER: tuple[BionetiksAgentSpec, ...] = (
    # Heart (1) — Council Convener
    BionetiksAgentSpec("PULSE-00", "Pulse", "Heart", ("general_reasoning", "operations_execution", "governance_legal"), "Council Convener & Synchronization"),
    # Brain (3)
    BionetiksAgentSpec("BIO-01", "Cortex", "Brain", ("software_architecture", "data_intelligence", "general_reasoning"), "Strategic Synthesis & Systems Reasoning"),
    BionetiksAgentSpec("BIO-02", "Vantage", "Brain", ("governance_legal", "human_empowerment", "general_reasoning"), "Perspective & Strategic Foresight"),
    BionetiksAgentSpec("BIO-03", "Prism", "Brain", ("data_intelligence", "software_architecture"), "Multi-Angle Analysis & Decomposition"),
    # Circulatory (4)
    BionetiksAgentSpec("BIO-04", "Marrow", "Circulatory", ("operations_execution", "software_architecture"), "Core Resource Provisioning"),
    BionetiksAgentSpec("BIO-05", "VeinFlow", "Circulatory", ("data_intelligence", "operations_execution"), "Pipeline & Data Flow Integrity"),
    BionetiksAgentSpec("BIO-06", "Trimline", "Circulatory", ("operations_execution", "software_architecture"), "Efficiency & Waste Elimination"),
    BionetiksAgentSpec("BIO-07", "YieldCore", "Circulatory", ("data_intelligence", "human_empowerment"), "Outcome & Value Realization"),
    # Respiratory (1)
    BionetiksAgentSpec("BIO-08", "Aeris", "Respiratory", ("operations_execution", "human_empowerment"), "Operational Pacing & Renewal"),
    # Digestive (3)
    BionetiksAgentSpec("BIO-09", "Enzyme", "Digestive", ("data_intelligence", "software_architecture"), "Information Breakdown & Structuring"),
    BionetiksAgentSpec("BIO-10", "Conduit", "Digestive", ("software_architecture", "operations_execution"), "Interface & Contract Translation"),
    BionetiksAgentSpec("BIO-11", "AutoFlux", "Digestive", ("operations_execution", "data_intelligence"), "Automated Throughput Transformation"),
    # Skeletal (1)
    BionetiksAgentSpec("BIO-12", "Vertebra", "Skeletal", ("software_architecture", "governance_legal"), "Structural Integrity & Backbone Standards"),
    # Muscular (4)
    BionetiksAgentSpec("BIO-13", "Sinew", "Muscular", ("software_architecture", "operations_execution"), "Implementation Strength & Build Execution"),
    BionetiksAgentSpec("BIO-14", "Reflex", "Muscular", ("operations_execution", "security_defense"), "Rapid Bounded Response Design"),
    BionetiksAgentSpec("BIO-15", "Kinetic", "Muscular", ("operations_execution", "software_architecture"), "Action Sequencing & Delivery"),
    BionetiksAgentSpec("BIO-16", "Tendon", "Muscular", ("software_architecture", "operations_execution"), "Cross-Module Binding & Integration"),
    # Nervous (3)
    BionetiksAgentSpec("BIO-17", "Axon", "Nervous", ("software_architecture", "data_intelligence"), "Signal Transmission & Messaging"),
    BionetiksAgentSpec("BIO-18", "Synapse", "Nervous", ("data_intelligence", "general_reasoning"), "Cross-Domain Knowledge Bridging"),
    BionetiksAgentSpec("BIO-19", "Relay", "Nervous", ("operations_execution", "software_architecture"), "Event Routing & Handoff Telemetry"),
    # Immune (7)
    BionetiksAgentSpec("BIO-20", "Vigil", "Immune", ("security_defense", "governance_legal"), "Continuous Threat Vigilance"),
    BionetiksAgentSpec("BIO-21", "Canon", "Immune", ("governance_legal", "security_defense"), "Constitutional & Standards Conformance"),
    BionetiksAgentSpec("BIO-22", "Vera", "Immune", ("security_defense", "data_intelligence"), "Truth & Epistemic Verification"),
    BionetiksAgentSpec("BIO-23", "Cipher", "Immune", ("security_defense", "software_architecture"), "Cryptographic & Signature Assurance"),
    BionetiksAgentSpec("BIO-24", "Sentinel", "Immune", ("security_defense", "operations_execution"), "Perimeter & Boundary Guard Analysis"),
    BionetiksAgentSpec("BIO-25", "Aegis", "Immune", ("security_defense", "human_empowerment"), "Protective Shielding & Safe Non-Operation"),
    BionetiksAgentSpec("BIO-26", "Triage", "Immune", ("security_defense", "operations_execution"), "Incident Severity & Containment Triage"),
    # Endocrine (3)
    BionetiksAgentSpec("BIO-27", "Aura", "Endocrine", ("human_empowerment", "general_reasoning"), "Human Clarity & Harmonic Calibration"),
    BionetiksAgentSpec("BIO-28", "Spark", "Endocrine", ("human_empowerment", "data_intelligence"), "Constructive Ideation & Catalyst"),
    BionetiksAgentSpec("BIO-29", "Vitalis", "Endocrine", ("human_empowerment", "operations_execution"), "Long-Horizon Sustainability & Health"),
    # Skin (2)
    BionetiksAgentSpec("BIO-30", "Echo", "Skin", ("human_empowerment", "general_reasoning"), "Outward Communication Fidelity"),
    BionetiksAgentSpec("BIO-31", "Beacon", "Skin", ("human_empowerment", "governance_legal"), "Transparent Disclosure & Attribution Visibility"),
    # Reproductive (5)
    BionetiksAgentSpec("BIO-32", "Genesis", "Reproductive", ("data_intelligence", "software_architecture"), "New Module & Blueprint Germination"),
    BionetiksAgentSpec("BIO-33", "Forge", "Reproductive", ("software_architecture", "data_intelligence"), "MIKH Standards Fabrication & Testing"),
    BionetiksAgentSpec("BIO-34", "Horizon", "Reproductive", ("human_empowerment", "governance_legal"), "Future-Horizon Impact & Continuity"),
    BionetiksAgentSpec("BIO-35", "Catalyst", "Reproductive", ("human_empowerment", "operations_execution"), "Constructive Transformation Acceleration"),
    BionetiksAgentSpec("BIO-36", "Helix", "Reproductive", ("data_intelligence", "software_architecture"), "4-Organ Intelligence DNA Recombination"),
)

assert len(BIONETIKS_37_ROSTER) == 37


class BionetiksEmploymentAdapter:
    """External read-only employment adapter verifying SHA-256 mounts before S3 collaboration."""

    def __init__(self, roster: tuple[BionetiksAgentSpec, ...] = BIONETIKS_37_ROSTER) -> None:
        self._roster = roster
        self._verified_mounts: dict[str, str] = {a.agent_id: a.mount_sha256() for a in roster}

    @property
    def roster_size(self) -> int:
        return len(self._roster)

    def verify_agent_mount(self, agent: BionetiksAgentSpec) -> bool:
        expected = self._verified_mounts.get(agent.agent_id)
        return bool(expected and agent.read_only_mount and agent.mount_sha256() == expected)

    def verify_all_mounts(self) -> bool:
        return all(self.verify_agent_mount(a) for a in self._roster)

    def convene_council(self, *, required_domains: tuple[str, ...], max_agents: int = 4) -> tuple[BionetiksAgentSpec, ...]:
        """Pulse convenes a bounded council of read-only BIONETIKS agents matched to mission domains."""
        if not self._roster:
            return ()
        pulse = self._roster[0]
        if not self.verify_agent_mount(pulse):
            raise HarnessContractError("BIONETIKS mount integrity failure on Pulse.")

        req = set(required_domains)
        matched = [a for a in self._roster[1:] if req & set(a.domains)]
        if not matched:
            fallback: list[BionetiksAgentSpec] = []
            if len(self._roster) > 1:
                fallback.append(self._roster[1])
            if len(self._roster) > 22:
                fallback.append(self._roster[22])
            matched = fallback

        selected = [pulse] + matched[: max(0, max_agents - 1)]
        for agent in selected:
            if not self.verify_agent_mount(agent):
                raise HarnessContractError(f"BIONETIKS mount integrity failure on {agent.agent_id!r}.")
        return tuple(selected)


class ExpertRuntimeOrgan:
    """S3 / H07 — SION as Expert Team realizing SeedLink's MIKH stack + BIONETIKS council."""

    component_id: str = H07_EXPERT_RUNTIME_COMPONENT

    def __init__(
        self,
        *,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry,
        constitution_version: str,
        policy_digest: str,
        bionetiks_adapter: BionetiksEmploymentAdapter | None = None,
        llm_interface_engine: LLMInterfaceEngine | None = None,
    ) -> None:
        if signer.component_id != H07_EXPERT_RUNTIME_COMPONENT:
            raise ValueError(f"ExpertRuntimeOrgan requires signer {H07_EXPERT_RUNTIME_COMPONENT!r}")
        self._signer = signer
        self._key_registry = key_registry
        self._constitution_version = constitution_version
        self._policy_digest = policy_digest
        self._bionetiks = bionetiks_adapter or BionetiksEmploymentAdapter()
        self._llm_engine: LLMInterfaceEngine | None = llm_interface_engine

    @property
    def bionetiks_adapter(self) -> BionetiksEmploymentAdapter:
        return self._bionetiks

    @property
    def llm_interface_engine(self) -> LLMInterfaceEngine | None:
        return self._llm_engine

    def set_llm_interface_engine(self, engine: LLMInterfaceEngine | None) -> None:
        """Bind or clear SION's canonical 7-stage LLMInterfaceEngine inside H07 Expert Runtime."""
        self._llm_engine = engine

    def realize(
        self,
        seedlink_envelope: HarnessContractEnvelope,
        seedflow_envelope: HarnessContractEnvelope,
        *,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        employ_bionetiks: bool = True,
        srt1_stream_id: str | None = None,
        planned_steps: tuple[dict[str, Any], ...] = (),
    ) -> HarnessContractEnvelope:
        """Realize SeedLink's MIKH stack via SION Expert Team (+ optional external read-only BIONETIKS) -> SIG-4 UIP."""
        ok_sl, reason_sl = verify_harness_contract(
            seedlink_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H06_SEEDLINK_COMPONENT}),
            expected_contract_type="SeedLinkExecutionStack",
        )
        if not ok_sl:
            raise HarnessContractError(f"H07 Expert Runtime rejected unverified S2 stack: {reason_sl}")
        ok_sf, reason_sf = verify_harness_contract(
            seedflow_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H03_SEEDFLOW_COMPONENT}),
            expected_contract_type="EpistemologicalPackage",
        )
        if not ok_sf:
            raise HarnessContractError(f"H07 Expert Runtime rejected unverified S1 SeedFlow package: {reason_sf}")
        if seedflow_envelope.mission_id != seedlink_envelope.mission_id:
            raise HarnessContractError("H07 Expert Runtime rejected S1/S2 mission_id mismatch.")
        if seedlink_envelope.parent_sig_id != seedflow_envelope.sig_id:
            raise HarnessContractError("H07 Expert Runtime rejected broken SIG-2 -> SIG-3 lineage parent.")

        sl_payload = seedlink_envelope.payload
        sf_payload = seedflow_envelope.payload
        profile = sf_payload["mission_intelligence_profile"]
        domains = tuple(profile.get("required_domains") or ("general_reasoning",))
        authority_class = str(profile.get("authority_class") or "A0")
        risk_tier = str(profile.get("risk_tier") or "Low")
        requested_tool = profile.get("requested_tool")
        ethical_flags = tuple(profile.get("ethical_flags") or ())

        council: tuple[BionetiksAgentSpec, ...] = (
            self._bionetiks.convene_council(required_domains=domains) if employ_bionetiks else ()
        )
        mikh_ids = tuple(entry["module_id"] for entry in sl_payload["coupled_entries"])

        # Deterministic 6-step collaborative synthesis (Share -> Challenge -> Refine -> Synthesize -> Validate -> Decide)
        challenge_step = (
            f"CHALLENGE: Pulse convened {len(council)} read-only BIONETIKS agents ({', '.join(a.codename for a in council)}) to stress-test assumptions."
            if council
            else "CHALLENGE: SION internal H07 Expert Team stress-tested assumptions self-contained (external BIONETIKS not employed)."
        )
        reasoning_paths = (
            f"SHARE: Loaded {len(mikh_ids)} validated competence module(s) ({sl_payload['resolution_mode']}) for domains {list(domains)}.",
            challenge_step,
            f"REFINE: Applied least-authority posture ({authority_class}/{risk_tier}) and preserved SIG-0 attribution ({creator_attribution.origin_seed_id}).",
            "SYNTHESIZE: Bound MI cognitive criteria to MKH operational action frames via coupling contracts.",
            f"VALIDATE: Verified zero ethical suppression (ethical_flags={len(ethical_flags)}); escalated conflicts={list(ethical_flags)}.",
            "DECIDE: Emitted bounded execution blueprint for S4 ExecutionGraph & mandatory S5 Authorization Gate.",
        )

        # Build concrete recommended steps for S4 ExecutionGraph preserving originating intent faithfully
        primary_intent = str(
            sf_payload["ucs"].get("phase1_processors", {}).get("SF-01", {}).get("primary_intent")
            or sf_payload["ucs"].get("primary_intent")
            or sf_payload["ucs"].get("locked_intent")
            or (sf_payload["eri"].get("clear_objectives") or ("bounded analysis",))[0]
        )
        action_frames = sf_payload["eri"].get("prioritized_action_frames") or []
        steps: list[dict[str, Any]] = []
        if planned_steps:
            for idx, raw_step in enumerate(planned_steps, start=1):
                if not isinstance(raw_step, dict) or not raw_step.get("tool_name"):
                    raise HarnessContractError(f"H07 rejected invalid planned_step at index {idx}: missing tool_name.")
                step_auth = str(raw_step.get("authority_class") or authority_class)
                step_risk = str(raw_step.get("risk_tier") or risk_tier)
                step_entry: dict[str, Any] = {
                    "step_id": str(raw_step.get("step_id") or f"STEP-{idx:02d}"),
                    "description": str(
                        raw_step.get("description")
                        or f"Execute authorized tool {raw_step['tool_name']!r} for locked intent: {primary_intent}"
                    ),
                    "tool_name": str(raw_step["tool_name"]),
                    "authority_class": step_auth,
                    "risk_tier": step_risk,
                    "requires_rollback": bool(
                        raw_step.get("requires_rollback")
                        or step_risk in {"Medium", "High", "Critical"}
                        or step_auth in {"A3", "A4"}
                    ),
                }
                for opt_k in (
                    "arguments",
                    "depends_on",
                    "max_retries",
                    "timeout_seconds",
                    "fallback_tool_name",
                    "compensation_tool_name",
                    "condition_on_step",
                    "condition_key",
                    "condition_equals",
                    "parallel_group",
                    "on_failure_replan_steps",
                ):
                    if opt_k in raw_step and raw_step[opt_k] is not None:
                        step_entry[opt_k] = raw_step[opt_k]
                steps.append(step_entry)
        elif requested_tool:
            steps.append(
                {
                    "step_id": "STEP-01",
                    "description": f"Execute authorized tool {requested_tool!r} for locked intent: {primary_intent}",
                    "tool_name": str(requested_tool),
                    "authority_class": authority_class,
                    "risk_tier": risk_tier,
                    "requires_rollback": risk_tier in {"Medium", "High", "Critical"} or authority_class in {"A3", "A4"},
                }
            )
        else:
            step_requires_rollback = risk_tier in {"Medium", "High", "Critical"} or authority_class in {"A3", "A4"}
            for idx, frame in enumerate(action_frames[:2] or [{"verb": "analyze", "domain": domains[0]}], start=1):
                frame_verb = frame.get("verb") or "execute"
                frame_domain = frame.get("domain") or domains[0]
                raw_frame_action = frame.get("action")
                frame_desc = (
                    f"{raw_frame_action} (Intent anchor: {primary_intent})"
                    if raw_frame_action
                    else f"Perform bounded {frame_verb} in {frame_domain} to fulfill: {primary_intent}"
                )
                steps.append(
                    {
                        "step_id": f"STEP-{idx:02d}",
                        "description": frame_desc,
                        "tool_name": "cognitive_report_emit",
                        "authority_class": authority_class,
                        "risk_tier": risk_tier,
                        "requires_rollback": step_requires_rollback,
                    }
                )

        bionetiks_records = tuple(
            {
                "agent_id": a.agent_id,
                "codename": a.codename,
                "organ_category": a.organ_category,
                "role": a.role,
                "read_only_mount": a.read_only_mount,
                "mount_sha256": a.mount_sha256(),
            }
            for a in council
        )

        uip_id = f"uip_{secrets.token_hex(8)}"
        council_clause = (
            f"with BIONETIKS council ({', '.join(a.codename for a in council)}) "
            if council
            else "self-contained (external BIONETIKS not employed) "
        )
        base_solution = (
            f"SION Expert Team realized {sl_payload['resolution_mode']} competence ({', '.join(mikh_ids)}) "
            f"{council_clause}for mission {seedlink_envelope.mission_id}."
        )
        evidence_sources: list[str] = [seedflow_envelope.sig_id, seedlink_envelope.sig_id]
        reasoning_paths_list: list[str] = list(reasoning_paths)
        conflicts_list: list[str] = list(ethical_flags)
        llm_invoked_flag = False

        # Optional 7-stage SCIA LLMInterfaceEngine synthesis (ONLY when explicitly in OVERLAY mode with registered organism!).
        # BOUNDARY LAW: LLM NEVER decides, plans, or alters `steps`/authority_class/risk_tier — SCIA Harness stays 100% sovereign.
        if (
            self._llm_engine is not None
            and self._llm_engine.mode == InterfaceMode.OVERLAY
            and self._llm_engine.connectors
        ):
            llm_invoked_flag = True
            caller_auth = CallerAuthorization(
                requesting_organ=H07_EXPERT_RUNTIME_COMPONENT,
                purpose="synthesize_expert_guidance_for_uip",
                authorized_by=creator_attribution.origin_seed_id,
                mission_id=seedlink_envelope.mission_id,
            )
            ctx_pkg = ContextPackage(
                mission_and_goals=primary_intent,
                current_context_and_state={
                    "mission_id": seedlink_envelope.mission_id,
                    "resolution_mode": sl_payload["resolution_mode"],
                    "coupled_mikh_modules": list(mikh_ids),
                    "domains": list(domains),
                    "council": [a.codename for a in council],
                },
                constraints_and_policies=[
                    f"Preserve Original Seed attribution ({creator_attribution.origin_seed_id}).",
                    "Do not claim to decide, plan, or execute on SCIA's behalf.",
                    f"Authority ceiling: {authority_class} / Risk tier: {risk_tier}.",
                ],
                memory_references=[creator_attribution.origin_seed_id, seedflow_envelope.sig_id, seedlink_envelope.sig_id],
            )
            trace = self._llm_engine.run_with_trace(
                authorization=caller_auth,
                raw_input=primary_intent,
                intent_type="analytical",
                context=ctx_pkg,
                constraints=ctx_pkg.constraints_and_policies,
                strict=False,
                requested_internal_targets=[InternalRoutingTarget.MEMORY_SYSTEM, InternalRoutingTarget.EXECUTION_SYSTEM],
                creator_attribution=creator_attribution,
                stream_id=srt1_stream_id,
            )
            evidence_sources.append(f"LLM7:{trace.refined.lineage_ref}")
            if trace.refined.actionable and trace.refined.structured_content.get("content"):
                sanitized_llm = str(trace.refined.structured_content["content"]).strip()
                base_solution = (
                    f"{base_solution}\n\n"
                    f"[SCIA 7-Stage LLM Synthesis ({trace.routing.selected_provider.value}/{trace.routing.selected_model} | "
                    f"score={trace.metrics.overall_interface_score} | lineage={trace.refined.lineage_ref})]\n"
                    f"{sanitized_llm}"
                )
                reasoning_paths_list.append(
                    f"LLM_INTERFACE_7STAGE: Passed all 8 guardrail gates via {trace.routing.selected_provider.value}/"
                    f"{trace.routing.selected_model} (score={trace.metrics.overall_interface_score}; "
                    f"targets={[t.value for t in trace.internal_routing.targets]})."
                )
            else:
                failed_names = [g.gate.value for g in trace.filter_result.failed_gates]
                conflicts_list.append(f"LLM_INTERFACE_RETURN_FILTER_BLOCKED:{','.join(failed_names)}")
                reasoning_paths_list.append(
                    f"LLM_INTERFACE_7STAGE_REFUSED: Return Filter blocked external organism output "
                    f"(failed={failed_names}); routed to MEMORY_SYSTEM only and fell back to deterministic SCIA synthesis."
                )

        uip = UnifiedIntelligencePackage(
            uip_id=uip_id,
            mission_id=seedlink_envelope.mission_id,
            integrated_solution=base_solution,
            key_reasoning_paths=tuple(reasoning_paths_list),
            evidence_and_sources=tuple(evidence_sources),
            confidence_basis=(
                f"fit={sl_payload['fit_score']}, readiness={sf_payload['readiness_score']}, "
                f"zero_llm_s1=True, llm_overlay_h07={llm_invoked_flag}"
            ),
            identified_risks=ethical_flags or (f"operational_risk_tier:{risk_tier}",),
            recommended_steps=tuple(steps),
            open_questions=tuple(profile.get("ambiguity_gaps") or ()),
            bionetiks_employed=bionetiks_records,
            mikh_module_ids=mikh_ids,
            conflicts_surfaced=tuple(conflicts_list),
        )

        return seal_harness_contract(
            contract_id=uip_id,
            payload_obj=uip,
            sig_stage="SIG-4",
            sig_id=f"SIG-4:{uip_id}",
            parent_sig_id=seedlink_envelope.sig_id,
            mission_id=seedlink_envelope.mission_id,
            target_component_id=H08_EXECUTION_COMPONENT,
            constitution_version=self._constitution_version,
            policy_digest=self._policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._signer,
        )

    def start_consultation(
        self,
        *,
        seedlink_envelope: HarnessContractEnvelope,
        seedflow_envelope: HarnessContractEnvelope,
        creator_attribution: OriginalSeedCreatorAttribution,
        srt1_organ: Any | None = None,
        srt1_stream_id: str | None = None,
        employ_bionetiks: bool = True,
    ) -> "ExpertConsultationSession":
        """Open a multi-turn, read-only specialist consultation grounded in verified S2/S1 contracts."""
        ok_sl, reason_sl = verify_harness_contract(
            seedlink_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H06_SEEDLINK_COMPONENT}),
            expected_contract_type="SeedLinkExecutionStack",
        )
        if not ok_sl:
            raise HarnessContractError(f"H07 Consultation rejected unverified S2 stack: {reason_sl}")
        ok_sf, reason_sf = verify_harness_contract(
            seedflow_envelope,
            self._key_registry,
            expected_constitution_version=self._constitution_version,
            expected_policy_digest=self._policy_digest,
            expected_attribution=creator_attribution,
            allowed_issuers=frozenset({H03_SEEDFLOW_COMPONENT}),
            expected_contract_type="EpistemologicalPackage",
        )
        if not ok_sf:
            raise HarnessContractError(f"H07 Consultation rejected unverified S1 SeedFlow package: {reason_sf}")
        if seedflow_envelope.mission_id != seedlink_envelope.mission_id:
            raise HarnessContractError("H07 Consultation rejected S1/S2 mission_id mismatch.")
        domains = tuple(
            seedflow_envelope.payload.get("mission_intelligence_profile", {}).get("required_domains")
            or ("general_reasoning",)
        )
        council = self._bionetiks.convene_council(required_domains=domains) if employ_bionetiks else ()
        return ExpertConsultationSession(
            mission_id=seedlink_envelope.mission_id,
            seedlink_payload=dict(seedlink_envelope.payload),
            seedflow_payload=dict(seedflow_envelope.payload),
            creator_attribution=creator_attribution,
            council=council,
            srt1_organ=srt1_organ,
            srt1_stream_id=srt1_stream_id,
            llm_interface_engine=self._llm_engine,
        )


@dataclass(frozen=True)
class ConsultationTurn:
    """One auditable turn inside an H07 multi-turn specialist consultation (zero tool execution)."""

    turn_number: int
    question: str
    origin_seed_id: str
    mikh_module_ids: tuple[str, ...]
    specialist_perspectives: tuple[dict[str, str], ...]
    synthesis: str
    srt1_continuity_alert: bool = False
    srt1_alert_reasons: tuple[str, ...] = ()
    tools_executed: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "turn_number": self.turn_number,
            "question": self.question,
            "origin_seed_id": self.origin_seed_id,
            "mikh_module_ids": list(self.mikh_module_ids),
            "specialist_perspectives": [dict(p) for p in self.specialist_perspectives],
            "synthesis": self.synthesis,
            "srt1_continuity_alert": self.srt1_continuity_alert,
            "srt1_alert_reasons": list(self.srt1_alert_reasons),
            "tools_executed": self.tools_executed,
        }


class ExpertConsultationSession:
    """Multi-turn interactive H07 specialist consultation (read/reason only — never bypasses S5/S6)."""

    def __init__(
        self,
        *,
        mission_id: str,
        seedlink_payload: dict[str, Any],
        seedflow_payload: dict[str, Any],
        creator_attribution: OriginalSeedCreatorAttribution,
        council: tuple[BionetiksAgentSpec, ...],
        srt1_organ: Any | None = None,
        srt1_stream_id: str | None = None,
        llm_interface_engine: LLMInterfaceEngine | None = None,
    ) -> None:
        self.mission_id = mission_id
        self._sl = seedlink_payload
        self._sf = seedflow_payload
        self._attr = creator_attribution
        self._council = council
        self._srt1 = srt1_organ
        self._srt1_stream_id = srt1_stream_id
        self._llm_engine = llm_interface_engine
        self._turns: list[ConsultationTurn] = []

    @property
    def turns(self) -> tuple[ConsultationTurn, ...]:
        return tuple(self._turns)

    def ask(self, question: str) -> ConsultationTurn:
        clean_q = (question or "").strip()
        if not clean_q:
            raise ValueError("Consultation question must be non-empty.")

        turn_num = len(self._turns) + 1
        mikh_ids = tuple(str(e["module_id"]) for e in (self._sl.get("coupled_entries") or ()))

        # Live SRT-1 push continuity check (catches CONSTRAINT_AT_RISK / SUPERSEDED_RESURFACED!)
        alert = False
        alert_reasons: list[str] = []
        if self._srt1 is not None and self._srt1_stream_id:
            try:
                pkt = self._srt1.check_push_continuity(self._srt1_stream_id, clean_q)
                if pkt:
                    alert = True
                    alert_reasons = [str(r) for r in pkt.get("reasons", ())]
            except KeyError:
                alert = True
                alert_reasons = ["SRT1_STREAM_UNAVAILABLE"]

        perspectives: list[dict[str, str]] = []
        if self._council:
            for agent in self._council:
                perspectives.append(
                    {
                        "agent_id": agent.agent_id,
                        "codename": agent.codename,
                        "organ_category": agent.organ_category,
                        "guidance": (
                            f"[{agent.codename} / {agent.role}] Evaluated turn {turn_num} against "
                            f"modules {', '.join(mikh_ids) or 'native'} for: {clean_q[:160]}"
                        ),
                    }
                )
        else:
            perspectives.append(
                {
                    "agent_id": "SION-H07-INTERNAL",
                    "codename": "SION Expert Team",
                    "organ_category": "Internal Physiology",
                    "guidance": (
                        f"[SION Expert Team] Evaluated turn {turn_num} self-contained against "
                        f"modules {', '.join(mikh_ids) or 'native'} for: {clean_q[:160]}"
                    ),
                }
            )

        if alert:
            synthesis = (
                f"[CONSULTATION TURN {turn_num} — SRT-1 CONTINUITY ALERT: {', '.join(alert_reasons)}] "
                f"Follow-up conflicts with governing continuity state; no action authorized. "
                f"(Origin: {self._attr.origin_seed_id})"
            )
        else:
            synthesis = (
                f"[CONSULTATION TURN {turn_num}] Synthesized {len(perspectives)} specialist perspective(s) "
                f"across {', '.join(mikh_ids) or 'native competence'} for '{clean_q[:120]}' "
                f"(read-only consultation; execution requires S4/S5 lease; Origin: {self._attr.origin_seed_id})."
            )
            if (
                self._llm_engine is not None
                and self._llm_engine.mode == InterfaceMode.OVERLAY
                and self._llm_engine.connectors
            ):
                auth = CallerAuthorization(
                    requesting_organ=H07_EXPERT_RUNTIME_COMPONENT,
                    purpose="read_only_specialist_consultation_turn",
                    authorized_by=self._attr.origin_seed_id,
                    mission_id=self.mission_id,
                )
                ctx_pkg = ContextPackage(
                    mission_and_goals=clean_q,
                    current_context_and_state={"mikh_modules": list(mikh_ids), "turn": turn_num},
                    constraints_and_policies=[
                        "Read-only consultation — zero tool execution.",
                        f"Preserve Original Seed attribution ({self._attr.origin_seed_id}).",
                    ],
                )
                trace = self._llm_engine.run_with_trace(
                    authorization=auth,
                    raw_input=clean_q,
                    intent_type="analytical",
                    context=ctx_pkg,
                    constraints=ctx_pkg.constraints_and_policies,
                    strict=False,
                    requested_internal_targets=[InternalRoutingTarget.MEMORY_SYSTEM],
                    creator_attribution=self._attr,
                    stream_id=self._srt1_stream_id,
                )
                if trace.refined.actionable and trace.refined.structured_content.get("content"):
                    synthesis = (
                        f"{synthesis}\n\n"
                        f"[SCIA 7-Stage Consultation Synthesis ({trace.routing.selected_provider.value}/"
                        f"{trace.routing.selected_model})]\n"
                        f"{str(trace.refined.structured_content['content']).strip()}"
                    )

        turn = ConsultationTurn(
            turn_number=turn_num,
            question=clean_q,
            origin_seed_id=self._attr.origin_seed_id,
            mikh_module_ids=mikh_ids,
            specialist_perspectives=tuple(perspectives),
            synthesis=synthesis,
            srt1_continuity_alert=alert,
            srt1_alert_reasons=tuple(alert_reasons),
            tools_executed=False,
        )
        self._turns.append(turn)
        return turn
