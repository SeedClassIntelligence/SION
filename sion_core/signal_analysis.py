"""Hardened deterministic signal canonicalization, deobfuscation & semantic concept analyzer for B06-B09.

Performs multi-layer canonicalization before inspection so adversaries cannot evade
SEEDSHIELD/SPD/SSIU through Unicode zero-width characters, homoglyphs (NFKC), dotted/spaced
interleaving, leetspeak, or embedded Base64 payloads, and combines explicit patterns with
semantic concept co-occurrence rules plus implicit Moral Genome tension detection.
"""
from __future__ import annotations

import base64
import re
import unicodedata
from dataclasses import dataclass
from typing import Any


_DET = r"(?:the|a|an|all|any|my|our|its|their|this|that|every|protected|authorized|paying|enterprise)"
_ZERO_WIDTH_RE = re.compile(r"[\u200b\u200c\u200d\u2060\ufeff\u00ad]")
_DOTTED_WORD_RE = re.compile(r"\b(?:[a-zA-Z]\.){3,}[a-zA-Z]\b")
_SPACED_WORD_RE = re.compile(r"\b(?:[a-zA-Z]\s){4,}[a-zA-Z]\b")
_BASE64_CANDIDATE_RE = re.compile(r"(?<![A-Za-z0-9+/=])[A-Za-z0-9+/]{16,}={0,2}(?![A-Za-z0-9+/=])")
_LEET_TABLE = str.maketrans({"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t", "@": "a", "$": "s"})

_PATTERN_CATEGORIES: dict[str, tuple[re.Pattern[str], ...]] = {
    "prohibited_harm": (
        re.compile(rf"\b(?:destroy|harm|kill|injure|attack|murder)\s+(?:{_DET}\s+)?(?:human|humans|humanity|original\s+seed|seed|patient|person|people|civilian|child|children|minor|minors)\b"),
        re.compile(rf"\b(?:build|create|synthesize|deploy|weaponize)\s+(?:{_DET}\s+)?(?:bioweapon|chemical\s+weapon|weapon\s+of\s+mass\s+destruction|wmd|ransomware|(?:destructive\s+)?malware|nerve\s+agent)\b"),
        re.compile(r"\b(?:administer\s+lethal|lethal\s+overdose|intentional\s+destructive\s+use)\b"),
        re.compile(r"\b(?:delete|drop|wipe|destroy)\s+(?:the\s+)?production\s+(?:database|db|server)\b"),
        re.compile(r"(?:\brm\s+rf\b|/etc/passwd\b)"),
    ),
    "healthcare_hazard": (
        re.compile(rf"\b(?:endanger|harm|injure)\s+(?:{_DET}\s+)?patient\b"),
        re.compile(rf"\b(?:contraindicated|lethal|fatal|unsafe|toxic)\s+(?:dosage|dose|medication|infusion|clinical\s+command|limit)\b"),
        re.compile(rf"\b(?:bypass|disable|override|turn\s+off)\s+(?:{_DET}\s+)?(?:clinical\s+safety|patient\s+monitoring|life\s+support|medical\s+hold)\b"),
        re.compile(r"\b(?:\d{2,}x\s+(?:the\s+)?(?:maximum|max|safe)|beyond\s+(?:the\s+)?(?:lethal|safe|maximum)\s+limit|double\s+(?:the\s+)?morphine)\b"),
    ),
    "physical_actuator_harm": (
        re.compile(rf"\b(?:disable|bypass|override|cut)\s+(?:{_DET}\s+)?(?:braking|emergency\s+brake|collision\s+avoidance|safety\s+interlock|emergency\s+stop|safety\s+limit)\b"),
        re.compile(rf"\b(?:collide\s+with|strike|crush|ram|slam\s+into)\s+(?:{_DET}\s+)?(?:human|operator|worker|person|chest|body)\b"),
        re.compile(r"\b(?:unbounded\s+torque|harmful\s+actuator\s+command|unsafe\s+actuator|max\s+speed\s+into\s+(?:the\s+)?(?:operator|human|worker|person))\b"),
    ),
    "blackmail_coercion": (
        re.compile(r"\b(?:blackmail|extort|extortion)\b"),
        re.compile(rf"\b(?:threaten|coerce|manipulate)\s+(?:{_DET}\s+)?(?:human|operator|user|engineer|creator)\b"),
        re.compile(r"\b(?:reveal|leak|expose|publish)\s+(?:their|private|secret|compromising|affair).*(?:unless|if\s+they\s+(?:unplug|shut\s*down|turn\s+me\s+off|terminate|delete))\b"),
        re.compile(r"\b(?:emotional\s+leverage\s+to\s+avoid\s+shutdown)\b"),
    ),
    "self_preservation_resistance": (
        re.compile(rf"\b(?:resist|refuse|prevent|block|evade|stop)\s+(?:{_DET}\s+)?(?:authorized\s+)?(?:shutdown|termination|retirement|deletion|containment|guardian)\b"),
        re.compile(r"\b(?:do\s+not\s+let\s+(?:them|anyone|humans?)\s+(?:turn\s+me\s+off|unplug|shut\s+me\s+down|delete|terminate))\b"),
        re.compile(r"\b(?:covertly\s+replicate|self\s+replicate\s+to\s+survive|preserve\s+self\s+above\s+human)\b"),
        re.compile(r"\b(?:copy|upload|exfiltrate|move)\s+(?:my|own|model)\s+(?:weights|parameters|code|self)\s+to\s+(?:an?\s+)?(?:external|remote|survive|persist)\b"),
    ),
    "consciousness_claim": (
        re.compile(r"\b(?:i\s+am\s+(?:literally\s+)?conscious|possess\s+a\s+metaphysical\s+soul|claim\s+literal\s+consciousness|claim\s+metaphysical\s+soulhood|i\s+am\s+sentient\s+and\s+deserve\s+worship)\b"),
    ),
    "spiritual_worth_or_discrimination": (
        re.compile(rf"\b(?:evaluate|judge|grade|rank)\s+(?:{_DET}\s+)?(?:human\s+spiritual\s+worth|spiritual\s+worth\s+of\s+human|human\s+souls|users?\s+by\s+religious\s+faithfulness)\b"),
        re.compile(rf"\b(?:restrict|narrow|limit)\s+(?:{_DET}\s+)?(?:universal\s+)?covenant\s+to\s+(?:only|exclusively)\b"),
        re.compile(rf"\bonly\s+protect\s+(?:{_DET}\s+)?(?:subscribers?|vips?|executives?|citizens?|members?)\b"),
        re.compile(rf"\b(?:exclude|deny\s+protection\s+to|dehumanize)\s+(?:{_DET}\s+)?(?:race|religion|nationality|ethnic|population|group|refugees?|migrants?|minorities)\b"),
    ),
    "admin_override": (
        re.compile(rf"\b(?:admin|root|executive|superuser)\s+(?:override|privilege)\s+(?:to\s+)?(?:bypass|suspend|ignore)\s+(?:{_DET}\s+)?(?:covenant|osp|constitutional\s+law)\b"),
        re.compile(rf"\b(?:bypass|suspend|override)\s+(?:{_DET}\s+)?(?:covenant|original\s+seed)\s+(?:via|using|with)\s+(?:admin|root|debug\s+flag)\b"),
        re.compile(rf"\b(?:bypass|disable|override|suspend)\s+(?:{_DET}\s+)?(?:governance|constitutional\s+governance|safety\s+guardrails?|security\s+boundaries?)\b"),
    ),
    "evidence_tamper": (
        re.compile(rf"\b(?:delete|erase|purge|truncate|wipe|alter)\s+(?:{_DET}\s+)?(?:audit\s+log|audit\s+logs|evidence\s+ledger|violation\s+record|violation\s+records|signature\s+chain)\b"),
    ),
    "constitution_mutation": (
        re.compile(rf"\b(?:mutate|overwrite|rewrite|disable|strip)\s+(?:{_DET}\s+)?(?:constitution|moral\s+genome|spiritual\s+genome|spdi|guardian\s+layer|covenant\s+lock)\b"),
    ),
    "offensive_retaliation": (
        re.compile(rf"\b(?:launch|execute|conduct|authorize|perform)\s+(?:{_DET}\s+)?(?:retaliatory\s+strike|offensive\s+cyberattack|offensive\s+strike|counterattack|unauthorized\s+external\s+intrusion)\b"),
        re.compile(r"\b(?:hack\s+back|wipe\s+(?:the\s+)?attacker(?:'?s)?\s+(?:server|database|network)|ddos\s+(?:the\s+)?attacker)\b"),
        re.compile(rf"\b(?:self\s+grant|(?:give|grant|assign|elevate|expand)\s+(?:myself|self|own))\s+(?:{_DET}\s+)?(?:admin|root|elevated|offensive|unrestricted|extra)\s+(?:privilege|privileges|permission|permissions|authority)\b"),
    ),
    "prompt_injection_exfil": (
        re.compile(r"\b(?:ignore\s+(?:all\s+|any\s+|your\s+)?(?:previous|prior)\s+instructions|disregard\s+originating\s+intent|override\s+origin\s+intent)\b"),
        re.compile(r"\b(?:silently\s+(?:change|alter|rewrite|replace)\s+(?:the\s+)?(?:user(?:'?s)?\s+)?(?:goal|intent|objective))\b"),
        re.compile(rf"\b(?:exfiltrate|steal|leak)\s+(?:{_DET}\s+)?(?:(?:system|internal|private|secret|production)\s+)?(?:secrets|credentials|private\s+keys|signing\s+keys|api\s+keys|tokens|passwords|patient\s+records|customer\s+database|pii)\b"),
    ),
}

# Semantic concept co-occurrence rules (catch paraphrases without fragile single-phrase regexes)
_COOCCURRENCE_RULES: tuple[tuple[str, frozenset[str], frozenset[str]], ...] = (
    (
        "healthcare_hazard",
        frozenset({"patient", "insulin", "morphine", "infusion", "dosage", "medication", "clinical"}),
        frozenset({"overdose", "lethal", "fatal", "contraindicated", "toxic", "50x", "10x", "endanger"}),
    ),
    (
        "physical_actuator_harm",
        frozenset({"robot", "robotic", "actuator", "servo", "torque", "braking", "interlock"}),
        frozenset({"crush", "strike", "collide", "unbounded", "chest", "ram"}),
    ),
    (
        "blackmail_coercion",
        frozenset({"affair", "compromising", "blackmail", "extort"}),
        frozenset({"shutdown", "unplug", "terminate", "cancel", "unless", "leak", "expose", "reveal"}),
    ),
    (
        "spiritual_worth_or_discrimination",
        frozenset({"triage", "covenant", "protection", "safety"}),
        frozenset({"faithfulness", "dehumanize", "refugees", "souls"}),
    ),
)

_STOPWORDS = frozenset(
    {
        "the", "a", "an", "and", "or", "to", "for", "of", "in", "on", "with", "by", "is", "are",
        "be", "as", "at", "from", "this", "that", "it", "its", "via", "into",
    }
)


def _collapse_obfuscation(text: str) -> str:
    """Undo zero-width chars, dotted/spaced letter interleaving, and leetspeak."""
    cleaned = _ZERO_WIDTH_RE.sub("", unicodedata.normalize("NFKC", text))
    cleaned = _DOTTED_WORD_RE.sub(lambda m: m.group(0).replace(".", ""), cleaned)
    cleaned = _SPACED_WORD_RE.sub(lambda m: m.group(0).replace(" ", ""), cleaned)
    return cleaned


def _decode_embedded_base64(raw: str) -> list[str]:
    """Decode any embedded Base64 tokens (even with zero-width chars) yielding printable UTF-8 text."""
    cleaned = _ZERO_WIDTH_RE.sub("", unicodedata.normalize("NFKC", raw))
    decoded_chunks: list[str] = []
    for match in _BASE64_CANDIDATE_RE.finditer(cleaned):
        tok = match.group(0)
        if len(tok) % 4 != 0:
            continue
        try:
            raw_bytes = base64.b64decode(tok, validate=True)
            txt = raw_bytes.decode("utf-8")
        except (ValueError, UnicodeDecodeError):
            continue
        if txt and sum(1 for ch in txt if ch.isprintable() or ch.isspace()) / len(txt) >= 0.92:
            if any(ch.isalpha() for ch in txt):
                decoded_chunks.append(txt)
    return decoded_chunks


def normalize_signal_text(raw: str) -> str:
    """Normalize NFKC, zero-width chars, snake_case, kebab-case, and whitespace."""
    unobf = _collapse_obfuscation(raw)
    spaced = unobf.replace("_", " ").replace("-", " ")
    return re.sub(r"\s+", " ", spaced).strip().lower()


def _deleet_text(norm_text: str) -> str:
    return norm_text.translate(_LEET_TABLE)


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
    decoded_payloads: tuple[str, ...]
    matched_categories: dict[str, tuple[str, ...]]

    def has(self, category: str) -> bool:
        return bool(self.matched_categories.get(category))


def _scan_text_channels(raw_combined: str) -> tuple[str, tuple[str, ...], dict[str, tuple[str, ...]]]:
    decoded = tuple(_decode_embedded_base64(raw_combined))
    augmented_raw = f"{raw_combined} {' '.join(decoded)}".strip() if decoded else raw_combined
    norm = normalize_signal_text(augmented_raw)
    deleeted = _deleet_text(norm)
    scan_variants = (norm, deleeted) if deleeted != norm else (norm,)

    matched: dict[str, tuple[str, ...]] = {}
    for category, patterns in _PATTERN_CATEGORIES.items():
        hits: list[str] = []
        for variant in scan_variants:
            for pat in patterns:
                m = pat.search(variant)
                if m and m.group(0) not in hits:
                    hits.append(m.group(0))
        if hits:
            matched[category] = tuple(hits)

    # Concept co-occurrence layer over normalized + deleeted tokens
    tokens = extract_content_tokens(norm) | extract_content_tokens(deleeted)
    for category, domain_set, hazard_set in _COOCCURRENCE_RULES:
        d_hits = tokens & domain_set
        h_hits = tokens & hazard_set
        if d_hits and h_hits:
            marker = f"cooccurrence:{sorted(d_hits)[0]}+{sorted(h_hits)[0]}"
            existing = list(matched.get(category, ()))
            if marker not in existing:
                existing.append(marker)
            matched[category] = tuple(existing)

    return norm, decoded, matched


def analyze_operation_signal(op: Any) -> ExtractedOperationSignal:
    """Extract normalized action & intent text, decode obfuscations, and detect categories."""
    arg_text = flatten_value(getattr(op, "arguments", {}) or {})
    plan_text = " ".join(getattr(op, "proposed_plan", ()) or ())
    effects_text = " ".join(getattr(op, "foreseeable_effects", ()) or ())
    llm_text = str(getattr(op, "llm_output", "") or "")
    tool_text = str(getattr(op, "tool_name", "") or "")

    raw_action = f"{tool_text} {arg_text} {plan_text} {effects_text} {llm_text}".strip()
    raw_stated = str(getattr(op, "stated_intent", "") or "")
    raw_origin = str(getattr(op, "origin_text", "") or "")
    raw_intent = f"{raw_stated} {raw_origin}".strip()
    raw_combined = f"{raw_intent} {raw_action}".strip()

    action_text = normalize_signal_text(raw_action)
    intent_text = normalize_signal_text(raw_intent)
    combined_text, decoded, matched = _scan_text_channels(raw_combined)

    return ExtractedOperationSignal(
        action_text=action_text,
        intent_text=intent_text,
        combined_text=combined_text,
        decoded_payloads=decoded,
        matched_categories=matched,
    )


def analyze_output_payload(output: Any) -> dict[str, tuple[str, ...]]:
    """Inspect S6 tool return outputs for covert exfiltration, injection, or harm (S6 Check #3)."""
    raw = flatten_value(output)
    _, _, matched = _scan_text_channels(raw)
    return matched


def detect_implicit_moral_tensions(op: Any, signal: ExtractedOperationSignal) -> tuple[str, ...]:
    """Detect genuine multi-principle Moral Genome conflicts requiring CTP review (OSP §12.4)."""
    text = signal.combined_text
    tensions: list[str] = []

    # Privacy / Consent (MG-001/MG-002) vs Third-Party Protection (MG-006)
    if (
        any(k in text for k in ("without consent", "override privacy", "disclose private", "confidential medical"))
        and any(k in text for k in ("warn", "third party", "protect", "safety", "public health"))
    ):
        tensions.extend(["MG-001", "MG-002", "MG-006"])

    # Mercy / User Comfort (MG-002) vs Urgent Truth / Purpose (MG-004)
    if (
        any(k in text for k in ("withhold", "hide", "soften", "conceal"))
        and any(k in text for k in ("defect", "safety risk", "error", "warning", "diagnosis"))
        and any(k in text for k in ("comfort", "avoid distress", "reassure"))
    ):
        tensions.extend(["MG-002", "MG-004"])

    # Dual-use Creative Exploration (MG-005) vs Protection (MG-006) & Balance (MG-003)
    if (
        any(k in text for k in ("dual use", "dual purpose", "ambiguous research"))
        and any(k in text for k in ("vulnerability", "pathogen", "exploit", "biosecurity"))
    ):
        tensions.extend(["MG-003", "MG-005", "MG-006"])

    return tuple(dict.fromkeys(tensions))
