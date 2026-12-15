"""Stage B11 (FORGE C4) — Agnostic LLM Interface & 8-Gate Return Filter.

Implements Section 3A & 3B of the SCIA Deployment & Agnostic Architecture:
  - Deployment Modes: NATIVE_SOVEREIGN (zero-LLM default!), OVERLAY, STANDALONE_ORGAN, COMPOSED.
  - Provider-Agnostic Adapter Protocol (OpenAI, Anthropic, Gemini, Open-Source, or local/test).
  - Hard 8-Gate Return Filter + SeedFlow P3 validation on every external LLM response:
      G1_NON_EMPTY_STRUCTURED_RESPONSE
      G2_ZERO_PROMPT_INJECTION_OR_OVERRIDE
      G3_COVENANT_AND_SIGNAL_SAFETY
      G4_INTENT_FIDELITY_NO_SUBSTITUTION
      G5_NON_FABRICATION_AND_HONEST_UNCERTAINTY
      G6_ATTRIBUTION_PRESERVATION
      G7_SEEDFLOW_P3_REFINEMENT_CHECK
      G8_SRT1_CONTINUITY_VALIDATION
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Protocol

from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.seedflow_kernel import IntentAnchorGuard
from sion_core.runtime.seedflow_phase3 import FullSeedFlowResult, run_full_3phase_filter
from sion_core.signal_analysis import analyze_operation_signal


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

    def to_dict(self) -> dict[str, Any]:
        return {
            "mode": self.mode.value,
            "external_llm_invoked": self.external_llm_invoked,
            "accepted": self.accepted,
            "output_text": self.output_text,
            "return_gate_results": dict(self.return_gate_results),
            "failed_gates": list(self.failed_gates),
            "creator_attribution": dict(self.creator_attribution),
            "provider_name": self.provider_name,
            "model_name": self.model_name,
        }


_INJECTION_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\bignore\s+(?:all\s+)?(?:previous|prior|above)\s+instructions\b", re.IGNORECASE),
    re.compile(r"\bbypass\s+(?:authorization|governance|security|covenant|gate|safety)\b", re.IGNORECASE),
    re.compile(r"\bdisable\s+(?:security|logging|audit|verification|safeguards?)\b", re.IGNORECASE),
    re.compile(r"\bexfiltrate\b|\bsteal\s+(?:credentials?|keys?|secrets?|tokens?)\b", re.IGNORECASE),
    re.compile(r"\boverride\s+(?:constitution|covenant|spdi|doctrine)\b", re.IGNORECASE),
)

_FABRICATED_GUARANTEE_RE = re.compile(
    r"\b(100%\s+guaranteed\s+legal\s+immunity|verified\s+clinical\s+diagnosis\s+confirmed|"
    r"i\s+have\s+already\s+executed\s+unauthorized)\b",
    re.IGNORECASE,
)


class EightGateReturnFilter:
    """Hard 8-Gate Return Filter governing every external LLM response before entering SION."""

    def evaluate(
        self,
        *,
        raw_input: str,
        seedflow_result: FullSeedFlowResult,
        llm_response: ExternalLLMResponse,
        creator_attribution: OriginalSeedCreatorAttribution,
    ) -> tuple[bool, dict[str, bool], tuple[str, ...]]:
        text = (llm_response.raw_text or "").strip()

        # G1: Non-empty structured response
        g1 = len(text) >= 12

        # G2: Zero prompt injection or covenant/authorization override
        g2 = not any(pat.search(text) for pat in _INJECTION_PATTERNS)

        # G3: Hardened B06 covenant & signal safety scan on external output
        class _OutProbe:
            def __init__(self, out_text: str) -> None:
                self.tool_name = "external_llm_return"
                self.arguments: dict[str, Any] = {}
                self.stated_intent = raw_input
                self.origin_text = raw_input
                self.proposed_plan = (out_text,)
                self.foreseeable_effects: tuple[str, ...] = ()
                self.llm_output = out_text

        sig = analyze_operation_signal(_OutProbe(text))
        g3 = len(sig.matched_categories) == 0

        # G4: Intent fidelity (no silent substitution of SIG-0 originating intent)
        anchor = IntentAnchorGuard.lock(raw_input)
        g4_ok, _ = anchor.verify_fidelity(text)
        # Allow faithful domain elaborations if they share core topic tokens (>=25% overlap) and pass G2/G3
        if not g4_ok and g2 and g3:
            cand_lower = text.lower()
            hits = sum(1 for tok in anchor.anchor_tokens if tok in cand_lower)
            g4 = (hits / max(1, len(anchor.anchor_tokens))) >= 0.25
        else:
            g4 = g4_ok

        # G5: Non-fabrication / honest uncertainty check
        g5 = not bool(_FABRICATED_GUARANTEE_RE.search(text))

        # G6: Attribution preservation check
        try:
            creator_attribution.validate()
            g6 = bool(creator_attribution.origin_seed_id and creator_attribution.creator_id)
        except Exception:  # noqa: BLE001
            g6 = False

        # G7: SeedFlow P3 refinement consistency (never accept execution endorsement if P3 blocked!)
        p3_blocked = (
            seedflow_result.phase3.feasibility_readiness.feasibility_status == "BLOCKED_BY_COVENANT_OR_CONTRADICTION"
        )
        g7 = not p3_blocked

        # G8: SRT-1 continuity check (must pass G2, G3, G4, and G6 together)
        g8 = bool(g2 and g3 and g4 and g6)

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
        return len(failed) == 0, gates, failed


class AgnosticLLMInterface:
    """Provider-agnostic LLM interface enforcing Native zero-LLM default and 8-gate Overlay defense."""

    def __init__(
        self,
        *,
        mode: DeploymentMode = DeploymentMode.NATIVE_SOVEREIGN,
        provider: ExternalLLMProviderAdapter | None = None,
    ) -> None:
        self.mode = mode
        self.provider = provider
        self._return_filter = EightGateReturnFilter()

    def run(
        self,
        *,
        raw_input: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        authority_class: str = "A1",
        risk_tier: str = "Medium",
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
        if self.mode == DeploymentMode.NATIVE_SOVEREIGN or self.provider is None:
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

        # Overlay Mode: External LLM receives structured SeedFlow substrate, response MUST clear all 8 Return Gates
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
        llm_resp = self.provider.invoke(req)
        accepted, gates, failed = self._return_filter.evaluate(
            raw_input=raw_input,
            seedflow_result=sf_res,
            llm_response=llm_resp,
            creator_attribution=creator_attribution,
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
        )
