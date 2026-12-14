"""Original Seed Creator Attribution & Dual-Purpose Seed Signature (G5 / Amendment 1).

Primary External Purpose:
    Preserve non-strippable Original Seed Creator Attribution (human creator identity,
    origin_seed_id, origin_digest, optional zero-custody cryptographic Seed Signature,
    and platform attestation) across every idea, conversation, mission, MIKH module,
    memory commit, output, and export.

Internal Architectural Purpose:
    Organ-isolated Ed25519 signing (SIG-0..SIG-7) tracks tamper-evident internal
    state transitions and seam handoffs without ever holding custody of a human
    creator's private key. Declining user cryptographic signing never blocks native
    operation, yet creator attribution metadata is ALWAYS preserved.
"""
from __future__ import annotations

import base64
from dataclasses import asdict, dataclass
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from sion_core.crypto import canonical_digest, text_digest


ATTRIBUTION_POLICY_NON_STRIPPABLE = "NON_STRIPPABLE_ORIGINAL_SEED_ATTRIBUTION"


class AttributionViolationError(ValueError):
    """Raised when an organ, adapter, or export strips or tampers with Original Seed Creator Attribution."""


@dataclass(frozen=True)
class OriginalSeedCreatorAttribution:
    """Non-strippable creator attribution bound to SIG-0 and every derived artifact."""

    origin_seed_id: str
    creator_id: str
    creator_display_name: str
    origin_digest: str
    created_at: str
    platform_attestation_key_id: str
    attribution_policy: str = ATTRIBUTION_POLICY_NON_STRIPPABLE
    creator_signature_b64: str | None = None
    creator_public_key_b64: str | None = None
    license_terms: str | None = None

    def validate(self) -> None:
        if not self.origin_seed_id or not self.origin_seed_id.startswith("SIG-0:"):
            raise AttributionViolationError("origin_seed_id must start with canonical 'SIG-0:' root prefix.")
        if not self.creator_id or not self.creator_display_name:
            raise AttributionViolationError("OriginalSeedCreatorAttribution requires creator_id and creator_display_name.")
        if not self.origin_digest or len(self.origin_digest) != 64:
            raise AttributionViolationError("origin_digest must be a 64-char SHA-256 hex digest.")
        if not self.created_at or not self.platform_attestation_key_id:
            raise AttributionViolationError("created_at and platform_attestation_key_id are mandatory.")
        if self.attribution_policy != ATTRIBUTION_POLICY_NON_STRIPPABLE:
            raise AttributionViolationError(f"Unsupported attribution_policy: {self.attribution_policy!r}")
        if (self.creator_signature_b64 is None) != (self.creator_public_key_b64 is None):
            raise AttributionViolationError(
                "Optional creator signature requires both creator_signature_b64 and creator_public_key_b64."
            )

    def signable_creator_statement(self) -> dict[str, Any]:
        """Deterministic statement that an external creator wallet/key may optionally sign (zero custody)."""
        return {
            "origin_seed_id": self.origin_seed_id,
            "creator_id": self.creator_id,
            "creator_display_name": self.creator_display_name,
            "origin_digest": self.origin_digest,
            "created_at": self.created_at,
            "attribution_policy": self.attribution_policy,
            "license_terms": self.license_terms,
        }

    def attribution_digest(self) -> str:
        return canonical_digest(self.signable_creator_statement())

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def build_creator_attribution(
    *,
    raw_input: str,
    creator_id: str,
    creator_display_name: str,
    created_at: str,
    platform_attestation_key_id: str,
    creator_signature_b64: str | None = None,
    creator_public_key_b64: str | None = None,
    license_terms: str | None = None,
) -> OriginalSeedCreatorAttribution:
    """Create canonical SIG-0 creator attribution from originating human input."""
    digest = text_digest(raw_input)
    origin_seed_id = f"SIG-0:{digest[:16]}"
    attr = OriginalSeedCreatorAttribution(
        origin_seed_id=origin_seed_id,
        creator_id=creator_id,
        creator_display_name=creator_display_name,
        origin_digest=digest,
        created_at=created_at,
        platform_attestation_key_id=platform_attestation_key_id,
        creator_signature_b64=creator_signature_b64,
        creator_public_key_b64=creator_public_key_b64,
        license_terms=license_terms,
    )
    attr.validate()
    if attr.creator_signature_b64 is not None:
        ok, reason = verify_optional_creator_signature(attr)
        if not ok:
            raise AttributionViolationError(f"Optional creator signature failed verification: {reason}")
    return attr


def verify_optional_creator_signature(attribution: OriginalSeedCreatorAttribution) -> tuple[bool, str]:
    """Verify optional zero-custody Ed25519 creator signature without ever storing creator private keys."""
    if attribution.creator_signature_b64 is None and attribution.creator_public_key_b64 is None:
        return True, "CREATOR_SIGNATURE_NOT_PROVIDED_ATTRIBUTION_PRESERVED"
    if not attribution.creator_signature_b64 or not attribution.creator_public_key_b64:
        return False, "INCOMPLETE_CREATOR_SIGNATURE_FIELDS"
    try:
        pub_bytes = base64.b64decode(attribution.creator_public_key_b64.encode("ascii"))
        sig_bytes = base64.b64decode(attribution.creator_signature_b64.encode("ascii"))
        pub = Ed25519PublicKey.from_public_bytes(pub_bytes)
        statement_digest = attribution.attribution_digest().encode("utf-8")
        pub.verify(sig_bytes, statement_digest)
        return True, "CREATOR_ED25519_SIGNATURE_VERIFIED"
    except (ValueError, InvalidSignature):
        return False, "INVALID_CREATOR_ED25519_SIGNATURE"


def verify_attribution_preserved(
    expected: OriginalSeedCreatorAttribution,
    artifact: dict[str, Any],
) -> tuple[bool, str]:
    """Enforce non-stripping of Original Seed Creator Attribution on any derived artifact or export."""
    carried = artifact.get("creator_attribution")
    if not isinstance(carried, dict):
        return False, "CREATOR_ATTRIBUTION_STRIPPED"
    for field_name in (
        "origin_seed_id",
        "creator_id",
        "creator_display_name",
        "origin_digest",
        "created_at",
        "attribution_policy",
    ):
        if carried.get(field_name) != getattr(expected, field_name):
            return False, f"CREATOR_ATTRIBUTION_MUTATED_{field_name.upper()}"
    if expected.creator_signature_b64 is not None:
        if carried.get("creator_signature_b64") != expected.creator_signature_b64:
            return False, "CREATOR_SIGNATURE_STRIPPED"
        if carried.get("creator_public_key_b64") != expected.creator_public_key_b64:
            return False, "CREATOR_PUBLIC_KEY_STRIPPED"
    return True, "CREATOR_ATTRIBUTION_PRESERVED"
