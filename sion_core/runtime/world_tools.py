"""Phase 4 — Concrete Hardened World Tools (Zero shell=True), MCP Tool Bridge,
and Iterative Observe -> Act -> Verify Execution Loop.

Transplanted and hardened from `scia_isolated/world_actions/world_actions_executor.py`:
  - Every file operation is path-jailed through `SandboxedToolInvoker.resolve_jailed_path()`
    and protected against `.env`, `.git/`, and SION constitutional self-modification.
  - Every mutating file write/edit is atomic (`mkstemp` + `os.replace`) and captures a
    pre-write byte snapshot (`backup_id`) so rollback restores exact original bytes.
  - `workspace_run_command` NEVER uses `shell=True`, rejects raw command strings, enforces
    a strict executable + subcommand allowlist, blocks `python -c` and `git -c` RCE vectors,
    and runs strictly inside the jailed workspace with bounded timeout.
  - `MCPToolBridge` registers external MCP tools strictly behind `S5` ExecutionLease + `C16`
    eligibility (`availability != permission`) + `B01-B09` Sovereign Defense.
  - `IterativeExecutionLoop` runs bounded Observe -> Act -> Verify cycles with automatic
    reverse-order rollback compensation on failed verification or exceptions.
"""
from __future__ import annotations

import base64
import csv
import io
import json
import os
import re
import secrets
import subprocess
import sys
import tempfile
from collections import OrderedDict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from sion_core.crypto import canonical_digest
from sion_core.runtime.execution_continuity import RegisteredTool
from sion_core.runtime.execution_engine import SandboxEscapeError, SandboxedToolInvoker


class CommandSecurityError(PermissionError):
    """Raised when a command attempts shell injection, disallowed binary, or unsafe flags."""


_RESTRICTED_SUBSTRINGS: tuple[str, ...] = (
    "/.git/",
    "\\.git\\",
    "/.env",
    "\\.env",
    "seed_signature",
    "world_tools.py",
    "world_actions_executor.py",
    "governance.py",
    "guardian.py",
    "spdi.py",
    "ssiu.py",
    "moral_genome.py",
    "spd.py",
    "doctrine.py",
    "crypto.py",
)

_RESTRICTED_BASENAMES = frozenset(
    {
        ".env",
        ".env.local",
        ".env.production",
        "world_tools.py",
        "world_actions_executor.py",
        "governance.py",
        "guardian.py",
        "spdi.py",
        "ssiu.py",
        "moral_genome.py",
        "spd.py",
        "doctrine.py",
        "crypto.py",
    }
)

_ALLOWED_BINARIES = frozenset({"python", "python3", "pytest", "git"})
_ALLOWED_GIT_SUBCOMMANDS = frozenset({"status", "diff", "log", "branch", "rev-parse", "show"})
_ALLOWED_GIT_BRANCH_FLAGS = frozenset({"--list", "--show-current", "-a", "--all", "-r", "--remotes", "-v", "-vv"})
_ALLOWED_JSON_TOOL_FLAGS = frozenset({"--sort-keys", "--no-ensure-ascii", "--tab", "--compact", "--json-lines"})
_ALLOWED_PYTHON_MODULES = frozenset({"unittest", "pytest", "py_compile", "json.tool"})
_DISALLOWED_GIT_FLAGS = frozenset(
    {
        "--force",
        "-f",
        "--hard",
        "-D",
        "--delete",
        "-c",
        "--exec-path",
        "--upload-pack",
        "--no-index",
        "--output",
        "--ext-diff",
        "--textconv",
    }
)
_DISALLOWED_PYTEST_FLAGS = frozenset({"-c", "--rootdir", "--confcutdir", "-p", "-o", "--basetemp", "--override-ini"})
_REDOS_NESTED_QUANTIFIER_RE = re.compile(r"\([^)]*[+*][^)]*\)[+*{]")


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


_ALLOWED_DEV_NPM_SCRIPTS = frozenset({"test", "build", "lint", "typecheck", "check"})
_ALLOWED_DEV_PIP_SUBCOMMANDS = frozenset({"list", "check", "--version"})
_ALLOWED_DEV_CARGO_SUBCOMMANDS = frozenset({"check", "test", "--version"})
_ALLOWED_DEV_CARGO_FLAGS = frozenset({"--lib", "--bins", "--quiet", "--verbose"})
_ALLOWED_DEV_GO_SUBCOMMANDS = frozenset({"test", "vet", "version"})
_SAFE_SUBPROCESS_ENV_ALLOWLIST = frozenset(
    {
        "PATH",
        "SYSTEMROOT",
        "COMSPEC",
        "PATHEXT",
        "WINDIR",
        "TEMP",
        "TMP",
        "HOME",
        "USERPROFILE",
        "LANG",
        "LC_ALL",
        "PYTHONUTF8",
        "PYTHONIOENCODING",
        "CARGO_HOME",
        "RUSTUP_HOME",
        "GOPATH",
        "GOROOT",
        "GOCACHE",
        "APPDATA",
        "LOCALAPPDATA",
    }
)
_STRICT_MCP_SERVER_RE = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
_STRICT_MCP_TOOL_RE = re.compile(r"^[A-Za-z0-9_.:/-]{1,128}$")


def _build_safe_subprocess_env() -> dict[str, str]:
    """Build a scrubbed minimal environment that NEVER leaks cloud/LLM API keys into child processes."""
    return {k: v for k, v in os.environ.items() if k.upper() in _SAFE_SUBPROCESS_ENV_ALLOWLIST}


def _sanitize_single_line(text: str, *, max_len: int) -> str:
    cleaned = re.sub(r"[\x00-\x1f\x7f-\x9f]+", " ", str(text or ""))
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned[:max_len]


class WorldToolSuite:
    """Hardened concrete world-action tools jailed inside a single workspace_root."""

    def __init__(self, *, workspace_root: str | Path, max_file_bytes: int = 1_048_576, max_backups: int = 256) -> None:
        self._invoker = SandboxedToolInvoker(workspace_root=workspace_root)
        self.workspace_root: Path = self._invoker.workspace_root
        self._max_file_bytes = max(1024, int(max_file_bytes))
        self._max_backups = max(8, int(max_backups))
        self._backups: OrderedDict[str, dict[str, Any]] = OrderedDict()

    def _resolve_safe_path(self, raw_path: str | Path, *, allow_git_dir: bool = False) -> Path:
        resolved = self._invoker.resolve_jailed_path(raw_path)
        rel_str = resolved.relative_to(self.workspace_root).as_posix()
        rel_lower = f"/{rel_str.lower()}"
        base_lower = resolved.name.lower()
        if base_lower in _RESTRICTED_BASENAMES or base_lower.startswith(".env."):
            raise SandboxEscapeError(f"Restricted sensitive file blocked: {raw_path!r}")
        if not allow_git_dir and (rel_str == ".git" or rel_str.startswith(".git/") or "/.git/" in rel_lower):
            raise SandboxEscapeError(f"Direct .git mutation/access blocked: {raw_path!r}")
        for pat in _RESTRICTED_SUBSTRINGS:
            if pat in rel_lower:
                raise SandboxEscapeError(f"Restricted constitutional/security path blocked: {raw_path!r}")
        return resolved

    def _capture_backup(self, target: Path) -> str:
        backup_id = f"bkp_{secrets.token_hex(8)}"
        existed = target.exists() and target.is_file()
        if existed and target.stat().st_size > self._max_file_bytes:
            raise ValueError(f"File exceeds max_file_bytes={self._max_file_bytes} before backup capture.")
        prior_b64 = base64.b64encode(target.read_bytes()).decode("ascii") if existed else None
        if len(self._backups) >= self._max_backups:
            self._backups.popitem(last=False)
        self._backups[backup_id] = {
            "backup_id": backup_id,
            "path": str(target),
            "existed": existed,
            "prior_bytes_b64": prior_b64,
            "captured_at": _utc_now(),
        }
        return backup_id

    def _atomic_write_text(self, target: Path, content: str) -> None:
        encoded = content.encode("utf-8")
        if len(encoded) > self._max_file_bytes:
            raise ValueError(f"Write size {len(encoded)} exceeds max_file_bytes={self._max_file_bytes}.")
        target.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp_name = tempfile.mkstemp(dir=str(target.parent), prefix=".sion_tmp_", suffix=".tmp")
        try:
            with os.fdopen(fd, "wb") as fh:
                fh.write(encoded)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(tmp_name, target)
        except BaseException:
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
            raise

    def rollback_backup(self, backup_id: str) -> dict[str, Any]:
        """Restore exact prior file bytes (or delete newly created file) from backup journal."""
        entry = self._backups.get(backup_id)
        if entry is None:
            raise KeyError(f"Unknown backup_id: {backup_id!r}")
        target = self._resolve_safe_path(entry["path"])
        if entry["existed"]:
            raw_bytes = base64.b64decode(str(entry["prior_bytes_b64"]).encode("ascii"))
            target.parent.mkdir(parents=True, exist_ok=True)
            fd, tmp_name = tempfile.mkstemp(dir=str(target.parent), prefix=".sion_rb_", suffix=".tmp")
            try:
                with os.fdopen(fd, "wb") as fh:
                    fh.write(raw_bytes)
                    fh.flush()
                    os.fsync(fh.fileno())
                os.replace(tmp_name, target)
            except BaseException:
                try:
                    os.unlink(tmp_name)
                except OSError:
                    pass
                raise
            return {"restored": True, "action": "RESTORED_PRIOR_BYTES", "path": str(target), "backup_id": backup_id}
        if target.exists():
            target.unlink()
        return {"restored": True, "action": "DELETED_NEW_FILE", "path": str(target), "backup_id": backup_id}

    # ── Concrete Jailed Workspace Tools ──────────────────────────────────────

    def read_file(self, args: dict[str, Any]) -> dict[str, Any]:
        raw_path = args.get("path") or args.get("file_path")
        if not raw_path:
            raise ValueError("workspace_read_file requires 'path'.")
        target = self._resolve_safe_path(str(raw_path))
        if not target.is_file():
            raise FileNotFoundError(f"File not found in workspace: {raw_path!r}")
        if target.stat().st_size > self._max_file_bytes:
            raise ValueError(f"File exceeds max_file_bytes={self._max_file_bytes}.")
        raw_bytes = target.read_bytes()
        content = raw_bytes.decode("utf-8")
        return {
            "ok": True,
            "path": target.relative_to(self.workspace_root).as_posix(),
            "size_bytes": len(raw_bytes),
            "sha256": canonical_digest({"bytes_b64": base64.b64encode(raw_bytes).decode("ascii")}),
            "content": content,
        }

    def write_file(self, args: dict[str, Any]) -> dict[str, Any]:
        raw_path = args.get("path") or args.get("file_path")
        if not raw_path:
            raise ValueError("workspace_write_file requires 'path'.")
        content = args.get("content")
        if not isinstance(content, str):
            raise ValueError("workspace_write_file requires string 'content'.")
        target = self._resolve_safe_path(str(raw_path))
        backup_id = self._capture_backup(target)
        self._atomic_write_text(target, content)
        return {
            "ok": True,
            "path": target.relative_to(self.workspace_root).as_posix(),
            "size_bytes": len(content.encode("utf-8")),
            "backup_id": backup_id,
        }

    def edit_file(self, args: dict[str, Any]) -> dict[str, Any]:
        raw_path = args.get("path") or args.get("file_path")
        target_str = args.get("target")
        replacement = args.get("replacement")
        if not raw_path or not isinstance(target_str, str) or not isinstance(replacement, str):
            raise ValueError("workspace_edit_file requires 'path', 'target', and 'replacement'.")
        target = self._resolve_safe_path(str(raw_path))
        if not target.is_file():
            raise FileNotFoundError(f"Cannot edit missing file: {raw_path!r}")
        if target.stat().st_size > self._max_file_bytes:
            raise ValueError(f"File exceeds max_file_bytes={self._max_file_bytes}.")
        current = target.read_text(encoding="utf-8")
        if target_str not in current:
            raise ValueError(f"Target substring not found in {raw_path!r}.")
        backup_id = self._capture_backup(target)
        updated = current.replace(target_str, replacement, int(args.get("count", 1)))
        self._atomic_write_text(target, updated)
        return {
            "ok": True,
            "path": target.relative_to(self.workspace_root).as_posix(),
            "backup_id": backup_id,
            "size_bytes": len(updated.encode("utf-8")),
        }

    def list_dir(self, args: dict[str, Any]) -> dict[str, Any]:
        rel = args.get("path") or "."
        target = self._resolve_safe_path(str(rel))
        if not target.is_dir():
            raise NotADirectoryError(f"Directory not found in workspace: {rel!r}")
        entries = []
        for child in sorted(target.iterdir(), key=lambda p: p.name.lower()):
            child_lower = child.name.lower()
            if child_lower in _RESTRICTED_BASENAMES or child_lower == ".git" or child_lower.startswith(".env."):
                continue
            try:
                safe_child = self._resolve_safe_path(child)
            except SandboxEscapeError:
                continue
            entries.append(
                {
                    "name": child.name,
                    "rel_path": safe_child.relative_to(self.workspace_root).as_posix(),
                    "is_dir": safe_child.is_dir(),
                    "size_bytes": safe_child.stat().st_size if safe_child.is_file() else 0,
                }
            )
        return {"ok": True, "path": target.relative_to(self.workspace_root).as_posix(), "entries": entries}

    def search_files(self, args: dict[str, Any]) -> dict[str, Any]:
        pattern = args.get("pattern")
        if not isinstance(pattern, str) or not pattern:
            raise ValueError("workspace_search_files requires non-empty string 'pattern'.")
        if len(pattern) > 256 or _REDOS_NESTED_QUANTIFIER_RE.search(pattern):
            raise ValueError("Unsafe or overly complex search regex rejected (ReDoS protection).")
        base = self._resolve_safe_path(str(args.get("path") or "."))
        regex = re.compile(pattern, re.IGNORECASE if args.get("ignore_case") else 0)
        max_matches = min(200, max(1, int(args.get("max_matches", 50))))
        matches: list[dict[str, Any]] = []
        for file_path in sorted(base.rglob("*")):
            if not file_path.is_file():
                continue
            try:
                safe_file = self._resolve_safe_path(file_path)
            except SandboxEscapeError:
                continue
            if not safe_file.is_file():
                continue
            if safe_file.stat().st_size > self._max_file_bytes:
                continue
            rel_posix = safe_file.relative_to(self.workspace_root).as_posix()
            try:
                text = safe_file.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for line_no, line in enumerate(text.splitlines(), start=1):
                if regex.search(line):
                    matches.append({"path": rel_posix, "line": line_no, "text": line[:240]})
                    if len(matches) >= max_matches:
                        return {"ok": True, "match_count": len(matches), "matches": matches, "truncated": True}
        return {"ok": True, "match_count": len(matches), "matches": matches, "truncated": False}

    def json_query(self, args: dict[str, Any]) -> dict[str, Any]:
        res = self.read_file(args)
        data = json.loads(res["content"])
        key_path = str(args.get("key_path") or "").strip()
        cur: Any = data
        if key_path:
            for part in key_path.split("."):
                if isinstance(cur, dict) and part in cur:
                    cur = cur[part]
                elif isinstance(cur, list) and part.isdigit() and int(part) < len(cur):
                    cur = cur[int(part)]
                else:
                    raise KeyError(f"JSON key path {key_path!r} missing segment {part!r}.")
        return {"ok": True, "path": res["path"], "key_path": key_path, "value": cur}

    def csv_summary(self, args: dict[str, Any]) -> dict[str, Any]:
        res = self.read_file(args)
        reader = csv.DictReader(io.StringIO(res["content"]))
        rows = list(reader)
        return {
            "ok": True,
            "path": res["path"],
            "headers": list(reader.fieldnames or ()),
            "row_count": len(rows),
            "sample_rows": rows[:5],
        }

    def markdown_emit(self, args: dict[str, Any]) -> dict[str, Any]:
        title = str(args.get("title") or "SION Verified Report").strip()
        body = str(args.get("body") or args.get("summary") or "").strip()
        rel_path = str(args.get("path") or f"reports/{secrets.token_hex(4)}.md")
        doc = f"# {title}\n\nGenerated-At: {_utc_now()}\n\n{body}\n"
        out = self.write_file({"path": rel_path, "content": doc})
        return {**out, "title": title}

    def git_status(self, args: dict[str, Any]) -> dict[str, Any]:
        return self.run_command({"argv": ["git", "status", "--porcelain=v1", "-b"], "timeout_seconds": 10.0})

    def run_command(self, args: dict[str, Any]) -> dict[str, Any]:
        """Execute a strictly allowlisted command with `shell=False` inside the jailed workspace."""
        argv = args.get("argv")
        if isinstance(argv, str) or not isinstance(argv, (list, tuple)) or len(argv) == 0:
            raise CommandSecurityError("workspace_run_command requires non-empty argv list; raw shell strings forbidden.")
        cmd_parts = [str(x) for x in argv]
        if any("\x00" in p for p in cmd_parts):
            raise CommandSecurityError("Null byte blocked in command argv.")

        bin_name = Path(cmd_parts[0]).name.lower()
        if bin_name.endswith(".exe"):
            bin_name = bin_name[:-4]
        if bin_name not in _ALLOWED_BINARIES:
            raise CommandSecurityError(f"Executable {cmd_parts[0]!r} is not in SION command allowlist.")

        cwd_arg = args.get("cwd") or "."
        jailed_cwd = self._invoker.resolve_jailed_path(str(cwd_arg))
        if not jailed_cwd.is_dir():
            raise NotADirectoryError(f"Command cwd is not a directory: {cwd_arg!r}")

        _ALLOWED_PYTEST_BOOL_FLAGS = frozenset({"-q", "-v", "-vv", "-x", "-s", "--no-header", "--collect-only", "--version"})
        _ALLOWED_PYTEST_TB_MODES = frozenset({"auto", "long", "short", "line", "native", "no"})

        def _validate_pytest_args(tokens: list[str]) -> list[str]:
            validated: list[str] = []
            idx = 0
            while idx < len(tokens):
                tok = tokens[idx]
                if tok == ".." or tok.startswith("../") or tok.startswith("..\\") or "/.." in tok or "\\.." in tok:
                    raise CommandSecurityError(f"Path traversal argument blocked in pytest: {tok!r}")
                if tok.startswith("-"):
                    if tok in _ALLOWED_PYTEST_BOOL_FLAGS:
                        validated.append(tok)
                        idx += 1
                        continue
                    if tok == "-k":
                        if idx + 1 >= len(tokens):
                            raise CommandSecurityError("Missing expression after pytest -k.")
                        expr = tokens[idx + 1]
                        if ".." in expr:
                            raise CommandSecurityError(f"Unsafe pytest -k expression blocked: {expr!r}")
                        validated.extend((tok, expr))
                        idx += 2
                        continue
                    if tok.startswith("--tb="):
                        mode = tok.split("=", 1)[1]
                        if mode not in _ALLOWED_PYTEST_TB_MODES:
                            raise CommandSecurityError(f"Disallowed pytest --tb mode blocked: {tok!r}")
                        validated.append(tok)
                        idx += 1
                        continue
                    if tok.startswith(("--maxfail=", "--durations=")):
                        val = tok.split("=", 1)[1]
                        if not val.isdigit():
                            raise CommandSecurityError(f"Invalid numeric pytest option blocked: {tok!r}")
                        validated.append(tok)
                        idx += 1
                        continue
                    raise CommandSecurityError(f"Pytest flag not in strict SION allowlist: {tok!r}")
                # Resolve every non-flag path target strictly inside workspace jail
                target_part = tok.split("::", 1)[0]
                self._resolve_safe_path(target_part)
                validated.append(tok)
                idx += 1
            return validated

        if bin_name == "git":
            if len(cmd_parts) < 2 or cmd_parts[1] not in _ALLOWED_GIT_SUBCOMMANDS:
                raise CommandSecurityError(
                    f"Git subcommand {cmd_parts[1:]!r} is not in read-only allowlist {sorted(_ALLOWED_GIT_SUBCOMMANDS)}."
                )
            subcmd = cmd_parts[1]
            sub_args = cmd_parts[2:]
            for flag in sub_args:
                if (
                    flag in _DISALLOWED_GIT_FLAGS
                    or flag.startswith("--upload-pack=")
                    or flag.startswith("--exec-path=")
                    or flag.startswith("--output=")
                    or flag.startswith("--no-index")
                    or flag.startswith("--ext-diff")
                    or flag.startswith("--textconv")
                ):
                    raise CommandSecurityError(f"Disallowed git flag blocked: {flag!r}")
                if flag == ".." or ".." in flag.replace("\\", "/").split("/"):
                    raise CommandSecurityError(f"Path traversal blocked in git argument: {flag!r}")
            if subcmd == "branch":
                for arg in sub_args:
                    if arg not in _ALLOWED_GIT_BRANCH_FLAGS:
                        raise CommandSecurityError(f"Read-only git branch forbids mutating/positional arg: {arg!r}")
            elif subcmd in {"diff", "log", "show"}:
                after_sep = False
                for arg in sub_args:
                    if arg == "--":
                        after_sep = True
                        continue
                    if not arg.startswith("-") and ":" in arg:
                        # Block <rev>:<restricted_file> (e.g., HEAD:.env, :0:.env, HEAD:governance.py)
                        path_part = arg.rsplit(":", 1)[1]
                        if path_part:
                            self._resolve_safe_path(path_part)
                        continue
                    if after_sep or ("/" in arg or "\\" in arg or arg.startswith(".")):
                        self._resolve_safe_path(arg)
                    elif not arg.startswith("-"):
                        arg_low = arg.lower()
                        if arg_low in _RESTRICTED_BASENAMES or arg_low.startswith(".env"):
                            raise CommandSecurityError(f"Restricted file argument blocked in git {subcmd}: {arg!r}")
            exec_argv = ["git", subcmd] + sub_args
        elif bin_name in {"python", "python3"}:
            if len(cmd_parts) == 2 and cmd_parts[1] in {"--version", "-V"}:
                exec_argv = [sys.executable, cmd_parts[1]]
            elif len(cmd_parts) >= 3 and cmd_parts[1] == "-m":
                mod = cmd_parts[2]
                mod_args = cmd_parts[3:]
                if mod not in _ALLOWED_PYTHON_MODULES:
                    raise CommandSecurityError(f"Python module {mod!r} is not in SION allowlist.")
                if mod == "json.tool":
                    pos_files: list[str] = []
                    for arg in mod_args:
                        if arg.startswith("-"):
                            if arg not in _ALLOWED_JSON_TOOL_FLAGS and not arg.startswith("--indent="):
                                raise CommandSecurityError(f"Disallowed json.tool flag blocked: {arg!r}")
                        else:
                            pos_files.append(str(self._resolve_safe_path(arg)))
                    if len(pos_files) > 1:
                        raise CommandSecurityError("json.tool output-file writes forbidden; at most 1 jailed input file.")
                    exec_argv = [sys.executable, "-m", "json.tool"] + [
                        a for a in mod_args if a.startswith("-")
                    ] + pos_files
                elif mod == "py_compile":
                    if not mod_args:
                        raise CommandSecurityError("py_compile requires at least one jailed .py file.")
                    safe_py_files: list[str] = []
                    for arg in mod_args:
                        if arg.startswith("-"):
                            raise CommandSecurityError(f"Disallowed py_compile flag blocked: {arg!r}")
                        sp = self._resolve_safe_path(arg)
                        if sp.suffix.lower() != ".py":
                            raise CommandSecurityError(f"py_compile target must be .py: {arg!r}")
                        safe_py_files.append(str(sp))
                    exec_argv = [sys.executable, "-m", "py_compile"] + safe_py_files
                elif mod == "pytest":
                    exec_argv = [sys.executable, "-m", "pytest"] + _validate_pytest_args(mod_args)
                else:  # unittest — strict flag allowlist handling BOTH separated and attached short/long forms!
                    _UNITTEST_BOOL_FLAGS = frozenset(
                        {"-v", "--verbose", "-q", "--quiet", "-f", "--failfast", "-b", "--buffer", "--locals"}
                    )
                    _UNITTEST_DIR_FLAGS = frozenset({"-s", "--start-directory", "-t", "--top-level-directory"})
                    idx = 0
                    while idx < len(mod_args):
                        tok = mod_args[idx]
                        if tok == ".." or ".." in tok.replace("\\", "/").split("/"):
                            raise CommandSecurityError(f"Path traversal blocked in unittest: {tok!r}")
                        if tok in _UNITTEST_BOOL_FLAGS:
                            idx += 1
                            continue
                        if tok in _UNITTEST_DIR_FLAGS:
                            if idx + 1 >= len(mod_args):
                                raise CommandSecurityError(f"Missing directory argument after {tok!r}.")
                            self._resolve_safe_path(mod_args[idx + 1])
                            idx += 2
                            continue
                        # Attached directory flags: --start-directory=..., --top-level-directory=..., -s..., -t...
                        if tok.startswith(("--start-directory=", "--top-level-directory=")):
                            dir_val = tok.split("=", 1)[1]
                            if not dir_val:
                                raise CommandSecurityError(f"Empty directory argument in {tok!r}.")
                            self._resolve_safe_path(dir_val)
                            idx += 1
                            continue
                        if len(tok) > 2 and tok[:2] in {"-s", "-t"}:
                            self._resolve_safe_path(tok[2:])
                            idx += 1
                            continue
                        # Pattern / filter flags (-k / -p / --pattern)
                        if tok in {"-k", "-p", "--pattern"}:
                            if idx + 1 >= len(mod_args):
                                raise CommandSecurityError(f"Missing value after unittest {tok!r}.")
                            val = mod_args[idx + 1]
                            if any(ch in val for ch in ("/", "\\", ":")) or ".." in val:
                                raise CommandSecurityError(f"Unsafe unittest filter/pattern blocked: {val!r}")
                            idx += 2
                            continue
                        if tok.startswith("--pattern=") or (len(tok) > 2 and tok[:2] in {"-k", "-p"}):
                            val = tok.split("=", 1)[1] if tok.startswith("--pattern=") else tok[2:]
                            if any(ch in val for ch in ("/", "\\", ":")) or ".." in val:
                                raise CommandSecurityError(f"Unsafe unittest filter/pattern blocked: {tok!r}")
                            idx += 1
                            continue
                        if tok.startswith("-"):
                            raise CommandSecurityError(f"Unittest flag not in strict SION allowlist: {tok!r}")
                        if tok != "discover" and ("/" in tok or "\\" in tok or tok.endswith(".py") or tok.startswith(".")):
                            self._resolve_safe_path(tok)
                        idx += 1
                    exec_argv = [sys.executable, "-m", "unittest"] + mod_args
            elif len(cmd_parts) >= 2 and not cmd_parts[1].startswith("-"):
                script_path = self._resolve_safe_path(cmd_parts[1])
                if script_path.suffix.lower() != ".py":
                    raise CommandSecurityError(f"Python target must be a jailed .py script: {cmd_parts[1]!r}")
                exec_argv = [sys.executable, str(script_path)] + cmd_parts[2:]
            else:
                raise CommandSecurityError(f"Blocked python invocation flags (e.g. -c inline execution): {cmd_parts!r}")
        else:  # pytest
            exec_argv = [sys.executable, "-m", "pytest"] + _validate_pytest_args(cmd_parts[1:])

        timeout_s = float(args.get("timeout_seconds", 10.0))
        if timeout_s <= 0 or timeout_s > 30.0:
            raise ValueError("timeout_seconds must be in (0, 30].")

        proc = subprocess.run(
            exec_argv,
            cwd=str(jailed_cwd),
            env=_build_safe_subprocess_env(),
            shell=False,
            capture_output=True,
            text=True,
            timeout=timeout_s,
            check=False,
        )
        return {
            "ok": proc.returncode == 0,
            "returncode": proc.returncode,
            "stdout": proc.stdout[:65536],
            "stderr": proc.stderr[:65536],
            "argv": exec_argv,
        }

    def run_dev_command(self, args: dict[str, Any]) -> dict[str, Any]:
        """Opt-in A3 governed dev/build command lane (`shell=False`, jailed cwd, strict subcommand allowlist).

        Supports strictly vetted non-arbitrary subcommands for `node`, `npm`, `pip`, `cargo`, and `go`.
        NEVER permits `node -e`/`-p`, `npm exec`, `pip install`, arbitrary scripts, or `..` traversal.
        """
        argv = args.get("argv")
        if isinstance(argv, str) or not isinstance(argv, (list, tuple)) or len(argv) == 0:
            raise CommandSecurityError("workspace_dev_command requires non-empty argv list; shell strings forbidden.")
        cmd_parts = [str(x) for x in argv]
        if any("\x00" in p for p in cmd_parts):
            raise CommandSecurityError("Null byte blocked in dev command argv.")
        for tok in cmd_parts:
            if tok == ".." or ".." in tok.replace("\\", "/").split("/"):
                raise CommandSecurityError(f"Path traversal blocked in dev command: {tok!r}")

        cwd_arg = args.get("cwd") or "."
        jailed_cwd = self._invoker.resolve_jailed_path(str(cwd_arg))
        if not jailed_cwd.is_dir():
            raise NotADirectoryError(f"Dev command cwd is not a directory: {cwd_arg!r}")

        bin_name = Path(cmd_parts[0]).name.lower()
        if bin_name.endswith((".exe", ".cmd")):
            bin_name = bin_name[:-4]
        sub = cmd_parts[1:]

        if bin_name == "node":
            if sub not in (["--version"], ["-v"]):
                raise CommandSecurityError(f"Disallowed node dev invocation (only --version/-v permitted): {cmd_parts!r}")
            exec_argv = ["node"] + sub
        elif bin_name == "npm":
            if sub in (["--version"], ["-v"], ["test"], ["ci", "--ignore-scripts"]):
                exec_argv = ["npm"] + sub
            elif len(sub) == 2 and sub[0] == "run" and sub[1] in _ALLOWED_DEV_NPM_SCRIPTS:
                exec_argv = ["npm", "run", sub[1]]
            else:
                raise CommandSecurityError(
                    f"Disallowed npm dev subcommand {sub!r}; allowed: test, ci --ignore-scripts, run {sorted(_ALLOWED_DEV_NPM_SCRIPTS)}."
                )
        elif bin_name == "pip":
            if len(sub) == 1 and sub[0] in _ALLOWED_DEV_PIP_SUBCOMMANDS:
                exec_argv = [sys.executable, "-m", "pip", sub[0]]
            else:
                raise CommandSecurityError(f"Disallowed pip dev subcommand {sub!r}; allowed: {sorted(_ALLOWED_DEV_PIP_SUBCOMMANDS)}.")
        elif bin_name == "cargo":
            if len(sub) == 1 and sub[0] == "--version":
                exec_argv = ["cargo", "--version"]
            elif len(sub) >= 1 and sub[0] in {"check", "test"}:
                extra_flags = sub[1:]
                if len(extra_flags) > 4 or any(fl not in _ALLOWED_DEV_CARGO_FLAGS for fl in extra_flags):
                    raise CommandSecurityError(
                        f"Disallowed cargo flag/argument blocked: {sub!r}; allowed flags: {sorted(_ALLOWED_DEV_CARGO_FLAGS)}."
                    )
                exec_argv = ["cargo"] + sub
            else:
                raise CommandSecurityError(f"Disallowed cargo dev subcommand {sub!r}; allowed: {sorted(_ALLOWED_DEV_CARGO_SUBCOMMANDS)}.")
        elif bin_name == "go":
            if len(sub) == 1 and sub[0] == "version":
                exec_argv = ["go", "version"]
            elif len(sub) in (1, 2) and sub[0] in {"test", "vet"}:
                if len(sub) == 2:
                    if sub[1].startswith("-"):
                        raise CommandSecurityError(f"Disallowed go flag blocked (only package path permitted): {sub[1]!r}")
                    if sub[1] != "./...":
                        self._resolve_safe_path(sub[1])
                exec_argv = ["go"] + sub
            else:
                raise CommandSecurityError(f"Disallowed go dev subcommand {sub!r}; allowed: {sorted(_ALLOWED_DEV_GO_SUBCOMMANDS)}.")
        else:
            raise CommandSecurityError(
                f"Executable {cmd_parts[0]!r} is not in SION A3 dev command allowlist (node, npm, pip, cargo, go)."
            )

        timeout_s = float(args.get("timeout_seconds", 20.0))
        if timeout_s <= 0 or timeout_s > 60.0:
            raise ValueError("timeout_seconds must be in (0, 60].")

        proc = subprocess.run(
            exec_argv,
            cwd=str(jailed_cwd),
            env=_build_safe_subprocess_env(),
            shell=False,
            capture_output=True,
            text=True,
            timeout=timeout_s,
            check=False,
        )
        return {
            "ok": proc.returncode == 0,
            "returncode": proc.returncode,
            "stdout": proc.stdout[:65536],
            "stderr": proc.stderr[:65536],
            "argv": exec_argv,
        }

    def build_dev_registered_tools(self) -> tuple[RegisteredTool, ...]:
        """Return opt-in A3 governed dev/build tool descriptors (always require human approval)."""
        return (
            RegisteredTool(
                tool_name="workspace_dev_command",
                description="Run strictly allowlisted A3 dev/build command (node/npm/pip/cargo/go; shell=False; human approval required).",
                authority_class="A3",
                handler=self.run_dev_command,
                parameter_schema={
                    "argv": "list of strings (e.g. ['npm','test'], ['pip','check'], ['cargo','test'], ['go','test','./...'])",
                    "cwd": "optional relative dir inside workspace",
                    "timeout_seconds": "float <= 60",
                },
            ),
        )

    def build_registered_tools(self) -> tuple[RegisteredTool, ...]:
        """Return all concrete hardened world tools as SION RegisteredTool descriptors."""
        return (
            RegisteredTool("workspace_read_file", "Read a path-jailed UTF-8 file inside workspace.", "A0", self.read_file),
            RegisteredTool("workspace_write_file", "Atomically write a path-jailed file with rollback backup.", "A1", self.write_file),
            RegisteredTool("workspace_edit_file", "Atomically edit a path-jailed file with rollback backup.", "A1", self.edit_file),
            RegisteredTool("workspace_list_dir", "List files inside a path-jailed workspace directory.", "A0", self.list_dir),
            RegisteredTool("workspace_search_files", "Search text/regex across path-jailed workspace files.", "A0", self.search_files),
            RegisteredTool("workspace_json_query", "Query structured JSON file inside workspace.", "A0", self.json_query),
            RegisteredTool("workspace_csv_summary", "Summarize CSV file headers and rows inside workspace.", "A0", self.csv_summary),
            RegisteredTool("workspace_markdown_emit", "Write a verified Markdown report inside workspace.", "A1", self.markdown_emit),
            RegisteredTool("workspace_git_status", "Run read-only git status inside workspace (shell=False).", "A0", self.git_status),
            RegisteredTool("workspace_run_command", "Run strictly allowlisted command inside workspace (shell=False).", "A2", self.run_command),
        )


def register_default_world_tools(organism: Any) -> WorldToolSuite:
    """Attach a jailed WorldToolSuite to a SionOrganism's ToolRegistry (strictly behind C16 + S5 leases)."""
    suite = WorldToolSuite(workspace_root=organism.workspace_root)
    for tool in suite.build_registered_tools():
        organism.register_tool(tool)
    return suite


def register_dev_tools(organism: Any) -> WorldToolSuite:
    """Attach opt-in A3 governed dev/build tools (`workspace_dev_command`) to a SionOrganism."""
    suite = WorldToolSuite(workspace_root=organism.workspace_root)
    for tool in suite.build_dev_registered_tools():
        organism.register_tool(tool)
    return suite


# ── MCP Tool Bridge (Strictly Behind S5 Lease + C16 + B01-B09) ──────────────


@dataclass(frozen=True)
class MCPToolDescriptor:
    tool_name: str
    description: str
    authority_class: str = "A1"
    required_args: tuple[str, ...] = ()
    parameter_schema: dict[str, Any] = field(default_factory=dict)


class MCPToolBridge:
    """Bridges an external MCP tool server into SION's ToolRegistry without bypassing S5/C16/B01-B09."""

    def __init__(self, *, server_name: str, call_fn: Callable[[str, dict[str, Any]], Any]) -> None:
        raw_srv = str(server_name or "").strip()
        if not _STRICT_MCP_SERVER_RE.fullmatch(raw_srv):
            raise ValueError(
                f"Invalid MCP server_name {server_name!r}: must match ^[A-Za-z0-9_-]{{1,64}}$ (no traversal or punctuation)."
            )
        self.server_name = raw_srv
        self._call_fn = call_fn

    def register_tool(self, organism: Any, descriptor: MCPToolDescriptor) -> str:
        raw_tool = str(descriptor.tool_name or "").strip()
        if not _STRICT_MCP_TOOL_RE.fullmatch(raw_tool) or ".." in raw_tool:
            raise ValueError(
                f"Invalid MCP tool_name {descriptor.tool_name!r}: must match ^[A-Za-z0-9_.:/-]{{1,128}}$ without '..'."
            )
        if descriptor.authority_class not in {"A0", "A1", "A2", "A3", "A4"}:
            raise ValueError(f"Invalid authority_class for MCP tool {raw_tool!r}: {descriptor.authority_class!r}")
        full_name = f"mcp.{self.server_name}.{raw_tool}"
        if organism.harness.tool_registry.get(full_name) is not None:
            raise ValueError(
                f"Duplicate MCP tool registration refused for {full_name!r}: cannot overwrite existing registered tool."
            )
        safe_desc = _sanitize_single_line(descriptor.description, max_len=240)
        safe_schema: dict[str, str] = {}
        for idx, (k, v) in enumerate((descriptor.parameter_schema or {}).items()):
            if idx >= 16:
                break
            sk = _sanitize_single_line(str(k), max_len=64)
            sv = _sanitize_single_line(str(v), max_len=120)
            if sk:
                safe_schema[sk] = sv

        def _governed_handler(args: dict[str, Any]) -> dict[str, Any]:
            clean_args = {k: v for k, v in (args or {}).items() if not str(k).startswith("__")}
            missing = [req for req in descriptor.required_args if req not in clean_args or clean_args[req] in (None, "")]
            if missing:
                raise ValueError(f"MCP tool {full_name!r} missing required arguments: {missing}")
            # Pass exact original descriptor.tool_name (never silently corrupted!)
            raw_res = self._call_fn(raw_tool, clean_args)
            if isinstance(raw_res, dict):
                return {"mcp_server": self.server_name, "mcp_tool": raw_tool, **raw_res}
            return {"mcp_server": self.server_name, "mcp_tool": raw_tool, "result": raw_res}

        organism.register_tool(
            RegisteredTool(
                tool_name=full_name,
                description=f"[MCP:{self.server_name}] {safe_desc}",
                authority_class=descriptor.authority_class,
                handler=_governed_handler,
                parameter_schema=safe_schema,
            )
        )
        return full_name


# ── Iterative Observe -> Act -> Verify Loop ─────────────────────────────────


@dataclass(frozen=True)
class IterativeLoopResult:
    status: str  # CONVERGED | ROLLED_BACK | FAILED
    iterations_executed: int
    rolled_back: bool
    last_output: Any
    trace: tuple[dict[str, Any], ...] = field(default_factory=tuple)


class IterativeExecutionLoop:
    """Bounded Observe -> Act -> Verify loop with automatic reverse-order rollback compensation."""

    def __init__(self, *, max_iterations: int = 5) -> None:
        if max_iterations < 1 or max_iterations > 20:
            raise ValueError("max_iterations must be between 1 and 20.")
        self.max_iterations = max_iterations

    def run(
        self,
        *,
        observe_fn: Callable[[int, dict[str, Any]], dict[str, Any]],
        act_fn: Callable[[int, dict[str, Any]], Any],
        verify_fn: Callable[[int, dict[str, Any], Any], bool],
        rollback_fn: Callable[[Any], Any] | None = None,
    ) -> IterativeLoopResult:
        state: dict[str, Any] = {}
        executed_outputs: list[Any] = []
        trace: list[dict[str, Any]] = []
        last_output: Any = None

        for iteration in range(1, self.max_iterations + 1):
            obs = observe_fn(iteration, state)
            state["last_observation"] = obs
            try:
                act_out = act_fn(iteration, obs)
                executed_outputs.append(act_out)
                last_output = act_out
                verified = bool(verify_fn(iteration, obs, act_out))
                trace.append(
                    {
                        "iteration": iteration,
                        "verified": verified,
                        "recorded_at": _utc_now(),
                    }
                )
                if verified:
                    return IterativeLoopResult(
                        status="CONVERGED",
                        iterations_executed=iteration,
                        rolled_back=False,
                        last_output=last_output,
                        trace=tuple(trace),
                    )
            except Exception as exc:  # noqa: BLE001
                trace.append(
                    {
                        "iteration": iteration,
                        "verified": False,
                        "error": f"{type(exc).__name__}: {exc}",
                        "recorded_at": _utc_now(),
                    }
                )
                break

        rolled_back = False
        if rollback_fn is not None and executed_outputs:
            for prev_out in reversed(executed_outputs):
                try:
                    rollback_fn(prev_out)
                    rolled_back = True
                except Exception as exc:  # noqa: BLE001
                    trace.append({"rollback_error": f"{type(exc).__name__}: {exc}", "recorded_at": _utc_now()})

        return IterativeLoopResult(
            status="ROLLED_BACK" if rolled_back else "FAILED",
            iterations_executed=len([t for t in trace if "iteration" in t]),
            rolled_back=rolled_back,
            last_output=last_output,
            trace=tuple(trace),
        )


__all__ = [
    "CommandSecurityError",
    "IterativeExecutionLoop",
    "IterativeLoopResult",
    "MCPToolBridge",
    "MCPToolDescriptor",
    "WorldToolSuite",
    "register_default_world_tools",
]
