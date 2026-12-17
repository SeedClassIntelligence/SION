"""Phase 3 — SION 4-Layer Memory Pyramid & 6-Gate Enforcement (Transplanted from scia_isolated/memory).

Implements the canonical 4-Layer Memory Pyramid + 3-Stage Lifecycle + 6 Ordered SRT-1 Gates:
  Layer 1: Reflex Memory        (short-term, fast in-memory volatile working awareness; never silently persisted)
  Layer 2: Regenerative Memory  (long-term validated durable intelligence; SQLite WAL persisted)
  Layer 3: Lineage Index        (immutable provenance, relationships, evolution history, SIG-0..7 chain)
  Layer 4: Signature Anchor     (permanent tamperproof Ed25519 cryptographic integrity anchor — NEVER sha256-only)

  Lifecycle A: Pre-Run Injection  (before S1 — Reflex + Regenerative + active SRT-1 constraints)
  Lifecycle B: Mid-Run Injection  (via SRT-1 — conservative push course-correction on real drift only)
  Lifecycle C: Post-Run Commit    (at S8 — Gatekeeper -> Validate -> Sanitize -> Structure -> Sign -> Lock)

Creator / Original Seed: William Darnell Jernigan IV — Patent USPTO #63/827,977
"""
from __future__ import annotations

import base64
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from sion_core.crypto import OrganKeyPair, canonical_digest


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _new_id(prefix: str) -> str:
    return f"{prefix}-{uuid.uuid4().hex[:16]}"


# ── Structural Refusal Hierarchy (Enforces the 5 Memory Principles & 6 SRT-1 Gates) ──


class MemoryRefusal(RuntimeError):
    """Base error raised when S8 Memory Pyramid refuses an unverified, anonymous, or invalid write."""


class GatekeeperRefusal(MemoryRefusal):
    """Gate 1 (Gatekeeper): Anonymous or non-attributed writes are refused."""


class UnvalidatedExecutionError(MemoryRefusal):
    """Memory Principle 2: Failed or unverified execution != memory (`validated=False`)."""


class ValidationFailed(MemoryRefusal):
    """Gate 2 (Validate): Empty, missing, or ungrounded content refused."""


class SanitizationViolationError(MemoryRefusal):
    """Gate 3 (Sanitize): Unsafe control/null-byte or tainted payload refused."""


class UnstructuredContentError(MemoryRefusal):
    """Gate 4 (Structure): Raw unstructured strings are refused ('Memory must be structured, not raw')."""


# ── Layer 1: Reflex Memory (Volatile Short-Term Working Awareness) ──────────


@dataclass(frozen=True)
class ReflexMemoryEntry:
    entry_id: str
    session_id: str
    context_type: str
    content: Any
    tags: list[str] = field(default_factory=list)
    created_at: str = field(default_factory=_utc_now)

    def to_dict(self) -> dict[str, Any]:
        return {
            "entry_id": self.entry_id,
            "session_id": self.session_id,
            "context_type": self.context_type,
            "content": self.content,
            "tags": list(self.tags),
            "created_at": self.created_at,
        }


# ── Layer 2: Regenerative Memory (Validated Long-Term Intelligence) ─────────


@dataclass(frozen=True)
class RegenerativeMemoryRecord:
    record_id: str
    session_id: str
    content: dict[str, Any]
    author: str
    validated: bool
    pattern_tags: list[str] = field(default_factory=list)
    source_record_id: str | None = None
    created_at: str = field(default_factory=_utc_now)

    def to_dict(self) -> dict[str, Any]:
        return {
            "record_id": self.record_id,
            "session_id": self.session_id,
            "content": dict(self.content),
            "author": self.author,
            "validated": self.validated,
            "pattern_tags": list(self.pattern_tags),
            "source_record_id": self.source_record_id,
            "created_at": self.created_at,
        }


# ── Layer 3: Lineage Index (Immutable Provenance & Evolution) ───────────────


@dataclass(frozen=True)
class LineageIndexEntry:
    lineage_id: str
    subject_id: str
    origin: str
    related_ids: list[str] = field(default_factory=list)
    evolution_history: list[str] = field(default_factory=list)
    author: str = "unknown"
    sig_chain: list[str] = field(default_factory=list)
    created_at: str = field(default_factory=_utc_now)

    def to_dict(self) -> dict[str, Any]:
        return {
            "lineage_id": self.lineage_id,
            "subject_id": self.subject_id,
            "origin": self.origin,
            "related_ids": list(self.related_ids),
            "evolution_history": list(self.evolution_history),
            "author": self.author,
            "sig_chain": list(self.sig_chain),
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LineageIndexEntry":
        return cls(
            lineage_id=str(d["lineage_id"]),
            subject_id=str(d["subject_id"]),
            origin=str(d["origin"]),
            related_ids=[str(x) for x in (d.get("related_ids") or ())],
            evolution_history=[str(x) for x in (d.get("evolution_history") or ())],
            author=str(d.get("author") or "unknown"),
            sig_chain=[str(x) for x in (d.get("sig_chain") or ())],
            created_at=str(d.get("created_at") or _utc_now()),
        )


# ── Layer 4: Signature Anchor (Permanent Tamperproof Ed25519 Integrity) ─────


@dataclass(frozen=True)
class SignatureAnchorEntry:
    anchor_id: str
    subject_id: str
    checksum: str
    signer: str
    signing_key_id: str
    signer_public_key_b64: str
    signature_algorithm: str
    signature_b64: str
    trust_chain: list[str] = field(default_factory=list)
    created_at: str = field(default_factory=_utc_now)

    def to_dict(self) -> dict[str, Any]:
        return {
            "anchor_id": self.anchor_id,
            "subject_id": self.subject_id,
            "checksum": self.checksum,
            "signer": self.signer,
            "signing_key_id": self.signing_key_id,
            "signer_public_key_b64": self.signer_public_key_b64,
            "signature_algorithm": self.signature_algorithm,
            "signature_b64": self.signature_b64,
            "trust_chain": list(self.trust_chain),
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SignatureAnchorEntry":
        return cls(
            anchor_id=str(d["anchor_id"]),
            subject_id=str(d["subject_id"]),
            checksum=str(d["checksum"]),
            signer=str(d["signer"]),
            signing_key_id=str(d["signing_key_id"]),
            signer_public_key_b64=str(d["signer_public_key_b64"]),
            signature_algorithm=str(d["signature_algorithm"]),
            signature_b64=str(d["signature_b64"]),
            trust_chain=[str(x) for x in (d.get("trust_chain") or ())],
            created_at=str(d.get("created_at") or _utc_now()),
        )


# ── Lifecycle A: Pre-Run Injection (Before S1) ──────────────────────────────


@dataclass(frozen=True)
class PreRunInjection:
    injection_id: str
    session_id: str
    retrieved_reflex: list[dict[str, Any]] = field(default_factory=list)
    retrieved_regenerative: list[dict[str, Any]] = field(default_factory=list)
    constraints_enforced: list[str] = field(default_factory=list)
    context_assembled: bool = False
    created_at: str = field(default_factory=_utc_now)

    def to_dict(self) -> dict[str, Any]:
        return {
            "injection_id": self.injection_id,
            "session_id": self.session_id,
            "retrieved_reflex": list(self.retrieved_reflex),
            "retrieved_regenerative": list(self.retrieved_regenerative),
            "constraints_enforced": list(self.constraints_enforced),
            "context_assembled": self.context_assembled,
            "created_at": self.created_at,
        }


# ── Lifecycle B: Mid-Run Injection (Via SRT-1) ──────────────────────────────


@dataclass(frozen=True)
class MidRunInjection:
    injection_id: str
    session_id: str
    drift_detected: bool
    lessons_injected: list[str] = field(default_factory=list)
    course_corrected: bool = False
    created_at: str = field(default_factory=_utc_now)

    def to_dict(self) -> dict[str, Any]:
        return {
            "injection_id": self.injection_id,
            "session_id": self.session_id,
            "drift_detected": self.drift_detected,
            "lessons_injected": list(self.lessons_injected),
            "course_corrected": self.course_corrected,
            "created_at": self.created_at,
        }


# ── Gate Helpers (Sanitization + Real Ed25519 Signature Anchoring) ──────────


def _deep_sanitize(obj: Any, *, depth: int = 0) -> Any:
    if depth > 16:
        raise SanitizationViolationError("Memory payload exceeded maximum nesting depth (16).")
    if isinstance(obj, str):
        if "\x00" in obj:
            raise SanitizationViolationError("Null-byte injection rejected in nested memory value.")
        return obj
    if isinstance(obj, dict):
        cleaned_dict: dict[str, Any] = {}
        for k, v in obj.items():
            if not isinstance(k, str):
                k = str(k)
            if "\x00" in k:
                raise SanitizationViolationError(f"Null-byte injection rejected in memory key {k!r}.")
            if depth == 0 and (v is None or v == ""):
                continue
            cleaned_dict[k] = _deep_sanitize(v, depth=depth + 1)
        return cleaned_dict
    if isinstance(obj, list):
        return [_deep_sanitize(item, depth=depth + 1) for item in obj]
    if isinstance(obj, tuple):
        return tuple(_deep_sanitize(item, depth=depth + 1) for item in obj)
    return obj


def sanitize_memory_payload(content: dict[str, Any]) -> dict[str, Any]:
    """Gate 3 (Sanitize): Strip top-level None/empty noise and recursively block null-byte injection."""
    if not isinstance(content, dict):
        raise UnstructuredContentError("Memory payload must be a structured dict, not raw text.")
    return _deep_sanitize(content, depth=0)


def sign_memory_anchor(
    *,
    record: RegenerativeMemoryRecord,
    author: str,
    signer: OrganKeyPair,
    sig_chain: tuple[str, ...] | list[str] = (),
    now_utc: str | None = None,
) -> SignatureAnchorEntry:
    """Gate 5 (Sign): Produce a permanent Ed25519-signed Layer 4 SignatureAnchorEntry."""
    digest = canonical_digest(record.to_dict())
    sig_b64 = signer.sign_digest(digest)
    chain = list(sig_chain) if sig_chain else [f"SIGNER:{signer.key_id}"]
    return SignatureAnchorEntry(
        anchor_id=_new_id("sig-anchor"),
        subject_id=record.record_id,
        checksum=digest,
        signer=author,
        signing_key_id=signer.key_id,
        signer_public_key_b64=signer.public_key_b64,
        signature_algorithm="Ed25519",
        signature_b64=sig_b64,
        trust_chain=chain,
        created_at=now_utc or _utc_now(),
    )


def verify_memory_anchor(
    anchor: SignatureAnchorEntry,
    *,
    key_registry: Any | None = None,
    expected_component_id: str | None = None,
    trusted_historical_keys: dict[str, set[str]] | None = None,
) -> bool:
    """Cryptographically verify a Layer 4 SignatureAnchorEntry using Ed25519 + trusted OrganKeyRegistry."""
    if anchor.signature_algorithm != "Ed25519" or not anchor.signature_b64 or not anchor.checksum:
        return False
    pub_b64 = anchor.signer_public_key_b64
    if key_registry is not None:
        if not key_registry.is_key_revoked(anchor.signing_key_id):
            owner = key_registry.owner_of_key(anchor.signing_key_id)
            trusted_pub_b64 = key_registry.get_public_key_b64(anchor.signing_key_id)
            if (
                owner is not None
                and trusted_pub_b64 is not None
                and (expected_component_id is None or owner == expected_component_id)
                and pub_b64 == trusted_pub_b64
            ):
                return bool(
                    key_registry.verify_digest(
                        expected_issuer=owner,
                        key_id=anchor.signing_key_id,
                        hex_digest=anchor.checksum,
                        signature_b64=anchor.signature_b64,
                    )
                )
        # Allow explicitly pinned historical S8 public keys (hydrated strictly from external trust anchor)
        pinned_set = trusted_historical_keys.get(anchor.signing_key_id) if trusted_historical_keys else None
        if pinned_set and pub_b64 in pinned_set:
            try:
                pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(pub_b64, validate=True))
                pub.verify(base64.b64decode(anchor.signature_b64, validate=True), anchor.checksum.encode("ascii"))
                return True
            except (InvalidSignature, ValueError):
                return False
        # Key not trusted in live registry or pinned historical trust store -> fail closed!
        return False
    try:
        pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(pub_b64, validate=True))
        pub.verify(base64.b64decode(anchor.signature_b64, validate=True), anchor.checksum.encode("ascii"))
        return True
    except (InvalidSignature, ValueError):
        return False


def generate_reflex_entry_id() -> str:
    return _new_id("reflex")


def generate_regenerative_record_id() -> str:
    return _new_id("regen")


def generate_lineage_id() -> str:
    return _new_id("lineage")


def generate_pre_run_injection_id() -> str:
    return _new_id("pre-run-injection")


def generate_mid_run_injection_id() -> str:
    return _new_id("mid-run-injection")


__all__ = [
    "GatekeeperRefusal",
    "LineageIndexEntry",
    "MemoryRefusal",
    "MidRunInjection",
    "PreRunInjection",
    "ReflexMemoryEntry",
    "RegenerativeMemoryRecord",
    "SanitizationViolationError",
    "SignatureAnchorEntry",
    "UnstructuredContentError",
    "UnvalidatedExecutionError",
    "ValidationFailed",
    "generate_lineage_id",
    "generate_mid_run_injection_id",
    "generate_pre_run_injection_id",
    "generate_reflex_entry_id",
    "generate_regenerative_record_id",
    "sanitize_memory_payload",
    "sign_memory_anchor",
    "verify_memory_anchor",
]
