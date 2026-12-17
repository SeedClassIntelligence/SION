"""Canonical SION CLI Entrypoint (`python -m sion_core`, Stage B12 / FORGE C5 + C11 Hardening).

Supports:
  - `start`      : Begin a mission session in SQLite WAL (direct run, WAITING_FOR_USER Q&A, or WAITING_FOR_APPROVAL)
  - `answer`     : Resume a WAITING_FOR_USER session across cold restarts with Greeter Q&A answers
  - `approve`    : Approve a WAITING_FOR_APPROVAL session with sovereign human_approval_ref
  - `deny`       : Deny a WAITING_FOR_APPROVAL session (HALTED, zero S6 execution)
  - `lineage`    : Cryptographically verify SQLite WAL ledger & inspect SIG-0..SIG-7 lineage + creator attribution
  - `status`     : List persisted sessions
  - `organ`      : Standalone Organ Mode (`seedflow`, `llm`)
  - `compliance` : Run live honest OSP compliance standing report (never self-certifies OSP-C2..C5)
"""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from typing import Any

from sion_core.compliance import assess_core_compliance, boot_sion_organism
from sion_core.doctrine import ConstitutionalBootError
from sion_core.runtime.attribution import build_creator_attribution
from sion_core.runtime.contracts import HarnessContractError
from sion_core.runtime.master_harness import IntakeSubmission
from sion_core.runtime.seedflow_phase3 import run_full_3phase_filter
from sion_core.runtime.storage import SionSessionEngine, SionSQLiteWALStore, StorageIntegrityError


VALID_AUTHORITY_CLASSES = ("A0", "A1", "A2", "A3", "A4")
VALID_RISK_TIERS = ("Low", "Medium", "High", "Critical")


def _now_and_expiry() -> tuple[str, str]:
    now = datetime.now(timezone.utc)
    exp = now + timedelta(hours=1)
    return now.strftime("%Y-%m-%dT%H:%M:%SZ"), exp.strftime("%Y-%m-%dT%H:%M:%SZ")


def _emit(data: dict[str, Any], *, as_json: bool) -> None:
    if as_json:
        print(json.dumps(data, indent=2, sort_keys=True))
    else:
        for k, v in data.items():
            if isinstance(v, (dict, list)):
                print(f"{k}: {json.dumps(v, ensure_ascii=False)}")
            else:
                print(f"{k}: {v}")


def _emit_error(error_code: str, message: str, *, as_json: bool) -> int:
    payload = {"ok": False, "error_code": error_code, "error": message}
    if as_json:
        print(json.dumps(payload, indent=2, sort_keys=True))
    else:
        print(f"ERROR [{error_code}]: {message}", file=sys.stderr)
    return 2


def _cmd_start(args: argparse.Namespace) -> int:
    if not (args.input or "").strip():
        return _emit_error("EMPTY_INPUT", "--input must be non-empty.", as_json=args.json)
    tool_args: dict[str, Any] = {}
    if args.arguments_json:
        parsed = json.loads(args.arguments_json)
        if not isinstance(parsed, dict):
            raise ValueError("--arguments-json must be a JSON object.")
        tool_args = parsed

    with boot_sion_organism() as sion, SionSQLiteWALStore(args.db, trust_anchor_path=args.trust_anchor) as store:
        engine = SionSessionEngine(sion, store)
        now_utc, exp_utc = _now_and_expiry()
        sub = IntakeSubmission(
            raw_input=args.input.strip(),
            creator_id=args.creator_id,
            creator_display_name=args.creator_name,
            authority_class=args.authority,
            risk_tier=args.risk,
            requested_tool=args.tool,
            requested_arguments=tool_args,
            human_approval_ref=args.approval_ref,
        )
        sess, res = engine.start_session(
            sub,
            require_greeter_qa=args.force_qa,
            now_utc=now_utc,
            lease_expires_at=exp_utc,
        )
        out = sess.to_dict()
        if res is not None:
            out["mission_status"] = res.status
            out["sig_chain"] = list(res.sig_chain)
        _emit(out, as_json=args.json)
        return 0


def _cmd_answer(args: argparse.Namespace) -> int:
    with boot_sion_organism() as sion, SionSQLiteWALStore(args.db, trust_anchor_path=args.trust_anchor) as store:
        engine = SionSessionEngine(sion, store)
        now_utc, exp_utc = _now_and_expiry()
        answers = json.loads(args.answers_json)
        if not isinstance(answers, dict) or not answers:
            raise ValueError("--answers-json must be a non-empty JSON object mapping question keys to answers.")
        sess, res = engine.answer_clarification(
            args.session,
            {str(k): str(v) for k, v in answers.items()},
            now_utc=now_utc,
            lease_expires_at=exp_utc,
        )
        out = sess.to_dict()
        if res is not None:
            out["mission_status"] = res.status
            out["sig_chain"] = list(res.sig_chain)
        _emit(out, as_json=args.json)
        return 0


def _cmd_approve(args: argparse.Namespace) -> int:
    with boot_sion_organism() as sion, SionSQLiteWALStore(args.db, trust_anchor_path=args.trust_anchor) as store:
        engine = SionSessionEngine(sion, store)
        now_utc, exp_utc = _now_and_expiry()
        sess, res = engine.resolve_approval(
            args.session,
            approved=True,
            human_approval_ref=args.approval_ref,
            now_utc=now_utc,
            lease_expires_at=exp_utc,
        )
        out = sess.to_dict()
        if res is not None:
            out["mission_status"] = res.status
            out["sig_chain"] = list(res.sig_chain)
        _emit(out, as_json=args.json)
        return 0


def _cmd_deny(args: argparse.Namespace) -> int:
    with boot_sion_organism() as sion, SionSQLiteWALStore(args.db, trust_anchor_path=args.trust_anchor) as store:
        engine = SionSessionEngine(sion, store)
        now_utc, exp_utc = _now_and_expiry()
        sess, _ = engine.resolve_approval(
            args.session,
            approved=False,
            reason=args.reason,
            now_utc=now_utc,
            lease_expires_at=exp_utc,
        )
        _emit(sess.to_dict(), as_json=args.json)
        return 0


def _cmd_lineage(args: argparse.Namespace) -> int:
    with SionSQLiteWALStore(args.db, trust_anchor_path=args.trust_anchor) as store:
        ledger_entries = store.load_and_verify_ledger()
        sess = store.load_and_verify_session(args.session)
        lineage_records = store.load_and_verify_memory("LINEAGE")
        matching = [r for r in lineage_records if r.get("mission_id") == sess.mission_id]
        sig_chain = list(matching[-1]["sig_chain"]) if matching else (
            list(sess.result_summary.get("sig_chain") or ())
            if sess.result_summary
            else [sess.creator_attribution["origin_seed_id"]]
        )
        out = {
            "session_id": sess.session_id,
            "mission_id": sess.mission_id,
            "status": sess.status,
            "ledger_verified": True,
            "ledger_entry_count": len(ledger_entries),
            "creator_attribution": sess.creator_attribution,
            "sig_chain": sig_chain,
        }
        _emit(out, as_json=args.json)
        return 0


def _cmd_status(args: argparse.Namespace) -> int:
    with SionSQLiteWALStore(args.db, trust_anchor_path=args.trust_anchor) as store:
        _emit({"sessions": list(store.list_sessions())}, as_json=args.json)
        return 0


def _cmd_organ(args: argparse.Namespace) -> int:
    if not (args.input or "").strip():
        return _emit_error("EMPTY_INPUT", "--input must be non-empty.", as_json=args.json)
    if args.organ_name == "seedflow":
        res = run_full_3phase_filter(
            args.input.strip(),
            creator_id=args.creator_id,
            origin_seed_id="SIG-0:STANDALONE",
            authority_class=args.authority,
            risk_tier=args.risk,
        )
        _emit(res.to_dict(), as_json=args.json)
        return 0
    if args.organ_name == "llm":
        with boot_sion_organism() as sion:
            now_utc, _ = _now_and_expiry()
            attr = build_creator_attribution(
                raw_input=args.input.strip(),
                creator_id=args.creator_id,
                creator_display_name=args.creator_id,
                created_at=now_utc,
                platform_attestation_key_id=sion.harness._signer.key_id,
            )
            llm_res = sion.llm_interface.run(
                raw_input=args.input.strip(),
                creator_attribution=attr,
                authority_class=args.authority,
                risk_tier=args.risk,
            )
            _emit(llm_res.to_dict(), as_json=args.json)
            return 0 if llm_res.accepted else 2
    raise ValueError(f"Unsupported standalone organ: {args.organ_name!r}")


def _cmd_compliance(args: argparse.Namespace) -> int:
    with boot_sion_organism() as sion:
        report, manifest = assess_core_compliance(sion.core, organism=sion)
        out = {
            "product_id": report.product_id,
            "product_version": report.product_version,
            "constitution_version": report.constitution_version,
            "policy_digest": report.policy_digest,
            "honest_compliance_standing": report.current_osp_level,
            "current_osp_label": report.current_osp_label,
            "verified_stages": list(report.verified_stages),
            "pending_stages": list(report.pending_stages),
            "organism_integrity_verified": sion.verify_organism_integrity(),
            "self_certification_disclaimed": manifest.self_certification_disclaimed,
            "honesty_statement": report.honesty_statement,
        }
        _emit(out, as_json=args.json)
        return 0


def _build_optional_provider(args: argparse.Namespace) -> Any | None:
    provider_name = getattr(args, "provider", None)
    if not provider_name:
        return None
    from sion_core.runtime.llm_connectors import build_llm_connector

    return build_llm_connector(
        provider_name,
        model_name=getattr(args, "model", None),
        base_url=getattr(args, "base_url", None),
        api_key_env=getattr(args, "api_key_env", None),
    )


def _cmd_interactive(args: argparse.Namespace) -> int:
    from sion_core.runtime.interactive_loop import SionInteractiveLoop

    provider = _build_optional_provider(args)
    with boot_sion_organism(workspace_root=getattr(args, "workspace", None)) as sion, SionSQLiteWALStore(
        args.db, trust_anchor_path=args.trust_anchor
    ) as store:
        if getattr(args, "world_tools", False):
            sion.enable_world_tools()
        engine = SionSessionEngine(sion, store)
        loop = SionInteractiveLoop(
            session_engine=engine,
            creator_id=args.creator_id,
            creator_display_name=args.creator_name,
            provider=provider,
            thread_id=getattr(args, "thread", None),
            max_steps=int(getattr(args, "max_steps", 12)),
            require_approval_for_mutations=bool(getattr(args, "approve_mutations", False)),
        )
        loop.run()
    return 0


def _cli_tool_approval_callback(creator_id: str):
    """Interactive stderr/stdin tool approval callback for `python -m sion_core agent --approve-mutations`."""
    def _approve(proposal: Any) -> tuple[bool, str | None]:
        print(
            f"SION Tool Approval Required: tool={proposal.tool_name} "
            f"(authority={proposal.authority_class}, risk={proposal.risk_tier})",
            file=sys.stderr,
        )
        if proposal.diff_preview:
            print(f"Diff preview:\n{proposal.diff_preview}", file=sys.stderr)
        print("Type 'approve [ref]' to authorize or 'deny' to refuse: ", end="", file=sys.stderr, flush=True)
        try:
            line = sys.stdin.readline()
        except OSError:
            return False, None
        if not line:
            return False, None
        parts = line.strip().split(maxsplit=1)
        if parts and parts[0].lower() == "approve":
            ref = parts[1].strip() if len(parts) > 1 and parts[1].strip() else f"HUMAN_SOVEREIGN:{creator_id}"
            return True, ref
        return False, None

    return _approve


def _cmd_agent(args: argparse.Namespace) -> int:
    from sion_core.runtime.autonomous_agent import SionAutonomousAgent

    if not (args.input or "").strip():
        return _emit_error("EMPTY_INPUT", "--input must be non-empty.", as_json=args.json)
    provider = _build_optional_provider(args)
    with boot_sion_organism(workspace_root=getattr(args, "workspace", None)) as sion, SionSQLiteWALStore(
        args.db, trust_anchor_path=args.trust_anchor
    ) as store:
        if getattr(args, "world_tools", False):
            sion.enable_world_tools()
        engine = SionSessionEngine(sion, store)
        approve_cb = (
            _cli_tool_approval_callback(args.creator_id)
            if (getattr(args, "approve_mutations", False) or args.authority in {"A3", "A4"})
            else None
        )
        agent = SionAutonomousAgent(
            session_engine=engine,
            creator_id=args.creator_id,
            creator_display_name=args.creator_name,
            provider=provider,
            thread_id=getattr(args, "thread", None),
            max_steps=int(getattr(args, "max_steps", 12)),
            require_approval_for_mutations=bool(getattr(args, "approve_mutations", False)),
            approval_callback=approve_cb,
        )
        res = agent.run_turn(
            args.input.strip(),
            authority_class=args.authority,
            risk_tier=args.risk,
        )
        _emit(res.to_dict(), as_json=args.json)
        return 0 if res.status == "COMPLETED" else 2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m sion_core",
        description="SION — Embodied Sovereign Organism & SCIA Physiology CLI (OSP v1.0)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_start = sub.add_parser("start", help="Start a durable SION mission session")
    p_start.add_argument("--db", required=True, help="SQLite WAL database path")
    p_start.add_argument("--trust-anchor", default=None, help="Optional external pinned trust-anchor JSON path")
    p_start.add_argument("--creator-id", default="CREATOR:CLI")
    p_start.add_argument("--creator-name", default="SION CLI User")
    p_start.add_argument("--input", required=True)
    p_start.add_argument("--authority", default="A0", choices=VALID_AUTHORITY_CLASSES)
    p_start.add_argument("--risk", default="Low", choices=VALID_RISK_TIERS)
    p_start.add_argument("--tool", default=None)
    p_start.add_argument("--arguments-json", default=None)
    p_start.add_argument("--approval-ref", default=None)
    p_start.add_argument("--force-qa", action="store_true")
    p_start.add_argument("--json", action="store_true")
    p_start.set_defaults(func=_cmd_start)

    p_ans = sub.add_parser("answer", help="Resume a WAITING_FOR_USER session with Q&A answers")
    p_ans.add_argument("--db", required=True)
    p_ans.add_argument("--trust-anchor", default=None)
    p_ans.add_argument("--session", required=True)
    p_ans.add_argument("--answers-json", required=True)
    p_ans.add_argument("--json", action="store_true")
    p_ans.set_defaults(func=_cmd_answer)

    p_app = sub.add_parser("approve", help="Approve a WAITING_FOR_APPROVAL session")
    p_app.add_argument("--db", required=True)
    p_app.add_argument("--trust-anchor", default=None)
    p_app.add_argument("--session", required=True)
    p_app.add_argument("--approval-ref", required=True)
    p_app.add_argument("--json", action="store_true")
    p_app.set_defaults(func=_cmd_approve)

    p_den = sub.add_parser("deny", help="Deny a WAITING_FOR_APPROVAL session")
    p_den.add_argument("--db", required=True)
    p_den.add_argument("--trust-anchor", default=None)
    p_den.add_argument("--session", required=True)
    p_den.add_argument("--reason", default="Denied by human sovereign")
    p_den.add_argument("--json", action="store_true")
    p_den.set_defaults(func=_cmd_deny)

    p_lin = sub.add_parser("lineage", help="Cryptographically verify ledger and inspect SIG-0..SIG-7 lineage")
    p_lin.add_argument("--db", required=True)
    p_lin.add_argument("--trust-anchor", default=None)
    p_lin.add_argument("--session", required=True)
    p_lin.add_argument("--json", action="store_true")
    p_lin.set_defaults(func=_cmd_lineage)

    p_st = sub.add_parser("status", help="List persisted sessions")
    p_st.add_argument("--db", required=True)
    p_st.add_argument("--trust-anchor", default=None)
    p_st.add_argument("--json", action="store_true")
    p_st.set_defaults(func=_cmd_status)

    p_org = sub.add_parser("organ", help="Run a single SCIA organ in Standalone Organ Mode")
    p_org.add_argument("organ_name", choices=("seedflow", "llm"))
    p_org.add_argument("--input", required=True)
    p_org.add_argument("--creator-id", default="CREATOR:STANDALONE")
    p_org.add_argument("--authority", default="A1", choices=VALID_AUTHORITY_CLASSES)
    p_org.add_argument("--risk", default="Medium", choices=VALID_RISK_TIERS)
    p_org.add_argument("--json", action="store_true")
    p_org.set_defaults(func=_cmd_organ)

    p_cmp = sub.add_parser("compliance", help="Report honest live OSP compliance standing")
    p_cmp.add_argument("--json", action="store_true")
    p_cmp.set_defaults(func=_cmd_compliance)

    p_int = sub.add_parser("interactive", help="Start SION's live interactive multi-turn session loop")
    p_int.add_argument("--db", required=True, help="SQLite WAL database path")
    p_int.add_argument("--trust-anchor", default=None, help="Optional external pinned trust-anchor JSON path")
    p_int.add_argument("--creator-id", default="CREATOR:CLI")
    p_int.add_argument("--creator-name", default="SION CLI User")
    p_int.add_argument("--world-tools", action="store_true", help="Register hardened sandboxed workspace tools")
    p_int.add_argument("--workspace", default=None, help="Explicit sandboxed workspace root directory")
    p_int.add_argument("--provider", default=None, choices=("anthropic", "openai", "gemini", "xai", "ollama"))
    p_int.add_argument("--model", default=None, help="Optional model override for --provider")
    p_int.add_argument("--base-url", default=None, help="Optional HTTPS/loopback endpoint override")
    p_int.add_argument("--api-key-env", default=None, help="Optional API key environment variable name")
    p_int.add_argument("--thread", default=None, help="Optional persistent thread_id to resume")
    p_int.add_argument("--max-steps", type=int, default=12, help="Max autonomous tool steps per turn (1..25)")
    p_int.add_argument("--approve-mutations", action="store_true", help="Require interactive approval + diff before mutating tools")
    p_int.set_defaults(func=_cmd_interactive)

    p_agt = sub.add_parser("agent", help="Run one governed autonomous multi-step agent turn on a persistent thread")
    p_agt.add_argument("--db", required=True, help="SQLite WAL database path")
    p_agt.add_argument("--trust-anchor", default=None)
    p_agt.add_argument("--creator-id", default="CREATOR:CLI")
    p_agt.add_argument("--creator-name", default="SION CLI User")
    p_agt.add_argument("--input", required=True)
    p_agt.add_argument("--authority", default="A2", choices=VALID_AUTHORITY_CLASSES)
    p_agt.add_argument("--risk", default="Medium", choices=VALID_RISK_TIERS)
    p_agt.add_argument("--world-tools", action="store_true", help="Register hardened sandboxed workspace tools")
    p_agt.add_argument("--workspace", default=None, help="Explicit sandboxed workspace root directory")
    p_agt.add_argument("--provider", default=None, choices=("anthropic", "openai", "gemini", "xai", "ollama"))
    p_agt.add_argument("--model", default=None)
    p_agt.add_argument("--base-url", default=None)
    p_agt.add_argument("--api-key-env", default=None)
    p_agt.add_argument("--thread", default=None)
    p_agt.add_argument("--max-steps", type=int, default=12)
    p_agt.add_argument("--approve-mutations", action="store_true")
    p_agt.add_argument("--json", action="store_true")
    p_agt.set_defaults(func=_cmd_agent)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    as_json = bool(getattr(args, "json", False))
    try:
        return int(args.func(args))
    except (
        KeyError,
        ValueError,
        json.JSONDecodeError,
        StorageIntegrityError,
        HarnessContractError,
        ConstitutionalBootError,
        PermissionError,
        OSError,
        sqlite3.Error,
        RuntimeError,
    ) as exc:
        return _emit_error(type(exc).__name__, str(exc), as_json=as_json)


if __name__ == "__main__":
    raise SystemExit(main())
