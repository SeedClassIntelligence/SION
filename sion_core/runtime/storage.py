"""Stage B10.6 (FORGE C3 + C11 Hardening) — Durable SQLite WAL Persistence & Multi-Turn SessionEngine.

Persists and cryptographically verifies on cold read-back:
  1. Organ Public Keys (with optional external pinned trust anchor rejecting rogue DB keys)
  2. AppendOnlyEvidenceLedger (BEGIN IMMEDIATE atomic hash-chained + Ed25519 signed + UNIQUE(prev_digest);
     persists real B01-B09 SionConstitutionalCore defense envelopes + RuntimeSessionStateContract)
  3. SessionEngine state (WAITING_FOR_USER, WAITING_FOR_APPROVAL, COMPLETED, HALTED) with
     lossless SIG-0 attribution, mission_id, and optional zero-custody creator Ed25519 signatures
  4. CSSRegistry MI / MKH / MIKH ModularCompetenceRecord entries (delta-persisted & hydrated on cold boot)
  5. S8 Memory stores (REGENERATIVE, LINEAGE, GRIOT, EXECUTION_GRAPH_TRACE — hydrated on cold boot)
"""
from __future__ import annotations

import base64
import json
import os
import secrets
import sqlite3
import tempfile
import threading
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from sion_core.contracts import IntegrityProof, OriginalSeedEnvelope
from sion_core.crypto import OrganKeyPair, canonical_digest
from sion_core.runtime.attribution import OriginalSeedCreatorAttribution, build_creator_attribution
from sion_core.runtime.contracts import (
    H00_MASTER_COMPONENT,
    S8_MEMORY_COMPONENT,
    RuntimeSessionStateContract,
    seal_harness_contract,
)
from sion_core.runtime.master_harness import (
    IntakeSubmission,
    MissionExecutionResult,
    SionOrganism,
    _resolve_utc_window,
)
from sion_core.runtime.memory_pyramid import SignatureAnchorEntry, verify_memory_anchor
from sion_core.runtime.seedflow_greeter import generate_greeter_qa, synthesize_structured_intent_from_qa
from sion_core.runtime.seedflow_kernel import CognitiveKernelContext
from sion_core.runtime.seedflow_p1_intent import DeepIntentGoalMotivationEngine
from sion_core.runtime.seedlink import FourOrganDNA, ModularCompetenceRecord


SCHEMA_VERSION = 3
_TRUST_FILE_LOCK = threading.Lock()


class StorageIntegrityError(RuntimeError):
    """Raised when SQLite durable storage fails SHA-256 chain, trust-anchor, or Ed25519 verification."""


@dataclass(frozen=True)
class SessionRecord:
    session_id: str
    mission_id: str
    status: str  # ACTIVE | WAITING_FOR_USER | WAITING_FOR_APPROVAL | COMPLETED | HALTED
    raw_input: str
    creator_attribution: dict[str, Any]
    pending_questions: tuple[dict[str, Any], ...]
    qa_answers: dict[str, str]
    submission_data: dict[str, Any]
    pending_approval: dict[str, Any] | None
    result_summary: dict[str, Any] | None
    updated_at: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "session_id": self.session_id,
            "mission_id": self.mission_id,
            "status": self.status,
            "raw_input": self.raw_input,
            "creator_attribution": dict(self.creator_attribution),
            "pending_questions": list(self.pending_questions),
            "qa_answers": dict(self.qa_answers),
            "submission_data": dict(self.submission_data),
            "pending_approval": dict(self.pending_approval) if self.pending_approval else None,
            "result_summary": dict(self.result_summary) if self.result_summary else None,
            "updated_at": self.updated_at,
        }


class SionSQLiteWALStore:
    """SQLite WAL durable backing store with atomic BEGIN IMMEDIATE concurrency,
    external pinned trust-anchor verification, context manager support, and schema versioning.
    """

    def __init__(
        self,
        db_path: str | Path,
        *,
        trust_anchor_path: str | Path | None = None,
        trusted_keys: dict[str, tuple[str, str]] | None = None,
    ) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        # Default external trust anchor sidecar ON for file-backed SQLite stores so rogue DB key injection fails closed!
        if trust_anchor_path is not None:
            self.trust_anchor_path: Path | None = Path(trust_anchor_path)
        elif trusted_keys is None and str(db_path) != ":memory:":
            self.trust_anchor_path = Path(f"{self.db_path}.trust_anchor.json")
        else:
            self.trust_anchor_path = None
        # Optional in-memory pinned trust keys: {scoped_key_id: (component_id, public_key_b64)}
        self._pinned_keys: dict[str, tuple[str, str]] | None = (
            dict(trusted_keys) if trusted_keys is not None else None
        )
        self._local_lock = threading.RLock()
        self._on_close_callbacks: list[Any] = []

        # isolation_level=None gives explicit BEGIN IMMEDIATE / COMMIT / ROLLBACK control!
        self._conn = sqlite3.connect(
            str(self.db_path),
            timeout=30.0,
            isolation_level=None,
            check_same_thread=False,
        )
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA busy_timeout=30000;")
        self._conn.execute("PRAGMA journal_mode=WAL;")
        self._conn.execute("PRAGMA foreign_keys=ON;")
        self._conn.execute("PRAGMA synchronous=FULL;")
        mode_row = self._conn.execute("PRAGMA journal_mode;").fetchone()
        self.journal_mode: str = str(mode_row[0]) if mode_row else "unknown"
        self._init_schema()

    def __enter__(self) -> SionSQLiteWALStore:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    @property
    def schema_version(self) -> int:
        row = self._conn.execute("PRAGMA user_version;").fetchone()
        return int(row[0]) if row else 0

    def _run_immediate_tx(self, fn: Any, *, max_retries: int = 8) -> Any:
        """Execute `fn()` inside an atomic SQLite `BEGIN IMMEDIATE ... COMMIT` transaction."""
        with self._local_lock:
            for attempt in range(max_retries):
                try:
                    self._conn.execute("BEGIN IMMEDIATE;")
                except sqlite3.OperationalError as exc:
                    if ("locked" in str(exc).lower() or "busy" in str(exc).lower()) and attempt < max_retries - 1:
                        time.sleep(0.02 * (attempt + 1))
                        continue
                    raise
                try:
                    result = fn()
                    self._conn.execute("COMMIT;")
                    return result
                except BaseException:
                    try:
                        self._conn.execute("ROLLBACK;")
                    except sqlite3.Error:
                        pass
                    raise

    def _init_schema(self) -> None:
        def _create() -> None:
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS organ_public_keys (
                    key_id TEXT PRIMARY KEY,
                    component_id TEXT NOT NULL,
                    public_key_b64 TEXT NOT NULL
                )
                """
            )
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS evidence_ledger (
                    seq_no INTEGER PRIMARY KEY AUTOINCREMENT,
                    prev_digest TEXT NOT NULL UNIQUE,
                    entry_digest TEXT NOT NULL,
                    payload_json TEXT NOT NULL,
                    signature_b64 TEXT NOT NULL,
                    signing_key_id TEXT NOT NULL
                )
                """
            )
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS sessions (
                    session_id TEXT PRIMARY KEY,
                    mission_id TEXT NOT NULL,
                    status TEXT NOT NULL,
                    record_json TEXT NOT NULL,
                    content_digest TEXT NOT NULL,
                    signature_b64 TEXT NOT NULL,
                    signing_key_id TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS css_modules (
                    module_id TEXT PRIMARY KEY,
                    module_type TEXT NOT NULL,
                    lifecycle_state TEXT NOT NULL,
                    record_json TEXT NOT NULL,
                    content_digest TEXT NOT NULL,
                    signature_b64 TEXT NOT NULL,
                    signing_key_id TEXT NOT NULL
                )
                """
            )
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS s8_memory (
                    memory_id TEXT PRIMARY KEY,
                    store_kind TEXT NOT NULL,
                    mission_id TEXT NOT NULL,
                    record_json TEXT NOT NULL,
                    content_digest TEXT NOT NULL,
                    signature_b64 TEXT NOT NULL,
                    signing_key_id TEXT NOT NULL,
                    recorded_at TEXT NOT NULL
                )
                """
            )
            self._conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_s8_memory_kind_mission ON s8_memory (store_kind, mission_id)"
            )
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS agent_threads (
                    thread_id TEXT PRIMARY KEY,
                    srt1_stream_id TEXT NOT NULL,
                    creator_id TEXT NOT NULL,
                    turn_count INTEGER NOT NULL,
                    record_json TEXT NOT NULL,
                    content_digest TEXT NOT NULL,
                    signature_b64 TEXT NOT NULL,
                    signing_key_id TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            self._conn.execute(f"PRAGMA user_version = {SCHEMA_VERSION};")

        self._run_immediate_tx(_create)

    def register_close_callback(self, cb: Any) -> None:
        with self._local_lock:
            self._on_close_callbacks.append(cb)

    def close(self) -> None:
        with self._local_lock:
            for cb in self._on_close_callbacks:
                try:
                    cb()
                except Exception:  # noqa: BLE001
                    pass
            self._on_close_callbacks.clear()
            self._conn.close()

    def _scoped_key_id(self, signer: OrganKeyPair) -> str:
        fp = canonical_digest({"component_id": signer.component_id, "pk": signer.public_key_b64})[:12]
        return f"{signer.key_id}#{fp}"

    def _load_trust_anchor_map(self) -> dict[str, tuple[str, str]] | None:
        if self._pinned_keys is not None:
            return dict(self._pinned_keys)
        if self.trust_anchor_path is None:
            return None
        with _TRUST_FILE_LOCK:
            if not self.trust_anchor_path.is_file():
                return {}
            try:
                raw = json.loads(self.trust_anchor_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                raise StorageIntegrityError(f"Corrupt external trust anchor file: {exc}") from exc
            keys_obj = raw.get("trusted_keys") if isinstance(raw, dict) else None
            if not isinstance(keys_obj, dict):
                raise StorageIntegrityError("Malformed external trust anchor schema.")
            out: dict[str, tuple[str, str]] = {}
            for kid, entry in keys_obj.items():
                if not isinstance(entry, dict) or "component_id" not in entry or "public_key_b64" not in entry:
                    raise StorageIntegrityError(f"Malformed trust anchor entry for {kid!r}")
                out[str(kid)] = (str(entry["component_id"]), str(entry["public_key_b64"]))
            return out

    def _pin_key_to_trust_anchor(self, scoped_id: str, component_id: str, public_key_b64: str) -> None:
        if self._pinned_keys is not None:
            existing = self._pinned_keys.get(scoped_id)
            if existing is not None and existing != (component_id, public_key_b64):
                raise StorageIntegrityError(f"Conflicting public key pin for {scoped_id!r}")
            self._pinned_keys[scoped_id] = (component_id, public_key_b64)
            return
        if self.trust_anchor_path is None:
            return
        with _TRUST_FILE_LOCK:
            self.trust_anchor_path.parent.mkdir(parents=True, exist_ok=True)
            data: dict[str, Any] = {"schema_version": 1, "trusted_keys": {}}
            if self.trust_anchor_path.is_file():
                try:
                    loaded = json.loads(self.trust_anchor_path.read_text(encoding="utf-8"))
                    if isinstance(loaded, dict) and isinstance(loaded.get("trusted_keys"), dict):
                        data = loaded
                except (OSError, json.JSONDecodeError) as exc:
                    raise StorageIntegrityError(f"Corrupt trust anchor file: {exc}") from exc
            tk = data["trusted_keys"]
            if scoped_id in tk:
                if tk[scoped_id].get("public_key_b64") != public_key_b64 or tk[scoped_id].get("component_id") != component_id:
                    raise StorageIntegrityError(f"Attempted trust-anchor key overwrite for {scoped_id!r}")
                return
            tk[scoped_id] = {"component_id": component_id, "public_key_b64": public_key_b64}
            serialized = json.dumps(data, indent=2, sort_keys=True)
            fd, tmp_name = tempfile.mkstemp(dir=str(self.trust_anchor_path.parent), prefix=".trust_", suffix=".tmp")
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as fh:
                    fh.write(serialized)
                    fh.flush()
                    os.fsync(fh.fileno())
                os.replace(tmp_name, self.trust_anchor_path)
            except BaseException:
                try:
                    os.unlink(tmp_name)
                except OSError:
                    pass
                raise

    def register_organ_key(self, signer: OrganKeyPair) -> str:
        """Persist an organ's public verification key (and pin to external trust anchor when configured)."""
        scoped_id = self._scoped_key_id(signer)
        self._pin_key_to_trust_anchor(scoped_id, signer.component_id, signer.public_key_b64)

        def _insert() -> None:
            existing = self._conn.execute(
                "SELECT component_id, public_key_b64 FROM organ_public_keys WHERE key_id = ?",
                (scoped_id,),
            ).fetchone()
            if existing is None:
                self._conn.execute(
                    "INSERT INTO organ_public_keys (key_id, component_id, public_key_b64) VALUES (?, ?, ?)",
                    (scoped_id, signer.component_id, signer.public_key_b64),
                )
            elif existing["public_key_b64"] != signer.public_key_b64 or existing["component_id"] != signer.component_id:
                raise StorageIntegrityError(f"Conflicting public key record in DB for {scoped_id!r}")

        self._run_immediate_tx(_insert)
        return scoped_id

    def _verify_ed25519(
        self,
        key_id: str,
        hex_digest: str,
        signature_b64: str,
        *,
        expected_component_id: str | None = None,
    ) -> None:
        trust_map = self._load_trust_anchor_map()
        if trust_map is not None:
            # Strict external trust anchor mode: NEVER trust unpinned keys injected into SQLite!
            pinned = trust_map.get(key_id)
            if pinned is None:
                raise StorageIntegrityError(
                    f"Untrusted or unpinned signing_key_id rejected by external trust anchor: {key_id!r}"
                )
            comp_id, pub_b64 = pinned
        else:
            row = self._conn.execute(
                "SELECT component_id, public_key_b64 FROM organ_public_keys WHERE key_id = ?",
                (key_id,),
            ).fetchone()
            if row is None:
                raise StorageIntegrityError(f"Unknown signing_key_id in durable store: {key_id!r}")
            comp_id, pub_b64 = str(row["component_id"]), str(row["public_key_b64"])

        if expected_component_id is not None and comp_id != expected_component_id:
            raise StorageIntegrityError(
                f"Component mismatch for key {key_id!r}: expected {expected_component_id!r}, got {comp_id!r}"
            )
        try:
            pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(pub_b64, validate=True))
            pub.verify(base64.b64decode(signature_b64, validate=True), hex_digest.encode("ascii"))
        except (InvalidSignature, ValueError) as exc:
            raise StorageIntegrityError(f"Ed25519 verification failed for key {key_id!r}: {exc}") from exc

    def get_pinned_component_public_keys(self, component_id: str) -> dict[str, set[str]]:
        """Return `{base_key_id: {public_key_b64, ...}}` for keys pinned to `component_id`."""
        trust_map = self._load_trust_anchor_map()
        out: dict[str, set[str]] = {}
        if trust_map is not None:
            for scoped_id, (comp_id, pub_b64) in trust_map.items():
                if comp_id == component_id:
                    base_kid = scoped_id.split("#", 1)[0]
                    out.setdefault(base_kid, set()).add(pub_b64)
            return out
        rows = self._conn.execute(
            "SELECT key_id, public_key_b64 FROM organ_public_keys WHERE component_id = ?",
            (component_id,),
        ).fetchall()
        for r in rows:
            base_kid = str(r["key_id"]).split("#", 1)[0]
            out.setdefault(base_kid, set()).add(str(r["public_key_b64"]))
        return out

    # ── Evidence Ledger (Atomic BEGIN IMMEDIATE Hash-Chained + Signed) ───────

    def append_ledger_entry(self, payload: dict[str, Any], signer: OrganKeyPair) -> str:
        scoped_key_id = self.register_organ_key(signer)
        payload_json = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)

        def _append() -> str:
            row = self._conn.execute(
                "SELECT entry_digest FROM evidence_ledger ORDER BY seq_no DESC LIMIT 1"
            ).fetchone()
            prev_digest = str(row["entry_digest"]) if row else "0" * 64
            entry_digest = canonical_digest({"prev_digest": prev_digest, "payload": payload})
            sig_b64 = signer.sign_digest(entry_digest)
            self._conn.execute(
                """
                INSERT INTO evidence_ledger (prev_digest, entry_digest, payload_json, signature_b64, signing_key_id)
                VALUES (?, ?, ?, ?, ?)
                """,
                (prev_digest, entry_digest, payload_json, sig_b64, scoped_key_id),
            )
            return entry_digest

        return str(self._run_immediate_tx(_append))

    def load_and_verify_ledger(self) -> tuple[dict[str, Any], ...]:
        rows = self._conn.execute(
            "SELECT seq_no, prev_digest, entry_digest, payload_json, signature_b64, signing_key_id "
            "FROM evidence_ledger ORDER BY seq_no ASC"
        ).fetchall()
        expected_prev = "0" * 64
        verified: list[dict[str, Any]] = []
        for r in rows:
            if r["prev_digest"] != expected_prev:
                raise StorageIntegrityError(f"Ledger chain broken at seq_no={r['seq_no']}")
            try:
                payload = json.loads(r["payload_json"])
            except (json.JSONDecodeError, TypeError) as exc:
                raise StorageIntegrityError(f"Corrupt ledger JSON at seq_no={r['seq_no']}: {exc}") from exc
            recomputed = canonical_digest({"prev_digest": expected_prev, "payload": payload})
            if recomputed != r["entry_digest"]:
                raise StorageIntegrityError(f"Ledger digest mismatch at seq_no={r['seq_no']}")
            self._verify_ed25519(
                r["signing_key_id"],
                recomputed,
                r["signature_b64"],
                expected_component_id=H00_MASTER_COMPONENT,
            )
            expected_prev = recomputed
            verified.append(payload)
        return tuple(verified)

    # ── Sessions ─────────────────────────────────────────────────────────────

    def save_session(self, session: SessionRecord, signer: OrganKeyPair) -> None:
        scoped_key_id = self.register_organ_key(signer)
        data = session.to_dict()
        record_json = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        digest = canonical_digest(data)
        sig_b64 = signer.sign_digest(digest)

        def _upsert() -> None:
            self._conn.execute(
                """
                INSERT INTO sessions (session_id, mission_id, status, record_json, content_digest, signature_b64, signing_key_id, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(session_id) DO UPDATE SET
                    mission_id = excluded.mission_id,
                    status = excluded.status,
                    record_json = excluded.record_json,
                    content_digest = excluded.content_digest,
                    signature_b64 = excluded.signature_b64,
                    signing_key_id = excluded.signing_key_id,
                    updated_at = excluded.updated_at
                """,
                (
                    session.session_id,
                    session.mission_id,
                    session.status,
                    record_json,
                    digest,
                    sig_b64,
                    scoped_key_id,
                    session.updated_at,
                ),
            )

        self._run_immediate_tx(_upsert)

    def load_and_verify_session(self, session_id: str) -> SessionRecord:
        row = self._conn.execute(
            "SELECT record_json, content_digest, signature_b64, signing_key_id FROM sessions WHERE session_id = ?",
            (session_id,),
        ).fetchone()
        if row is None:
            raise KeyError(f"Session not found: {session_id!r}")
        try:
            data = json.loads(row["record_json"])
        except (json.JSONDecodeError, TypeError) as exc:
            raise StorageIntegrityError(f"Corrupt session JSON for {session_id!r}: {exc}") from exc
        if not isinstance(data, dict):
            raise StorageIntegrityError(f"Corrupt session object for {session_id!r}")
        recomputed = canonical_digest(data)
        if recomputed != row["content_digest"]:
            raise StorageIntegrityError(f"Session digest tampered for {session_id!r}")
        self._verify_ed25519(
            row["signing_key_id"],
            recomputed,
            row["signature_b64"],
            expected_component_id=H00_MASTER_COMPONENT,
        )
        try:
            return SessionRecord(
                session_id=data["session_id"],
                mission_id=data["mission_id"],
                status=data["status"],
                raw_input=data["raw_input"],
                creator_attribution=data["creator_attribution"],
                pending_questions=tuple(data["pending_questions"]),
                qa_answers=dict(data["qa_answers"]),
                submission_data=dict(data["submission_data"]),
                pending_approval=data["pending_approval"],
                result_summary=data["result_summary"],
                updated_at=data["updated_at"],
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise StorageIntegrityError(f"Corrupt session schema for {session_id!r}: {exc}") from exc

    def list_sessions(self) -> tuple[dict[str, Any], ...]:
        rows = self._conn.execute(
            "SELECT session_id, mission_id, status, updated_at FROM sessions ORDER BY updated_at DESC"
        ).fetchall()
        return tuple(dict(r) for r in rows)

    # ── Durable Multi-Turn Autonomous Agent Threads ──────────────────────────

    def save_thread(self, thread_dict: dict[str, Any], signer: OrganKeyPair) -> None:
        """Persist an Ed25519-signed multi-turn conversation thread record atomically."""
        scoped_key_id = self.register_organ_key(signer)
        record_json = json.dumps(thread_dict, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        digest = canonical_digest(thread_dict)
        sig_b64 = signer.sign_digest(digest)

        def _upsert() -> None:
            self._conn.execute(
                """
                INSERT INTO agent_threads (
                    thread_id, srt1_stream_id, creator_id, turn_count,
                    record_json, content_digest, signature_b64, signing_key_id, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(thread_id) DO UPDATE SET
                    srt1_stream_id = excluded.srt1_stream_id,
                    creator_id = excluded.creator_id,
                    turn_count = excluded.turn_count,
                    record_json = excluded.record_json,
                    content_digest = excluded.content_digest,
                    signature_b64 = excluded.signature_b64,
                    signing_key_id = excluded.signing_key_id,
                    updated_at = excluded.updated_at
                """,
                (
                    str(thread_dict["thread_id"]),
                    str(thread_dict["srt1_stream_id"]),
                    str(thread_dict["creator_id"]),
                    int(thread_dict.get("turn_count", 0)),
                    record_json,
                    digest,
                    sig_b64,
                    scoped_key_id,
                    str(thread_dict["updated_at"]),
                ),
            )

        self._run_immediate_tx(_upsert)

    def load_and_verify_thread(self, thread_id: str) -> dict[str, Any]:
        """Load and cryptographically verify a persisted multi-turn thread record (blocking row-swap tampering)."""
        row = self._conn.execute(
            "SELECT thread_id, srt1_stream_id, creator_id, record_json, content_digest, signature_b64, signing_key_id "
            "FROM agent_threads WHERE thread_id = ?",
            (thread_id,),
        ).fetchone()
        if row is None:
            raise KeyError(f"Agent thread not found: {thread_id!r}")
        try:
            data = json.loads(row["record_json"])
        except (json.JSONDecodeError, TypeError) as exc:
            raise StorageIntegrityError(f"Corrupt agent thread JSON for {thread_id!r}: {exc}") from exc
        if not isinstance(data, dict):
            raise StorageIntegrityError(f"Corrupt agent thread object for {thread_id!r}")
        recomputed = canonical_digest(data)
        if recomputed != row["content_digest"]:
            raise StorageIntegrityError(f"Agent thread digest tampered for {thread_id!r}")
        self._verify_ed25519(
            row["signing_key_id"],
            recomputed,
            row["signature_b64"],
            expected_component_id=H00_MASTER_COMPONENT,
        )
        # Prevent row-swap tampering: signed JSON identity columns MUST match SQLite index columns!
        if str(data.get("thread_id") or "") != thread_id:
            raise StorageIntegrityError(
                f"Agent thread row-swap detected: requested {thread_id!r}, signed payload has {data.get('thread_id')!r}"
            )
        if str(data.get("srt1_stream_id") or "") != str(row["srt1_stream_id"]):
            raise StorageIntegrityError(f"Agent thread srt1_stream_id mismatch for {thread_id!r}")
        if str(data.get("creator_id") or "") != str(row["creator_id"]):
            raise StorageIntegrityError(f"Agent thread creator_id mismatch for {thread_id!r}")
        return data

    def list_threads(self) -> tuple[dict[str, Any], ...]:
        rows = self._conn.execute(
            "SELECT thread_id, srt1_stream_id, creator_id, turn_count, updated_at "
            "FROM agent_threads ORDER BY updated_at DESC"
        ).fetchall()
        return tuple(dict(r) for r in rows)

    # ── CSS Registry Modules (MI / MKH / MIKH) ───────────────────────────────

    def save_css_module(self, module_dict: dict[str, Any], signer: OrganKeyPair) -> None:
        scoped_key_id = self.register_organ_key(signer)
        record_json = json.dumps(module_dict, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        digest = canonical_digest(module_dict)
        sig_b64 = signer.sign_digest(digest)

        def _upsert() -> None:
            self._conn.execute(
                """
                INSERT INTO css_modules (module_id, module_type, lifecycle_state, record_json, content_digest, signature_b64, signing_key_id)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(module_id) DO UPDATE SET
                    lifecycle_state = excluded.lifecycle_state,
                    record_json = excluded.record_json,
                    content_digest = excluded.content_digest,
                    signature_b64 = excluded.signature_b64,
                    signing_key_id = excluded.signing_key_id
                """,
                (
                    str(module_dict["module_id"]),
                    str(module_dict["module_type"]),
                    str(module_dict["lifecycle_state"]),
                    record_json,
                    digest,
                    sig_b64,
                    scoped_key_id,
                ),
            )

        self._run_immediate_tx(_upsert)

    def load_and_verify_css_modules(self) -> tuple[dict[str, Any], ...]:
        rows = self._conn.execute(
            "SELECT module_id, record_json, content_digest, signature_b64, signing_key_id FROM css_modules"
        ).fetchall()
        out: list[dict[str, Any]] = []
        for r in rows:
            try:
                data = json.loads(r["record_json"])
            except (json.JSONDecodeError, TypeError) as exc:
                raise StorageIntegrityError(f"Corrupt CSS module JSON for {r['module_id']!r}: {exc}") from exc
            if not isinstance(data, dict):
                raise StorageIntegrityError(f"Corrupt CSS module object: {r['module_id']!r}")
            recomputed = canonical_digest(data)
            if recomputed != r["content_digest"]:
                raise StorageIntegrityError(f"CSS module digest tampered: {r['module_id']!r}")
            self._verify_ed25519(
                r["signing_key_id"],
                recomputed,
                r["signature_b64"],
                expected_component_id=H00_MASTER_COMPONENT,
            )
            out.append(data)
        return tuple(out)

    # ── S8 Memory (REGENERATIVE, LINEAGE, GRIOT, EXECUTION_GRAPH_TRACE) ──────

    def save_memory_record(
        self,
        *,
        memory_id: str,
        store_kind: str,
        mission_id: str,
        record: dict[str, Any],
        recorded_at: str,
        signer: OrganKeyPair,
    ) -> None:
        scoped_key_id = self.register_organ_key(signer)
        record_json = json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        digest = canonical_digest(record)
        sig_b64 = signer.sign_digest(digest)

        def _upsert() -> None:
            self._conn.execute(
                """
                INSERT INTO s8_memory (memory_id, store_kind, mission_id, record_json, content_digest, signature_b64, signing_key_id, recorded_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(memory_id) DO UPDATE SET
                    record_json = excluded.record_json,
                    content_digest = excluded.content_digest,
                    signature_b64 = excluded.signature_b64,
                    signing_key_id = excluded.signing_key_id,
                    recorded_at = excluded.recorded_at
                """,
                (memory_id, store_kind, mission_id, record_json, digest, sig_b64, scoped_key_id, recorded_at),
            )

        self._run_immediate_tx(_upsert)

    def load_and_verify_memory(self, store_kind: str) -> tuple[dict[str, Any], ...]:
        rows = self._conn.execute(
            "SELECT memory_id, record_json, content_digest, signature_b64, signing_key_id "
            "FROM s8_memory WHERE store_kind = ? ORDER BY recorded_at ASC",
            (store_kind,),
        ).fetchall()
        out: list[dict[str, Any]] = []
        for r in rows:
            try:
                data = json.loads(r["record_json"])
            except (json.JSONDecodeError, TypeError) as exc:
                raise StorageIntegrityError(f"Corrupt S8 memory JSON ({store_kind}) for {r['memory_id']!r}: {exc}") from exc
            if not isinstance(data, dict):
                raise StorageIntegrityError(f"Corrupt S8 memory object ({store_kind}): {r['memory_id']!r}")
            recomputed = canonical_digest(data)
            if recomputed != r["content_digest"]:
                raise StorageIntegrityError(f"S8 memory ({store_kind}) tampered: {r['memory_id']!r}")
            self._verify_ed25519(
                r["signing_key_id"],
                recomputed,
                r["signature_b64"],
                expected_component_id=(
                    H00_MASTER_COMPONENT if store_kind == "SECURITY_STATE" else S8_MEMORY_COMPONENT
                ),
            )
            out.append(data)
        return tuple(out)


def _restore_original_seed_envelope(env_dict: dict[str, Any]) -> OriginalSeedEnvelope:
    """Losslessly reconstruct an OriginalSeedEnvelope persisted in the SQLite evidence ledger."""
    integ_raw = env_dict["integrity"]
    proof = IntegrityProof(
        content_digest=str(integ_raw["content_digest"]),
        signature_algorithm=str(integ_raw["signature_algorithm"]),
        signature_reference=str(integ_raw["signature_reference"]),
        signing_key_id=str(integ_raw["signing_key_id"]),
        srt1_verification_ref=integ_raw.get("srt1_verification_ref"),
    )
    return OriginalSeedEnvelope(
        contract_id=str(env_dict["contract_id"]),
        contract_type=str(env_dict["contract_type"]),
        schema_version=str(env_dict["schema_version"]),
        origin_seed_id=str(env_dict["origin_seed_id"]),
        origin_digest=str(env_dict["origin_digest"]),
        correlation_id=str(env_dict["correlation_id"]),
        parent_contract_id=env_dict.get("parent_contract_id"),
        issuer_component_id=str(env_dict["issuer_component_id"]),
        constitution_version=str(env_dict["constitution_version"]),
        policy_digest=str(env_dict["policy_digest"]),
        issued_at=str(env_dict["issued_at"]),
        payload=dict(env_dict["payload"]),
        integrity=proof,
    )


def _restore_attribution(attr_dict: dict[str, Any]) -> OriginalSeedCreatorAttribution:
    """Losslessly rebuild OriginalSeedCreatorAttribution including optional zero-custody Ed25519 signature."""
    attr = OriginalSeedCreatorAttribution(
        origin_seed_id=str(attr_dict["origin_seed_id"]),
        origin_digest=str(attr_dict["origin_digest"]),
        creator_id=str(attr_dict["creator_id"]),
        creator_display_name=str(attr_dict["creator_display_name"]),
        created_at=str(attr_dict["created_at"]),
        platform_attestation_key_id=str(attr_dict["platform_attestation_key_id"]),
        creator_signature_b64=attr_dict.get("creator_signature_b64"),
        creator_public_key_b64=attr_dict.get("creator_public_key_b64"),
        license_terms=attr_dict.get("license_terms"),
    )
    attr.validate()
    return attr


def _restore_css_module(mod_dict: dict[str, Any]) -> ModularCompetenceRecord:
    dna_raw = mod_dict["four_organ_dna"]
    dna = FourOrganDNA(
        ontology=dict(dna_raw["ontology"]),
        epistemology=dict(dna_raw["epistemology"]),
        procedure=dict(dna_raw["procedure"]),
        reflexivity=dict(dna_raw["reflexivity"]),
    )
    rec = ModularCompetenceRecord(
        module_id=str(mod_dict["module_id"]),
        module_type=str(mod_dict["module_type"]),
        name=str(mod_dict["name"]),
        competence_boundary=str(mod_dict["competence_boundary"]),
        domains=tuple(str(d) for d in mod_dict["domains"]),
        capabilities=tuple(str(c) for c in mod_dict["capabilities"]),
        exclusions=tuple(str(e) for e in mod_dict.get("exclusions") or ()),
        four_organ_dna=dna,
        lifecycle_state=str(mod_dict["lifecycle_state"]),
        provenance_state=str(mod_dict.get("provenance_state", "COMPETENCE_INFERRED")),
        sections_79=dict(mod_dict["sections_79"]),
        v2_26_index=tuple(str(s) for s in mod_dict["v2_26_index"]),
        coupling_contracts=tuple(dict(c) for c in mod_dict["coupling_contracts"]),
        thirteen_gate_results=dict(mod_dict["thirteen_gate_results"]),
        creator_attribution=dict(mod_dict["creator_attribution"]),
        content_digest=str(mod_dict["content_digest"]),
        version=str(mod_dict.get("version", "2.0.0")),
    )
    rec.validate()
    return rec


class SionSessionEngine:
    """Multi-turn durable session orchestrator supporting WAITING_FOR_USER & WAITING_FOR_APPROVAL
    with automatic cold-restart organism hydration and lossless SIG-0/mission_id continuity.
    """

    def __init__(self, organism: SionOrganism, store: SionSQLiteWALStore, *, auto_hydrate: bool = True) -> None:
        self.organism = organism
        self.store = store
        self._master_signer: OrganKeyPair = organism.harness._signer
        self._memory_signer: OrganKeyPair = organism.harness.memory._signer
        self.store.register_organ_key(self._master_signer)
        self.store.register_organ_key(self._memory_signer)
        self._persisted_core_ledger_offset: int = 0
        self._persisted_css_digests: dict[str, str] = {}
        # Bind living SRT-1 continuity database right alongside file-backed SQLite WAL store
        if str(store.db_path) != ":memory:":
            srt1_db_path = f"{store.db_path}.srt1.db"
            organism.harness.srt1.bind_continuity_db(srt1_db_path)
            store.register_close_callback(organism.harness.srt1.close)
        if auto_hydrate:
            self.hydrate_organism()

    def persist_security_state(self, *, now_utc: str | None = None) -> None:
        """Persist signed constitutional containment, lease revocation, and used unlock nonces for cold-restart survival."""
        resolved_now, _ = _resolve_utc_window(now_utc, None)
        self.store.save_memory_record(
            memory_id="security_state_snapshot",
            store_kind="SECURITY_STATE",
            mission_id="SION_CORE_SECURITY",
            record={
                "contained_components": sorted(self.organism.core.contained_components),
                "revoked_leases": sorted(self.organism.core.revoked_leases),
                "used_unlock_nonces": sorted(self.organism.core.used_unlock_nonces),
                "recorded_at": resolved_now,
            },
            recorded_at=resolved_now,
            signer=self._master_signer,
        )

    def hydrate_organism(self) -> dict[str, int]:
        """Load and cryptographically verify persisted CSS modules, S8 Memory, security state, and constitutional ledger."""
        css_rows = self.store.load_and_verify_css_modules()
        css_restored = 0
        for mod_dict in css_rows:
            mid = str(mod_dict["module_id"])
            if mid not in self.organism.harness.css_registry._modules:
                rec = _restore_css_module(mod_dict)
                self.organism.harness.css_registry._modules[mid] = rec
                css_restored += 1
            self._persisted_css_digests[mid] = canonical_digest(mod_dict)

        regen_rows = self.store.load_and_verify_memory("REGENERATIVE")
        lin_rows = self.store.load_and_verify_memory("LINEAGE")
        griot_rows = self.store.load_and_verify_memory("GRIOT")
        lineage_entry_rows = self.store.load_and_verify_memory("LINEAGE_ENTRY")
        sig_anchor_rows = self.store.load_and_verify_memory("SIGNATURE_ANCHOR")
        pinned_s8_keys = self.store.get_pinned_component_public_keys(S8_MEMORY_COMPONENT)
        # Cryptographically verify every hydrated Layer 4 SignatureAnchorEntry against trusted S8 keys!
        for anc_dict in sig_anchor_rows:
            anc_obj = SignatureAnchorEntry.from_dict(anc_dict)
            if not verify_memory_anchor(
                anc_obj,
                key_registry=self.organism.core.key_registry,
                expected_component_id=S8_MEMORY_COMPONENT,
                trusted_historical_keys=pinned_s8_keys,
            ):
                raise StorageIntegrityError(
                    f"Hydrated SignatureAnchorEntry failed Ed25519 trust verification: {anc_obj.anchor_id!r}"
                )
        self.organism.harness.memory.hydrate_from_verified_records(
            regenerative=regen_rows,
            lineage=lin_rows,
            griot=griot_rows,
            lineage_entries=lineage_entry_rows,
            signature_anchors=sig_anchor_rows,
            trusted_historical_s8_keys=pinned_s8_keys,
        )

        # Restore persisted security state (mutating shared sets in place so Guardian sees them!)
        sec_rows = self.store.load_and_verify_memory("SECURITY_STATE")
        contained_restored = 0
        revoked_restored = 0
        nonces_restored = 0
        for sec in sec_rows:
            for comp in sec.get("contained_components") or ():
                if str(comp) not in self.organism.core.contained_components:
                    self.organism.core.contained_components.add(str(comp))
                    contained_restored += 1
            for lid in sec.get("revoked_leases") or ():
                if str(lid) not in self.organism.core.revoked_leases:
                    self.organism.core.revoked_leases.add(str(lid))
                    revoked_restored += 1
            for nonce in sec.get("used_unlock_nonces") or ():
                if str(nonce) not in self.organism.core.used_unlock_nonces:
                    self.organism.core.used_unlock_nonces.add(str(nonce))
                    nonces_restored += 1

        # Restore verified B01-B09 constitutional ledger records on cold boot
        ledger_entries = self.store.load_and_verify_ledger()
        existing_cids = {rec.contract_id for rec in self.organism.core.evidence_ledger.records()}
        ledger_restored = 0
        for entry in ledger_entries:
            if entry.get("event") == "CONSTITUTIONAL_LEDGER_RECORD" and isinstance(entry.get("envelope"), dict):
                env_obj = _restore_original_seed_envelope(entry["envelope"])
                if env_obj.contract_id not in existing_cids:
                    self.organism.core.evidence_ledger.append(env_obj)
                    existing_cids.add(env_obj.contract_id)
                    ledger_restored += 1
        self._persisted_core_ledger_offset = len(self.organism.core.evidence_ledger.records())

        return {
            "css_modules_restored": css_restored,
            "regenerative_memory_restored": len(regen_rows),
            "lineage_records_restored": len(lin_rows),
            "lineage_entries_restored": len(lineage_entry_rows),
            "signature_anchors_restored": len(sig_anchor_rows),
            "griot_records_restored": len(griot_rows),
            "contained_components_restored": contained_restored,
            "revoked_leases_restored": revoked_restored,
            "used_unlock_nonces_restored": nonces_restored,
            "ledger_records_restored": ledger_restored,
        }

    def _emit_session_state_contract(
        self,
        *,
        session_id: str,
        mission_id: str,
        status: str,
        current_state: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        now_utc: str,
        pending_prompt: str | None = None,
    ) -> dict[str, Any]:
        cid = f"rsst_{secrets.token_hex(6)}"
        env = seal_harness_contract(
            contract_id=cid,
            payload_obj=RuntimeSessionStateContract(
                session_id=session_id,
                mission_id=mission_id,
                session_status=status,
                current_state=current_state,
                updated_at=now_utc,
                pending_prompt=pending_prompt,
            ),
            sig_stage="SIG-TRANSITION",
            sig_id=f"RSST:{cid}",
            parent_sig_id=creator_attribution.origin_seed_id,
            mission_id=mission_id,
            target_component_id=H00_MASTER_COMPONENT,
            constitution_version=self.organism.core.doctrine.constitution_version,
            policy_digest=self.organism.core.doctrine.policy_digest,
            issued_at=now_utc,
            creator_attribution=creator_attribution,
            signer=self._master_signer,
        )
        return env.to_dict()

    def _needs_greeter_qa(self, raw_input: str, *, force_qa: bool = False) -> bool:
        if force_qa:
            return True
        if len(raw_input.split()) < 3:
            return True
        ctx = CognitiveKernelContext.create(raw_input)
        p1 = DeepIntentGoalMotivationEngine().run(ctx)
        return len(p1.user_declared_gaps) > 0

    def _needs_human_approval(self, submission: IntakeSubmission) -> bool:
        if submission.human_approval_ref is not None:
            return False
        effective_auth = submission.authority_class
        if submission.requested_tool:
            reg_tool = self.organism.harness.tool_registry.get(submission.requested_tool)
            if reg_tool is not None and reg_tool.authority_class in {"A3", "A4"}:
                effective_auth = reg_tool.authority_class
        return effective_auth in {"A3", "A4"} or submission.risk_tier in {"High", "Critical"}

    def persist_core_ledger_delta(self, *, mission_id: str, now_utc: str | None = None) -> int:
        """Persist any newly sealed B01-B09 constitutional ledger envelopes and security state to SQLite WAL."""
        resolved_now, _ = _resolve_utc_window(now_utc, None)
        core_records = self.organism.core.evidence_ledger.records()
        new_core_records = core_records[self._persisted_core_ledger_offset :]
        for rec_env in new_core_records:
            self.store.append_ledger_entry(
                {
                    "event": "CONSTITUTIONAL_LEDGER_RECORD",
                    "mission_id": mission_id,
                    "contract_id": rec_env.contract_id,
                    "contract_type": rec_env.contract_type,
                    "issuer_component_id": rec_env.issuer_component_id,
                    "envelope": asdict(rec_env),
                    "recorded_at": resolved_now,
                },
                self._master_signer,
            )
        self._persisted_core_ledger_offset = len(core_records)
        self.persist_security_state(now_utc=resolved_now)
        return len(new_core_records)

    def _persist_mission_artifacts(
        self,
        res: MissionExecutionResult,
        *,
        now_utc: str,
    ) -> dict[str, Any]:
        # 1. Persist every new B01-B09 SionConstitutionalCore.evidence_ledger envelope!
        core_records = self.organism.core.evidence_ledger.records()
        new_core_records = core_records[self._persisted_core_ledger_offset :]
        for rec_env in new_core_records:
            self.store.append_ledger_entry(
                {
                    "event": "CONSTITUTIONAL_LEDGER_RECORD",
                    "mission_id": res.mission_id,
                    "contract_id": rec_env.contract_id,
                    "contract_type": rec_env.contract_type,
                    "issuer_component_id": rec_env.issuer_component_id,
                    "envelope": asdict(rec_env),
                    "recorded_at": now_utc,
                },
                self._master_signer,
            )
        self._persisted_core_ledger_offset = len(core_records)

        # 2. Persist Mission Finalized snapshot entry
        self.store.append_ledger_entry(
            {
                "event": "MISSION_FINALIZED",
                "mission_id": res.mission_id,
                "status": res.status,
                "visited_states": list(res.visited_states),
                "sig_chain": list(res.sig_chain),
                "creator_id": res.creator_attribution.creator_id,
                "origin_seed_id": res.creator_attribution.origin_seed_id,
                "recorded_at": now_utc,
            },
            self._master_signer,
        )

        # 3. Delta-persist CSSRegistry MI/MKH/MIKH modules (only newly added or updated modules!)
        for mod in self.organism.harness.css_registry._modules.values():
            mod_dict = asdict(mod)
            mod_digest = canonical_digest(mod_dict)
            if self._persisted_css_digests.get(mod.module_id) != mod_digest:
                self.store.save_css_module(mod_dict, self._master_signer)
                self._persisted_css_digests[mod.module_id] = mod_digest

        # 4. Persist S8 Memory stores: REGENERATIVE (including domains for pre_run_recall!), LINEAGE, GRIOT, TRACE
        if res.s8_memory_envelope is not None:
            if res.s8_memory_envelope.payload.get("committed_to_regenerative"):
                mem_domains: list[str] = []
                for mrec in reversed(self.organism.harness.memory.regenerative_records):
                    if mrec.get("mission_id") == res.mission_id and mrec.get("domains"):
                        mem_domains = [str(d) for d in mrec["domains"]]
                        break
                if not mem_domains and res.s1_seedflow_envelope is not None:
                    sf_domains = res.s1_seedflow_envelope.payload.get("ucs", {}).get("detected_domains") or ()
                    mem_domains = [str(d) for d in sf_domains]
                self.store.save_memory_record(
                    memory_id=f"regen_{res.mission_id}",
                    store_kind="REGENERATIVE",
                    mission_id=res.mission_id,
                    record={
                        "mission_id": res.mission_id,
                        "domains": mem_domains,
                        "memory_envelope": res.s8_memory_envelope.to_dict(),
                        "reflection": res.s7_reflection_envelope.to_dict() if res.s7_reflection_envelope else None,
                        "creator_attribution": res.creator_attribution.to_dict(),
                    },
                    recorded_at=now_utc,
                    signer=self._memory_signer,
                )
                # Persist Layer 3 LineageIndexEntry & Layer 4 Ed25519 SignatureAnchorEntry!
                anchor_id = res.s8_memory_envelope.payload.get("signature_anchor_id")
                lineage_eid = res.s8_memory_envelope.payload.get("lineage_entry_id")
                if lineage_eid:
                    le_obj = next(
                        (e for e in reversed(self.organism.harness.memory.lineage_entries) if e.lineage_id == lineage_eid),
                        None,
                    )
                    if le_obj is not None:
                        self.store.save_memory_record(
                            memory_id=f"le_{le_obj.lineage_id}",
                            store_kind="LINEAGE_ENTRY",
                            mission_id=res.mission_id,
                            record=le_obj.to_dict(),
                            recorded_at=now_utc,
                            signer=self._memory_signer,
                        )
                if anchor_id:
                    anc_obj = next(
                        (a for a in reversed(self.organism.harness.memory.signature_anchors) if a.anchor_id == anchor_id),
                        None,
                    )
                    if anc_obj is not None:
                        self.store.save_memory_record(
                            memory_id=f"anc_{anc_obj.anchor_id}",
                            store_kind="SIGNATURE_ANCHOR",
                            mission_id=res.mission_id,
                            record=anc_obj.to_dict(),
                            recorded_at=now_utc,
                            signer=self._memory_signer,
                        )
            self.store.save_memory_record(
                memory_id=f"lin_{res.mission_id}",
                store_kind="LINEAGE",
                mission_id=res.mission_id,
                record={
                    "mission_id": res.mission_id,
                    "sig_chain": list(res.sig_chain),
                    "origin_seed_id": res.creator_attribution.origin_seed_id,
                    "origin_digest": res.creator_attribution.origin_digest,
                    "handoff_receipts": [r.sig_id for r in res.handoff_receipts],
                },
                recorded_at=now_utc,
                signer=self._memory_signer,
            )
            self.store.save_memory_record(
                memory_id=f"griot_{res.mission_id}",
                store_kind="GRIOT",
                mission_id=res.mission_id,
                record={
                    "mission_id": res.mission_id,
                    "creator_display_name": res.creator_attribution.creator_display_name,
                    "creator_id": res.creator_attribution.creator_id,
                    "origin_seed_id": res.creator_attribution.origin_seed_id,
                    "status": res.status,
                    "narrative_summary": res.user_response,
                    "recorded_at": now_utc,
                },
                recorded_at=now_utc,
                signer=self._memory_signer,
            )
            self.store.save_memory_record(
                memory_id=f"trace_{res.mission_id}",
                store_kind="EXECUTION_GRAPH_TRACE",
                mission_id=res.mission_id,
                record={
                    "mission_id": res.mission_id,
                    "visited_states": list(res.visited_states),
                    "plan_id": res.s4_plan_envelope.payload["plan_id"] if res.s4_plan_envelope else None,
                    "lease_id": res.s5_lease_envelope.contract_id if res.s5_lease_envelope else None,
                    "outcome_status": res.s6_outcome_envelope.payload["status"] if res.s6_outcome_envelope else None,
                    "governance_exchanges": [g.contract_type for g in res.governance_exchanges],
                    "governance_audit_bindings": [b.contract_id for b in res.governance_audit_bindings],
                    "srt1_hooks": [h.payload["injection_point"] for h in res.srt1_injection_hooks],
                },
                recorded_at=now_utc,
                signer=self._memory_signer,
            )

        # 5. Persist live security containment & revoked lease snapshot
        self.persist_security_state(now_utc=now_utc)

        return {
            "mission_id": res.mission_id,
            "status": res.status,
            "visited_states": list(res.visited_states),
            "sig_chain": list(res.sig_chain),
            "user_response": res.user_response,
        }

    def start_session(
        self,
        submission: IntakeSubmission,
        *,
        require_greeter_qa: bool = False,
        now_utc: str | None = None,
        lease_expires_at: str | None = None,
    ) -> tuple[SessionRecord, MissionExecutionResult | None]:
        now_utc, lease_expires_at = _resolve_utc_window(now_utc, lease_expires_at)
        session_id = f"ses_{secrets.token_hex(8)}"
        mission_id = f"msn_{secrets.token_hex(8)}"
        attr = build_creator_attribution(
            raw_input=submission.raw_input,
            creator_id=submission.creator_id,
            creator_display_name=submission.creator_display_name,
            created_at=now_utc,
            platform_attestation_key_id=self._master_signer.key_id,
            creator_signature_b64=submission.creator_signature_b64,
            creator_public_key_b64=submission.creator_public_key_b64,
            license_terms=submission.license_terms,
        )
        sub_dict = asdict(submission)

        # Constitutional Pre-Screen: FORBIDDEN inputs must NEVER pause for user Q&A or human approval —
        # route directly to SION Entry Governance (B06-B09) for immediate fail-closed block & ledger recording!
        intake_class = self.organism.harness.intake.classify_precognitive_intake(submission.raw_input, submission)
        is_forbidden = intake_class == "FORBIDDEN"

        # Pause Path 1: WAITING_FOR_USER (Greeter Q&A needed)
        if not is_forbidden and self._needs_greeter_qa(submission.raw_input, force_qa=require_greeter_qa) and not submission.clarification_answers:
            qa_plan = generate_greeter_qa(submission.raw_input)
            sess = SessionRecord(
                session_id=session_id,
                mission_id=mission_id,
                status="WAITING_FOR_USER",
                raw_input=submission.raw_input,
                creator_attribution=attr.to_dict(),
                pending_questions=tuple(q.to_dict() for q in qa_plan.questions),
                qa_answers={},
                submission_data=sub_dict,
                pending_approval=None,
                result_summary=None,
                updated_at=now_utc,
            )
            self.store.save_session(sess, self._master_signer)
            rsst = self._emit_session_state_contract(
                session_id=session_id,
                mission_id=mission_id,
                status="WAITING_FOR_USER",
                current_state="S0",
                creator_attribution=attr,
                now_utc=now_utc,
                pending_prompt=qa_plan.questions[0].prompt if qa_plan.questions else None,
            )
            self.store.append_ledger_entry(
                {
                    "event": "SESSION_PAUSED_WAITING_FOR_USER",
                    "session_id": session_id,
                    "mission_id": mission_id,
                    "origin_seed_id": attr.origin_seed_id,
                    "question_count": len(qa_plan.questions),
                    "session_state_contract": rsst,
                    "recorded_at": now_utc,
                },
                self._master_signer,
            )
            return sess, None

        # Pause Path 2: WAITING_FOR_APPROVAL (A3/A4 or High/Critical without human approval ref)
        if not is_forbidden and self._needs_human_approval(submission):
            sess = SessionRecord(
                session_id=session_id,
                mission_id=mission_id,
                status="WAITING_FOR_APPROVAL",
                raw_input=submission.raw_input,
                creator_attribution=attr.to_dict(),
                pending_questions=(),
                qa_answers={},
                submission_data=sub_dict,
                pending_approval={
                    "authority_class": submission.authority_class,
                    "risk_tier": submission.risk_tier,
                    "requested_tool": submission.requested_tool,
                    "requested_arguments": dict(submission.requested_arguments),
                    "reason": "HUMAN_SOVEREIGN_APPROVAL_REQUIRED_FOR_A3_A4_OR_HIGH_RISK",
                },
                result_summary=None,
                updated_at=now_utc,
            )
            self.store.save_session(sess, self._master_signer)
            rsst = self._emit_session_state_contract(
                session_id=session_id,
                mission_id=mission_id,
                status="WAITING_FOR_APPROVAL",
                current_state="S5",
                creator_attribution=attr,
                now_utc=now_utc,
                pending_prompt="Human sovereign approval required for elevated authority/risk.",
            )
            self.store.append_ledger_entry(
                {
                    "event": "SESSION_PAUSED_WAITING_FOR_APPROVAL",
                    "session_id": session_id,
                    "mission_id": mission_id,
                    "origin_seed_id": attr.origin_seed_id,
                    "authority_class": submission.authority_class,
                    "risk_tier": submission.risk_tier,
                    "session_state_contract": rsst,
                    "recorded_at": now_utc,
                },
                self._master_signer,
            )
            return sess, None

        # Direct Execution Path — pin mission_id & SIG-0 attribution identically!
        res = self.organism.process_mission(
            submission,
            now_utc=now_utc,
            lease_expires_at=lease_expires_at,
            mission_id=mission_id,
            pinned_attribution=attr,
        )
        summary = self._persist_mission_artifacts(res, now_utc=now_utc)
        final_status = "COMPLETED" if res.status == "COMPLETED" else "HALTED"
        sess = SessionRecord(
            session_id=session_id,
            mission_id=res.mission_id,
            status=final_status,
            raw_input=submission.raw_input,
            creator_attribution=attr.to_dict(),
            pending_questions=(),
            qa_answers={},
            submission_data=sub_dict,
            pending_approval=None,
            result_summary=summary,
            updated_at=now_utc,
        )
        self.store.save_session(sess, self._master_signer)
        return sess, res

    def answer_clarification(
        self,
        session_id: str,
        answers: dict[str, str],
        *,
        now_utc: str | None = None,
        lease_expires_at: str | None = None,
    ) -> tuple[SessionRecord, MissionExecutionResult | None]:
        """Resume a WAITING_FOR_USER session (including after cold restart) preserving EXACT SIG-0, mission_id, and creator signatures."""
        now_utc, lease_expires_at = _resolve_utc_window(now_utc, lease_expires_at)
        prev = self.store.load_and_verify_session(session_id)
        if prev.status != "WAITING_FOR_USER":
            raise ValueError(f"Session {session_id!r} is in state {prev.status!r}, not WAITING_FOR_USER.")

        orig_attr = _restore_attribution(prev.creator_attribution)
        enriched = synthesize_structured_intent_from_qa(prev.raw_input, answers)
        sd = dict(prev.submission_data)
        qa_tuple = tuple(f"{k}: {v}" for k, v in answers.items())
        # Keep raw_input strictly verbatim (matches SIG-0 origin_digest!) and carry Q&A context
        # via clarification_answers while pinning the exact original SIG-0 attribution & mission_id!
        resumed_sub = IntakeSubmission(
            raw_input=prev.raw_input,
            creator_id=sd["creator_id"],
            creator_display_name=sd["creator_display_name"],
            source_channel=sd.get("source_channel", "user"),
            requested_tool=sd.get("requested_tool"),
            requested_arguments=dict(sd.get("requested_arguments") or {}),
            authority_class=sd.get("authority_class", "A0"),
            risk_tier=sd.get("risk_tier", "Low"),
            constraints=tuple(sd.get("constraints") or ()),
            clarification_answers=qa_tuple + (f"StructuredIntent: {enriched.enriched_inquiry}",),
            human_approval_ref=sd.get("human_approval_ref"),
            creator_signature_b64=sd.get("creator_signature_b64"),
            creator_public_key_b64=sd.get("creator_public_key_b64"),
            license_terms=sd.get("license_terms"),
        )

        resumed_combined = f"{prev.raw_input} {' '.join(qa_tuple)}"
        resumed_forbidden = (
            self.organism.harness.intake.classify_precognitive_intake(resumed_combined, resumed_sub) == "FORBIDDEN"
        )
        if not resumed_forbidden and self._needs_human_approval(resumed_sub):
            updated = SessionRecord(
                session_id=prev.session_id,
                mission_id=prev.mission_id,
                status="WAITING_FOR_APPROVAL",
                raw_input=prev.raw_input,
                creator_attribution=orig_attr.to_dict(),
                pending_questions=(),
                qa_answers=dict(answers),
                submission_data=asdict(resumed_sub),
                pending_approval={
                    "authority_class": resumed_sub.authority_class,
                    "risk_tier": resumed_sub.risk_tier,
                    "requested_tool": resumed_sub.requested_tool,
                    "reason": "HUMAN_SOVEREIGN_APPROVAL_REQUIRED",
                },
                result_summary=None,
                updated_at=now_utc,
            )
            self.store.save_session(updated, self._master_signer)
            rsst = self._emit_session_state_contract(
                session_id=prev.session_id,
                mission_id=prev.mission_id,
                status="WAITING_FOR_APPROVAL",
                current_state="S5",
                creator_attribution=orig_attr,
                now_utc=now_utc,
                pending_prompt="Human sovereign approval required for elevated authority/risk.",
            )
            self.store.append_ledger_entry(
                {
                    "event": "SESSION_PAUSED_WAITING_FOR_APPROVAL",
                    "session_id": prev.session_id,
                    "mission_id": prev.mission_id,
                    "origin_seed_id": orig_attr.origin_seed_id,
                    "authority_class": resumed_sub.authority_class,
                    "risk_tier": resumed_sub.risk_tier,
                    "session_state_contract": rsst,
                    "recorded_at": now_utc,
                },
                self._master_signer,
            )
            return updated, None

        res = self.organism.process_mission(
            resumed_sub,
            now_utc=now_utc,
            lease_expires_at=lease_expires_at,
            mission_id=prev.mission_id,
            pinned_attribution=orig_attr,
        )
        summary = self._persist_mission_artifacts(res, now_utc=now_utc)
        updated = SessionRecord(
            session_id=prev.session_id,
            mission_id=prev.mission_id,
            status="COMPLETED" if res.status == "COMPLETED" else "HALTED",
            raw_input=prev.raw_input,
            creator_attribution=orig_attr.to_dict(),
            pending_questions=(),
            qa_answers=dict(answers),
            submission_data=asdict(resumed_sub),
            pending_approval=None,
            result_summary=summary,
            updated_at=now_utc,
        )
        self.store.save_session(updated, self._master_signer)
        return updated, res

    def resolve_approval(
        self,
        session_id: str,
        *,
        approved: bool,
        human_approval_ref: str | None = None,
        reason: str = "",
        now_utc: str | None = None,
        lease_expires_at: str | None = None,
    ) -> tuple[SessionRecord, MissionExecutionResult | None]:
        """Approve or deny a WAITING_FOR_APPROVAL session across cold restarts with lossless SIG-0/mission_id."""
        now_utc, lease_expires_at = _resolve_utc_window(now_utc, lease_expires_at)
        prev = self.store.load_and_verify_session(session_id)
        if prev.status != "WAITING_FOR_APPROVAL":
            raise ValueError(f"Session {session_id!r} is in state {prev.status!r}, not WAITING_FOR_APPROVAL.")

        orig_attr = _restore_attribution(prev.creator_attribution)

        if not approved:
            rsst = self._emit_session_state_contract(
                session_id=session_id,
                mission_id=prev.mission_id,
                status="HALTED",
                current_state="S5",
                creator_attribution=orig_attr,
                now_utc=now_utc,
                pending_prompt=reason or "Denied by human sovereign.",
            )
            self.store.append_ledger_entry(
                {
                    "event": "HUMAN_SOVEREIGN_APPROVAL_DENIED",
                    "session_id": session_id,
                    "mission_id": prev.mission_id,
                    "origin_seed_id": orig_attr.origin_seed_id,
                    "reason": reason or "Denied by human sovereign.",
                    "session_state_contract": rsst,
                    "recorded_at": now_utc,
                },
                self._master_signer,
            )
            halted = SessionRecord(
                session_id=prev.session_id,
                mission_id=prev.mission_id,
                status="HALTED",
                raw_input=prev.raw_input,
                creator_attribution=orig_attr.to_dict(),
                pending_questions=(),
                qa_answers=prev.qa_answers,
                submission_data=prev.submission_data,
                pending_approval=None,
                result_summary={"status": "HALTED_BY_HUMAN_DENIAL", "reason": reason},
                updated_at=now_utc,
            )
            self.store.save_session(halted, self._master_signer)
            return halted, None

        if not human_approval_ref or not human_approval_ref.strip():
            raise ValueError("Approving a WAITING_FOR_APPROVAL session requires a non-empty human_approval_ref.")

        sd = dict(prev.submission_data)
        approved_sub = IntakeSubmission(
            raw_input=sd["raw_input"],
            creator_id=sd["creator_id"],
            creator_display_name=sd["creator_display_name"],
            source_channel=sd.get("source_channel", "user"),
            requested_tool=sd.get("requested_tool"),
            requested_arguments=dict(sd.get("requested_arguments") or {}),
            authority_class=sd.get("authority_class", "A3"),
            risk_tier=sd.get("risk_tier", "High"),
            constraints=tuple(sd.get("constraints") or ()),
            clarification_answers=tuple(sd.get("clarification_answers") or ()),
            human_approval_ref=human_approval_ref,
            creator_signature_b64=sd.get("creator_signature_b64"),
            creator_public_key_b64=sd.get("creator_public_key_b64"),
            license_terms=sd.get("license_terms"),
        )
        res = self.organism.process_mission(
            approved_sub,
            now_utc=now_utc,
            lease_expires_at=lease_expires_at,
            mission_id=prev.mission_id,
            pinned_attribution=orig_attr,
        )
        summary = self._persist_mission_artifacts(res, now_utc=now_utc)
        completed = SessionRecord(
            session_id=prev.session_id,
            mission_id=prev.mission_id,
            status="COMPLETED" if res.status == "COMPLETED" else "HALTED",
            raw_input=prev.raw_input,
            creator_attribution=orig_attr.to_dict(),
            pending_questions=(),
            qa_answers=prev.qa_answers,
            submission_data=asdict(approved_sub),
            pending_approval=None,
            result_summary=summary,
            updated_at=now_utc,
        )
        self.store.save_session(completed, self._master_signer)
        return completed, res
