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
from sion_core.runtime.autonomous_agent import (
    AgentStepRecord,
    SionAutonomousAgent,
    ToolCallProposal,
)
from sion_core.runtime.contracts import H05_CSS_REGISTRY_COMPONENT
from sion_core.runtime.expert_runtime import ExpertConsultationSession
from sion_core.runtime.llm_interface import ExternalLLMProviderAdapter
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
        provider: ExternalLLMProviderAdapter | None = None,
        thread_id: str | None = None,
        max_steps: int = 12,
        require_approval_for_mutations: bool = False,
    ) -> None:
        self._engine = session_engine
        self._organism = session_engine.organism
        self._creator_id = creator_id
        self._creator_name = creator_display_name
        self._input = input_fn
        self._output = output_fn
        self._last_result: MissionExecutionResult | None = None
        self._active_consultation: ExpertConsultationSession | None = None
        self._agent = SionAutonomousAgent(
            session_engine=session_engine,
            creator_id=creator_id,
            creator_display_name=creator_display_name,
            provider=provider,
            thread_id=thread_id,
            max_steps=max_steps,
            require_approval_for_mutations=require_approval_for_mutations,
            approval_callback=self._interactive_tool_approval,
            step_observer=self._emit_agent_step,
        )

    @property
    def agent(self) -> SionAutonomousAgent:
        return self._agent

    def _provider_label(self) -> str:
        if self._agent.provider is not None:
            return f"{self._agent.provider.provider_name}/{self._agent.provider.model_name}"
        return "NATIVE_SOVEREIGN (zero-LLM)"

    def _handle_mikh_command(self, arg_str: str) -> None:
        parts = arg_str.split(maxsplit=1)
        sub = parts[0].lower() if parts else "list"
        if sub in {"", "list"}:
            mods = self._organism.harness.css_registry.all_modules
            if not mods:
                self._output("MIKH Registry: (no modules loaded)")
                return
            lines = [f"MIKH / MI / MKH Registry ({len(mods)} modules):"]
            for m in sorted(mods, key=lambda rec: (rec.lifecycle_state != "ACTIVE", rec.module_id)):
                doms = ", ".join(m.domains[:3])
                lines.append(f"  - {m.module_id} [{m.module_type}] state={m.lifecycle_state} domains=[{doms}]")
            self._output("\n".join(lines))
            return
        if sub == "approve":
            if len(parts) < 2 or not parts[1].strip():
                self._output("Usage: /mikh approve <module_id>")
                return
            mod_id = parts[1].strip()
            existing = self._organism.harness.css_registry.get_module(mod_id)
            if existing is None:
                self._output(f"MIKH NOT FOUND: {mod_id!r} (no H01 promotion decision minted).")
                return
            if existing.lifecycle_state == "ACTIVE":
                self._output(f"MIKH ALREADY ACTIVE: {existing.module_id} [{existing.module_type}]")
                return
            now_utc, _ = _utc_window()
            attr = build_creator_attribution(
                raw_input=f"interactive_mikh_approve:{mod_id}",
                creator_id=self._creator_id,
                creator_display_name=self._creator_name,
                created_at=now_utc,
                platform_attestation_key_id=self._organism.harness._signer.key_id,
            )
            gov_dec = self._organism.harness.governance.approve_module_promotion(
                mission_id="interactive_mikh_approve",
                module_id=mod_id,
                permitted=True,
                parent_sig_id=attr.origin_seed_id,
                creator_attribution=attr,
                now_utc=now_utc,
                reason_code="INTERACTIVE_FOUNDER_MIKH_APPROVAL",
            )
            promoted = self._organism.harness.css_registry.promote_module_with_signed_governance(
                mod_id,
                governance_decision_envelope=gov_dec,
            )
            self._output(
                f"MIKH APPROVED & PROMOTED: {promoted.module_id} [{promoted.module_type}] -> {promoted.lifecycle_state}"
            )
            return
        self._output("Usage: /mikh [list | approve <module_id>]")

    def _emit_agent_step(self, step: AgentStepRecord) -> None:
        if step.action == "tool_call":
            rcpt = f" receipt={step.receipt_id}" if step.receipt_id else ""
            self._output(
                f"  [step {step.step_number}] tool={step.tool_name} ({step.authority_class or '?'}) "
                f"-> {step.status}{rcpt}"
            )
        elif step.action == "blocked_llm_turn":
            self._output(f"  [step {step.step_number}] FILTER_BLOCKED: {step.observation_summary}")

    def _interactive_tool_approval(self, proposal: ToolCallProposal) -> tuple[bool, str | None]:
        self._output(
            f"SION Tool Approval Required: tool={proposal.tool_name} "
            f"(authority={proposal.authority_class}, risk={proposal.risk_tier})"
        )
        if proposal.rationale:
            self._output(f"  Rationale: {proposal.rationale}")
        if proposal.diff_preview:
            self._output(f"  Diff preview:\n{proposal.diff_preview}")
        self._output("  Type 'approve [ref]' to authorize or 'deny [reason]' to refuse:")
        try:
            decision = (self._input("tool-approval> ") or "").strip()
        except EOFError:
            self._output("  Input closed during tool approval; refusing execution (fail-closed).")
            return False, None
        parts = decision.split(maxsplit=1)
        verb = parts[0].lower() if parts else ""
        if verb == "approve":
            ref = parts[1].strip() if len(parts) > 1 and parts[1].strip() else f"HUMAN_SOVEREIGN:{self._creator_id}"
            return True, ref
        return False, None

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
            self._agent.record_native_mission_turn(
                raw_input=raw_input,
                user_response=res.user_response,
                mission_id=res.mission_id,
                status=res.status,
            )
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
            "agent_turns_completed": 0,
            "agent_tool_calls": 0,
        }
        self._output(
            f"SION Interactive Session ready (Creator: {self._creator_name} / {self._creator_id} | "
            f"Thread: {self._agent.thread.thread_id} | Mode: {self._provider_label()}). "
            "Commands: /thread, /threads, /compact, /tools, /mode, /model <id>, /mikh [list|approve <id>], "
            "/consult <q>, /continuity, /memory, /css <query>, /status, /a3 <mission>, /help, /exit"
        )
        while True:
            try:
                line = self._input("SION> ")
            except EOFError:
                break
            except KeyboardInterrupt:
                self._output("\nTurn cancelled (Ctrl+C). Type /exit to close cleanly.")
                continue
            cmd = (line or "").strip()
            if not cmd:
                continue
            lower = cmd.lower()
            if lower in {"/exit", "/quit", "exit", "quit"}:
                self._output("SION session closing cleanly.")
                break
            if lower == "/help":
                self._output(
                    "Commands: /thread | /threads | /compact | /tools | /mode | /model <id> | "
                    "/mikh [list|approve <id>] | /consult <question> | /continuity | /memory | "
                    "/css <query> | /status | /a3 <high-authority mission> | /exit"
                )
                continue
            try:
                if lower == "/mode":
                    self._output(
                        f"MODE: {self._agent.mode.value} | provider={self._provider_label()} | "
                        f"workspace={self._organism.workspace_root}"
                    )
                    continue
                if lower == "/model" or lower.startswith("/model "):
                    new_model = cmd[6:].strip()
                    if not new_model:
                        self._output(f"ACTIVE MODEL: {self._provider_label()}")
                    else:
                        self._agent.set_model(new_model)
                        self._output(f"MODEL UPDATED: {self._provider_label()}")
                    continue
                if lower == "/mikh" or lower.startswith("/mikh "):
                    self._handle_mikh_command(cmd[5:].strip())
                    continue
                if lower == "/thread":
                    th = self._agent.thread
                    st = self._organism.harness.srt1.get_living_state(th.srt1_stream_id)
                    self._output(
                        f"THREAD {th.thread_id}: turns={th.turn_count} messages={len(th.messages)} "
                        f"compactions={th.compaction_count} receipts={len(th.turn_receipts)} "
                        f"srt1={th.srt1_stream_id} (v{st['state_version']})"
                    )
                    continue
                if lower == "/threads":
                    threads = self._engine.store.list_threads()
                    self._output(
                        f"Persisted threads ({len(threads)}): "
                        f"{[t['thread_id'] + ':turns=' + str(t['turn_count']) for t in threads]}"
                    )
                    continue
                if lower == "/compact":
                    cres = self._agent.compact_thread()
                    self._output(f"COMPACT: {cres}")
                    continue
                if lower == "/tools":
                    tools = self._organism.harness.tool_registry.all_tools()
                    self._output(
                        f"Registered tools ({len(tools)}): "
                        + ", ".join(f"{t.tool_name}[{t.authority_class}]" for t in tools)
                    )
                    continue
                if lower == "/status":
                    sessions = self._engine.store.list_sessions()
                    self._output(f"Persisted sessions ({len(sessions)}): {[s['session_id'] + ':' + s['status'] for s in sessions]}")
                    continue
                if lower == "/memory":
                    pstat = self._organism.harness.memory.pyramid_status()
                    self._output(f"MEMORY PYRAMID: {pstat}")
                    continue
                if lower == "/continuity":
                    sid = (
                        self._last_result.srt1_stream_id
                        if (self._last_result is not None and self._last_result.srt1_stream_id)
                        else self._agent.thread.srt1_stream_id
                    )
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
                        if self._agent.provider is not None:
                            ares = self._agent.run_turn(mission_text, authority_class="A3", risk_tier="High")
                            if ares.status == "COMPLETED":
                                stats["agent_turns_completed"] += 1
                                stats["missions_completed"] += 1
                            stats["agent_tool_calls"] += sum(1 for s in ares.steps if s.action == "tool_call")
                            self._output(
                                f"[{ares.status}] thread={ares.thread_id} turn={ares.turn_id} | "
                                f"steps={len(ares.steps)} receipts={len(ares.receipt_ids)} | "
                                f"srt1_v={ares.srt1_state_version}\n"
                                f"{ares.response_text}"
                            )
                        else:
                            self._run_mission_turn(mission_text, authority_class="A3", risk_tier="High", stats=stats)
                    continue

                if self._agent.provider is not None:
                    ares = self._agent.run_turn(cmd, authority_class="A2", risk_tier="Medium")
                    if ares.status == "COMPLETED":
                        stats["agent_turns_completed"] += 1
                        stats["missions_completed"] += 1
                    stats["agent_tool_calls"] += sum(1 for s in ares.steps if s.action == "tool_call")
                    self._output(
                        f"[{ares.status}] thread={ares.thread_id} turn={ares.turn_id} | "
                        f"steps={len(ares.steps)} receipts={len(ares.receipt_ids)} | "
                        f"srt1_v={ares.srt1_state_version}\n"
                        f"{ares.response_text}"
                    )
                else:
                    self._run_mission_turn(cmd, authority_class="A0", risk_tier="Low", stats=stats)
            except KeyboardInterrupt:
                self._output("\nTurn aborted by user (Ctrl+C). State preserved cleanly.")
            except Exception as exc:  # noqa: BLE001
                self._output(f"ERROR [{type(exc).__name__}]: {exc}")

        return stats


__all__ = ["SionInteractiveLoop"]
