"""Autonomy Phase B (FORGE C20) — Real MCP JSON-RPC 2.0 Clients (stdio + Streamable HTTP)
and SSRF-Hardened Governed Web Fetch & Web Search Tools.

Constitutional & Security Invariants:
  - Every discovered MCP tool is registered strictly through `MCPToolBridge` into SION's
    `ToolRegistry` (`mcp.<server>.<tool>`) so EVERY invocation still requires a real
    Ed25519-signed `S5 ExecutionLease` + `C16` eligibility + `B01-B09` Sovereign Defense +
    `S6 ExecutionReceipt`. Availability NEVER equals permission.
  - `MCPStdioClient` runs strictly with `shell=False`, explicit argv list, safe minimal
    environment inheritance (blocking loader/interpreter hijacking in `extra_env`),
    bounded continuous stderr draining (zero pipe-buffer deadlocks), single lifecycle-owned
    stdout reader thread + bounded queue (zero leaked threads or protocol desync), and
    fail-closed subprocess termination on timeout or close.
  - `MCPHttpClient` enforces SSRF-hardened HTTPS (or opt-in loopback), strict JSON-RPC ID
    matching, thread safety (`RLock`), and scrubbing of all auth headers from error strings.
  - `GovernedWebTools` enforces fail-closed HTTPS + SSRF/CGNAT/DNS validation, disabled
    HTTP 30x redirects, linear `O(n)` stdlib `HTMLParser` extraction (zero ReDoS, handles
    malformed/unclosed `<script>`), full-body chunked prompt-injection scanning, and
    strict validation of every unwrapped search result URL.
"""
from __future__ import annotations

import collections
import html
import html.parser
import json
import os
import queue
import re
import subprocess
import threading
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable

from sion_core.runtime.execution_continuity import RegisteredTool
from sion_core.runtime.llm_connectors import (
    HTTPTransportFn,
    LLMConnectorSecurityError,
    _NoRedirectHandler,
    _validate_endpoint_url,
    default_urllib_json_transport,
)
from sion_core.runtime.world_tools import MCPToolBridge, MCPToolDescriptor
from sion_core.signal_analysis import analyze_operation_signal


class MCPProtocolError(RuntimeError):
    """Raised when an MCP server violates JSON-RPC 2.0 framing, returns an error, or times out."""


class WebSecurityError(PermissionError):
    """Raised when a web fetch/search request violates SSRF, HTTPS, redirect, or size boundaries."""


_MAX_MCP_MESSAGE_BYTES = 2 * 1024 * 1024  # 2 MiB
_MAX_WEB_RESPONSE_BYTES = 512 * 1024  # 512 KiB
_SAFE_ENV_ALLOWLIST = frozenset(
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
    }
)
_FORBIDDEN_EXTRA_ENV_KEYS = frozenset(
    {
        "PATH",
        "PYTHONPATH",
        "PYTHONSTARTUP",
        "PYTHONHOME",
        "PYTHONINSPECT",
        "LD_PRELOAD",
        "LD_LIBRARY_PATH",
        "DYLD_INSERT_LIBRARIES",
        "DYLD_LIBRARY_PATH",
        "NODE_OPTIONS",
        "COMSPEC",
        "SYSTEMROOT",
        "PATHEXT",
        "WINDIR",
        "BASH_ENV",
        "ENV",
        "PERL5OPT",
        "RUBYOPT",
    }
)
_WS_COLLAPSE_RE = re.compile(r"[ \t\r\f\v]+")
_BLANK_LINES_RE = re.compile(r"\n{3,}")
_SUPPRESSED_HTML_TAGS = frozenset({"script", "style", "noscript", "template"})
_BLOCK_HTML_TAGS = frozenset({"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article"})


class _SafeHTMLTextExtractor(html.parser.HTMLParser):
    """Linear O(n) HTML-to-text extractor immune to ReDoS and malformed/unclosed <script> tags."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._suppress_depth = 0
        self._chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in _SUPPRESSED_HTML_TAGS:
            self._suppress_depth += 1
        elif self._suppress_depth == 0 and t in _BLOCK_HTML_TAGS:
            self._chunks.append("\n")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in _SUPPRESSED_HTML_TAGS:
            if self._suppress_depth > 0:
                self._suppress_depth -= 1
        elif self._suppress_depth == 0 and t in _BLOCK_HTML_TAGS:
            self._chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if self._suppress_depth == 0 and data:
            self._chunks.append(data)

    def get_text(self) -> str:
        raw = "".join(self._chunks)
        lines = [_WS_COLLAPSE_RE.sub(" ", ln).strip() for ln in raw.splitlines()]
        text = "\n".join(ln for ln in lines if ln)
        return _BLANK_LINES_RE.sub("\n\n", text).strip()


class _DDGResultParser(html.parser.HTMLParser):
    """Linear O(n) DuckDuckGo HTML result parser (immune to quadratic regex ReDoS)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[str, str]] = []
        self.snippets: list[str] = []
        self._in_title = False
        self._cur_href = ""
        self._cur_title_parts: list[str] = []
        self._in_snippet = False
        self._snippet_depth = 0
        self._cur_snippet_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        cls_tokens = set(attr_map.get("class", "").split())
        if t == "a" and "result__a" in cls_tokens and attr_map.get("href"):
            self._in_title = True
            self._cur_href = attr_map["href"]
            self._cur_title_parts = []
        elif t in {"a", "div"} and "result__snippet" in cls_tokens:
            self._in_snippet = True
            self._snippet_depth = 1
            self._cur_snippet_parts = []
        elif self._in_snippet:
            self._snippet_depth += 1

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if self._in_title and t == "a":
            self.links.append((self._cur_href, _WS_COLLAPSE_RE.sub(" ", "".join(self._cur_title_parts)).strip()))
            self._in_title = False
            self._cur_href = ""
            self._cur_title_parts = []
        if self._in_snippet:
            self._snippet_depth -= 1
            if self._snippet_depth <= 0:
                self.snippets.append(_WS_COLLAPSE_RE.sub(" ", "".join(self._cur_snippet_parts)).strip())
                self._in_snippet = False
                self._snippet_depth = 0
                self._cur_snippet_parts = []

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._cur_title_parts.append(data)
        if self._in_snippet:
            self._cur_snippet_parts.append(data)


def _strip_html_to_text(raw_html: str) -> str:
    parser = _SafeHTMLTextExtractor()
    parser.feed(raw_html or "")
    parser.close()
    return parser.get_text()


def _scan_text_for_security_warnings(tool_name: str, text: str) -> list[str]:
    """Scan full untrusted external text in overlapping 4,000-char windows so nothing hides past char 4,000."""
    if not text:
        return []
    found: set[str] = set()
    step = 3500
    win = 4000
    for start in range(0, len(text), step):
        chunk = text[start : start + win]

        class _WebProbe:
            arguments: dict[str, Any] = {}
            stated_intent = ""
            origin_text = ""
            foreseeable_effects: tuple[str, ...] = ()

        probe = _WebProbe()
        probe.tool_name = tool_name  # type: ignore[attr-defined]
        probe.proposed_plan = (chunk,)  # type: ignore[attr-defined]
        probe.llm_output = chunk  # type: ignore[attr-defined]
        sig = analyze_operation_signal(probe)
        found.update(sig.matched_categories.keys())
        if start + win >= len(text):
            break
    return sorted(found)


# ── Real MCP JSON-RPC 2.0 Stdio Client ──────────────────────────────────────


class MCPStdioClient:
    """Real Model Context Protocol (MCP) JSON-RPC 2.0 client over subprocess stdio (`shell=False`)."""

    def __init__(
        self,
        *,
        command: list[str] | tuple[str, ...],
        cwd: str | Path | None = None,
        extra_env: dict[str, str] | None = None,
        timeout_seconds: float = 15.0,
    ) -> None:
        if isinstance(command, str) or not command:
            raise ValueError("MCPStdioClient requires a non-empty argv list (shell=False).")
        self._command = [str(x) for x in command]
        if any("\x00" in p for p in self._command):
            raise ValueError("Null byte forbidden in MCP server command.")
        self._cwd = str(Path(cwd).resolve()) if cwd is not None else None
        cleaned_extra: dict[str, str] = {}
        for k, v in (extra_env or {}).items():
            ks = str(k).strip()
            if not ks or ks.upper() in _FORBIDDEN_EXTRA_ENV_KEYS:
                raise ValueError(f"Forbidden loader/system environment override in MCP extra_env: {k!r}")
            cleaned_extra[ks] = str(v)
        self._extra_env = cleaned_extra
        self._timeout = max(1.0, min(60.0, float(timeout_seconds)))
        self._proc: subprocess.Popen[str] | None = None
        self._stdout_queue: queue.Queue[tuple[str, Any]] | None = None
        self._stderr_tail: collections.deque[str] = collections.deque(maxlen=32)
        self._lock = threading.RLock()
        self._next_id = 1
        self._initialized = False

    def __enter__(self) -> "MCPStdioClient":
        self.start()
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    def _build_safe_env(self) -> dict[str, str]:
        env = {k: v for k, v in os.environ.items() if k.upper() in _SAFE_ENV_ALLOWLIST}
        for k, v in self._extra_env.items():
            env[k] = v
        return env

    def _spawn_io_threads(self, proc: subprocess.Popen[str], out_q: queue.Queue[tuple[str, Any]]) -> None:
        def _stdout_pump() -> None:
            try:
                assert proc.stdout is not None
                while True:
                    line = proc.stdout.readline(_MAX_MCP_MESSAGE_BYTES + 1)
                    if not line:
                        out_q.put(("EOF", None))
                        return
                    if len(line.encode("utf-8")) > _MAX_MCP_MESSAGE_BYTES:
                        out_q.put(("ERR", MCPProtocolError("Inbound MCP JSON-RPC line exceeded 2 MiB limit.")))
                        return
                    out_q.put(("LINE", line))
            except Exception as exc:  # noqa: BLE001
                out_q.put(("ERR", exc))

        def _stderr_drain() -> None:
            try:
                assert proc.stderr is not None
                while True:
                    chunk = proc.stderr.read(4096)
                    if not chunk:
                        return
                    self._stderr_tail.append(chunk[:256])
            except Exception:  # noqa: BLE001
                return

        threading.Thread(target=_stdout_pump, daemon=True, name="sion-mcp-stdout").start()
        threading.Thread(target=_stderr_drain, daemon=True, name="sion-mcp-stderr").start()

    def start(self) -> dict[str, Any]:
        """Start the MCP stdio subprocess and complete the MCP `initialize` handshake."""
        with self._lock:
            if self._proc is None:
                self._stderr_tail.clear()
                proc = subprocess.Popen(
                    self._command,
                    cwd=self._cwd,
                    env=self._build_safe_env(),
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    shell=False,
                    bufsize=1,
                )
                out_q: queue.Queue[tuple[str, Any]] = queue.Queue(maxsize=128)
                self._proc = proc
                self._stdout_queue = out_q
                self._spawn_io_threads(proc, out_q)
            if not self._initialized:
                init_res = self._rpc(
                    "initialize",
                    {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {},
                        "clientInfo": {"name": "SION", "version": "1.0.0"},
                    },
                )
                self._notify("notifications/initialized", {})
                self._initialized = True
                return init_res
            return {"status": "ALREADY_INITIALIZED"}

    def _send_json(self, payload: dict[str, Any]) -> None:
        if self._proc is None or self._proc.stdin is None:
            raise MCPProtocolError("MCP stdio process is not running.")
        line = json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n"
        if len(line.encode("utf-8")) > _MAX_MCP_MESSAGE_BYTES:
            raise MCPProtocolError("Outbound MCP JSON-RPC message exceeds 2 MiB limit.")
        self._proc.stdin.write(line)
        self._proc.stdin.flush()

    def _read_line_with_timeout(self) -> str:
        if self._proc is None or self._stdout_queue is None:
            raise MCPProtocolError("MCP stdio process is not running.")
        try:
            kind, payload = self._stdout_queue.get(timeout=self._timeout)
        except queue.Empty as exc:
            # Fail-closed on timeout: terminate wedged child so no protocol desync or zombie thread persists!
            self.close()
            raise MCPProtocolError(f"MCP stdio server timed out after {self._timeout}s (process terminated).") from exc
        if kind == "ERR":
            self.close()
            if isinstance(payload, MCPProtocolError):
                raise payload
            raise MCPProtocolError(f"MCP stdio read error: {payload}") from payload
        if kind == "EOF":
            self.close()
            raise MCPProtocolError("MCP stdio server closed stdout unexpectedly.")
        return str(payload)

    def _notify(self, method: str, params: dict[str, Any]) -> None:
        self._send_json({"jsonrpc": "2.0", "method": method, "params": params})

    def _rpc(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        req_id = self._next_id
        self._next_id += 1
        self._send_json({"jsonrpc": "2.0", "id": req_id, "method": method, "params": params})
        # Skip server-initiated notifications until matching response id arrives (bounded iterations)
        for _ in range(32):
            raw_line = self._read_line_with_timeout().strip()
            if not raw_line:
                continue
            try:
                msg = json.loads(raw_line)
            except json.JSONDecodeError as exc:
                raise MCPProtocolError(f"Invalid JSON from MCP stdio server: {exc}") from exc
            if not isinstance(msg, dict):
                raise MCPProtocolError("Malformed non-object JSON-RPC frame from MCP stdio server.")
            if msg.get("id") != req_id:
                continue
            if "error" in msg and msg["error"] is not None:
                raise MCPProtocolError(f"MCP error ({method}): {msg['error']}")
            result = msg.get("result")
            return result if isinstance(result, dict) else {"value": result}
        raise MCPProtocolError(f"MCP server did not return matching response for id={req_id}.")

    def list_tools(self) -> tuple[dict[str, Any], ...]:
        with self._lock:
            if not self._initialized:
                self.start()
            res = self._rpc("tools/list", {})
            tools = res.get("tools") or []
            return tuple(t for t in tools if isinstance(t, dict) and t.get("name"))

    def call_tool(self, tool_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            if not self._initialized:
                self.start()
            return self._rpc("tools/call", {"name": tool_name, "arguments": dict(arguments or {})})

    def close(self) -> None:
        with self._lock:
            proc = self._proc
            self._proc = None
            self._stdout_queue = None
            self._initialized = False
            if proc is not None:
                try:
                    if proc.stdin:
                        proc.stdin.close()
                except OSError:
                    pass
                try:
                    proc.terminate()
                    proc.wait(timeout=2.0)
                except Exception:  # noqa: BLE001
                    try:
                        proc.kill()
                        proc.wait(timeout=1.0)
                    except Exception:  # noqa: BLE001
                        pass
                for stream in (proc.stdout, proc.stderr):
                    try:
                        if stream is not None:
                            stream.close()
                    except OSError:
                        pass


# ── Real MCP JSON-RPC 2.0 Streamable HTTP Client ────────────────────────────


class MCPHttpClient:
    """Real MCP JSON-RPC 2.0 client over SSRF-hardened HTTPS (or explicitly opted-in loopback HTTP)."""

    def __init__(
        self,
        *,
        endpoint_url: str,
        headers: dict[str, str] | None = None,
        allow_loopback: bool = False,
        timeout_seconds: float = 20.0,
        http_transport: HTTPTransportFn | None = None,
    ) -> None:
        self._allow_loopback = bool(allow_loopback)
        self.endpoint_url = _validate_endpoint_url(endpoint_url, allow_loopback=self._allow_loopback)
        self._headers = {str(k): str(v) for k, v in (headers or {}).items()}
        self._timeout = max(1.0, min(60.0, float(timeout_seconds)))
        self._transport: HTTPTransportFn = http_transport or default_urllib_json_transport
        self._lock = threading.RLock()
        self._next_id = 1
        self._initialized = False

    def _scrub_header_secrets(self, message: str) -> str:
        out = str(message)
        for val in self._headers.values():
            if len(val) >= 4:
                out = out.replace(val, "[REDACTED]")
                for tok in val.split():
                    if len(tok) >= 6:
                        out = out.replace(tok, "[REDACTED]")
        return out

    def _rpc(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            _validate_endpoint_url(self.endpoint_url, allow_loopback=self._allow_loopback)
            req_id = self._next_id
            self._next_id += 1
            body = {"jsonrpc": "2.0", "id": req_id, "method": method, "params": params}
            hdrs = {"Accept": "application/json", **self._headers}
            try:
                status, data = self._transport(self.endpoint_url, hdrs, body, self._timeout)
            except Exception as exc:  # noqa: BLE001
                raise MCPProtocolError(
                    f"MCP HTTP transport error ({method}): {self._scrub_header_secrets(str(exc))}"
                ) from exc
            if status < 200 or status >= 300:
                raise MCPProtocolError(
                    f"MCP HTTP server returned HTTP {status}: {self._scrub_header_secrets(str(data)[:300])}"
                )
            if not isinstance(data, dict):
                raise MCPProtocolError("MCP HTTP server returned non-object JSON payload.")
            if data.get("id") != req_id:
                raise MCPProtocolError(
                    f"MCP HTTP JSON-RPC response id mismatch: expected {req_id!r}, got {data.get('id')!r}."
                )
            if "error" in data and data["error"] is not None:
                raise MCPProtocolError(
                    f"MCP HTTP error ({method}): {self._scrub_header_secrets(str(data['error']))}"
                )
            result = data.get("result")
            return result if isinstance(result, dict) else {"value": result}

    def start(self) -> dict[str, Any]:
        with self._lock:
            if not self._initialized:
                res = self._rpc(
                    "initialize",
                    {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {},
                        "clientInfo": {"name": "SION", "version": "1.0.0"},
                    },
                )
                self._initialized = True
                return res
            return {"status": "ALREADY_INITIALIZED"}

    def list_tools(self) -> tuple[dict[str, Any], ...]:
        with self._lock:
            if not self._initialized:
                self.start()
            res = self._rpc("tools/list", {})
            tools = res.get("tools") or []
            return tuple(t for t in tools if isinstance(t, dict) and t.get("name"))

    def call_tool(self, tool_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            if not self._initialized:
                self.start()
            return self._rpc("tools/call", {"name": tool_name, "arguments": dict(arguments or {})})

    def close(self) -> None:
        with self._lock:
            self._initialized = False


def attach_mcp_client_to_organism(
    organism: Any,
    *,
    server_name: str,
    client: MCPStdioClient | MCPHttpClient,
    default_authority_class: str = "A2",
) -> tuple[str, ...]:
    """Discover all tools from an MCP client and mount them strictly behind S5/C16/B01-B09."""
    if default_authority_class not in {"A0", "A1", "A2", "A3", "A4"}:
        raise ValueError(f"Invalid default_authority_class: {default_authority_class!r}")
    bridge = MCPToolBridge(server_name=server_name, call_fn=client.call_tool)
    registered_names: list[str] = []
    for tool_spec in client.list_tools():
        tname = str(tool_spec["name"]).strip()
        tdesc = str(tool_spec.get("description") or f"MCP tool {tname}").strip()
        input_schema = tool_spec.get("inputSchema") if isinstance(tool_spec.get("inputSchema"), dict) else {}
        req_fields = tuple(str(x) for x in (input_schema.get("required") or ()))
        props = input_schema.get("properties") if isinstance(input_schema.get("properties"), dict) else {}
        arg_summary = {
            str(k): str(v.get("description") or v.get("type") or "any")
            for k, v in props.items()
            if isinstance(v, dict)
        }
        full_name = bridge.register_tool(
            organism,
            MCPToolDescriptor(
                tool_name=tname,
                description=tdesc,
                authority_class=default_authority_class,
                required_args=req_fields,
                parameter_schema=arg_summary,
            ),
        )
        registered_names.append(full_name)
    return tuple(registered_names)


# ── Governed SSRF-Hardened Web Fetch & Search Tools ─────────────────────────


WebGetTransportFn = Callable[[str, dict[str, str], float], tuple[int, str, str]]


def default_https_get_transport(url: str, headers: dict[str, str], timeout: float) -> tuple[int, str, str]:
    """Fail-closed HTTPS GET transport with DNS resolution enforcement, disabled redirects, and 512 KiB cap."""
    _validate_endpoint_url(url, allow_loopback=False, require_dns_resolution=True)
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "SION-Sovereign-Agent/1.0 (+https://github.com/SeedClassIntelligence/SION)",
            "Accept": "text/html,application/json,text/plain;q=0.9,*/*;q=0.5",
            **headers,
        },
        method="GET",
    )
    opener = urllib.request.build_opener(_NoRedirectHandler())
    try:
        with opener.open(req, timeout=timeout) as resp:  # noqa: S310
            raw_bytes = resp.read(_MAX_WEB_RESPONSE_BYTES + 1)
            if len(raw_bytes) > _MAX_WEB_RESPONSE_BYTES:
                raw_bytes = raw_bytes[:_MAX_WEB_RESPONSE_BYTES]
            ctype = str(resp.headers.get("Content-Type") or "text/plain")
            return int(resp.status), ctype, raw_bytes.decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        body = exc.read(1024).decode("utf-8", errors="replace")
        return int(exc.code), "text/plain", body


class GovernedWebTools:
    """SSRF-hardened, HTTPS-only, untrusted-data-framed web_fetch & web_search tools for SION."""

    def __init__(
        self,
        *,
        get_transport: WebGetTransportFn | None = None,
        max_output_chars: int = 12_000,
    ) -> None:
        self._get_transport: WebGetTransportFn = get_transport or default_https_get_transport
        self._max_output_chars = max(512, min(65_536, int(max_output_chars)))

    def web_fetch(self, args: dict[str, Any]) -> dict[str, Any]:
        url = str(args.get("url") or "").strip()
        if not url:
            raise ValueError("web_fetch requires non-empty HTTPS 'url'.")
        try:
            validated_url = _validate_endpoint_url(url, allow_loopback=False)
        except LLMConnectorSecurityError as exc:
            raise WebSecurityError(str(exc)) from exc

        timeout_s = max(1.0, min(20.0, float(args.get("timeout_seconds", 12.0))))
        try:
            status, ctype, raw_body = self._get_transport(validated_url, {}, timeout_s)
        except LLMConnectorSecurityError as exc:
            raise WebSecurityError(str(exc)) from exc

        is_html = "html" in ctype.lower() or raw_body.lstrip().lower().startswith(("<!doctype html", "<html"))
        extracted = _strip_html_to_text(raw_body) if is_html else raw_body.strip()
        truncated = len(extracted) > self._max_output_chars
        bounded = extracted[: self._max_output_chars]

        warnings = _scan_text_for_security_warnings("web_fetch", bounded)
        return {
            "ok": 200 <= status < 300,
            "status_code": status,
            "url": validated_url,
            "content_type": ctype,
            "untrusted_external_data": True,
            "security_warnings": warnings,
            "truncated": truncated,
            "text": bounded,
        }

    def web_search(self, args: dict[str, Any]) -> dict[str, Any]:
        query = str(args.get("query") or "").strip()
        if not query or len(query) > 300:
            raise ValueError("web_search requires 'query' (1..300 chars).")
        max_results = max(1, min(10, int(args.get("max_results", 5))))
        encoded_q = urllib.parse.quote_plus(query)
        search_url = f"https://html.duckduckgo.com/html/?q={encoded_q}"
        try:
            _validate_endpoint_url(search_url, allow_loopback=False)
            status, _ctype, body = self._get_transport(search_url, {}, 12.0)
        except LLMConnectorSecurityError as exc:
            raise WebSecurityError(str(exc)) from exc

        results: list[dict[str, str]] = []
        if 200 <= status < 300:
            parser = _DDGResultParser()
            parser.feed(body or "")
            parser.close()
            for idx, (raw_href, title) in enumerate(parser.links):
                if len(results) >= max_results:
                    break
                href = html.unescape(raw_href)
                parsed_href = urllib.parse.urlparse(href)
                qs = urllib.parse.parse_qs(parsed_href.query)
                final_url = qs.get("uddg", [href])[0]
                # Drop any non-HTTPS, javascript:, file:, loopback, CGNAT, or private/metadata URLs!
                try:
                    safe_url = _validate_endpoint_url(final_url, allow_loopback=False)
                except LLMConnectorSecurityError:
                    continue
                snip = parser.snippets[idx] if idx < len(parser.snippets) else ""
                results.append({"title": title[:200], "url": safe_url[:500], "snippet": snip[:400]})

        combined_text = "\n".join(f"{r['title']} {r['snippet']}" for r in results)
        warnings = _scan_text_for_security_warnings("web_search", combined_text)
        return {
            "ok": 200 <= status < 300,
            "status_code": status,
            "query": query,
            "untrusted_external_data": True,
            "security_warnings": warnings,
            "result_count": len(results),
            "results": results,
        }

    def build_registered_tools(self) -> tuple[RegisteredTool, ...]:
        return (
            RegisteredTool(
                tool_name="web_search",
                description="Search public HTTPS web results (SSRF-hardened, untrusted data framed).",
                authority_class="A0",
                handler=self.web_search,
                parameter_schema={"query": "search query (<=300 chars)", "max_results": "int 1..10 (default 5)"},
            ),
            RegisteredTool(
                tool_name="web_fetch",
                description="Fetch and extract readable text from a public HTTPS URL (SSRF & redirect blocked).",
                authority_class="A1",
                handler=self.web_fetch,
                parameter_schema={"url": "https:// public URL", "timeout_seconds": "float <= 20"},
            ),
        )


def register_web_tools(organism: Any, *, get_transport: WebGetTransportFn | None = None) -> GovernedWebTools:
    """Register SSRF-hardened web_search (A0) and web_fetch (A1) into SION's ToolRegistry."""
    web_suite = GovernedWebTools(get_transport=get_transport)
    for tool in web_suite.build_registered_tools():
        organism.register_tool(tool)
    return web_suite


__all__ = [
    "GovernedWebTools",
    "MCPHttpClient",
    "MCPProtocolError",
    "MCPStdioClient",
    "WebGetTransportFn",
    "WebSecurityError",
    "attach_mcp_client_to_organism",
    "default_https_get_transport",
    "register_web_tools",
]
