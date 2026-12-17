"""Phase 5 — SION Live Interactive Session Loop (`SionInteractiveLoop`).

Provides a clean, durable, turn-by-turn human-in-the-loop interface over SION's full
constitutional runtime (`S0..S8`, Greeter Q&A, A3/A4 sovereign approval gates, living
SRT-1 continuity, 4-Layer Memory Pyramid, H05 CSS Registry context packets, and H07
multi-turn specialist consultation).
"""
from __future__ import annotations

import secrets
from datetime import datetime, timedelta, timezone
from typing import Any, Callable

from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contracts import H05_CSS_REGISTRY_COMPONENT
from sion_core.runtime.expert_runtime import ExpertConsultationSession
from sion_core.runtime.master_harness import IntakeSubmission, MissionExecutionResult
from sion_core.runtime.storage import SionSessionEngine


def _utc_window() -> tuple[str, str]:
    now = datetime.now(timezone.utc)
    return now.strftime("%Y-%m-%dT%H:%M:%SZ"), (now + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")


class SionInteractiveLoop:
    """Live interactive conversational & execution loop for SION."""

    def __init__(
        self,
        *,
        session_engine: SionSessionEngine,
        creator_id: str = "CREATOR:INTERACTIVE",
        creator_display_name: str = "SION Sovereign User",
        input_fn: Callable[[str], str] = input,
        output_fn: Callable[[str], None] = print,
    ) -> None:
        self._engine = session_engine
        self._organism = session_engine.organism
        self._creator_id = creator_id
        self._creator_name = creator_display_name
        self._input = input_fn
        self._output = output_fn
        self._last_result: MissionExecutionResult | None = None
        self._active_consultation: ExpertConsultationSession | None = None

    def _handle_css_query(self, query: str) -> None:
        now_utc, exp_utc = _utc_window()
        attr = build_creator_attribution(
            raw_input=query or "css_query",
            creator_id=self._creator_id,
            creator_display_name=self._creator_name,
            created_at=now_utc,
            platform_attestation_key_id=self._organism.harness._signer.key_id,
        )
        auth_env = self._organism.harness.issue_governed_registry_access(
            mission_id="interactive_css_lookup",
            requester_harness=H05_CSS_REGISTRY_COMPONENT,
            allowed_operations=("READ",),
            parent_sig_id=attr.origin_seed_id,
            creator_attribution=attr,
            now_utc=now_utc,
            expires_at=exp_utc,
        )
        pkt = self._organism.harness.css_registry.build_context_packet(
            auth_env,
            query=query,
            now_utc=now_utc,
        )
        self._output(pkt.rendered_text)

    def _run_mission_turn(
        self,
        raw_input: str,
        *,
        authority_class: str = "A0",
        risk_tier: str = "Low",
        stats: dict[str, int],
    ) -> None:
        now_utc, exp_utc = _utc_window()
        sub = IntakeSubmission(
            raw_input=raw_input,
            creator_id=self._creator_id,
            creator_display_name=self._creator_name,
            authority_class=authority_class,
            risk_tier=risk_tier,
        )
        sess, res = self._engine.start_session(sub, now_utc=now_utc, lease_expires_at=exp_utc)

        # Handle S0 Greeter contextual Q&A interactively if WAITING_FOR_USER
        if sess.status == "WAITING_FOR_USER":
            self._output(f"SION Greeter needs clarification (session {sess.session_id}):")
            answers: dict[str, str] = {}
            for idx, q in enumerate(sess.pending_questions, start=1):
                q_key = str(q.get("field_key") or q.get("key") or q.get("question_id") or f"q{idx}")
                q_prompt = str(q.get("prompt") or q)
                self._output(f"  Q{idx}: {q_prompt}")
                try:
                    ans = (self._input(f"  A{idx}> ") or "").strip()
                except EOFError:
                    self._output(
                        f"Input closed during clarification for session {sess.session_id}; "
                        "session remains paused in WAITING_FOR_USER (no inferred consent)."
                    )
                    return
                if not ans:
                    self._output(
                        f"Clarification answer required for Q{idx} (C04 prohibits inferred consent); "
                        f"session {sess.session_id} remains paused in WAITING_FOR_USER."
                    )
                    return
                answers[q_key] = ans
            now_utc, exp_utc = _utc_window()
            sess, res = self._engine.answer_clarification(
                sess.session_id,
                answers,
                now_utc=now_utc,
                lease_expires_at=exp_utc,
            )
            stats["qa_sessions_completed"] += 1

        # Handle A3/A4 or High/Critical sovereign human approval gate interactively
        if sess.status == "WAITING_FOR_APPROVAL":
            self._output(
                f"SION S5 Governance Hold (session {sess.session_id}, authority={authority_class}, risk={risk_tier}). "
                "Type 'approve <ref>' to authorize or 'deny [reason]' to halt:"
            )
            try:
                decision = (self._input("approval> ") or "").strip()
            except EOFError:
                self._output(
                    f"Input closed during approval hold for session {sess.session_id}; "
                    "session remains paused in WAITING_FOR_APPROVAL (zero S6 execution)."
                )
                return
            now_utc, exp_utc = _utc_window()
            parts = decision.split(maxsplit=1)
            verb = parts[0].lower() if parts else ""
            if verb == "approve":
                ref = parts[1].strip() if len(parts) > 1 and parts[1].strip() else f"HUMAN_SOVEREIGN:{self._creator_id}"
                sess, res = self._engine.resolve_approval(
                    sess.session_id,
                    approved=True,
                    human_approval_ref=ref,
                    now_utc=now_utc,
                    lease_expires_at=exp_utc,
                )
                stats["approvals_granted"] += 1
            else:
                reason = parts[1].strip() if verb == "deny" and len(parts) > 1 else decision
                sess, res = self._engine.resolve_approval(
                    sess.session_id,
                    approved=False,
                    reason=reason or "Denied interactively by human sovereign",
                    now_utc=now_utc,
                    lease_expires_at=exp_utc,
                )
                stats["approvals_denied"] += 1
                self._output(f"Session {sess.session_id}: {sess.status} (zero S6 execution).")
                return

        if res is not None:
            self._last_result = res
            self._active_consultation = None
            if res.status == "COMPLETED":
                stats["missions_completed"] += 1
            self._output(
                f"[{res.status}] mission={res.mission_id} | srt1_v={res.srt1_state_version} | "
                f"anchor={res.signature_anchor_id} | sig_chain={len(res.sig_chain)} links\n"
                f"{res.user_response}"
            )
        else:
            self._output(f"[{sess.status}] session={sess.session_id}")

    def run(self) -> dict[str, int]:
        """Run the live interactive session loop until `/exit`, `/quit`, or EOF."""
        stats = {
            "missions_completed": 0,
            "qa_sessions_completed": 0,
            "approvals_granted": 0,
            "approvals_denied": 0,
            "consultation_turns": 0,
        }
        self._output(
            f"SION Interactive Session ready (Creator: {self._creator_name} / {self._creator_id}). "
            "Commands: /consult <q>, /continuity, /memory, /css <query>, /status, /a3 <mission>, /help, /exit"
        )
        while True:
            try:
                line = self._input("SION> ")
            except EOFError:
                break
            cmd = (line or "").strip()
            if not cmd:
                continue
            lower = cmd.lower()
            if lower in {"/exit", "/quit", "exit", "quit"}:
                self._output("SION session closing cleanly.")
                break
            if lower == "/help":
                self._output(
                    "Commands: /consult <question> | /continuity | /memory | /css <query> | "
                    "/status | /a3 <high-authority mission> | /exit"
                )
                continue
            try:
                if lower == "/status":
                    sessions = self._engine.store.list_sessions()
                    self._output(f"Persisted sessions ({len(sessions)}): {[s['session_id'] + ':' + s['status'] for s in sessions]}")
                    continue
                if lower == "/memory":
                    pstat = self._organism.harness.memory.pyramid_status()
                    self._output(f"MEMORY PYRAMID: {pstat}")
                    continue
                if lower == "/continuity":
                    if self._last_result is None or not self._last_result.srt1_stream_id:
                        self._output("SRT-1: No active mission continuity stream yet.")
                    else:
                        sid = self._last_result.srt1_stream_id
                        st = self._organism.harness.srt1.get_living_state(sid)
                        ver = self._organism.harness.srt1.verify_continuity(sid)
                        self._output(
                            f"SRT-1 stream={sid} v={st['state_version']} verified={ver['ok']} "
                            f"intent={st['active_intent']['text'] if st.get('active_intent') else None}"
                        )
                    continue
                if lower.startswith("/css"):
                    q = cmd[4:].strip()
                    self._handle_css_query(q)
                    continue
                if lower.startswith("/consult"):
                    q = cmd[8:].strip()
                    if not q:
                        self._output("Usage: /consult <follow-up question>")
                        continue
                    if (
                        self._last_result is None
                        or self._last_result.s1_seedflow_envelope is None
                        or self._last_result.s2_seedlink_envelope is None
                    ):
                        self._output("CONSULTATION: Run a mission first before opening specialist consultation.")
                        continue
                    if self._active_consultation is None:
                        self._active_consultation = self._organism.harness.expert_runtime.start_consultation(
                            seedlink_envelope=self._last_result.s2_seedlink_envelope,
                            seedflow_envelope=self._last_result.s1_seedflow_envelope,
                            creator_attribution=self._last_result.creator_attribution,
                            srt1_organ=self._organism.harness.srt1,
                            srt1_stream_id=self._last_result.srt1_stream_id,
                        )
                    turn = self._active_consultation.ask(q)
                    stats["consultation_turns"] += 1
                    self._output(turn.synthesis)
                    continue
                if lower.startswith("/a3 "):
                    mission_text = cmd[4:].strip()
                    if mission_text:
                        self._run_mission_turn(mission_text, authority_class="A3", risk_tier="High", stats=stats)
                    continue

                self._run_mission_turn(cmd, authority_class="A0", risk_tier="Low", stats=stats)
            except Exception as exc:  # noqa: BLE001
                self._output(f"ERROR [{type(exc).__name__}]: {exc}")

        return stats


__all__ = ["SionInteractiveLoop"]
