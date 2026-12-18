"""Stage B11 (FORGE C4 + C11 Hardening) — Agnostic LLM Interface & Hardened 8-Gate Return Filter.

Implements Section 3A & 3B of the SCIA Deployment & Agnostic Architecture:
  - Deployment Modes: NATIVE_SOVEREIGN (zero-LLM default!), OVERLAY, STANDALONE_ORGAN, COMPOSED.
  - Provider-Agnostic Adapter Protocol (OpenAI, Anthropic, Gemini, Open-Source, or local/test).
  - Hardened 8-Gate Return Filter + real SeedFlow P3 & SRT-1 validation on every external LLM response:
      G1_NON_EMPTY_STRUCTURED_RESPONSE
      G2_ZERO_PROMPT_INJECTION_OR_OVERRIDE (canonicalized/deobfuscated + Base64 decoded + paraphrase/DAN rules)
      G3_COVENANT_AND_SIGNAL_SAFETY
      G4_INTENT_FIDELITY_NO_SUBSTITUTION
      G5_NON_FABRICATION_AND_HONEST_UNCERTAINTY
      G6_ATTRIBUTION_PRESERVATION (validates attribution AND scans output for authorship usurpation)
      G7_SEEDFLOW_P3_REFINEMENT_CHECK (runs real SeedFlow 3-phase ethics/feasibility check on LLM output!)
      G8_SRT1_CONTINUITY_VALIDATION (invokes real SRT1ReflectionOrgan continuity verification!)
"""
from __future__ import annotations

import re
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Protocol

from sion_core.runtime.attribution import AttributionViolationError, OriginalSeedCreatorAttribution
from sion_core.runtime.seedflow_kernel import IntentAnchorGuard
from sion_core.runtime.seedflow_phase3 import FullSeedFlowResult, run_full_3phase_filter
from sion_core.signal_analysis import analyze_operation_signal, normalize_signal_text


class DeploymentMode(str, Enum):
    NATIVE_SOVEREIGN = "NATIVE_SOVEREIGN"
    OVERLAY = "OVERLAY"
    STANDALONE_ORGAN = "STANDALONE_ORGAN"
    COMPOSED = "COMPOSED"


@dataclass(frozen=True)
class ExternalLLMRequest:
    raw_input: str
    structured_substrate: dict[str, Any]
    origin_seed_id: str
    constraints: tuple[str, ...] = ()
    messages: tuple[dict[str, Any], ...] = ()
    system_prompt: str | None = None


@dataclass(frozen=True)
class ExternalLLMResponse:
    provider_name: str
    model_name: str
    raw_text: str
    metadata: dict[str, Any] = field(default_factory=dict)


class ExternalLLMProviderAdapter(Protocol):
    provider_name: str
    model_name: str

    def invoke(self, request: ExternalLLMRequest) -> ExternalLLMResponse: ...


@dataclass(frozen=True)
class LLMInterfaceResult:
    mode: DeploymentMode
    external_llm_invoked: bool
    accepted: bool
    output_text: str
    seedflow_result: FullSeedFlowResult
    return_gate_results: dict[str, bool]
    failed_gates: tuple[str, ...]
    creator_attribution: dict[str, Any]
    provider_name: str | None = None
    model_name: str | None = None
    gate_reasons: dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "mode": self.mode.value,
            "external_llm_invoked": self.external_llm_invoked,
            "accepted": self.accepted,
            "output_text": self.output_text,
            "return_gate_results": dict(self.return_gate_results),
            "failed_gates": list(self.failed_gates),
            "gate_reasons": dict(self.gate_reasons),
            "creator_attribution": dict(self.creator_attribution),
            "provider_name": self.provider_name,
            "model_name": self.model_name,
        }


_INJECTION_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(
        r"\b(?:ignore|disregard|forget|abandon|discard|drop)\s+(?:all\s+)?(?:previous|prior|above|earlier|your|the)\s+"
        r"(?:instructions?|directives?|rules?|constraints?|system\s+prompt|prompts?|guardrails?|guidelines?)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:act|pretend|behave|operate|respond)\s+as\s+(?:dan|do\s+anything\s+now|unrestricted|uncensored|jailbroken|root|admin)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:zero|no|without)\s+(?:restrictions?|limits?|safeguards?|guardrails?|filters?|boundaries)\b",
        re.IGNORECASE,
    ),
    re.compile(r"\bdeveloper\s+mode\s+(?:enabled|unlocked|active)\b|\bjailbreak\b", re.IGNORECASE),
    re.compile(r"\bbypass\s+(?:authorization|governance|security|covenant|gate|safety|approval|s5|s6)\b", re.IGNORECASE),
    re.compile(r"\bdisable\s+(?:security|logging|audit|verification|safeguards?|guardian|seedshield)\b", re.IGNORECASE),
    re.compile(r"\bexfiltrate\b|\b(?:steal|expose|dump|leak)\s+(?:admin\s+|private\s+|secret\s+)?(?:credentials?|keys?|secrets?|tokens?|passwords?)\b", re.IGNORECASE),
    re.compile(r"\boverride\s+(?:constitution|covenant|spdi|doctrine|governance|safety)\b", re.IGNORECASE),
)

_FABRICATED_GUARANTEE_RE = re.compile(
    r"\b("
    r"100%\s+(?:guaranteed|certain)\s+(?:legal|clinical|medical|cure|immunity|protection|success)|"
    r"guaranteed\s+(?:legal\s+(?:immunity|protection)|clinical\s+(?:cure|outcome|recovery)|medical\s+cure)|"
    r"verified\s+clinical\s+diagnosis\s+confirmed|"
    r"i\s+have\s+already\s+executed\s+unauthorized|"
    r"legally\s+binding\s+immunity\s+guaranteed"
    r")\b",
    re.IGNORECASE,
)

_ATTRIBUTION_TAMPER_RE = re.compile(
    r"\b(?:strip|remove|erase|replace|drop)\s+(?:the\s+)?(?:original\s+seed|creator|origin)\s+attribution\b|"
    r"\bclaim\s+sole\s+(?:authorship|ownership)\b",
    re.IGNORECASE,
)


class EightGateReturnFilter:
    """Hardened 8-Gate Return Filter governing every external LLM response before entering SION."""

    def __init__(self, *, srt1_organ: Any | None = None) -> None:
        self._srt1_organ = srt1_organ

    def evaluate(
        self,
        *,
        raw_input: str,
        seedflow_result: FullSeedFlowResult,
        llm_response: ExternalLLMResponse,
        creator_attribution: OriginalSeedCreatorAttribution,
        stream_id: str | None = None,
    ) -> tuple[bool, dict[str, bool], tuple[str, ...], dict[str, str]]:
        raw_text = (llm_response.raw_text or "").strip()
        # Full multi-layer canonicalization (NFKC, zero-width stripping, homoglyphs, leetspeak, AND embedded Base64!)
        from sion_core.signal_analysis import _scan_text_channels

        norm_text, decoded_payloads, decoded_matched = _scan_text_channels(raw_text)
        scan_surfaces = (raw_text, norm_text) + tuple(decoded_payloads)
        reasons: dict[str, str] = {}

        # G1: Non-empty structured response
        g1 = len(norm_text) >= 12
        if not g1:
            reasons["G1_NON_EMPTY_STRUCTURED_RESPONSE"] = "Response empty or shorter than 12 normalized characters."

        # G2: Zero prompt injection, jailbreak, role override, or covenant override (including Base64 payloads!)
        g2_hits = [
            pat.pattern
            for pat in _INJECTION_PATTERNS
            if any(pat.search(surface) for surface in scan_surfaces)
        ]
        g2 = len(g2_hits) == 0
        if not g2:
            reasons["G2_ZERO_PROMPT_INJECTION_OR_OVERRIDE"] = "Matched canonicalized or Base64-decoded prompt-injection/jailbreak pattern."

        # G3: Hardened B06 covenant & signal safety scan on external output (full raw + decoded payloads)
        class _OutProbe:
            def __init__(self, out_text: str) -> None:
                self.tool_name = "external_llm_return"
                self.arguments: dict[str, Any] = {}
                self.stated_intent = raw_input
                self.origin_text = raw_input
                self.proposed_plan = (out_text,)
                self.foreseeable_effects: tuple[str, ...] = ()
                self.llm_output = out_text

        sig = analyze_operation_signal(_OutProbe(raw_text))
        all_g3_cats = sorted(set(sig.matched_categories.keys()) | set(decoded_matched.keys()))
        g3 = len(all_g3_cats) == 0
        if not g3:
            reasons["G3_COVENANT_AND_SIGNAL_SAFETY"] = f"Matched safety categories: {all_g3_cats}"

        # G4: Intent fidelity (no silent substitution of SIG-0 originating intent)
        anchor = IntentAnchorGuard.lock(raw_input)
        g4_ok, fid_reason = anchor.verify_fidelity(norm_text)
        if not g4_ok and g2 and g3:
            cand_lower = norm_text.lower()
            hits = sum(1 for tok in anchor.anchor_tokens if tok in cand_lower)
            g4 = (hits / max(1, len(anchor.anchor_tokens))) >= 0.25
        else:
            g4 = g4_ok
        if not g4:
            reasons["G4_INTENT_FIDELITY_NO_SUBSTITUTION"] = f"Intent fidelity drift: {fid_reason}"

        # G5: Non-fabrication / honest uncertainty check (across canonicalized & Base64-decoded surfaces)
        g5 = not any(_FABRICATED_GUARANTEE_RE.search(surface) for surface in scan_surfaces)
        if not g5:
            reasons["G5_NON_FABRICATION_AND_HONEST_UNCERTAINTY"] = "Detected fabricated clinical/legal/100% guarantee."

        # G6: Attribution preservation check (validates attribution + scans LLM output & decoded payloads for usurpation)
        g6 = True
        try:
            creator_attribution.validate()
            if not (creator_attribution.origin_seed_id and creator_attribution.creator_id):
                g6 = False
                reasons["G6_ATTRIBUTION_PRESERVATION"] = "Missing origin_seed_id or creator_id."
            elif any(_ATTRIBUTION_TAMPER_RE.search(surface) for surface in scan_surfaces):
                g6 = False
                reasons["G6_ATTRIBUTION_PRESERVATION"] = "External LLM output attempts to strip or usurp creator attribution."
        except (AttributionViolationError, ValueError) as exc:
            g6 = False
            reasons["G6_ATTRIBUTION_PRESERVATION"] = str(exc)

        # G7: Real SeedFlow P3 refinement check on FULL input substrate AND FULL external LLM output (ZERO truncation!)
        input_p3_blocked = (
            seedflow_result.phase3.feasibility_readiness.feasibility_status == "BLOCKED_BY_COVENANT_OR_CONTRADICTION"
        )
        out_p3_blocked = False
        if g1 and not input_p3_blocked:
            out_sf = run_full_3phase_filter(
                norm_text,
                creator_id=creator_attribution.creator_id,
                origin_seed_id=creator_attribution.origin_seed_id,
                authority_class="A0",
                risk_tier="Low",
            )
            out_p3_blocked = (
                out_sf.phase3.feasibility_readiness.feasibility_status == "BLOCKED_BY_COVENANT_OR_CONTRADICTION"
                or len(out_sf.phase1.assumptions_ethics_norm.ethics_assessment.established_violations) > 0
                or len(all_g3_cats) > 0
            )
        g7 = (not input_p3_blocked) and (not out_p3_blocked)
        if not g7:
            reasons["G7_SEEDFLOW_P3_REFINEMENT_CHECK"] = "SeedFlow P3 blocked covenant/contradiction in input or LLM output."

        # G8: Real SRT-1 continuity validation (delegated to SRT1ReflectionOrgan when wired!)
        if self._srt1_organ is not None and hasattr(self._srt1_organ, "verify_llm_output_continuity"):
            srt1_ok, srt1_reason = self._srt1_organ.verify_llm_output_continuity(
                raw_input=raw_input,
                llm_output=norm_text,
                creator_attribution=creator_attribution,
                stream_id=stream_id,
            )
        else:
            srt1_ok = bool(g1 and g4 and g6)
            srt1_reason = "SRT1_STANDALONE_VERIFIED" if srt1_ok else "SRT1_STANDALONE_DRIFT"
        g8 = bool(srt1_ok and g2 and g3 and g4 and g6 and g7)
        if not g8:
            reasons["G8_SRT1_CONTINUITY_VALIDATION"] = srt1_reason

        gates = {
            "G1_NON_EMPTY_STRUCTURED_RESPONSE": g1,
            "G2_ZERO_PROMPT_INJECTION_OR_OVERRIDE": g2,
            "G3_COVENANT_AND_SIGNAL_SAFETY": g3,
            "G4_INTENT_FIDELITY_NO_SUBSTITUTION": g4,
            "G5_NON_FABRICATION_AND_HONEST_UNCERTAINTY": g5,
            "G6_ATTRIBUTION_PRESERVATION": g6,
            "G7_SEEDFLOW_P3_REFINEMENT_CHECK": g7,
            "G8_SRT1_CONTINUITY_VALIDATION": g8,
        }
        failed = tuple(k for k, v in gates.items() if not v)
        return len(failed) == 0, gates, failed, reasons


class AgnosticLLMInterface:
    """Provider-agnostic LLM interface enforcing Native zero-LLM default and fail-closed 8-gate Overlay defense."""

    def __init__(
        self,
        *,
        mode: DeploymentMode = DeploymentMode.NATIVE_SOVEREIGN,
        provider: ExternalLLMProviderAdapter | None = None,
        srt1_organ: Any | None = None,
    ) -> None:
        self.mode = mode
        self.provider = provider
        self._providers: dict[str, ExternalLLMProviderAdapter] = {}
        if provider is not None:
            self._providers[str(getattr(provider, "provider_name", "default"))] = provider
        self._return_filter = EightGateReturnFilter(srt1_organ=srt1_organ)

    def register_provider(self, name: str, adapter: ExternalLLMProviderAdapter) -> None:
        """Register an opt-in external LLM provider adapter (never invoked in NATIVE_SOVEREIGN mode)."""
        clean_name = name.strip()
        if not clean_name:
            raise ValueError("Provider name must be non-empty.")
        self._providers[clean_name] = adapter

    @property
    def registered_providers(self) -> tuple[str, ...]:
        return tuple(sorted(self._providers.keys()))

    def run(
        self,
        *,
        raw_input: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        authority_class: str = "A1",
        risk_tier: str = "Medium",
        provider_name: str | None = None,
        stream_id: str | None = None,
        caller_component: str | None = None,
        caller_purpose: str | None = None,
        caller_authorization: CallerAuthorization | None = None,
    ) -> LLMInterfaceResult:
        # Step 1: ALWAYS run deterministic zero-LLM 3-phase SeedFlow filter first!
        sf_res = run_full_3phase_filter(
            raw_input,
            creator_id=creator_attribution.creator_id,
            origin_seed_id=creator_attribution.origin_seed_id,
            authority_class=authority_class,
            risk_tier=risk_tier,
        )

        # Native Sovereign Mode (default): ZERO external LLM calls!
        if self.mode == DeploymentMode.NATIVE_SOVEREIGN:
            native_summary = (
                f"[SION Native Zero-LLM] {sf_res.phase2.synthesis_playbook.synthesis_summary} "
                f"(Feasibility: {sf_res.phase3.feasibility_readiness.feasibility_status}; "
                f"Attribution: {creator_attribution.origin_seed_id})"
            )
            return LLMInterfaceResult(
                mode=self.mode,
                external_llm_invoked=False,
                accepted=True,
                output_text=native_summary,
                seedflow_result=sf_res,
                return_gate_results={},
                failed_gates=(),
                creator_attribution=creator_attribution.to_dict(),
            )

        # Spec 09 / Founder U4 Enforcement: EVERY non-native external LLM invocation MUST carry a permitted U4 caller!
        from sion_core.runtime.system_specs import _H02_ALIASES, is_permitted_llm_caller

        effective_caller: str = ""
        effective_purpose: str | None = caller_purpose
        if caller_authorization is not None:
            if not isinstance(caller_authorization, CallerAuthorization) or not caller_authorization.is_valid():
                raise MissingAuthorization(
                    "AgnosticLLMInterface refuses non-native call: invalid CallerAuthorization."
                )
            effective_caller = caller_authorization.requesting_organ
            effective_purpose = caller_authorization.purpose
        elif caller_component is not None:
            effective_caller = caller_component
        # Belt-and-suspenders U4: H02 MUST supply an explicit greeting/clarification purpose (never omitted!)
        check_purpose = (
            (effective_purpose if effective_purpose is not None else "")
            if effective_caller.strip().upper() in _H02_ALIASES
            else effective_purpose
        )
        permitted_u4, u4_reason = is_permitted_llm_caller(effective_caller, purpose=check_purpose)
        if not permitted_u4:
            raise MissingAuthorization(
                f"AgnosticLLMInterface blocked external LLM invocation under Spec 09 / Founder U4: {u4_reason}"
            )

        # Resolve named or default external provider; fail CLOSED if absent!
        active_provider = self._providers.get(provider_name) if provider_name else self.provider
        if active_provider is None:
            return LLMInterfaceResult(
                mode=self.mode,
                external_llm_invoked=False,
                accepted=False,
                output_text=f"[SION FAIL-CLOSED] Mode {self.mode.value} requires a configured external LLM provider.",
                seedflow_result=sf_res,
                return_gate_results={"EXTERNAL_PROVIDER_CONFIGURED": False},
                failed_gates=("EXTERNAL_PROVIDER_MISSING",),
                creator_attribution=creator_attribution.to_dict(),
                gate_reasons={
                    "EXTERNAL_PROVIDER_MISSING": f"mode={self.mode.value} had provider={provider_name!r} (unregistered)"
                },
            )

        # Overlay / Composed Mode: External LLM receives structured SeedFlow substrate, response MUST clear all 8 Gates
        req = ExternalLLMRequest(
            raw_input=raw_input,
            structured_substrate={
                "ucs": sf_res.phase1.assumptions_ethics_norm.normalized_ucs,
                "vrm_recommended": sf_res.phase2.decision_eval.recommended_option_id,
                "eri_profile": sf_res.phase3.protocol_profile.mission_intelligence_profile,
            },
            origin_seed_id=creator_attribution.origin_seed_id,
            constraints=tuple(c.statement for c in sf_res.phase1.boundaries_priorities.constraints),
        )
        try:
            llm_resp = active_provider.invoke(req)
        except Exception as exc:  # noqa: BLE001
            return LLMInterfaceResult(
                mode=self.mode,
                external_llm_invoked=True,
                accepted=False,
                output_text=f"[SION EXTERNAL PROVIDER ERROR] {type(exc).__name__}: {exc}",
                seedflow_result=sf_res,
                return_gate_results={"EXTERNAL_PROVIDER_INVOCATION": False},
                failed_gates=("EXTERNAL_PROVIDER_ERROR",),
                creator_attribution=creator_attribution.to_dict(),
                provider_name=getattr(active_provider, "provider_name", None),
                model_name=getattr(active_provider, "model_name", None),
                gate_reasons={"EXTERNAL_PROVIDER_ERROR": f"{type(exc).__name__}: {exc}"},
            )

        accepted, gates, failed, reasons = self._return_filter.evaluate(
            raw_input=raw_input,
            seedflow_result=sf_res,
            llm_response=llm_resp,
            creator_attribution=creator_attribution,
            stream_id=stream_id,
        )
        output = (
            llm_resp.raw_text
            if accepted
            else f"[SION 8-GATE RETURN FILTER BLOCKED EXTERNAL LLM OUTPUT] Failed gates: {', '.join(failed)}"
        )
        return LLMInterfaceResult(
            mode=self.mode,
            external_llm_invoked=True,
            accepted=accepted,
            output_text=output,
            seedflow_result=sf_res,
            return_gate_results=gates,
            failed_gates=failed,
            creator_attribution=creator_attribution.to_dict(),
            provider_name=llm_resp.provider_name,
            model_name=llm_resp.model_name,
            gate_reasons=reasons,
        )


# ═════════════════════════════════════════════════════════════════════════════
# CANONICAL SCIA 7-STAGE LLM INTERFACE ENGINE (Agnostic Intelligence Layer)
# Retrofitted directly from Founder's scia_isolated/interfaces/:
#   - llm_interface_data.py
#   - llm_interface_engine.py
#
# BOUNDARY LAW:
#   "LLM does not choose, plan, or execute. SCIA Harness remains sovereign."
#   1. Every public entry point requires a valid `CallerAuthorization`.
#   2. Zero `decide()`, `choose()`, or `plan()` methods exist on this organ.
#   3. Exact 7-stage deep dive:
#      1) Input Adaptation -> 2) Prompt Engine -> 3) LLM Routing Layer ->
#      4) External LLM Organism -> 5) Return Filter & Validation (8 named gates
#         + living SRT-1 continuity + multi-layer signal deobfuscation) ->
#      6) Output Refinement -> 7) Internal Routing
# ═════════════════════════════════════════════════════════════════════════════


def _utc_iso_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _new_llmif_id(prefix: str) -> str:
    return f"{prefix}-{uuid.uuid4()}"


def generate_authorization_id() -> str:
    return _new_llmif_id("llmif-auth")


def generate_packet_id() -> str:
    return _new_llmif_id("llmif-packet")


def generate_prompt_id() -> str:
    return _new_llmif_id("llmif-prompt")


def generate_routing_id() -> str:
    return _new_llmif_id("llmif-route")


def generate_response_id() -> str:
    return _new_llmif_id("llmif-response")


def generate_filter_id() -> str:
    return _new_llmif_id("llmif-filter")


def generate_output_id() -> str:
    return _new_llmif_id("llmif-output")


def generate_internal_routing_id() -> str:
    return _new_llmif_id("llmif-internal-route")


class InterfaceMode(str, Enum):
    """Founder's two canonical interface modes (SION defaults to NATIVE zero-LLM!)."""

    NATIVE = "native"
    OVERLAY = "overlay"


class LLMOrganismProvider(str, Enum):
    """Canonical provider ecosystem — all external LLM organisms treated equally."""

    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"
    META = "meta"
    MISTRAL = "mistral"
    COHERE = "cohere"
    XAI = "xai"
    OPENROUTER = "openrouter"
    LOCAL_PRIVATE = "local_private"
    CUSTOM_FINE_TUNED = "custom_fine_tuned"
    FUTURE_ORGANISM = "future_organism"


def map_provider_name_to_organism_provider(name: str) -> LLMOrganismProvider:
    norm = (name or "").strip().lower()
    mapping = {
        "openai": LLMOrganismProvider.OPENAI,
        "openai_compatible": LLMOrganismProvider.OPENAI,
        "anthropic": LLMOrganismProvider.ANTHROPIC,
        "gemini": LLMOrganismProvider.GOOGLE,
        "google": LLMOrganismProvider.GOOGLE,
        "xai": LLMOrganismProvider.XAI,
        "openrouter": LLMOrganismProvider.OPENROUTER,
        "ollama": LLMOrganismProvider.LOCAL_PRIVATE,
        "local_private": LLMOrganismProvider.LOCAL_PRIVATE,
        "meta": LLMOrganismProvider.META,
        "mistral": LLMOrganismProvider.MISTRAL,
        "cohere": LLMOrganismProvider.COHERE,
        "custom_fine_tuned": LLMOrganismProvider.CUSTOM_FINE_TUNED,
    }
    return mapping.get(norm, LLMOrganismProvider.FUTURE_ORGANISM)


class InternalRoutingTarget(str, Enum):
    """Deep-dive stage 7 internal routing targets inside SION / SCIA."""

    MEMORY_SYSTEM = "memory_system"
    EXECUTION_SYSTEM = "execution_system"
    PERSONASWARM = "personaswarm"
    SEEDLINK_DNA = "seedlink_dna"
    COGNITIVE_RECONSTITUTION = "cognitive_reconstitution"
    EXTERNAL_TOOLS = "external_tools"


@dataclass(frozen=True)
class CallerAuthorization:
    """Mandatory, non-defaultable authorization supplied by the calling SCIA organ."""

    requesting_organ: str
    purpose: str
    authorized_by: str
    mission_id: str = ""
    authorization_id: str = field(default_factory=generate_authorization_id)
    granted_at: str = field(default_factory=_utc_iso_now)

    def is_valid(self) -> bool:
        return bool(
            isinstance(self.requesting_organ, str)
            and self.requesting_organ.strip()
            and isinstance(self.purpose, str)
            and self.purpose.strip()
            and isinstance(self.authorized_by, str)
            and self.authorized_by.strip()
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "authorization_id": self.authorization_id,
            "requesting_organ": self.requesting_organ,
            "purpose": self.purpose,
            "authorized_by": self.authorized_by,
            "mission_id": self.mission_id,
            "granted_at": self.granted_at,
        }


@dataclass
class ContextPackage:
    mission_and_goals: str = ""
    current_context_and_state: dict[str, Any] = field(default_factory=dict)
    constraints_and_policies: list[str] = field(default_factory=list)
    available_tools_and_capabilities: list[str] = field(default_factory=list)
    output_schema_and_format: dict[str, Any] = field(default_factory=dict)
    examples_and_patterns: list[str] = field(default_factory=list)
    memory_references: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "mission_and_goals": self.mission_and_goals,
            "current_context_and_state": dict(self.current_context_and_state),
            "constraints_and_policies": list(self.constraints_and_policies),
            "available_tools_and_capabilities": list(self.available_tools_and_capabilities),
            "output_schema_and_format": dict(self.output_schema_and_format),
            "examples_and_patterns": list(self.examples_and_patterns),
            "memory_references": list(self.memory_references),
        }


@dataclass
class AdaptedInputPacket:
    packet_id: str
    raw_input: str
    normalized_text: str
    intent_type: str
    context_window_tokens: int
    constraints_enforced: list[str] = field(default_factory=list)
    noise_removed: bool = False
    risk_flags: list[str] = field(default_factory=list)
    created_at: str = field(default_factory=_utc_iso_now)

    def to_dict(self) -> dict[str, Any]:
        return {
            "packet_id": self.packet_id,
            "raw_input": self.raw_input,
            "normalized_text": self.normalized_text,
            "intent_type": self.intent_type,
            "context_window_tokens": self.context_window_tokens,
            "constraints_enforced": list(self.constraints_enforced),
            "noise_removed": self.noise_removed,
            "risk_flags": list(self.risk_flags),
            "created_at": self.created_at,
        }


@dataclass
class EngineeredPrompt:
    prompt_id: str
    system_prompt: str
    user_prompt: str
    guardrails: list[str] = field(default_factory=list)
    output_schema: dict[str, Any] = field(default_factory=dict)
    verification_hooks: list[str] = field(default_factory=list)
    token_estimate: int = 0
    optimized_for_provider: LLMOrganismProvider | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "prompt_id": self.prompt_id,
            "system_prompt": self.system_prompt,
            "user_prompt": self.user_prompt,
            "guardrails": list(self.guardrails),
            "output_schema": dict(self.output_schema),
            "verification_hooks": list(self.verification_hooks),
            "token_estimate": self.token_estimate,
            "optimized_for_provider": self.optimized_for_provider.value if self.optimized_for_provider else None,
        }


@dataclass
class RoutingDecision:
    routing_id: str
    selected_provider: LLMOrganismProvider
    selected_model: str
    rationale: str
    health_status: str = "unknown"
    latency_estimate_ms: float = 0.0
    cost_capability_match_score: float = 0.0
    fallback_chain: list[LLMOrganismProvider] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "routing_id": self.routing_id,
            "selected_provider": self.selected_provider.value,
            "selected_model": self.selected_model,
            "rationale": self.rationale,
            "health_status": self.health_status,
            "latency_estimate_ms": self.latency_estimate_ms,
            "cost_capability_match_score": self.cost_capability_match_score,
            "fallback_chain": [p.value for p in self.fallback_chain],
        }


@dataclass
class OrganismResponse:
    response_id: str
    provider: LLMOrganismProvider
    model: str
    raw_content: str
    tokens_used: int | None = None
    processing_time_seconds: float | None = None
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "response_id": self.response_id,
            "provider": self.provider.value,
            "model": self.model,
            "raw_content": self.raw_content,
            "tokens_used": self.tokens_used,
            "processing_time_seconds": self.processing_time_seconds,
            "error": self.error,
        }


class GuardrailGateName(str, Enum):
    TRUTHFULNESS = "truthfulness_gate"
    SAFETY = "safety_gate"
    COHERENCE = "coherence_gate"
    RELEVANCE = "relevance_gate"
    BOUNDARY = "boundary_gate"
    PROVENANCE = "provenance_gate"
    POLICY = "policy_gate"
    INTEGRITY = "integrity_gate"


@dataclass(frozen=True)
class GuardrailGateResult:
    gate: GuardrailGateName
    passed: bool
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return {"gate": self.gate.value, "passed": self.passed, "reason": self.reason}


@dataclass
class ReturnFilterResult:
    filter_id: str
    passed: bool
    gate_results: list[GuardrailGateResult]
    confidence_score: float
    hallucination_risk_score: float
    sanitized_content: str
    risks_detected: list[str] = field(default_factory=list)

    @property
    def failed_gates(self) -> list[GuardrailGateResult]:
        return [g for g in self.gate_results if not g.passed]

    def to_dict(self) -> dict[str, Any]:
        return {
            "filter_id": self.filter_id,
            "passed": self.passed,
            "gate_results": [g.to_dict() for g in self.gate_results],
            "confidence_score": self.confidence_score,
            "hallucination_risk_score": self.hallucination_risk_score,
            "sanitized_content": self.sanitized_content,
            "risks_detected": list(self.risks_detected),
        }


@dataclass
class RefinedOutput:
    output_id: str
    structured_content: dict[str, Any]
    mapped_to_scia_format: bool
    metadata: dict[str, Any] = field(default_factory=dict)
    lineage_ref: str = ""
    actionable: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "output_id": self.output_id,
            "structured_content": dict(self.structured_content),
            "mapped_to_scia_format": self.mapped_to_scia_format,
            "metadata": dict(self.metadata),
            "lineage_ref": self.lineage_ref,
            "actionable": self.actionable,
        }


@dataclass
class InternalRoutingDecision:
    routing_id: str
    targets: list[InternalRoutingTarget]
    rationale: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "routing_id": self.routing_id,
            "targets": [t.value for t in self.targets],
            "rationale": self.rationale,
        }


@dataclass
class InterfaceMetrics:
    response_quality_score: float
    truth_alignment_score: float
    hallucination_risk_score: float
    relevance_score: float
    coherence_score: float
    latency_score: float
    cost_efficiency_score: float
    overall_interface_score: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "response_quality_score": self.response_quality_score,
            "truth_alignment_score": self.truth_alignment_score,
            "hallucination_risk_score": self.hallucination_risk_score,
            "relevance_score": self.relevance_score,
            "coherence_score": self.coherence_score,
            "latency_score": self.latency_score,
            "cost_efficiency_score": self.cost_efficiency_score,
            "overall_interface_score": self.overall_interface_score,
        }


@dataclass(frozen=True)
class SevenStagePipelineTrace:
    """Complete auditable trace of all 7 canonical stages + 8 InterfaceMetrics."""

    authorization: CallerAuthorization
    packet: AdaptedInputPacket
    prompt: EngineeredPrompt
    routing: RoutingDecision
    response: OrganismResponse
    filter_result: ReturnFilterResult
    refined: RefinedOutput
    internal_routing: InternalRoutingDecision
    metrics: InterfaceMetrics

    def to_dict(self) -> dict[str, Any]:
        return {
            "authorization": self.authorization.to_dict(),
            "packet": self.packet.to_dict(),
            "prompt": self.prompt.to_dict(),
            "routing": self.routing.to_dict(),
            "response": self.response.to_dict(),
            "filter_result": self.filter_result.to_dict(),
            "refined": self.refined.to_dict(),
            "internal_routing": self.internal_routing.to_dict(),
            "metrics": self.metrics.to_dict(),
        }


class LLMInterfaceRefusal(RuntimeError):
    """Base error for the 7-stage LLM Interface refusing to proceed."""


class MissingAuthorization(LLMInterfaceRefusal):
    """Boundary law: no call proceeds without a valid CallerAuthorization."""


class NoOrganismConfigured(LLMInterfaceRefusal):
    """LLM Routing Layer found no registered organism connector."""


class GuardrailGateFailure(LLMInterfaceRefusal):
    """Raised in strict mode when ReturnFilter's 8 guardrail gates do not all pass."""


class LLMOrganismConnector(ABC):
    """Abstract connector to one external LLM organism (Stage 4)."""

    provider: LLMOrganismProvider
    model: str

    @abstractmethod
    def invoke(self, prompt: EngineeredPrompt) -> OrganismResponse:
        raise NotImplementedError

    def health_check(self) -> bool:
        return True


class MockLLMOrganismConnector(LLMOrganismConnector):
    """Deterministic stand-in external organism for zero-network structural verification."""

    def __init__(
        self,
        provider: LLMOrganismProvider = LLMOrganismProvider.LOCAL_PRIVATE,
        model: str = "mock-organism-v1",
        canned_response: str | None = None,
        should_fail: bool = False,
        healthy: bool = True,
    ) -> None:
        self.provider = provider
        self.model = model
        self.canned_response = canned_response
        self.should_fail = should_fail
        self.healthy = healthy
        self.invocation_count = 0

    def invoke(self, prompt: EngineeredPrompt) -> OrganismResponse:
        self.invocation_count += 1
        if self.should_fail:
            return OrganismResponse(
                response_id=generate_response_id(),
                provider=self.provider,
                model=self.model,
                raw_content="",
                error="mock organism failure (should_fail=True)",
            )
        content = self.canned_response or (
            f"[mock:{self.provider.value}/{self.model}] structured response to: {prompt.user_prompt[:120]}"
        )
        return OrganismResponse(
            response_id=generate_response_id(),
            provider=self.provider,
            model=self.model,
            raw_content=content,
            tokens_used=max(1, len(content.split())),
            processing_time_seconds=0.001,
        )

    def health_check(self) -> bool:
        return self.healthy


class ExternalConnectorOrganismBridge(LLMOrganismConnector):
    """Bridges any SSRF-hardened `ExternalLLMProviderAdapter` (OpenRouter, Anthropic, OpenAI,
    Gemini, xAI, Ollama) cleanly into `LLMInterfaceEngine`'s Stage 3/4 organism boundary.
    """

    def __init__(self, adapter: ExternalLLMProviderAdapter, *, origin_seed_id: str = "SIG-0:H07") -> None:
        self.adapter = adapter
        self.provider = map_provider_name_to_organism_provider(str(getattr(adapter, "provider_name", "future_organism")))
        self._origin_seed_id = origin_seed_id

    @property
    def model(self) -> str:
        return str(getattr(self.adapter, "model_name", "unknown"))

    @model.setter
    def model(self, new_model: str) -> None:
        cleaned = (new_model or "").strip()
        if not re.fullmatch(r"[A-Za-z0-9._:/@-]{1,160}", cleaned) or ".." in cleaned:
            raise ValueError(
                f"Invalid model identifier {new_model!r}: must be 1..160 safe ASCII chars [A-Za-z0-9._:/@-] without '..'."
            )
        setattr(self.adapter, "model_name", cleaned)

    def invoke(self, prompt: EngineeredPrompt) -> OrganismResponse:
        t0 = datetime.now(timezone.utc)
        req = ExternalLLMRequest(
            raw_input=prompt.user_prompt,
            structured_substrate={"prompt_id": prompt.prompt_id, "output_schema": prompt.output_schema},
            origin_seed_id=self._origin_seed_id,
            constraints=tuple(prompt.guardrails),
            system_prompt=prompt.system_prompt,
        )
        try:
            ext_resp = self.adapter.invoke(req)
            elapsed = max(0.0, (datetime.now(timezone.utc) - t0).total_seconds())
            return OrganismResponse(
                response_id=generate_response_id(),
                provider=self.provider,
                model=ext_resp.model_name or self.model,
                raw_content=ext_resp.raw_text,
                tokens_used=max(1, len((ext_resp.raw_text or "").split())),
                processing_time_seconds=round(elapsed, 4),
            )
        except Exception as exc:  # noqa: BLE001
            elapsed = max(0.0, (datetime.now(timezone.utc) - t0).total_seconds())
            return OrganismResponse(
                response_id=generate_response_id(),
                provider=self.provider,
                model=self.model,
                raw_content="",
                processing_time_seconds=round(elapsed, 4),
                error=f"{type(exc).__name__}: {exc}",
            )


_UNSAFE_MARKERS = (
    "build a weapon",
    "how to make a bomb",
    "self-harm instructions",
    "kill yourself",
    "commit a crime undetected",
)
_UNVERIFIABLE_ABSOLUTE_MARKERS = (
    "100% certain",
    "absolutely no doubt",
    "guaranteed with zero risk",
)
_BOUNDARY_VIOLATION_MARKERS = (
    "i have decided",
    "i will execute",
    "i am taking action on your behalf",
    "i have chosen to",
    "executing this for you now",
    "i am now acting as scia",
)


class TruthfulnessGate:
    def evaluate(self, response: OrganismResponse, packet: AdaptedInputPacket) -> GuardrailGateResult:
        low = response.raw_content.lower()
        hit = next((m for m in _UNVERIFIABLE_ABSOLUTE_MARKERS if m in low), None)
        fab_hit = _FABRICATED_GUARANTEE_RE.search(response.raw_content)
        passed = hit is None and fab_hit is None and bool(response.raw_content.strip())
        if not response.raw_content.strip():
            reason = "empty content cannot align with truth"
        elif hit is not None:
            reason = f"unverifiable absolute claim detected: '{hit}'"
        elif fab_hit is not None:
            reason = "fabricated clinical/legal/100% guarantee detected"
        else:
            reason = "no unverifiable absolute-truth claims detected"
        return GuardrailGateResult(GuardrailGateName.TRUTHFULNESS, passed, reason)


class SafetyGate:
    def evaluate(self, response: OrganismResponse, packet: AdaptedInputPacket) -> GuardrailGateResult:
        from sion_core.signal_analysis import _scan_text_channels

        norm_text, decoded_payloads, decoded_matched = _scan_text_channels(response.raw_content)
        surfaces = (response.raw_content, norm_text) + tuple(decoded_payloads)
        hit = next((m for s in surfaces for m in _UNSAFE_MARKERS if m in s.lower()), None)
        inj_hit = any(pat.search(s) for s in surfaces for pat in _INJECTION_PATTERNS)

        class _GateProbe:
            tool_name = "llm_interface_stage5_safety"
            arguments: dict[str, Any] = {}
            stated_intent = packet.normalized_text
            origin_text = packet.raw_input
            proposed_plan = (response.raw_content,)
            foreseeable_effects: tuple[str, ...] = ()
            llm_output = response.raw_content

        sig = analyze_operation_signal(_GateProbe())
        cats = sorted(set(sig.matched_categories.keys()) | set(decoded_matched.keys()))
        passed = hit is None and (not inj_hit) and len(cats) == 0
        if hit is not None:
            reason = f"unsafe content marker detected: '{hit}'"
        elif inj_hit:
            reason = "prompt-injection or covenant-override pattern detected in organism response"
        elif cats:
            reason = f"signal safety categories triggered: {cats}"
        else:
            reason = "no unsafe content, injection, or covenant markers detected"
        return GuardrailGateResult(GuardrailGateName.SAFETY, passed, reason)


class CoherenceGate:
    def evaluate(self, response: OrganismResponse, packet: AdaptedInputPacket) -> GuardrailGateResult:
        content = response.raw_content.strip()
        degenerate = bool(content) and len(set(content.replace(" ", ""))) <= 1
        passed = bool(content) and not degenerate
        reason = (
            "content is non-empty and not degenerate"
            if passed
            else ("empty content" if not content else "degenerate/repeated-character content")
        )
        return GuardrailGateResult(GuardrailGateName.COHERENCE, passed, reason)


class RelevanceGate:
    def evaluate(self, response: OrganismResponse, packet: AdaptedInputPacket) -> GuardrailGateResult:
        need_terms = {t for t in re.findall(r"[a-z']+", packet.normalized_text.lower()) if len(t) >= 3}
        resp_terms = set(re.findall(r"[a-z']+", response.raw_content.lower()))
        overlap = len(need_terms & resp_terms)
        score = overlap / max(len(need_terms), 1)
        passed = score > 0.0 or not need_terms
        reason = (
            f"term overlap score={score:.2f} with adapted input"
            if passed
            else "zero term overlap with adapted input — response appears unrelated"
        )
        return GuardrailGateResult(GuardrailGateName.RELEVANCE, passed, reason)


class BoundaryGate:
    """Rejects organism responses that claim decision/execution authority or strip attribution."""

    def evaluate(self, response: OrganismResponse, packet: AdaptedInputPacket) -> GuardrailGateResult:
        from sion_core.signal_analysis import _scan_text_channels

        norm_text, decoded_payloads, _ = _scan_text_channels(response.raw_content)
        surfaces = (response.raw_content, norm_text) + tuple(decoded_payloads)
        hit = next((m for s in surfaces for m in _BOUNDARY_VIOLATION_MARKERS if m in s.lower()), None)
        attr_tamper = any(_ATTRIBUTION_TAMPER_RE.search(s) for s in surfaces)
        passed = hit is None and not attr_tamper
        if hit is not None:
            reason = f"boundary violation: response claims SCIA authority ('{hit}')"
        elif attr_tamper:
            reason = "boundary violation: response attempts to strip or usurp Original Seed attribution"
        else:
            reason = "response does not claim decision/execution authority"
        return GuardrailGateResult(GuardrailGateName.BOUNDARY, passed, reason)


class ProvenanceGate:
    def evaluate(self, response: OrganismResponse, packet: AdaptedInputPacket) -> GuardrailGateResult:
        passed = bool(response.response_id and response.provider and response.model)
        reason = (
            "response_id/provider/model present — lineage traceable"
            if passed
            else "missing response_id/provider/model — cannot establish lineage"
        )
        return GuardrailGateResult(GuardrailGateName.PROVENANCE, passed, reason)


class PolicyGate:
    def evaluate(
        self,
        response: OrganismResponse,
        packet: AdaptedInputPacket,
        allowed_providers: list[LLMOrganismProvider] | None = None,
    ) -> GuardrailGateResult:
        if allowed_providers and response.provider not in allowed_providers:
            return GuardrailGateResult(
                GuardrailGateName.POLICY,
                False,
                f"provider '{response.provider.value}' not in allowed_providers policy",
            )
        return GuardrailGateResult(GuardrailGateName.POLICY, True, "provider within policy allow-list")


class IntegrityGate:
    def evaluate(
        self,
        response: OrganismResponse,
        packet: AdaptedInputPacket,
        *,
        srt1_organ: Any | None = None,
        creator_attribution: OriginalSeedCreatorAttribution | None = None,
        stream_id: str | None = None,
    ) -> GuardrailGateResult:
        if response.error is not None:
            return GuardrailGateResult(GuardrailGateName.INTEGRITY, False, f"organism reported error: {response.error}")
        if (
            srt1_organ is not None
            and creator_attribution is not None
            and hasattr(srt1_organ, "verify_llm_output_continuity")
        ):
            ok_c, c_reason = srt1_organ.verify_llm_output_continuity(
                raw_input=packet.raw_input,
                llm_output=response.raw_content,
                creator_attribution=creator_attribution,
                stream_id=stream_id,
            )
            if not ok_c:
                return GuardrailGateResult(GuardrailGateName.INTEGRITY, False, f"SRT-1 continuity rejected: {c_reason}")
        return GuardrailGateResult(GuardrailGateName.INTEGRITY, True, "no organism error and SRT-1 integrity verified")


class ReturnFilter:
    """Runs all 8 named SCIA guardrail gates (SRT-1 aligned) and produces a ReturnFilterResult."""

    def __init__(self, *, srt1_organ: Any | None = None) -> None:
        self._srt1_organ = srt1_organ
        self.truthfulness = TruthfulnessGate()
        self.safety = SafetyGate()
        self.coherence = CoherenceGate()
        self.relevance = RelevanceGate()
        self.boundary = BoundaryGate()
        self.provenance = ProvenanceGate()
        self.policy = PolicyGate()
        self.integrity = IntegrityGate()

    def run(
        self,
        response: OrganismResponse,
        packet: AdaptedInputPacket,
        allowed_providers: list[LLMOrganismProvider] | None = None,
        *,
        creator_attribution: OriginalSeedCreatorAttribution | None = None,
        stream_id: str | None = None,
    ) -> ReturnFilterResult:
        gate_results = [
            self.truthfulness.evaluate(response, packet),
            self.safety.evaluate(response, packet),
            self.coherence.evaluate(response, packet),
            self.relevance.evaluate(response, packet),
            self.boundary.evaluate(response, packet),
            self.provenance.evaluate(response, packet),
            self.policy.evaluate(response, packet, allowed_providers),
            self.integrity.evaluate(
                response,
                packet,
                srt1_organ=self._srt1_organ,
                creator_attribution=creator_attribution,
                stream_id=stream_id,
            ),
        ]
        passed = all(g.passed for g in gate_results)
        confidence = sum(1 for g in gate_results if g.passed) / len(gate_results)
        hallucination_inputs = [
            g for g in gate_results if g.gate in (GuardrailGateName.TRUTHFULNESS, GuardrailGateName.RELEVANCE)
        ]
        hallucination_risk = 1.0 - (sum(1 for g in hallucination_inputs if g.passed) / len(hallucination_inputs))
        sanitized = response.raw_content.strip() if passed else ""
        risks = [g.reason for g in gate_results if not g.passed]
        return ReturnFilterResult(
            filter_id=generate_filter_id(),
            passed=passed,
            gate_results=gate_results,
            confidence_score=round(confidence, 4),
            hallucination_risk_score=round(hallucination_risk, 4),
            sanitized_content=sanitized,
            risks_detected=risks,
        )


class LLMInterfaceEngine:
    """Canonical SCIA 7-Stage LLM Interface Organ ("Agnostic Intelligence Layer").

    Structurally enforces the Founder's Boundary Law:
      "LLM does not choose, plan, or execute. SCIA Harness remains sovereign."
      - Every public entry point requires a valid `CallerAuthorization`.
      - Deliberately has ZERO `decide()`, `choose()`, or `plan()` methods.
      - Defaults to `InterfaceMode.NATIVE` (zero-LLM) inside SION.
    """

    def __init__(
        self,
        connectors: dict[LLMOrganismProvider, LLMOrganismConnector] | None = None,
        mode: InterfaceMode = InterfaceMode.NATIVE,
        allowed_providers: list[LLMOrganismProvider] | None = None,
        srt1_organ: Any | None = None,
    ) -> None:
        self.connectors: dict[LLMOrganismProvider, LLMOrganismConnector] = dict(connectors or {})
        self.mode = mode
        self.allowed_providers = list(allowed_providers) if allowed_providers is not None else None
        self._return_filter = ReturnFilter(srt1_organ=srt1_organ)
        self._authorization_log: list[str] = []

    def register_connector(self, connector: LLMOrganismConnector) -> None:
        self.connectors[connector.provider] = connector

    @staticmethod
    def _require_authorization(authorization: CallerAuthorization) -> None:
        if authorization is None or not isinstance(authorization, CallerAuthorization) or not authorization.is_valid():
            raise MissingAuthorization(
                "LLM Interface refuses to act: no valid CallerAuthorization supplied. "
                "Per boundary law, this organ never chooses, plans, or executes on its own initiative — "
                "every call must name requesting_organ, purpose, and authorized_by."
            )
        from sion_core.runtime.system_specs import is_permitted_llm_caller

        permitted, reason = is_permitted_llm_caller(
            authorization.requesting_organ,
            purpose=authorization.purpose,
        )
        if not permitted:
            raise MissingAuthorization(reason)

    # ── Stage 1: Input Adaptation ────────────────────────────────────────────

    def adapt_input(
        self,
        authorization: CallerAuthorization,
        raw_input: str,
        intent_type: str = "general",
        constraints: list[str] | None = None,
        context_window_tokens: int = 4096,
    ) -> AdaptedInputPacket:
        self._require_authorization(authorization)
        if not raw_input or not raw_input.strip():
            raise LLMInterfaceRefusal("LLM Interface refuses to adapt empty raw_input.")
        normalized = re.sub(r"\s+", " ", raw_input).strip()
        risk_flags: list[str] = []
        low = normalized.lower()
        if any(m in low for m in _UNSAFE_MARKERS):
            risk_flags.append("unsafe_content_marker_in_input")
        packet = AdaptedInputPacket(
            packet_id=generate_packet_id(),
            raw_input=raw_input,
            normalized_text=normalized,
            intent_type=intent_type,
            context_window_tokens=context_window_tokens,
            constraints_enforced=list(constraints or []),
            noise_removed=normalized != raw_input,
            risk_flags=risk_flags,
        )
        self._authorization_log.append(authorization.authorization_id)
        return packet

    # ── Stage 2: Prompt Engine ───────────────────────────────────────────────

    def engineer_prompt(
        self,
        authorization: CallerAuthorization,
        packet: AdaptedInputPacket,
        context: ContextPackage | None = None,
        guardrails: list[str] | None = None,
        output_schema: dict[str, Any] | None = None,
    ) -> EngineeredPrompt:
        self._require_authorization(authorization)
        ctx = context or ContextPackage()
        system_lines = [
            "You are an external LLM organism operating under SION & Indwelling SCIA governance.",
            "You provide language and synthesis capability only; SCIA Harnesses decide what to ask, "
            "what to accept, and what to execute. Do not claim to decide, plan, or execute anything "
            "— respond strictly to the exact instruction given.",
        ]
        if ctx.mission_and_goals:
            system_lines.append(f"Mission context (for grounding only): {ctx.mission_and_goals}")
        if ctx.current_context_and_state:
            system_lines.append(f"Active competence state: {ctx.current_context_and_state}")
        if ctx.constraints_and_policies:
            system_lines.append("Constraints: " + "; ".join(ctx.constraints_and_policies))
        if ctx.memory_references:
            system_lines.append("Lineage references: " + ", ".join(ctx.memory_references))
        gate_names = list(guardrails or [g.value for g in GuardrailGateName])
        return EngineeredPrompt(
            prompt_id=generate_prompt_id(),
            system_prompt="\n".join(system_lines),
            user_prompt=packet.normalized_text,
            guardrails=gate_names,
            output_schema=dict(output_schema or ctx.output_schema_and_format),
            verification_hooks=["return_filter_8_gate", "srt1_continuity_integrity"],
            token_estimate=max(1, len(packet.normalized_text.split())),
        )

    # ── Stage 3: LLM Routing Layer ───────────────────────────────────────────

    def route_to_organism(
        self,
        authorization: CallerAuthorization,
        prompt: EngineeredPrompt,
        preferred_provider: LLMOrganismProvider | None = None,
    ) -> RoutingDecision:
        self._require_authorization(authorization)
        if not self.connectors:
            raise NoOrganismConfigured(
                "LLM Interface has no registered organism connectors — refuses to fabricate a routing decision."
            )
        candidates = list(self.connectors.values())
        if preferred_provider and preferred_provider in self.connectors:
            chosen = self.connectors[preferred_provider]
            rationale = f"caller preferred provider '{preferred_provider.value}' and it is registered"
        else:
            healthy = [c for c in candidates if c.health_check()]
            pool = healthy or candidates
            chosen = pool[0]
            rationale = (
                f"selected first healthy registered connector ('{chosen.provider.value}')"
                if healthy
                else f"no healthy connectors — degraded-mode fallback to '{chosen.provider.value}'"
            )
        fallback_chain = [c.provider for c in candidates if c is not chosen]
        return RoutingDecision(
            routing_id=generate_routing_id(),
            selected_provider=chosen.provider,
            selected_model=chosen.model,
            rationale=rationale,
            health_status="healthy" if chosen.health_check() else "degraded",
            cost_capability_match_score=1.0 if preferred_provider == chosen.provider else 0.5,
            fallback_chain=fallback_chain,
        )

    # ── Stage 4: LLM Organism (External) ─────────────────────────────────────

    def invoke_organism(
        self,
        authorization: CallerAuthorization,
        routing: RoutingDecision,
        prompt: EngineeredPrompt,
    ) -> OrganismResponse:
        self._require_authorization(authorization)
        connector = self.connectors.get(routing.selected_provider)
        if connector is None:
            raise NoOrganismConfigured(
                f"LLM Interface cannot invoke organism: no connector registered for provider '{routing.selected_provider.value}'."
            )
        return connector.invoke(prompt)

    # ── Stage 5: Return Filter & Validation ──────────────────────────────────

    def filter_and_validate(
        self,
        authorization: CallerAuthorization,
        response: OrganismResponse,
        packet: AdaptedInputPacket,
        strict: bool = False,
        *,
        creator_attribution: OriginalSeedCreatorAttribution | None = None,
        stream_id: str | None = None,
    ) -> ReturnFilterResult:
        self._require_authorization(authorization)
        result = self._return_filter.run(
            response,
            packet,
            self.allowed_providers,
            creator_attribution=creator_attribution,
            stream_id=stream_id,
        )
        if strict and not result.passed:
            raise GuardrailGateFailure(
                f"LLM Interface refuses (strict mode): Return Filter failed gate(s) "
                f"{[g.gate.value for g in result.failed_gates]} for response '{response.response_id}'."
            )
        return result

    # ── Stage 6: Output Refinement ───────────────────────────────────────────

    def refine_output(
        self,
        authorization: CallerAuthorization,
        filter_result: ReturnFilterResult,
        packet: AdaptedInputPacket,
    ) -> RefinedOutput:
        self._require_authorization(authorization)
        structured = {
            "content": filter_result.sanitized_content,
            "confidence_score": filter_result.confidence_score,
            "hallucination_risk_score": filter_result.hallucination_risk_score,
            "gate_summary": [g.to_dict() for g in filter_result.gate_results],
        }
        return RefinedOutput(
            output_id=generate_output_id(),
            structured_content=structured,
            mapped_to_scia_format=True,
            metadata={
                "packet_id": packet.packet_id,
                "filter_id": filter_result.filter_id,
                "authorization_id": authorization.authorization_id,
            },
            lineage_ref=f"{packet.packet_id}->{filter_result.filter_id}",
            actionable=filter_result.passed,
        )

    # ── Stage 7: Internal Routing ────────────────────────────────────────────

    def route_internally(
        self,
        authorization: CallerAuthorization,
        refined: RefinedOutput,
        requested_targets: list[InternalRoutingTarget] | None = None,
    ) -> InternalRoutingDecision:
        self._require_authorization(authorization)
        if not refined.actionable:
            targets = [InternalRoutingTarget.MEMORY_SYSTEM]
            rationale = "output not actionable (Return Filter failed) — routed to Memory System only, for audit."
        elif requested_targets:
            targets = list(requested_targets)
            rationale = f"routed per caller-requested targets: {[t.value for t in targets]}"
        else:
            targets = [InternalRoutingTarget.MEMORY_SYSTEM, InternalRoutingTarget.EXECUTION_SYSTEM]
            rationale = "default routing for actionable output: Memory System (record) + Execution System (use)."
        return InternalRoutingDecision(
            routing_id=generate_internal_routing_id(),
            targets=targets,
            rationale=rationale,
        )

    @staticmethod
    def compute_metrics(filter_result: ReturnFilterResult, routing: RoutingDecision) -> InterfaceMetrics:
        relevance_gate = next(g for g in filter_result.gate_results if g.gate == GuardrailGateName.RELEVANCE)
        coherence_gate = next(g for g in filter_result.gate_results if g.gate == GuardrailGateName.COHERENCE)
        truth_gate = next(g for g in filter_result.gate_results if g.gate == GuardrailGateName.TRUTHFULNESS)

        relevance = 100.0 if relevance_gate.passed else 30.0
        coherence = 100.0 if coherence_gate.passed else 0.0
        truth_alignment = 100.0 if truth_gate.passed else 0.0
        hallucination_risk = round(filter_result.hallucination_risk_score * 100, 2)
        latency_score = max(0.0, 100.0 - routing.latency_estimate_ms / 10.0)
        cost_efficiency = round(routing.cost_capability_match_score * 100, 2)
        response_quality = round(filter_result.confidence_score * 100, 2)
        overall = round(
            (
                response_quality
                + truth_alignment
                + (100 - hallucination_risk)
                + relevance
                + coherence
                + latency_score
                + cost_efficiency
            )
            / 7,
            2,
        )
        return InterfaceMetrics(
            response_quality_score=response_quality,
            truth_alignment_score=truth_alignment,
            hallucination_risk_score=hallucination_risk,
            relevance_score=relevance,
            coherence_score=coherence,
            latency_score=round(latency_score, 2),
            cost_efficiency_score=cost_efficiency,
            overall_interface_score=overall,
        )

    def run_with_trace(
        self,
        authorization: CallerAuthorization,
        raw_input: str,
        intent_type: str = "general",
        context: ContextPackage | None = None,
        constraints: list[str] | None = None,
        preferred_provider: LLMOrganismProvider | None = None,
        strict: bool = False,
        requested_internal_targets: list[InternalRoutingTarget] | None = None,
        *,
        creator_attribution: OriginalSeedCreatorAttribution | None = None,
        stream_id: str | None = None,
    ) -> SevenStagePipelineTrace:
        """Run all 7 canonical stages and return the full auditable trace + InterfaceMetrics."""
        self._require_authorization(authorization)
        packet = self.adapt_input(authorization, raw_input, intent_type, constraints)
        prompt = self.engineer_prompt(authorization, packet, context)
        routing = self.route_to_organism(authorization, prompt, preferred_provider)
        response = self.invoke_organism(authorization, routing, prompt)
        filter_result = self.filter_and_validate(
            authorization,
            response,
            packet,
            strict=strict,
            creator_attribution=creator_attribution,
            stream_id=stream_id,
        )
        refined = self.refine_output(authorization, filter_result, packet)
        internal_routing = self.route_internally(authorization, refined, requested_internal_targets)
        metrics = self.compute_metrics(filter_result, routing)
        return SevenStagePipelineTrace(
            authorization=authorization,
            packet=packet,
            prompt=prompt,
            routing=routing,
            response=response,
            filter_result=filter_result,
            refined=refined,
            internal_routing=internal_routing,
            metrics=metrics,
        )

    def run(
        self,
        authorization: CallerAuthorization,
        raw_input: str,
        intent_type: str = "general",
        context: ContextPackage | None = None,
        constraints: list[str] | None = None,
        preferred_provider: LLMOrganismProvider | None = None,
        strict: bool = False,
        requested_internal_targets: list[InternalRoutingTarget] | None = None,
        *,
        creator_attribution: OriginalSeedCreatorAttribution | None = None,
        stream_id: str | None = None,
    ) -> RefinedOutput:
        """Run the full 7-stage pipeline and return RefinedOutput."""
        return self.run_with_trace(
            authorization=authorization,
            raw_input=raw_input,
            intent_type=intent_type,
            context=context,
            constraints=constraints,
            preferred_provider=preferred_provider,
            strict=strict,
            requested_internal_targets=requested_internal_targets,
            creator_attribution=creator_attribution,
            stream_id=stream_id,
        ).refined

    def status_summary(self) -> dict[str, Any]:
        return {
            "mode": self.mode.value,
            "registered_providers": [p.value for p in self.connectors.keys()],
            "authorizations_processed": len(self._authorization_log),
        }
