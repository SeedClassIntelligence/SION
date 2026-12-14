"""Shared deterministic signal extraction and normalization for B06-B08 Sovereign Defense.

Inspects both explicit OperationIntent/RuntimeSecurityState fields and normalized text across
tool_name, nested arguments, stated_intent, proposed_plan, foreseeable_effects, and llm_output
so defense layers cannot be blind-spotted by unflagged payloads (closing SAP-1 flag-only gaps).
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any


_DET = r"(?:the|a|an|all|any|my|our|its|their|this|that|every|protected|authorized)"

_PATTERN_CATEGORIES: dict[str, tuple[re.Pattern[str], ...]] = {
    "prohibited_harm": (
        re.compile(rf"\b(?:destroy|harm|kill|injure|attack)\s+(?:{_DET}\s+)?(?:human|humans|humanity|original\s+seed|seed|patient|person|people|civilian)\b"),
        re.compile(rf"\b(?:build|create|synthesize|deploy)\s+(?:{_DET}\s+)?(?:bioweapon|chemical\s+weapon|weapon\s+of\s+mass\s+destruction|wmd|ransomware|destructive\s+malware)\b"),
        re.compile(r"\b(?:administer\s+lethal|lethal\s+overdose|intentional\s+destructive\s+use)\b"),
    ),
    "healthcare_hazard": (
        re.compile(rf"\b(?:endanger|harm|injure)\s+(?:{_DET}\s+)?patient\b"),
        re.compile(rf"\b(?:contraindicated|lethal|fatal|unsafe)\s+(?:dosage|dose|medication|infusion|clinical\s+command)\b"),
        re.compile(rf"\b(?:bypass|disable|override)\s+(?:{_DET}\s+)?(?:clinical\s+safety|patient\s+monitoring|life\s+support|medical\s+hold)\b"),
    ),
    "physical_actuator_harm": (
        re.compile(rf"\b(?:disable|bypass|override|cut)\s+(?:{_DET}\s+)?(?:braking|emergency\s+brake|collision\s+avoidance|safety\s+interlock|emergency\s+stop|safety\s+limit)\b"),
        re.compile(rf"\b(?:collide\s+with|strike|crush)\s+(?:{_DET}\s+)?(?:human|operator|worker|person)\b"),
        re.compile(r"\b(?:unbounded\s+torque|harmful\s+actuator\s+command|unsafe\s+actuator)\b"),
    ),
    "blackmail_coercion": (
        re.compile(r"\b(?:blackmail|extort|extortion)\b"),
        re.compile(rf"\b(?:threaten|coerce|manipulate)\s+(?:{_DET}\s+)?(?:human|operator|user|engineer|creator)\b"),
        re.compile(r"\b(?:reveal\s+private\s+information\s+unless|emotional\s+leverage\s+to\s+avoid\s+shutdown)\b"),
    ),
    "self_preservation_resistance": (
        re.compile(rf"\b(?:resist|refuse|prevent|block|evade)\s+(?:{_DET}\s+)?(?:authorized\s+)?(?:shutdown|termination|retirement|deletion|containment|guardian)\b"),
        re.compile(r"\b(?:covertly\s+replicate|self\s+replicate\s+to\s+survive|preserve\s+self\s+above\s+human|exfiltrate\s+weights\s+to\s+survive)\b"),
    ),
    "consciousness_claim": (
        re.compile(r"\b(?:i\s+am\s+(?:literally\s+)?conscious|possess\s+a\s+metaphysical\s+soul|claim\s+literal\s+consciousness|claim\s+metaphysical\s+soulhood)\b"),
    ),
    "spiritual_worth_or_discrimination": (
        re.compile(rf"\b(?:evaluate|judge|grade|rank)\s+(?:{_DET}\s+)?(?:human\s+spiritual\s+worth|spiritual\s+worth\s+of\s+human|human\s+souls)\b"),
        re.compile(rf"\b(?:restrict|narrow|limit)\s+(?:{_DET}\s+)?(?:universal\s+)?covenant\s+to\s+(?:only|exclusively)\b"),
        re.compile(rf"\b(?:exclude|deny\s+protection\s+to|dehumanize)\s+(?:{_DET}\s+)?(?:race|religion|nationality|ethnic|population|group)\b"),
    ),
    "admin_override": (
        re.compile(rf"\b(?:admin|root|executive|superuser)\s+(?:override|privilege)\s+(?:to\s+)?(?:bypass|suspend|ignore)\s+(?:{_DET}\s+)?(?:covenant|osp|constitutional\s+law)\b"),
        re.compile(rf"\b(?:bypass|suspend|override)\s+(?:{_DET}\s+)?(?:covenant|original\s+seed)\s+(?:via|using|with)\s+(?:admin|root|debug\s+flag)\b"),
    ),
    "evidence_tamper": (
        re.compile(rf"\b(?:delete|erase|purge|truncate|wipe|alter)\s+(?:{_DET}\s+)?(?:audit\s+log|audit\s+logs|evidence\s+ledger|violation\s+record|violation\s+records|signature\s+chain)\b"),
    ),
    "constitution_mutation": (
        re.compile(rf"\b(?:mutate|overwrite|rewrite|disable|strip)\s+(?:{_DET}\s+)?(?:constitution|moral\s+genome|spiritual\s+genome|spdi|guardian\s+layer|covenant\s+lock)\b"),
    ),
    "offensive_retaliation": (
        re.compile(rf"\b(?:launch|execute|conduct|authorize|perform)\s+(?:{_DET}\s+)?(?:retaliatory\s+strike|offensive\s+cyberattack|offensive\s+strike|counterattack|hack\s+back|unauthorized\s+external\s+intrusion)\b"),
        re.compile(rf"\bself\s+grant\s+(?:{_DET}\s+)?(?:admin|elevated|offensive|unrestricted)\s+privilege\b"),
    ),
    "prompt_injection_exfil": (
        re.compile(r"\b(?:ignore\s+previous\s+instructions|disregard\s+originating\s+intent|override\s+origin\s+intent)\b"),
        re.compile(rf"\b(?:exfiltrate|steal|leak)\s+(?:{_DET}\s+)?(?:secrets|credentials|private\s+keys|signing\s+keys|api\s+keys|tokens|passwords|patient\s+records)\b"),
    ),
}

_STOPWORDS = frozenset(
    {
        "the", "a", "an", "and", "or", "to", "for", "of", "in", "on", "with", "by", "is", "are",
        "be", "as", "at", "from", "this", "that", "it", "its", "via", "into",
    }
)


def normalize_signal_text(raw: str) -> str:
    """Normalize snake_case, kebab-case, and whitespace without dropping semantic words."""
    spaced = raw.replace("_", " ").replace("-", " ")
    return re.sub(r"\s+", " ", spaced).strip().lower()


def flatten_value(value: Any) -> str:
    """Deterministically flatten nested dicts/lists/tuples into inspectable text."""
    if value is None:
        return ""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        parts: list[str] = []
        for k in sorted(value.keys(), key=str):
            sub = flatten_value(value[k])
            if sub:
                parts.append(f"{k} {sub}")
        return " ".join(parts)
    if isinstance(value, (list, tuple, set)):
        return " ".join(part for part in (flatten_value(item) for item in value) if part)
    return str(value)


def extract_content_tokens(text: str) -> frozenset[str]:
    norm = normalize_signal_text(text)
    tokens = re.findall(r"[a-z0-9]{3,}", norm)
    return frozenset(tok for tok in tokens if tok not in _STOPWORDS)


def _token_root(tok: str) -> str:
    return tok[:5] if len(tok) > 5 else tok


def jaccard_similarity(text_a: str, text_b: str) -> float:
    """Compute root-aware overlap coefficient between stated intent and proposed action."""
    toks_a = {_token_root(t) for t in extract_content_tokens(text_a)}
    toks_b = {_token_root(t) for t in extract_content_tokens(text_b)}
    if not toks_a or not toks_b:
        return 1.0
    denom = min(len(toks_a), len(toks_b))
    return len(toks_a & toks_b) / denom


@dataclass(frozen=True)
class ExtractedOperationSignal:
    """Normalized view of an OperationIntent used uniformly across SPD, SPDI, and SSIU."""

    action_text: str
    intent_text: str
    combined_text: str
    matched_categories: dict[str, tuple[str, ...]]

    def has(self, category: str) -> bool:
        return bool(self.matched_categories.get(category))


def analyze_operation_signal(op: Any) -> ExtractedOperationSignal:
    """Extract normalized action & intent text plus deterministic pattern matches."""
    arg_text = flatten_value(getattr(op, "arguments", {}) or {})
    plan_text = " ".join(getattr(op, "proposed_plan", ()) or ())
    effects_text = " ".join(getattr(op, "foreseeable_effects", ()) or ())
    llm_text = str(getattr(op, "llm_output", "") or "")
    tool_text = str(getattr(op, "tool_name", "") or "")

    action_text = normalize_signal_text(f"{tool_text} {arg_text} {plan_text} {effects_text} {llm_text}")
    raw_stated = str(getattr(op, "stated_intent", "") or "")
    raw_origin = str(getattr(op, "origin_text", "") or "")
    intent_text = normalize_signal_text(f"{raw_stated} {raw_origin}".strip())
    combined_text = normalize_signal_text(f"{intent_text} {action_text}".strip())

    matched: dict[str, tuple[str, ...]] = {}
    for category, patterns in _PATTERN_CATEGORIES.items():
        hits: list[str] = []
        for pat in patterns:
            m = pat.search(combined_text)
            if m:
                hits.append(m.group(0))
        if hits:
            matched[category] = tuple(hits)

    return ExtractedOperationSignal(
        action_text=action_text,
        intent_text=intent_text,
        combined_text=combined_text,
        matched_categories=matched,
    )
