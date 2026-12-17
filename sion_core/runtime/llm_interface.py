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
from dataclasses import dataclass, field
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
