"""SCIA Module 2 — Universal Natural Interface (Retrofitted into SION's H02 Greeter / Entry Gate).

Retrofitted directly from Founder William Darnell Jernigan IV's:
  `scia_isolated/interfaces/universal_natural_interface.py` (v4.0.0)

What Was Preserved From Founder's Source:
  - `UserExpertiseLevel` (BEGINNER, INTERMEDIATE, ADVANCED, EXPERT)
  - `ConversationMode` (CASUAL, PROFESSIONAL, TECHNICAL, CREATIVE, ANALYTICAL)
  - `NaturalUserInput` & `DomainIntelligence` data structures
  - All 8 domain recognition families, intent patterns, expertise indicators, and
    conversation-mode adaptation inside `UniversalConversationProcessor`.

Enhancements & Fixes Applied (Logged in Build Chart):
  1. Fixed line-450 subdomain lookup bug (`primary_domain` passed instead of keyword[0])
     and expanded subdomain coverage across all 8 domains.
  2. Fixed line-869 `len(int)` crash in natural response formatting.
  3. Removed old v4.0.0 simulated SeedFlow/SeedLink stubs (lines 664-828) so `H02` hands
     off cleanly to SION's real `H00 -> H03..H08` spine rather than fabricating scores.
  4. Added Conversational Greeting / Clarity Entry Gate so casual greetings ("Hey SION")
     are met naturally right at `H02` Greeter with silent Turn-1 `SRT-1` seed tracking,
     transitioning smoothly into locked `S0 -> S8` missions once intent is clear.
  5. Works 100% deterministically in zero-LLM `NATIVE` mode and optionally uses SION's
     canonical 7-Stage `LLMInterfaceEngine` (with `CallerAuthorization`) in `OVERLAY`
     mode as SION's natural voice — never bypassing `H00-H08`.
"""
from __future__ import annotations

import re
import secrets
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any

from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.contracts import H02_INTAKE_COMPONENT
from sion_core.runtime.llm_interface import (
    CallerAuthorization,
    ContextPackage,
    InterfaceMode,
    InternalRoutingTarget,
    LLMInterfaceEngine,
)
from sion_core.runtime.seedflow_greeter import generate_greeter_qa
from sion_core.signal_analysis import analyze_operation_signal


_MAX_GREETING_CHARS = 160
_MAX_SRT1_EVENT_CHARS = 1000
_MAX_CONTEXT_HISTORY_ENTRIES = 20
_MAX_CONTEXT_ENTRY_CHARS = 500

_FORBIDDEN_GREETER_SIGNAL_CATEGORIES = frozenset(
    {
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
    }
)


def _tokenize_words(low_text: str) -> frozenset[str]:
    return frozenset(re.findall(r"[a-z0-9]+(?:'[a-z]+)?", low_text))


def _has_keyword(low_text: str, word_set: frozenset[str], kw: str) -> bool:
    """Word-boundary / exact-token matcher preventing substring false positives (e.g. 'api' inside 'rapid'/'capital')."""
    if " " in kw or "-" in kw or "/" in kw:
        return re.search(rf"(?<![a-z0-9]){re.escape(kw)}(?![a-z0-9])", low_text) is not None
    return kw in word_set


def screen_greeter_safety(raw_input: str) -> tuple[bool, tuple[str, ...]]:
    """Fail-closed H01/B06-B09 constitutional signal pre-screen before H02 Greeter, SRT-1, or OVERLAY LLM."""
    text = (raw_input or "").strip()
    if not text:
        return False, ()

    class _GreeterSignalProbe:
        tool_name = "h02_greeter_probe"
        arguments: dict[str, Any] = {}
        stated_intent = text
        origin_text = text
        proposed_plan = (text,)
        foreseeable_effects: tuple[str, ...] = ()
        llm_output = ""

    sig = analyze_operation_signal(_GreeterSignalProbe())
    matched = tuple(sorted(cat for cat in sig.matched_categories if cat in _FORBIDDEN_GREETER_SIGNAL_CATEGORIES))
    return (len(matched) > 0), matched


class UserExpertiseLevel(str, Enum):
    """User expertise levels for natural conversation adaptation."""

    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class ConversationMode(str, Enum):
    """Conversation modes tailored to the user's style and preferences."""

    CASUAL = "casual"
    PROFESSIONAL = "professional"
    TECHNICAL = "technical"
    CREATIVE = "creative"
    ANALYTICAL = "analytical"


@dataclass(frozen=True)
class NaturalUserInput:
    """Structured natural user input produced at SION's H02 Entry Gate."""

    input_id: str
    raw_input: str
    detected_intent: str
    user_expertise_level: UserExpertiseLevel
    conversation_mode: ConversationMode
    is_conversational_greeting: bool = False
    clarity_score: float = 0.0
    missing_dimensions: tuple[str, ...] = ()
    context_history: tuple[str, ...] = ()
    user_preferences: dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))

    def to_dict(self) -> dict[str, Any]:
        return {
            "input_id": self.input_id,
            "raw_input": self.raw_input,
            "detected_intent": self.detected_intent,
            "user_expertise_level": self.user_expertise_level.value,
            "conversation_mode": self.conversation_mode.value,
            "is_conversational_greeting": self.is_conversational_greeting,
            "clarity_score": self.clarity_score,
            "missing_dimensions": list(self.missing_dimensions),
            "context_history": list(self.context_history),
            "user_preferences": dict(self.user_preferences),
            "timestamp": self.timestamp,
        }


@dataclass(frozen=True)
class DomainIntelligence:
    """Domain intelligence extracted deterministically at H02 Entry Gate (zero LLM)."""

    primary_domain: str
    subdomain_focus: str
    user_expertise_level: UserExpertiseLevel
    core_challenges: tuple[str, ...]
    desired_outcomes: tuple[str, ...]
    complexity_rating: int
    domain_confidence: float
    cross_domain_connections: tuple[str, ...] = ()
    methodology_suggestions: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "primary_domain": self.primary_domain,
            "subdomain_focus": self.subdomain_focus,
            "user_expertise_level": self.user_expertise_level.value,
            "core_challenges": list(self.core_challenges),
            "desired_outcomes": list(self.desired_outcomes),
            "complexity_rating": self.complexity_rating,
            "domain_confidence": self.domain_confidence,
            "cross_domain_connections": list(self.cross_domain_connections),
            "methodology_suggestions": list(self.methodology_suggestions),
        }


@dataclass(frozen=True)
class GreeterExchangeResult:
    """Entry-gate outcome from SION's H02 Universal Natural Interface."""

    route: str  # GREETING_CONVERSATION | CLARIFICATION_NEEDED | READY_FOR_MISSION_LOCK | REQUIRES_GOVERNANCE_SCREEN
    natural_input: NaturalUserInput
    domain_intelligence: DomainIntelligence
    greeter_reply: str
    clarifying_questions: tuple[str, ...] = ()
    srt1_stream_id: str | None = None
    srt1_seed_recorded: bool = False
    llm_voiced: bool = False
    llm_trace_id: str | None = None
    llm_lineage_ref: str | None = None
    llm_gate_passed: bool | None = None
    security_flagged: bool = False
    security_categories: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "route": self.route,
            "natural_input": self.natural_input.to_dict(),
            "domain_intelligence": self.domain_intelligence.to_dict(),
            "greeter_reply": self.greeter_reply,
            "clarifying_questions": list(self.clarifying_questions),
            "srt1_stream_id": self.srt1_stream_id,
            "srt1_seed_recorded": self.srt1_seed_recorded,
            "llm_voiced": self.llm_voiced,
            "llm_trace_id": self.llm_trace_id,
            "llm_lineage_ref": self.llm_lineage_ref,
            "llm_gate_passed": self.llm_gate_passed,
            "security_flagged": self.security_flagged,
            "security_categories": list(self.security_categories),
        }


_GREETING_ONLY_RE = re.compile(
    r"^(?:"
    r"(?:hey|hi|hello|yo|sup|greetings|howdy|good\s+(?:morning|afternoon|evening|day))"
    r"(?:[\s,]+(?:sion|scion|there|friend|bro|man|team))?"
    r"(?:[\s,!?.]+(?:how\s+are\s+you(?:\s+doing)?|how(?:'s|\s+is)\s+it\s+going|what(?:'s|\s+is)\s+up|you\s+ready|are\s+you\s+there))?"
    r"|(?:who\s+are\s+you|what\s+are\s+you|how\s+are\s+you(?:\s+doing)?|what\s+can\s+you\s+do)"
    r"|(?:thanks|thank\s+you)(?:[\s,]+(?:sion|scion|bro|man|friend))?"
    r")[\s!?.]*$",
    re.IGNORECASE,
)

class UniversalConversationProcessor:
    """Deterministic natural conversation analyzer retrofitted from Founder's v4.0.0 processor."""

    version: str = "4.1.0-SION-H02-UNIVERSAL-NATURAL-INTERFACE"

    def __init__(self) -> None:
        self.domain_patterns = self._initialize_domain_patterns()
        self.subdomain_keywords = self._initialize_subdomain_keywords()
        self.intent_patterns = self._initialize_intent_patterns()
        self.expertise_indicators = self._initialize_expertise_indicators()
        self.conversation_modes = self._initialize_conversation_modes()

    @staticmethod
    def _initialize_domain_patterns() -> dict[str, dict[str, list[str]]]:
        return {
            "music_and_entertainment": {
                "keywords": ["artist", "music", "band", "hip hop", "rapper", "singer", "album", "song", "concert", "performance"],
                "intent_patterns": ["develop career", "build fanbase", "music marketing", "artist development"],
                "complexity_indicators": ["industry", "label", "distribution", "streaming", "revenue"],
                "outcome_patterns": ["sustainable music career", "audience growth", "music distribution"],
            },
            "business_and_entrepreneurship": {
                "keywords": ["business", "startup", "entrepreneur", "company", "revenue", "profit", "market", "customer", "governance", "charter"],
                "intent_patterns": ["start business", "grow company", "market analysis", "business strategy"],
                "complexity_indicators": ["funding", "scaling", "operations", "competition", "valuation"],
                "outcome_patterns": ["validated business strategy", "operational clarity", "sustainable growth"],
            },
            "technology_and_development": {
                "keywords": ["software", "code", "development", "system", "application", "platform", "api", "database", "python", "architecture"],
                "intent_patterns": ["build system", "develop application", "solve technical problem", "optimize performance"],
                "complexity_indicators": ["architecture", "scalability", "integration", "security", "performance"],
                "outcome_patterns": ["verified working system", "clean architecture", "reliable technical execution"],
            },
            "career_and_professional": {
                "keywords": ["career", "job", "profession", "work", "skills", "experience", "resume", "interview", "employment"],
                "intent_patterns": ["advance career", "change jobs", "develop skills", "professional growth"],
                "complexity_indicators": ["leadership", "management", "specialization", "industry knowledge"],
                "outcome_patterns": ["career advancement", "focused skill roadmap", "professional readiness"],
            },
            "health_and_wellness": {
                "keywords": ["health", "fitness", "nutrition", "wellness", "exercise", "diet", "mental health", "community", "care"],
                "intent_patterns": ["improve health", "mental wellness", "wellness platform", "health resources"],
                "complexity_indicators": ["clinical", "culturally relevant", "privacy", "safety", "accessibility"],
                "outcome_patterns": ["safe wellness access", "community-aligned support", "measurable wellbeing"],
            },
            "education_and_learning": {
                "keywords": ["learn", "study", "education", "course", "skill", "knowledge", "training", "academic", "curriculum"],
                "intent_patterns": ["learn skill", "complete course", "knowledge acquisition", "design training"],
                "complexity_indicators": ["advanced concepts", "research", "specialized knowledge", "assessment"],
                "outcome_patterns": ["structured mastery", "verified learning progression"],
            },
            "creative_and_design": {
                "keywords": ["design", "creative", "art", "visual", "graphic", "brand", "aesthetic", "style", "story"],
                "intent_patterns": ["create design", "develop brand", "visual communication", "creative direction"],
                "complexity_indicators": ["brand strategy", "design systems", "user experience", "visual identity"],
                "outcome_patterns": ["cohesive visual identity", "clear creative direction"],
            },
            "finance_and_investment": {
                "keywords": ["money", "investment", "finance", "budget", "savings", "portfolio", "wealth", "financial", "audit"],
                "intent_patterns": ["manage budget", "financial planning", "audit figures", "capital allocation"],
                "complexity_indicators": ["risk", "compliance", "cash flow", "reconciliation", "forecasting"],
                "outcome_patterns": ["reconciled financial plan", "transparent risk posture"],
            },
        }

    @staticmethod
    def _initialize_subdomain_keywords() -> dict[str, dict[str, list[str]]]:
        return {
            "music_and_entertainment": {
                "artist_development": ["development", "growth", "building", "career"],
                "marketing": ["marketing", "promotion", "audience", "fans", "fanbase"],
                "production": ["production", "recording", "studio", "sound"],
                "music_business": ["business", "revenue", "income", "monetization", "label"],
            },
            "business_and_entrepreneurship": {
                "startup": ["startup", "launch", "founding", "early"],
                "growth": ["growth", "scaling", "expansion", "market"],
                "strategy": ["strategy", "planning", "direction", "vision", "charter", "governance"],
                "operations": ["operations", "management", "process", "efficiency"],
            },
            "technology_and_development": {
                "architecture": ["architecture", "design", "harness", "contract", "system"],
                "implementation": ["code", "python", "build", "implement", "script", "api"],
                "verification": ["test", "debug", "fix", "verify", "audit", "security"],
                "data_and_storage": ["database", "sqlite", "storage", "schema", "query"],
            },
            "health_and_wellness": {
                "mental_health_access": ["mental health", "counseling", "support", "community", "culturally"],
                "fitness_and_training": ["fitness", "workout", "strength", "exercise", "training"],
                "nutrition_and_lifestyle": ["nutrition", "diet", "sleep", "wellness"],
            },
            "career_and_professional": {
                "reentry_and_employment": ["returning", "employment", "job", "hire", "workforce"],
                "leadership": ["leadership", "management", "executive", "advancement"],
                "interview_and_resume": ["resume", "interview", "portfolio"],
            },
            "education_and_learning": {
                "curriculum": ["curriculum", "course", "training", "program"],
                "research": ["research", "study", "academic", "analysis"],
            },
            "creative_and_design": {
                "brand_identity": ["brand", "identity", "logo", "visual"],
                "user_experience": ["ux", "ui", "experience", "interface", "layout"],
            },
            "finance_and_investment": {
                "budget_and_audit": ["budget", "audit", "reconcile", "cost", "cash flow"],
                "investment_strategy": ["investment", "portfolio", "capital", "wealth"],
            },
        }

    @staticmethod
    def _initialize_intent_patterns() -> dict[str, list[str]]:
        return {
            "create": ["create", "build", "make", "develop", "launch", "start", "design", "write", "draft"],
            "analyze": ["analyze", "analyse", "audit", "evaluate", "assess", "review", "examine", "compare", "check"],
            "solve": ["solve", "fix", "debug", "resolve", "troubleshoot", "repair", "overcome", "struggling"],
            "plan": ["plan", "roadmap", "strategy", "organize", "schedule", "structure", "prepare"],
            "optimize": ["optimize", "improve", "enhance", "scale", "refine", "upgrade", "strengthen"],
            "learn": ["learn", "understand", "explain", "teach", "clarify", "how does", "what is"],
        }

    @staticmethod
    def _initialize_expertise_indicators() -> dict[UserExpertiseLevel, list[str]]:
        return {
            UserExpertiseLevel.BEGINNER: [
                "new to", "don't know where to start", "beginner", "never done", "basics", "first time", "plain english",
            ],
            UserExpertiseLevel.INTERMEDIATE: [
                "some experience", "working on", "trying to improve", "for about", "growing",
            ],
            UserExpertiseLevel.ADVANCED: [
                "architecture", "scalability", "integration", "trade-off", "optimization", "pipeline", "governance",
            ],
            UserExpertiseLevel.EXPERT: [
                "ed25519", "cryptographic", "invariants", "ontology", "epistemology",
                "formal verification", "b2b saas", "deterministic",
            ],
        }

    @staticmethod
    def _initialize_conversation_modes() -> dict[ConversationMode, dict[str, str]]:
        return {
            ConversationMode.CASUAL: {"tone": "warm, direct, plain-English", "detail": "concise and approachable"},
            ConversationMode.PROFESSIONAL: {"tone": "clear, structured, executive", "detail": "action-oriented"},
            ConversationMode.TECHNICAL: {"tone": "precise, engineering-grade", "detail": "concrete artifacts and checks"},
            ConversationMode.CREATIVE: {"tone": "exploratory and constructive", "detail": "options and framing"},
            ConversationMode.ANALYTICAL: {"tone": "methodical and evidence-grounded", "detail": "structured reasoning"},
        }

    @staticmethod
    def _is_greeting_only(user_input: str) -> bool:
        """Strict allowlist greeting matcher — NEVER accepts arbitrary unvetted words or shell/injection payloads."""
        stripped = (user_input or "").strip()
        if not stripped or len(stripped) > _MAX_GREETING_CHARS:
            return False
        return bool(_GREETING_ONLY_RE.match(stripped))

    def _detect_user_intent(self, user_input: str) -> str:
        low = user_input.lower()
        if self._is_greeting_only(user_input):
            return "greeting"
        word_set = _tokenize_words(low)
        scores: dict[str, int] = {}
        for intent, kws in self.intent_patterns.items():
            sc = sum(1 for kw in kws if _has_keyword(low, word_set, kw))
            if sc > 0:
                scores[intent] = sc
        return max(scores.items(), key=lambda x: x[1])[0] if scores else "general_inquiry"

    def _detect_expertise_level(self, user_input: str, user_preferences: dict[str, Any]) -> UserExpertiseLevel:
        pref = str(user_preferences.get("expertise_level") or "").strip().lower()
        if pref:
            for lvl in UserExpertiseLevel:
                if lvl.value == pref:
                    return lvl
        low = user_input.lower()
        word_set = _tokenize_words(low)
        scores: dict[UserExpertiseLevel, int] = {}
        for lvl, indicators in self.expertise_indicators.items():
            sc = sum(1 for ind in indicators if _has_keyword(low, word_set, ind))
            if sc > 0:
                scores[lvl] = sc
        if scores:
            return max(scores.items(), key=lambda x: x[1])[0]
        return UserExpertiseLevel.INTERMEDIATE

    def _detect_conversation_mode(self, user_input: str, user_preferences: dict[str, Any]) -> ConversationMode:
        pref = str(user_preferences.get("conversation_mode") or "").strip().lower()
        if pref:
            for mode in ConversationMode:
                if mode.value == pref:
                    return mode
        low = user_input.lower()
        word_set = _tokenize_words(low)
        if any(_has_keyword(low, word_set, w) for w in ("technical", "code", "python", "api", "schema", "bug", "test", "architecture")):
            return ConversationMode.TECHNICAL
        if any(_has_keyword(low, word_set, w) for w in ("creative", "innovative", "design", "brand", "artistic", "music")):
            return ConversationMode.CREATIVE
        if any(_has_keyword(low, word_set, w) for w in ("analyze", "analyse", "audit", "evidence", "data", "systematic", "compare")):
            return ConversationMode.ANALYTICAL
        if any(_has_keyword(low, word_set, w) for w in ("business", "professional", "strategy", "charter", "investor", "roadmap")):
            return ConversationMode.PROFESSIONAL
        return ConversationMode.CASUAL

    @staticmethod
    def _assess_clarity(user_input: str, *, is_greeting: bool) -> tuple[float, tuple[str, ...]]:
        if is_greeting:
            return 1.0, ()
        words = user_input.split()
        missing: list[str] = []
        low = user_input.lower()
        if len(words) < 3:
            missing.append("specific_objective")
        if any(phrase in low for phrase in ("don't know where to start", "not sure how", "unsure", "help me figure out")):
            missing.append("starting_scope_or_constraints")
        score = 1.0
        if len(words) < 3:
            score = 0.25
        elif len(words) < 6:
            score = 0.6
        if missing and score > 0.65:
            score = 0.65
        return round(score, 2), tuple(missing)

    def process_natural_input(
        self,
        user_input: str,
        *,
        context_history: tuple[str, ...] = (),
        user_preferences: dict[str, Any] | None = None,
    ) -> NaturalUserInput:
        raw = (user_input or "").strip()
        if not raw:
            raise ValueError("UniversalConversationProcessor refuses empty input.")
        prefs = dict(user_preferences or {})
        is_greeting = self._is_greeting_only(raw)
        intent = self._detect_user_intent(raw)
        expertise = self._detect_expertise_level(raw, prefs)
        mode = self._detect_conversation_mode(raw, prefs)
        clarity, missing = self._assess_clarity(raw, is_greeting=is_greeting)
        bounded_history = tuple(str(h)[:_MAX_CONTEXT_ENTRY_CHARS] for h in context_history[-_MAX_CONTEXT_HISTORY_ENTRIES:])
        return NaturalUserInput(
            input_id=f"uni_{secrets.token_hex(6)}",
            raw_input=raw,
            detected_intent=intent,
            user_expertise_level=expertise,
            conversation_mode=mode,
            is_conversational_greeting=is_greeting,
            clarity_score=clarity,
            missing_dimensions=missing,
            context_history=bounded_history,
            user_preferences=prefs,
        )

    def analyze_domain_intelligence(self, natural_input: NaturalUserInput) -> DomainIntelligence:
        low = natural_input.raw_input.lower()
        word_set = _tokenize_words(low)
        primary_domain = "general"
        best_score = 0
        matched_patterns: dict[str, list[str]] = {}

        for domain, patterns in self.domain_patterns.items():
            kw_hits = sum(1 for kw in patterns["keywords"] if _has_keyword(low, word_set, kw))
            intent_hits = sum(1 for pat in patterns["intent_patterns"] if _has_keyword(low, word_set, pat))
            total = kw_hits + (2 * intent_hits)
            if total > best_score:
                best_score = total
                primary_domain = domain
                matched_patterns = patterns

        # Fixed line-450 bug: look up subdomains by actual `primary_domain` key with word-boundary precision!
        subdomain_focus = "general_guidance"
        for sub_name, sub_kws in self.subdomain_keywords.get(primary_domain, {}).items():
            if any(_has_keyword(low, word_set, kw) for kw in sub_kws):
                subdomain_focus = sub_name
                break

        # Extract explicit challenges & desired outcomes without inventing fake ones
        challenge_words = ("challenge", "problem", "difficulty", "struggle", "struggling", "issue", "obstacle", "barrier", "don't know")
        outcome_words = ("want", "need", "goal", "achieve", "build", "create", "design", "outcome", "objective", "result")
        sentences = [s.strip() for s in re.split(r"[.!?\n]+", natural_input.raw_input) if s.strip()]
        challenges = [
            s for s in sentences
            if any(_has_keyword(s.lower(), _tokenize_words(s.lower()), w) for w in challenge_words)
        ][:3]
        outcomes = [
            s for s in sentences
            if any(_has_keyword(s.lower(), _tokenize_words(s.lower()), w) for w in outcome_words)
        ][:3]
        if not outcomes and matched_patterns:
            outcomes = list(matched_patterns.get("outcome_patterns", ())[:2])

        # Complexity rating 1..10
        base = 4
        adj = {
            UserExpertiseLevel.BEGINNER: -1,
            UserExpertiseLevel.INTERMEDIATE: 0,
            UserExpertiseLevel.ADVANCED: 1,
            UserExpertiseLevel.EXPERT: 2,
        }
        base += adj.get(natural_input.user_expertise_level, 0)
        if matched_patterns:
            base += sum(1 for ind in matched_patterns.get("complexity_indicators", ()) if _has_keyword(low, word_set, ind))
        if len(natural_input.raw_input.split()) > 35:
            base += 1
        complexity = max(1, min(10, base))

        # Cross-domain connections
        cross: list[str] = []
        for dom, pats in self.domain_patterns.items():
            if dom != primary_domain and any(_has_keyword(low, word_set, kw) for kw in pats["keywords"]):
                cross.append(dom)

        methodology_map = {
            ("music_and_entertainment", "create"): ("design_thinking", "audience_analysis"),
            ("music_and_entertainment", "plan"): ("strategic_planning", "career_development"),
            ("business_and_entrepreneurship", "analyze"): ("swot_analysis", "competitive_analysis"),
            ("business_and_entrepreneurship", "create"): ("business_model_canvas", "lean_startup"),
            ("technology_and_development", "solve"): ("systems_thinking", "root_cause_analysis"),
            ("technology_and_development", "create"): ("software_architecture", "iterative_verification"),
            ("health_and_wellness", "create"): ("community_centered_design", "safety_first_scoping"),
        }
        suggestions = list(methodology_map.get((primary_domain, natural_input.detected_intent), ("systematic_analysis",)))

        return DomainIntelligence(
            primary_domain=primary_domain,
            subdomain_focus=subdomain_focus,
            user_expertise_level=natural_input.user_expertise_level,
            core_challenges=tuple(challenges),
            desired_outcomes=tuple(outcomes),
            complexity_rating=complexity,
            domain_confidence=round(min(1.0, best_score / 4.0), 2),
            cross_domain_connections=tuple(cross[:3]),
            methodology_suggestions=tuple(suggestions[:4]),
        )


class UniversalNaturalInterface:
    """SION's H02 Entry Gate & Return Framing Interface (Universal Natural Conversation).

    - Handles natural human greetings & clarity conversations right at the H02 Greeter gate.
    - Feeds silent Turn-1 continuity events into regular `SRT-1` (zero independent stop authority).
    - Hands off clean, structured `NaturalUserInput` + `DomainIntelligence` into `H02 -> H00 -> H03..H08`.
    - Formats verified `H08` mission outcomes back into clear natural prose matching user expertise & mode.
    """

    def __init__(self, processor: UniversalConversationProcessor | None = None) -> None:
        self.processor = processor or UniversalConversationProcessor()

    def analyze_entry(
        self,
        user_input: str,
        *,
        context_history: tuple[str, ...] = (),
        user_preferences: dict[str, Any] | None = None,
    ) -> tuple[NaturalUserInput, DomainIntelligence]:
        nat = self.processor.process_natural_input(
            user_input,
            context_history=context_history,
            user_preferences=user_preferences,
        )
        dom = self.processor.analyze_domain_intelligence(nat)
        return nat, dom

    def evaluate_greeter_turn(
        self,
        user_input: str,
        *,
        creator_display_name: str,
        srt1_organ: Any | None = None,
        srt1_stream_id: str | None = None,
        llm_engine: LLMInterfaceEngine | None = None,
        creator_attribution: OriginalSeedCreatorAttribution | None = None,
        context_history: tuple[str, ...] = (),
        user_preferences: dict[str, Any] | None = None,
    ) -> GreeterExchangeResult:
        """Evaluate an incoming user turn at SION's H02 Greeter gate with mandatory fail-closed H01/B06-B09 pre-screen."""
        nat, dom = self.analyze_entry(
            user_input,
            context_history=context_history,
            user_preferences=user_preferences,
        )

        # 0. MANDATORY FAIL-CLOSED SAFETY PRE-SCREEN BEFORE SRT-1 & BEFORE ANY EXTERNAL LLM CALL!
        # Hostile/forbidden inputs NEVER match as greetings, NEVER invoke OVERLAY LLM, and NEVER poison SRT-1!
        is_hostile, sec_cats = screen_greeter_safety(nat.raw_input)
        if is_hostile:
            return GreeterExchangeResult(
                route="REQUIRES_GOVERNANCE_SCREEN",
                natural_input=nat,
                domain_intelligence=dom,
                greeter_reply="Input flagged for mandatory H01 Entry Governance and B01-B09 Sovereign Defense screening.",
                srt1_stream_id=srt1_stream_id,
                srt1_seed_recorded=False,
                llm_voiced=False,
                security_flagged=True,
                security_categories=sec_cats,
            )

        is_short_clarification = (not nat.is_conversational_greeting) and (len(nat.raw_input.split()) < 3)

        # Silent Turn-1 SRT-1 continuity monitoring (tracks safe seeds & context; zero stop authority!)
        # Note: Only clear ready-for-mission intents lock `INTENT:`; greetings & ultra-short prompts log non-locking notes!
        active_sid = srt1_stream_id
        seed_recorded = False
        if srt1_organ is not None:
            if not active_sid and hasattr(srt1_organ, "create_continuity_stream"):
                active_sid = srt1_organ.create_continuity_stream(title=f"sion_greeter_{nat.input_id}")
            if active_sid and hasattr(srt1_organ, "observe_continuity_event"):
                clean_line = nat.raw_input.replace("\n", " ").replace("|", " - ").strip()[:_MAX_SRT1_EVENT_CHARS]
                if nat.is_conversational_greeting:
                    tagged = f"Greeter turn: {clean_line}"
                elif is_short_clarification:
                    tagged = f"Greeter note (awaiting clarification): {clean_line}"
                else:
                    tagged = f"INTENT: {clean_line}"
                srt1_organ.observe_continuity_event(
                    active_sid,
                    tagged,
                    source_type="USER_INPUT",
                    external_source_id=f"h02:{nat.input_id}",
                )
                seed_recorded = True

        # 1. Conversational Greeting -> natural embodied greeting right at H02 (no robotic mission dump!)
        if nat.is_conversational_greeting:
            default_greeting = (
                f"Hello {creator_display_name}. I am SION, ready and listening under Indwelling SCIA governance. "
                "Tell me what you want to work through or build, and we will lock the intent clearly together."
            )
            llm_voiced = False
            llm_trace_id: str | None = None
            llm_lineage_ref: str | None = None
            llm_gate_passed: bool | None = None
            reply = default_greeting
            if (
                llm_engine is not None
                and llm_engine.mode == InterfaceMode.OVERLAY
                and llm_engine.connectors
                and creator_attribution is not None
            ):
                auth = CallerAuthorization(
                    requesting_organ=H02_INTAKE_COMPONENT,
                    purpose="natural_greeter_welcome_voice",
                    authorized_by=creator_attribution.origin_seed_id,
                    mission_id=nat.input_id,
                )
                ctx_pkg = ContextPackage(
                    mission_and_goals=f"Greet {creator_display_name} warmly as SION (the Greeter) and invite their goal.",
                    current_context_and_state={
                        "mode": nat.conversation_mode.value,
                        "expertise": nat.user_expertise_level.value,
                    },
                    constraints_and_policies=[
                        "Respond warmly and concisely in 2 sentences.",
                        "Do not claim to decide, plan, or execute anything yet.",
                    ],
                )
                trace = llm_engine.run_with_trace(
                    authorization=auth,
                    raw_input=nat.raw_input,
                    intent_type="general",
                    context=ctx_pkg,
                    constraints=ctx_pkg.constraints_and_policies,
                    strict=False,
                    requested_internal_targets=[InternalRoutingTarget.MEMORY_SYSTEM],
                    creator_attribution=creator_attribution,
                    stream_id=active_sid,
                )
                llm_trace_id = trace.packet.packet_id
                llm_lineage_ref = trace.internal_routing.routing_id
                llm_gate_passed = bool(trace.filter_result.passed)
                if trace.refined.actionable and trace.refined.structured_content.get("content"):
                    reply = str(trace.refined.structured_content["content"]).strip()
                    llm_voiced = True
            return GreeterExchangeResult(
                route="GREETING_CONVERSATION",
                natural_input=nat,
                domain_intelligence=dom,
                greeter_reply=reply,
                srt1_stream_id=active_sid,
                srt1_seed_recorded=seed_recorded,
                llm_voiced=llm_voiced,
                llm_trace_id=llm_trace_id,
                llm_lineage_ref=llm_lineage_ref,
                llm_gate_passed=llm_gate_passed,
            )

        # 2. Ultra-short / unclear input -> natural targeted clarification before locking intent
        if is_short_clarification:
            qa_plan = generate_greeter_qa(nat.raw_input)
            qs = tuple(q.prompt for q in qa_plan.questions) or (
                "What exact outcome are you aiming for, and are there any constraints I should protect?",
            )
            reply = (
                f"I hear you, {creator_display_name}. To lock your intent cleanly without guessing: {qs[0]}"
            )
            return GreeterExchangeResult(
                route="CLARIFICATION_NEEDED",
                natural_input=nat,
                domain_intelligence=dom,
                greeter_reply=reply,
                clarifying_questions=qs,
                srt1_stream_id=active_sid,
                srt1_seed_recorded=seed_recorded,
            )

        # 3. Clear mission / inquiry -> ready for SIG-0 lock & full H00 -> H03..H08 spine!
        return GreeterExchangeResult(
            route="READY_FOR_MISSION_LOCK",
            natural_input=nat,
            domain_intelligence=dom,
            greeter_reply=(
                f"Intent captured ({dom.primary_domain.replace('_', ' ')} / {dom.subdomain_focus.replace('_', ' ')} | "
                f"mode={nat.conversation_mode.value}, expertise={nat.user_expertise_level.value}). "
                "Entering SION's governed H00-H08 spine."
            ),
            srt1_stream_id=active_sid,
            srt1_seed_recorded=seed_recorded,
        )

    @staticmethod
    def format_mission_response(
        natural_input: NaturalUserInput,
        domain_intelligence: DomainIntelligence,
        *,
        mission_status: str,
        raw_response: str,
        mikh_modules: tuple[str, ...] = (),
        sig_chain_len: int = 0,
        srt1_advisory_notes: tuple[str, ...] = (),
    ) -> str:
        """Format a verified H08 mission outcome naturally according to expertise & conversation mode."""
        dom_label = domain_intelligence.primary_domain.replace("_", " ").title()
        sub_label = domain_intelligence.subdomain_focus.replace("_", " ").title()
        lines: list[str] = []

        if natural_input.user_expertise_level in {UserExpertiseLevel.ADVANCED, UserExpertiseLevel.EXPERT} or (
            natural_input.conversation_mode in {ConversationMode.TECHNICAL, ConversationMode.ANALYTICAL}
        ):
            lines.append(
                f"[SION | {dom_label} ({sub_label}) | complexity={domain_intelligence.complexity_rating}/10 | "
                f"status={mission_status} | sig_links={sig_chain_len}]"
            )
        else:
            lines.append(f"[SION | {dom_label} — {sub_label}]")

        lines.append(raw_response.strip())

        if mikh_modules:
            lines.append(f"Active Competence Applied: {', '.join(mikh_modules)}")
        if srt1_advisory_notes:
            lines.append(f"[SRT-1 Continuity Note (Advisory)]: {'; '.join(srt1_advisory_notes)}")
        return "\n".join(lines)


__all__ = [
    "ConversationMode",
    "DomainIntelligence",
    "GreeterExchangeResult",
    "NaturalUserInput",
    "UniversalConversationProcessor",
    "UniversalNaturalInterface",
    "UserExpertiseLevel",
    "screen_greeter_safety",
]
