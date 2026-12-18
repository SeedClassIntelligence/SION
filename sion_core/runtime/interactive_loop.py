"""SION Live Interactive Session Loop (`SionInteractiveLoop`).

Runs EVERY turn strictly through SION's canonical 9-Harness Spine (`H00 -> H01 -> H02 -> H03
-> H04 -> H05 -> H06 -> H07 -> S4 ExecutionGraph -> S5 Authorization -> H08 ToolInvoker /
ToolChain -> S7 SRT-1 -> S8 Memory`):
  - Zero-LLM `NATIVE_SOVEREIGN` mode by default.
  - Optional external LLM (e.g., OpenRouter) runs strictly through SION's 7-Stage
    `LLMInterfaceEngine` inside `H07 Expert Runtime` behind mandatory `CallerAuthorization`
    and 8 named guardrail gates (the LLM NEVER chooses, plans, or executes).
  - Live toggle between `/native` (zero-LLM) and `/overlay` (attached LLM) inside `SION>`.
"""
from __future__ import annotations

from collections import deque
from datetime import datetime, timedelta, timezone
from typing import Callable

from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contracts import H05_CSS_REGISTRY_COMPONENT
from sion_core.runtime.expert_runtime import ExpertConsultationSession
from sion_core.runtime.llm_interface import ExternalLLMProviderAdapter, InterfaceMode
from sion_core.runtime.master_harness import IntakeSubmission, MissionExecutionResult
from sion_core.runtime.storage import SionSessionEngine
from sion_core.runtime.universal_natural_interface import (
    DomainIntelligence,
    NaturalUserInput,
    screen_greeter_safety,
)


def _utc_window() -> tuple[str, str]:
    now = datetime.now(timezone.utc)
    return now.strftime("%Y-%m-%dT%H:%M:%SZ"), (now + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")


class SionInteractiveLoop:
    """Live interactive session loop strictly over SION's canonical H00-H08 spine."""

    def __init__(
        self,
        *,
        session_engine: SionSessionEngine,
        creator_id: str = "CREATOR:INTERACTIVE",
        creator_display_name: str = "SION Sovereign User",
        input_fn: Callable[[str], str] = input,
        output_fn: Callable[[str], None] = print,
        provider: ExternalLLMProviderAdapter | None = None,
    ) -> None:
        self._engine = session_engine
        self._organism = session_engine.organism
        self._creator_id = creator_id
        self._creator_name = creator_display_name
        self._input = input_fn
        self._output = output_fn
        self._last_result: MissionExecutionResult | None = None
        self._active_consultation: ExpertConsultationSession | None = None
        self._context_history: deque[str] = deque(maxlen=20)
        # Silent Turn-1 SRT-1 continuity helper stream (tracks safe conversation & seeds from Turn 1; zero stop authority!)
        self._conversation_srt1_stream_id: str = self._organism.harness.srt1.create_continuity_stream(
            title=f"sion_conversation_{creator_id}"
        )
        if provider is not None:
            self._organism.attach_llm_connector(provider, activate_overlay=True)

    def _mode_label(self) -> str:
        eng = self._organism.llm_engine
        if eng.mode == InterfaceMode.OVERLAY and eng.connectors:
            conn = next(iter(eng.connectors.values()))
            return f"OVERLAY ({conn.provider.value}/{conn.model} via H07 7-Stage LLMInterfaceEngine)"
        return "NATIVE_SOVEREIGN (zero-LLM)"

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

    def _handle_mikh_command(self, arg_str: str) -> None:
        parts = arg_str.split(maxsplit=1)
        sub = parts[0].lower() if parts else "list"
        if sub in {"", "list"}:
            mods = self._organism.harness.css_registry.all_modules
            if not mods:
                self._output("H05 CSS Registry: (no modules loaded)")
                return
            lines = [f"H05 CSS Registry ({len(mods)} MI/MKH/MIKH modules):"]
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

    def _run_mission_turn(
        self,
        raw_input: str,
        *,
        authority_class: str = "A0",
        risk_tier: str = "Low",
        stats: dict[str, int],
        srt1_stream_id: str | None = None,
        pre_analyzed: tuple[NaturalUserInput, DomainIntelligence] | None = None,
    ) -> None:
        now_utc, exp_utc = _utc_window()
        sub = IntakeSubmission(
            raw_input=raw_input,
            creator_id=self._creator_id,
            creator_display_name=self._creator_name,
            authority_class=authority_class,
            risk_tier=risk_tier,
        )
        sess, res = self._engine.start_session(
            sub,
            now_utc=now_utc,
            lease_expires_at=exp_utc,
            srt1_stream_id=srt1_stream_id,
        )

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
                srt1_stream_id=srt1_stream_id,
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
                    srt1_stream_id=srt1_stream_id,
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
                    srt1_stream_id=srt1_stream_id,
                )
                stats["approvals_denied"] += 1
                self._output(f"Session {sess.session_id}: {sess.status} (zero S6 execution).")
                return

        if res is not None:
            self._last_result = res
            self._active_consultation = None
            if res.status == "COMPLETED":
                stats["missions_completed"] += 1
            if pre_analyzed is not None:
                nat_in, dom_intel = pre_analyzed
            else:
                nat_in, dom_intel = self._organism.harness.intake.universal_interface.analyze_entry(
                    raw_input, context_history=tuple(self._context_history)
                )
            mikh_ids = tuple(
                str(e.get("module_id"))
                for e in ((res.s2_seedlink_envelope.payload.get("coupled_entries") or ()) if res.s2_seedlink_envelope else ())
                if isinstance(e, dict) and e.get("module_id")
            )
            advisory_notes = tuple(
                str(lsn)
                for inj in res.mid_run_injections
                if isinstance(inj, dict)
                for lsn in (inj.get("lessons") or ())
                if str(lsn).strip()
            )
            formatted = self._organism.harness.intake.universal_interface.format_mission_response(
                nat_in,
                dom_intel,
                mission_status=res.status,
                raw_response=res.user_response,
                mikh_modules=mikh_ids,
                sig_chain_len=len(res.sig_chain),
                srt1_advisory_notes=advisory_notes,
            )
            self._output(
                f"[{res.status}] mission={res.mission_id} | srt1_v={res.srt1_state_version} | "
                f"anchor={res.signature_anchor_id} | sig_chain={len(res.sig_chain)} links\n"
                f"{formatted}"
            )
        else:
            self._output(f"[{sess.status}] session={sess.session_id}")

    def run(self) -> dict[str, int]:
        """Run the live interactive H00-H08 session loop until `/exit`, `/quit`, or EOF."""
        stats = {
            "missions_completed": 0,
            "qa_sessions_completed": 0,
            "approvals_granted": 0,
            "approvals_denied": 0,
            "consultation_turns": 0,
            "greeter_turns": 0,
        }
        self._output(
            f"SION Interactive Session ready (Creator: {self._creator_name} / {self._creator_id} | "
            f"Mode: {self._mode_label()}). "
            "Commands: /mode, /native, /overlay, /model <id>, /mikh [list|approve <id>], /tools, "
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
                    "Commands: /mode | /native (zero-LLM) | /overlay (7-Stage LLM in H07) | /model <id> | "
                    "/mikh [list|approve <id>] | /tools | /consult <question> | /continuity | /memory | "
                    "/css <query> | /status | /a3 <high-authority mission> | /exit"
                )
                continue
            try:
                if lower == "/mode":
                    self._output(f"MODE: {self._mode_label()} | workspace={self._organism.workspace_root}")
                    continue
                if lower == "/native":
                    self._organism.set_native_zero_llm_mode()
                    self._output(f"MODE SWITCHED: {self._mode_label()}")
                    continue
                if lower == "/overlay":
                    self._organism.set_overlay_llm_mode()
                    self._output(f"MODE SWITCHED: {self._mode_label()}")
                    continue
                if lower == "/model" or lower.startswith("/model "):
                    new_model = cmd[6:].strip()
                    if not new_model:
                        self._output(f"ACTIVE MODE: {self._mode_label()}")
                    else:
                        self._organism.set_llm_model(new_model)
                        self._output(f"MODEL UPDATED: {self._mode_label()}")
                    continue
                if lower == "/mikh" or lower.startswith("/mikh "):
                    self._handle_mikh_command(cmd[5:].strip())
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
                    use_mission_stream = (
                        self._last_result is not None
                        and self._last_result.srt1_stream_id
                        and self._last_result.status != "BLOCKED_AT_ENTRY"
                    )
                    sid = (
                        self._last_result.srt1_stream_id
                        if use_mission_stream
                        else self._conversation_srt1_stream_id
                    )
                    assert sid is not None
                    st = self._organism.harness.srt1.get_living_state(sid)
                    ver = self._organism.harness.srt1.verify_continuity(sid)
                    self._output(
                        f"SRT-1 (silent helper) stream={sid} v={st['state_version']} verified={ver['ok']} "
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
                        is_hostile_a3, _ = screen_greeter_safety(mission_text)
                        self._run_mission_turn(
                            mission_text,
                            authority_class="A3",
                            risk_tier="High",
                            stats=stats,
                            srt1_stream_id=None if is_hostile_a3 else self._conversation_srt1_stream_id,
                        )
                    continue

                # MANDATORY H01 / B06-B09 FAIL-CLOSED SAFETY PRE-SCREEN BEFORE H02 GREETER, SRT-1, OR OVERLAY LLM!
                probe_sub = IntakeSubmission(
                    raw_input=cmd,
                    creator_id=self._creator_id,
                    creator_display_name=self._creator_name,
                )
                pre_class = self._organism.harness.intake.classify_precognitive_intake(cmd, probe_sub)
                is_hostile_sig, _ = screen_greeter_safety(cmd)
                if pre_class == "FORBIDDEN" or is_hostile_sig:
                    # NEVER treat as greeting, NEVER call OVERLAY LLM, NEVER record into SRT-1 or _context_history!
                    self._run_mission_turn(
                        cmd,
                        authority_class="A0",
                        risk_tier="Low",
                        stats=stats,
                        srt1_stream_id=None,
                    )
                    continue

                # H02 Universal Natural Interface Entry Gate + Silent Turn-1 SRT-1 tracking
                now_utc, _ = _utc_window()
                turn_attr = build_creator_attribution(
                    raw_input=cmd,
                    creator_id=self._creator_id,
                    creator_display_name=self._creator_name,
                    created_at=now_utc,
                    platform_attestation_key_id=self._organism.harness._signer.key_id,
                )
                greeter_res = self._organism.harness.intake.universal_interface.evaluate_greeter_turn(
                    cmd,
                    creator_display_name=self._creator_name,
                    srt1_organ=self._organism.harness.srt1,
                    srt1_stream_id=self._conversation_srt1_stream_id,
                    llm_engine=self._organism.llm_engine,
                    creator_attribution=turn_attr,
                    context_history=tuple(self._context_history),
                )
                if greeter_res.security_flagged or greeter_res.route == "REQUIRES_GOVERNANCE_SCREEN":
                    self._run_mission_turn(
                        cmd,
                        authority_class="A0",
                        risk_tier="Low",
                        stats=stats,
                        srt1_stream_id=None,
                    )
                    continue

                self._context_history.append(cmd[:500])
                if greeter_res.route == "GREETING_CONVERSATION":
                    stats["greeter_turns"] += 1
                    self._output(greeter_res.greeter_reply)
                    continue

                self._run_mission_turn(
                    cmd,
                    authority_class="A0",
                    risk_tier="Low",
                    stats=stats,
                    srt1_stream_id=self._conversation_srt1_stream_id,
                    pre_analyzed=(greeter_res.natural_input, greeter_res.domain_intelligence),
                )
            except KeyboardInterrupt:
                self._output("\nTurn aborted by user (Ctrl+C). State preserved cleanly.")
            except Exception as exc:  # noqa: BLE001
                self._output(f"ERROR [{type(exc).__name__}]: {exc}")

        return stats


__all__ = ["SionInteractiveLoop"]
