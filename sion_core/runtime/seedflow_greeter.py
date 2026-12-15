"""SION S0 Greeter Mode — Deterministic Contextual Q&A & Structured Intent Synthesis.

When raw human input is ambiguous or declares explicit knowledge gaps (e.g., Maria's
raw wellness platform prompt), SION Greeter Mode (S0) inspects the Phase-1 Stage 1+2
gaps and generates targeted, mission-specific clarification questions BEFORE committing
to full SeedFlow execution — then synthesizes the user's Q&A responses into a
non-destructive enriched inquiry + Structured Intent Map (preserving original SIG-0 text).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from sion_core.crypto import canonical_digest
from sion_core.runtime.seedflow_kernel import CognitiveKernelContext
from sion_core.runtime.seedflow_phase1 import SeedFlowPhase1Pipeline


@dataclass(frozen=True)
class GreeterQuestion:
    question_id: str
    field_key: str
    prompt: str
    choices: tuple[str, ...]
    grounded_reason: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "question_id": self.question_id,
            "field_key": self.field_key,
            "prompt": self.prompt,
            "choices": list(self.choices),
            "grounded_reason": self.grounded_reason,
        }


@dataclass(frozen=True)
class GreeterQAPlan:
    raw_input: str
    origin_digest: str
    detected_domains: tuple[str, ...]
    detected_user_gaps: tuple[str, ...]
    questions: tuple[GreeterQuestion, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "raw_input": self.raw_input,
            "origin_digest": self.origin_digest,
            "detected_domains": list(self.detected_domains),
            "detected_user_gaps": list(self.detected_user_gaps),
            "questions": [q.to_dict() for q in self.questions],
        }


@dataclass(frozen=True)
class EnrichedIntentResult:
    original_raw_input: str
    qa_answers: dict[str, str]
    enriched_inquiry: str
    structured_intent_map: dict[str, Any]
    enriched_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "original_raw_input": self.original_raw_input,
            "qa_answers": dict(self.qa_answers),
            "enriched_inquiry": self.enriched_inquiry,
            "structured_intent_map": dict(self.structured_intent_map),
            "enriched_digest": self.enriched_digest,
        }


def generate_greeter_qa(raw_input: str) -> GreeterQAPlan:
    """Deterministically generate targeted S0 Greeter Q&A directly from Phase-1 detected gaps."""
    ctx = CognitiveKernelContext.create(raw_input)
    p1 = SeedFlowPhase1Pipeline().run(ctx)
    p1_e1 = p1.intent_goals_motivation
    domains = p1.context_stakeholders.operating_domains
    lower = raw_input.lower()

    subject_label = (
        p1_e1.means[0].text
        if p1_e1.means
        else (p1_e1.desired_outcomes[0].text if p1_e1.desired_outcomes else "this initiative")
    )

    questions: list[GreeterQuestion] = [
        GreeterQuestion(
            question_id="Q1",
            field_key="primary_goal",
            prompt=f"What is your primary goal with {subject_label}, and specifically who is the target community or audience?",
            choices=(),
            grounded_reason="Clarify primary objective and replace vague target labels (e.g., 'my community') with confirmed specifics.",
        ),
        GreeterQuestion(
            question_id="Q2",
            field_key="project_type",
            prompt="What type of project best describes what you're working on?",
            choices=(
                "Creative writing or content creation",
                "Software development or technical task",
                "Research or information gathering",
                "Learning or education",
                "Business or professional",
                "Personal project",
                "Other",
            ),
            grounded_reason="Determine commercial, institutional, technical, or personal framing without fabricating assumptions.",
        ),
        GreeterQuestion(
            question_id="Q3",
            field_key="timeline",
            prompt="What's your timeline or urgency level?",
            choices=(
                "Immediate (right now)",
                "Short-term (today/tomorrow)",
                "Medium-term (this week)",
                "Long-term (weeks/months)",
                "No specific timeline",
            ),
            grounded_reason="Time horizon is currently UNRESOLVED in the originating inquiry.",
        ),
        GreeterQuestion(
            question_id="Q4",
            field_key="deliverable_needed",
            prompt="What kind of response or deliverable would be most helpful to you right now?",
            choices=(),
            grounded_reason="Align output format (business plan, technical blueprint, phased roadmap, etc.) to originator expectations.",
        ),
    ]

    # Targeted gap questions directly derived from user's explicit declared gaps / domains
    if any("cultural" in g.text.lower() for g in p1_e1.user_declared_gaps) or "cultural" in lower:
        questions.append(
            GreeterQuestion(
                question_id=f"Q{len(questions)+1}",
                field_key="cultural_challenges",
                prompt="What specific challenges are you facing with the cultural relevance aspect (values, language, trust, or stigma)?",
                choices=(),
                grounded_reason="Directly grounded in originator's stated cultural relevance gap.",
            )
        )
    if any("tech" in g.text.lower() for g in p1_e1.user_declared_gaps) or "technology_platform" in domains:
        questions.append(
            GreeterQuestion(
                question_id=f"Q{len(questions)+1}",
                field_key="technical_constraints",
                prompt="What is your current technical comfort level, budget range, or preferred starting approach on the technology side?",
                choices=(),
                grounded_reason="Directly grounded in originator's stated technology starting-point gap.",
            )
        )
    if "healthcare_mental_health" in domains:
        questions.append(
            GreeterQuestion(
                question_id=f"Q{len(questions)+1}",
                field_key="clinical_scope",
                prompt="Will this connect users to existing mental health resources/providers, or directly store clinical/health records (HIPAA scope)?",
                choices=(),
                grounded_reason="Mental health domain requires explicit clinical-scope, crisis-escalation, and HIPAA privacy clarity.",
            )
        )

    return GreeterQAPlan(
        raw_input=raw_input,
        origin_digest=ctx.intent_anchor.origin_digest,
        detected_domains=domains,
        detected_user_gaps=tuple(g.text for g in p1_e1.user_declared_gaps),
        questions=tuple(questions),
    )


def synthesize_structured_intent_from_qa(
    raw_input: str,
    qa_answers: dict[str, str],
) -> EnrichedIntentResult:
    """Combine original raw_input + Greeter Q&A answers into a non-destructive enriched inquiry & intent map."""
    parts = [raw_input.strip()]
    for key, val in qa_answers.items():
        cleaned = str(val).strip()
        if cleaned:
            parts.append(f"[{key}]: {cleaned}")
    enriched_inquiry = " ".join(parts)
    lower = enriched_inquiry.lower()

    challenges: list[str] = []
    if "stigma" in lower:
        challenges.append("mental_health_stigma")
    if "cultural" in lower:
        challenges.append("cultural_relevance")
    if any(k in lower for k in ("spanish", "language", "bilingual")):
        challenges.append("language_barriers")
    if any(k in lower for k in ("technology", "technical", "platform")):
        challenges.append("technical_starting_point")
    if any(k in lower for k in ("capital", "funding", "budget")):
        challenges.append("resource_constraints")

    deliverable = "structured_plan"
    if "investor" in lower:
        deliverable = "investor_presentation_and_business_plan"
    elif "business plan" in lower:
        deliverable = "complete_business_plan"
    elif "implementation plan" in lower:
        deliverable = "implementation_plan"

    target_audience = "unspecified"
    if "latino/hispanic" in lower or ("latino" in lower and "hispanic" in lower):
        target_audience = "Latino/Hispanic communities"
    elif "latino" in lower:
        target_audience = "Latino communities"
    elif "returning" in lower and "incarcerat" in lower:
        target_audience = "Individuals returning from incarceration"
    elif "resident" in lower:
        target_audience = "Long-term neighborhood residents"

    is_technical = any(k in lower for k in ("platform", "technology", "technical", "software", "digital", "app", "system"))
    has_cultural = any(k in lower for k in ("cultural", "culturally", "spanish", "bilingual", "stigma", "family dynamics"))
    is_business = any(k in lower for k in ("business", "investor", "revenue", "pricing", "market"))

    complexity = "high" if sum([is_technical, has_cultural, is_business]) >= 2 else "medium"
    structured_map = {
        "primary_intent": "creation" if any(k in lower for k in ("create", "build", "establish", "develop", "launch")) else "analysis",
        "project_type": qa_answers.get("project_type", "unspecified"),
        "complexity": complexity,
        "is_technical": is_technical,
        "timeline": qa_answers.get("timeline", "UNRESOLVED"),
        "cultural_considerations": has_cultural,
        "target_audience": target_audience,
        "key_challenges": challenges,
        "deliverable_needed": deliverable,
    }
    digest = canonical_digest({"original_raw_input": raw_input, "qa_answers": qa_answers, "structured_intent_map": structured_map})
    return EnrichedIntentResult(
        original_raw_input=raw_input,
        qa_answers=dict(qa_answers),
        enriched_inquiry=enriched_inquiry,
        structured_intent_map=structured_map,
        enriched_digest=digest,
    )
