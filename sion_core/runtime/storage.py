"""Stage B10.6 (FORGE C3) — Durable SQLite WAL Persistence & Multi-Turn SessionEngine.

Persists and cryptographically verifies on cold read-back:
  1. Organ Public Keys (for offline/cold-restart Ed25519 signature verification)
  2. AppendOnlyEvidenceLedger (hash-chained + Ed25519 signed; tamper fails closed)
  3. SessionEngine state (WAITING_FOR_USER, WAITING_FOR_APPROVAL, COMPLETED, HALTED)
  4. CSSRegistry MI / MKH / MIKH ModularCompetenceRecord entries
  5. S8 Memory stores (REGENERATIVE, LINEAGE, GRIOT, plus EXECUTION_GRAPH_TRACE)
"""
from __future__ import annotations

import base64
import json
import secrets
import sqlite3
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from sion_core.crypto import OrganKeyPair, canonical_digest
from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contracts import H00_MASTER_COMPONENT, S8_MEMORY_COMPONENT
from sion_core.runtime.master_harness import IntakeSubmission, MissionExecutionResult, SionOrganism
from sion_core.runtime.seedflow_greeter import generate_greeter_qa, synthesize_structured_intent_from_qa
from sion_core.runtime.seedflow_kernel import CognitiveKernelContext
from sion_core.runtime.seedflow_p1_intent import DeepIntentGoalMotivationEngine


class StorageIntegrityError(RuntimeError):
    """Raised when SQLite durable storage fails SHA-256 chain or Ed25519 signature verification."""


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
    """SQLite WAL durable backing store with Ed25519 & SHA-256 verification on read-back."""

    def __init__(self, db_path: str | Path) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self.db_path))
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL;")
        self._conn.execute("PRAGMA foreign_keys=ON;")
        self._conn.execute("PRAGMA synchronous=FULL;")
        mode_row = self._conn.execute("PRAGMA journal_mode;").fetchone()
        self.journal_mode: str = str(mode_row[0]) if mode_row else "unknown"
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS organ_public_keys (
                key_id TEXT PRIMARY KEY,
                component_id TEXT NOT NULL,
                public_key_b64 TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS evidence_ledger (
                seq_no INTEGER PRIMARY KEY AUTOINCREMENT,
                prev_digest TEXT NOT NULL,
                entry_digest TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                signature_b64 TEXT NOT NULL,
                signing_key_id TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                mission_id TEXT NOT NULL,
                status TEXT NOT NULL,
                record_json TEXT NOT NULL,
                content_digest TEXT NOT NULL,
                signature_b64 TEXT NOT NULL,
                signing_key_id TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS css_modules (
                module_id TEXT PRIMARY KEY,
                module_type TEXT NOT NULL,
                lifecycle_state TEXT NOT NULL,
                record_json TEXT NOT NULL,
                content_digest TEXT NOT NULL,
                signature_b64 TEXT NOT NULL,
                signing_key_id TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS s8_memory (
                memory_id TEXT PRIMARY KEY,
                store_kind TEXT NOT NULL,
                mission_id TEXT NOT NULL,
                record_json TEXT NOT NULL,
                content_digest TEXT NOT NULL,
                signature_b64 TEXT NOT NULL,
                signing_key_id TEXT NOT NULL,
                recorded_at TEXT NOT NULL
            );
            """
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def _scoped_key_id(self, signer: OrganKeyPair) -> str:
        fp = canonical_digest({"component_id": signer.component_id, "pk": signer.public_key_b64})[:12]
        return f"{signer.key_id}#{fp}"

    def register_organ_key(self, signer: OrganKeyPair) -> str:
        """Persist an organ's public verification key indexed by cryptographic fingerprint (NEVER private keys!)."""
        scoped_id = self._scoped_key_id(signer)
        existing = self._conn.execute(
            "SELECT public_key_b64 FROM organ_public_keys WHERE key_id = ?",
            (scoped_id,),
        ).fetchone()
        if existing is None:
            self._conn.execute(
                "INSERT INTO organ_public_keys (key_id, component_id, public_key_b64) VALUES (?, ?, ?)",
                (scoped_id, signer.component_id, signer.public_key_b64),
            )
            self._conn.commit()
        return scoped_id

    def _verify_ed25519(self, key_id: str, hex_digest: str, signature_b64: str) -> None:
        row = self._conn.execute(
            "SELECT public_key_b64 FROM organ_public_keys WHERE key_id = ?",
            (key_id,),
        ).fetchone()
        if row is None:
            raise StorageIntegrityError(f"Unknown signing_key_id in durable store: {key_id!r}")
        try:
            pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(row["public_key_b64"]))
            pub.verify(base64.b64decode(signature_b64), hex_digest.encode("ascii"))
        except (InvalidSignature, ValueError) as exc:
            raise StorageIntegrityError(f"Ed25519 verification failed for key {key_id!r}: {exc}") from exc

    # ── Evidence Ledger (Append-Only Hash-Chained + Signed) ──────────────────

    def append_ledger_entry(self, payload: dict[str, Any], signer: OrganKeyPair) -> str:
        scoped_key_id = self.register_organ_key(signer)
        row = self._conn.execute(
            "SELECT entry_digest FROM evidence_ledger ORDER BY seq_no DESC LIMIT 1"
        ).fetchone()
        prev_digest = str(row["entry_digest"]) if row else "0" * 64
        payload_json = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        entry_digest = canonical_digest({"prev_digest": prev_digest, "payload": payload})
        sig_b64 = signer.sign_digest(entry_digest)
        self._conn.execute(
            """
            INSERT INTO evidence_ledger (prev_digest, entry_digest, payload_json, signature_b64, signing_key_id)
            VALUES (?, ?, ?, ?, ?)
            """,
            (prev_digest, entry_digest, payload_json, sig_b64, scoped_key_id),
        )
        self._conn.commit()
        return entry_digest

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
            except json.JSONDecodeError as exc:
                raise StorageIntegrityError(f"Corrupt ledger JSON at seq_no={r['seq_no']}: {exc}") from exc
            recomputed = canonical_digest({"prev_digest": expected_prev, "payload": payload})
            if recomputed != r["entry_digest"]:
                raise StorageIntegrityError(f"Ledger digest mismatch at seq_no={r['seq_no']}")
            self._verify_ed25519(r["signing_key_id"], recomputed, r["signature_b64"])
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
        self._conn.commit()

    def load_and_verify_session(self, session_id: str) -> SessionRecord:
        row = self._conn.execute(
            "SELECT record_json, content_digest, signature_b64, signing_key_id FROM sessions WHERE session_id = ?",
            (session_id,),
        ).fetchone()
        if row is None:
            raise KeyError(f"Session not found: {session_id!r}")
        data = json.loads(row["record_json"])
        recomputed = canonical_digest(data)
        if recomputed != row["content_digest"]:
            raise StorageIntegrityError(f"Session digest tampered for {session_id!r}")
        self._verify_ed25519(row["signing_key_id"], recomputed, row["signature_b64"])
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

    def list_sessions(self) -> tuple[dict[str, Any], ...]:
        rows = self._conn.execute(
            "SELECT session_id, mission_id, status, updated_at FROM sessions ORDER BY updated_at DESC"
        ).fetchall()
        return tuple(dict(r) for r in rows)

    # ── CSS Registry Modules (MI / MKH / MIKH) ───────────────────────────────

    def save_css_module(self, module_dict: dict[str, Any], signer: OrganKeyPair) -> None:
        scoped_key_id = self.register_organ_key(signer)
        record_json = json.dumps(module_dict, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        digest = canonical_digest(module_dict)
        sig_b64 = signer.sign_digest(digest)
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
        self._conn.commit()

    def load_and_verify_css_modules(self) -> tuple[dict[str, Any], ...]:
        rows = self._conn.execute(
            "SELECT module_id, record_json, content_digest, signature_b64, signing_key_id FROM css_modules"
        ).fetchall()
        out: list[dict[str, Any]] = []
        for r in rows:
            data = json.loads(r["record_json"])
            recomputed = canonical_digest(data)
            if recomputed != r["content_digest"]:
                raise StorageIntegrityError(f"CSS module digest tampered: {r['module_id']!r}")
            self._verify_ed25519(r["signing_key_id"], recomputed, r["signature_b64"])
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
        self._conn.commit()

    def load_and_verify_memory(self, store_kind: str) -> tuple[dict[str, Any], ...]:
        rows = self._conn.execute(
            "SELECT memory_id, record_json, content_digest, signature_b64, signing_key_id "
            "FROM s8_memory WHERE store_kind = ? ORDER BY recorded_at ASC",
            (store_kind,),
        ).fetchall()
        out: list[dict[str, Any]] = []
        for r in rows:
            data = json.loads(r["record_json"])
            recomputed = canonical_digest(data)
            if recomputed != r["content_digest"]:
                raise StorageIntegrityError(f"S8 memory ({store_kind}) tampered: {r['memory_id']!r}")
            self._verify_ed25519(r["signing_key_id"], recomputed, r["signature_b64"])
            out.append(data)
        return tuple(out)


class SionSessionEngine:
    """Multi-turn durable session orchestrator supporting WAITING_FOR_USER & WAITING_FOR_APPROVAL across cold restarts."""

    def __init__(self, organism: SionOrganism, store: SionSQLiteWALStore) -> None:
        self.organism = organism
        self.store = store
        self._master_signer = organism.harness._organ_keys[H00_MASTER_COMPONENT]
        self._memory_signer = organism.harness._organ_keys[S8_MEMORY_COMPONENT]
        self.store.register_organ_key(self._master_signer)
        self.store.register_organ_key(self._memory_signer)

    def _needs_greeter_qa(self, raw_input: str, *, force_qa: bool = False) -> bool:
        if force_qa:
            return True
        if len(raw_input.split()) < 3:
            return True
        ctx = CognitiveKernelContext.create(raw_input)
        p1 = DeepIntentGoalMotivationEngine().run(ctx)
        return len(p1.user_declared_gaps) > 0

    def _needs_human_approval(self, submission: IntakeSubmission) -> bool:
        return (
            submission.human_approval_ref is None
            and (submission.authority_class in {"A3", "A4"} or submission.risk_tier in {"High", "Critical"})
        )

    def _persist_mission_artifacts(
        self,
        res: MissionExecutionResult,
        *,
        now_utc: str,
    ) -> dict[str, Any]:
        # 1. Persist AppendOnlyEvidenceLedger snapshot entry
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

        # 2. Persist CSSRegistry MI/MKH/MIKH modules (including constructed candidates)
        for mod in self.organism.harness.css_registry._modules.values():
            self.store.save_css_module(asdict(mod), self._master_signer)

        # 3. Persist S8 Memory stores: REGENERATIVE, LINEAGE, GRIOT, and EXECUTION_GRAPH_TRACE
        if res.s8_memory_envelope is not None:
            self.store.save_memory_record(
                memory_id=f"regen_{res.mission_id}",
                store_kind="REGENERATIVE",
                mission_id=res.mission_id,
                record={
                    "mission_id": res.mission_id,
                    "memory_envelope": res.s8_memory_envelope.to_dict(),
                    "reflection": res.s7_reflection_envelope.to_dict() if res.s7_reflection_envelope else None,
                    "creator_attribution": res.creator_attribution.to_dict(),
                },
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
                    "srt1_hooks": [h.payload["injection_point"] for h in res.srt1_injection_hooks],
                },
                recorded_at=now_utc,
                signer=self._memory_signer,
            )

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
        now_utc: str = "2026-12-14T20:00:00Z",
        lease_expires_at: str = "2026-12-14T21:00:00Z",
    ) -> tuple[SessionRecord, MissionExecutionResult | None]:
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

        # Pause Path 1: WAITING_FOR_USER (Greeter Q&A needed)
        if self._needs_greeter_qa(submission.raw_input, force_qa=require_greeter_qa) and not submission.clarification_answers:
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
            self.store.append_ledger_entry(
                {
                    "event": "SESSION_PAUSED_WAITING_FOR_USER",
                    "session_id": session_id,
                    "origin_seed_id": attr.origin_seed_id,
                    "question_count": len(qa_plan.questions),
                    "recorded_at": now_utc,
                },
                self._master_signer,
            )
            return sess, None

        # Pause Path 2: WAITING_FOR_APPROVAL (A3/A4 or High/Critical without human approval ref)
        if self._needs_human_approval(submission):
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
            self.store.append_ledger_entry(
                {
                    "event": "SESSION_PAUSED_WAITING_FOR_APPROVAL",
                    "session_id": session_id,
                    "origin_seed_id": attr.origin_seed_id,
                    "authority_class": submission.authority_class,
                    "risk_tier": submission.risk_tier,
                    "recorded_at": now_utc,
                },
                self._master_signer,
            )
            return sess, None

        # Direct Execution Path
        res = self.organism.process_mission(submission, now_utc=now_utc, lease_expires_at=lease_expires_at)
        summary = self._persist_mission_artifacts(res, now_utc=now_utc)
        sess = SessionRecord(
            session_id=session_id,
            mission_id=res.mission_id,
            status="COMPLETED" if res.status == "COMPLETED" else "HALTED",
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
        now_utc: str = "2026-12-14T20:10:00Z",
        lease_expires_at: str = "2026-12-14T21:10:00Z",
    ) -> tuple[SessionRecord, MissionExecutionResult | None]:
        """Resume a WAITING_FOR_USER session (including after cold restart) preserving SIG-0 attribution."""
        prev = self.store.load_and_verify_session(session_id)
        if prev.status != "WAITING_FOR_USER":
            raise ValueError(f"Session {session_id!r} is in state {prev.status!r}, not WAITING_FOR_USER.")

        enriched = synthesize_structured_intent_from_qa(prev.raw_input, answers)
        sd = dict(prev.submission_data)
        resumed_sub = IntakeSubmission(
            raw_input=enriched.enriched_inquiry,
            creator_id=sd["creator_id"],
            creator_display_name=sd["creator_display_name"],
            source_channel=sd.get("source_channel", "user"),
            requested_tool=sd.get("requested_tool"),
            requested_arguments=dict(sd.get("requested_arguments") or {}),
            authority_class=sd.get("authority_class", "A0"),
            risk_tier=sd.get("risk_tier", "Low"),
            constraints=tuple(sd.get("constraints") or ()),
            clarification_answers=tuple(f"{k}: {v}" for k, v in answers.items()),
            human_approval_ref=sd.get("human_approval_ref"),
            license_terms=sd.get("license_terms"),
        )

        if self._needs_human_approval(resumed_sub):
            updated = SessionRecord(
                session_id=prev.session_id,
                mission_id=prev.mission_id,
                status="WAITING_FOR_APPROVAL",
                raw_input=prev.raw_input,
                creator_attribution=prev.creator_attribution,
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
            return updated, None

        res = self.organism.process_mission(resumed_sub, now_utc=now_utc, lease_expires_at=lease_expires_at)
        summary = self._persist_mission_artifacts(res, now_utc=now_utc)
        updated = SessionRecord(
            session_id=prev.session_id,
            mission_id=res.mission_id,
            status="COMPLETED" if res.status == "COMPLETED" else "HALTED",
            raw_input=prev.raw_input,
            creator_attribution=prev.creator_attribution,  # Preserves original SIG-0 origin_seed_id!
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
        now_utc: str = "2026-12-14T20:20:00Z",
        lease_expires_at: str = "2026-12-14T21:20:00Z",
    ) -> tuple[SessionRecord, MissionExecutionResult | None]:
        """Approve or deny a WAITING_FOR_APPROVAL session across cold restarts."""
        prev = self.store.load_and_verify_session(session_id)
        if prev.status != "WAITING_FOR_APPROVAL":
            raise ValueError(f"Session {session_id!r} is in state {prev.status!r}, not WAITING_FOR_APPROVAL.")

        if not approved:
            self.store.append_ledger_entry(
                {
                    "event": "HUMAN_SOVEREIGN_APPROVAL_DENIED",
                    "session_id": session_id,
                    "origin_seed_id": prev.creator_attribution["origin_seed_id"],
                    "reason": reason or "Denied by human sovereign.",
                    "recorded_at": now_utc,
                },
                self._master_signer,
            )
            halted = SessionRecord(
                session_id=prev.session_id,
                mission_id=prev.mission_id,
                status="HALTED",
                raw_input=prev.raw_input,
                creator_attribution=prev.creator_attribution,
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
            license_terms=sd.get("license_terms"),
        )
        res = self.organism.process_mission(approved_sub, now_utc=now_utc, lease_expires_at=lease_expires_at)
        summary = self._persist_mission_artifacts(res, now_utc=now_utc)
        completed = SessionRecord(
            session_id=prev.session_id,
            mission_id=res.mission_id,
            status="COMPLETED" if res.status == "COMPLETED" else "HALTED",
            raw_input=prev.raw_input,
            creator_attribution=prev.creator_attribution,
            pending_questions=(),
            qa_answers=prev.qa_answers,
            submission_data=asdict(approved_sub),
            pending_approval=None,
            result_summary=summary,
            updated_at=now_utc,
        )
        self.store.save_session(completed, self._master_signer)
        return completed, res
