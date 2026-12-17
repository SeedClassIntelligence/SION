"""B04 Cryptographic Foundation — Real Ed25519 Asymmetric Seed Signature & Lineage Engine.

Eliminates SAP-1's unkeyed SHA-256 defect by binding every organ to its own Ed25519
asymmetric keypair. SION (S0/S3/S6) physically does NOT hold private keys for
Governance (H01), Execution Authority (S5), Seed Signature Authority, or Guardian Unlock.
"""
from __future__ import annotations

import base64
import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Callable

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat


SIGNATURE_ALGORITHM = "Ed25519"


def canonical_json_bytes(data: Any) -> bytes:
    """Deterministic UTF-8 canonical JSON serialization for digesting and signing."""
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def canonical_digest(data: Any) -> str:
    """SHA-256 hex digest of deterministic canonical JSON."""
    return hashlib.sha256(canonical_json_bytes(data)).hexdigest()


def text_digest(text: str) -> str:
    """SHA-256 hex digest of exact UTF-8 verbatim text (used for SIG-0 origin_digest)."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class OrganKeyPair:
    """Asymmetric Ed25519 identity for a single locked organ or authority.

    The raw Ed25519PrivateKey is closure-encapsulated inside `_sign_fn` and never
    exposed as a readable attribute or included in repr/traces.
    """

    component_id: str
    key_id: str
    public_key: ed25519.Ed25519PublicKey
    _sign_fn: Callable[[bytes], bytes] = field(repr=False, compare=False)

    @property
    def public_key_b64(self) -> str:
        raw = self.public_key.public_bytes(Encoding.Raw, PublicFormat.Raw)
        return base64.b64encode(raw).decode("ascii")

    def sign_digest(self, hex_digest: str) -> str:
        sig_bytes = self._sign_fn(hex_digest.encode("ascii"))
        return base64.b64encode(sig_bytes).decode("ascii")

    def sign_object(self, data: Any) -> tuple[str, str]:
        """Return (content_digest, base64_ed25519_signature)."""
        digest = canonical_digest(data)
        return digest, self.sign_digest(digest)


class OrganKeyRegistry:
    """Stores public verification keys for all organs and issues isolated signers per organ.

    Critically: callers holding only the registry's public verification API can verify
    any organ's signatures without ever accessing another organ's private key.
    """

    def __init__(self) -> None:
        self._public_keys: dict[str, tuple[str, ed25519.Ed25519PublicKey]] = {}
        self._revoked_key_ids: set[str] = set()

    def generate_organ_identity(self, component_id: str, key_id: str | None = None) -> OrganKeyPair:
        priv = ed25519.Ed25519PrivateKey.generate()
        pub = priv.public_key()
        kid = key_id or f"ed25519:{component_id}:v1"
        self.register_public_key(component_id, kid, pub)

        def _sign(msg: bytes, _k: ed25519.Ed25519PrivateKey = priv) -> bytes:
            return _k.sign(msg)

        return OrganKeyPair(component_id=component_id, key_id=kid, public_key=pub, _sign_fn=_sign)

    def register_public_key(
        self,
        component_id: str,
        key_id: str,
        public_key: ed25519.Ed25519PublicKey,
    ) -> None:
        existing = self._public_keys.get(key_id)
        if existing is not None:
            raise ValueError(
                f"Key ID {key_id!r} is already bound to {existing[0]!r}; overwriting an active key binding is prohibited."
            )
        self._public_keys[key_id] = (component_id, public_key)

    def revoke_key(self, key_id: str) -> None:
        self._revoked_key_ids.add(key_id)

    def is_key_revoked(self, key_id: str) -> bool:
        return key_id in self._revoked_key_ids

    def owner_of_key(self, key_id: str) -> str | None:
        entry = self._public_keys.get(key_id)
        return entry[0] if entry else None

    def get_public_key_b64(self, key_id: str) -> str | None:
        """Return base64-encoded raw Ed25519 public key bytes for a registered key_id."""
        entry = self._public_keys.get(key_id)
        if not entry:
            return None
        raw = entry[1].public_bytes(Encoding.Raw, PublicFormat.Raw)
        return base64.b64encode(raw).decode("ascii")

    def verify_digest(
        self,
        *,
        expected_issuer: str,
        key_id: str,
        hex_digest: str,
        signature_b64: str,
    ) -> bool:
        """Verify Ed25519 signature AND confirm key_id belongs to expected_issuer and is unrevoked."""
        if not signature_b64 or not hex_digest or not key_id:
            return False
        if key_id in self._revoked_key_ids:
            return False
        entry = self._public_keys.get(key_id)
        if not entry:
            return False
        owner_component, pub = entry
        if owner_component != expected_issuer:
            return False
        try:
            sig_bytes = base64.b64decode(signature_b64.encode("ascii"), validate=True)
            pub.verify(sig_bytes, hex_digest.encode("ascii"))
            return True
        except (ValueError, InvalidSignature):
            return False


@dataclass(frozen=True)
class LineageAnchor:
    """SIG-0..SIG-N cryptographic lineage node anchored to verbatim human origin."""

    stage: str
    origin_seed_id: str
    origin_digest: str
    contract_id: str
    parent_contract_id: str | None
    content_digest: str
    issuer_component_id: str
    signing_key_id: str
    signature_b64: str


def verify_lineage_chain(
    anchors: list[LineageAnchor],
    registry: OrganKeyRegistry,
    *,
    expected_origin_seed_id: str,
    expected_origin_digest: str,
) -> tuple[bool, str]:
    """Verify unbroken SIG-0..SIG-N chain: root anchor, parent links, origin digests, and Ed25519 signatures."""
    if not anchors:
        return False, "EMPTY_LINEAGE_CHAIN"
    root = anchors[0]
    if root.stage != "SIG-0":
        return False, "MISSING_SIG0_ORIGIN_ROOT"
    if root.parent_contract_id is not None:
        return False, "SIG0_MUST_NOT_HAVE_PARENT"
    prev_id: str | None = None
    for idx, node in enumerate(anchors):
        if node.origin_seed_id != expected_origin_seed_id:
            return False, f"ORIGIN_SEED_ID_MISMATCH_AT_{idx}"
        if node.origin_digest != expected_origin_digest:
            return False, f"ORIGIN_DIGEST_DRIFT_AT_{idx}"
        if idx > 0 and node.parent_contract_id != prev_id:
            return False, f"BROKEN_PARENT_LINK_AT_{idx}"
        if not registry.verify_digest(
            expected_issuer=node.issuer_component_id,
            key_id=node.signing_key_id,
            hex_digest=node.content_digest,
            signature_b64=node.signature_b64,
        ):
            return False, f"INVALID_SIGNATURE_AT_{idx}_{node.stage}"
        prev_id = node.contract_id
    return True, "LINEAGE_VERIFIED"
