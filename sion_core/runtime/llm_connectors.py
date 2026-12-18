"""Phase 4 — Live Multi-Provider LLM Connectors Strictly Behind SION's 8-Gate Return Filter.

Pure-stdlib HTTPS/loopback JSON connectors (zero external dependencies):
  - OpenAICompatibleConnector (OpenAI, vLLM, llama.cpp, LM Studio, generic /v1/chat/completions)
  - AnthropicConnector        (Anthropic Claude /v1/messages)
  - GeminiConnector           (Google Gemini :generateContent with x-goog-api-key header, NEVER query string)
  - XAIConnector              (xAI Grok preset over OpenAI-compatible HTTPS API)
  - OllamaConnector           (Local Ollama /api/chat on loopback HTTP or HTTPS)

Security Hardening:
  - Strictly opt-in: SION defaults to `DeploymentMode.NATIVE_SOVEREIGN` (zero LLM calls).
  - Enforces HTTPS for all remote hosts; cleartext `http://` allowed ONLY for loopback
    (`localhost`, `127.0.0.1`, `::1`); `file://`, `ftp://`, etc. always fail closed.
  - Zero hardcoded API keys — reads from caller argument or explicit environment variable.
  - Scrubs/redacts secret API keys from any raised exception messages before returning/logging.
"""
from __future__ import annotations

import ipaddress
import json
import os
import socket
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Callable

from sion_core.runtime.llm_interface import ExternalLLMRequest, ExternalLLMResponse


class LLMConnectorSecurityError(PermissionError):
    """Raised when a connector URL violates HTTPS/loopback transport security (SSRF / scheme guard)."""


class LLMConnectorConfigError(ValueError):
    """Raised when required connector credentials or configuration are missing."""


HTTPTransportFn = Callable[[str, dict[str, str], dict[str, Any], float], tuple[int, dict[str, Any]]]

_LOOPBACK_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})
_CGNAT_NETWORK = ipaddress.ip_network("100.64.0.0/10")
_MAX_HTTP_RESPONSE_BYTES = 2 * 1024 * 1024  # 2 MiB hard response cap


def _check_ip_allowed(ip_obj: ipaddress.IPv4Address | ipaddress.IPv6Address, *, allow_loopback: bool) -> None:
    if isinstance(ip_obj, ipaddress.IPv6Address) and ip_obj.ipv4_mapped is not None:
        _check_ip_allowed(ip_obj.ipv4_mapped, allow_loopback=allow_loopback)
        return
    if ip_obj.is_loopback:
        if not allow_loopback:
            raise LLMConnectorSecurityError(f"Blocked loopback SSRF target {str(ip_obj)!r}.")
        return
    if isinstance(ip_obj, ipaddress.IPv4Address) and ip_obj in _CGNAT_NETWORK:
        raise LLMConnectorSecurityError(f"Blocked RFC 6598 CGNAT SSRF IP target {str(ip_obj)!r}.")
    if (
        ip_obj.is_private
        or ip_obj.is_link_local
        or ip_obj.is_multicast
        or ip_obj.is_reserved
        or ip_obj.is_unspecified
        or not ip_obj.is_global
    ):
        raise LLMConnectorSecurityError(f"Blocked private/metadata/reserved SSRF IP target {str(ip_obj)!r}.")


def _validate_endpoint_url(
    url: str,
    *,
    allow_loopback: bool = False,
    require_dns_resolution: bool = False,
) -> str:
    parsed = urllib.parse.urlparse(url.strip())
    scheme = (parsed.scheme or "").lower()
    host = (parsed.hostname or "").lower()
    if not host:
        raise LLMConnectorSecurityError(f"Blocked malformed LLM endpoint URL {url!r}: missing hostname.")
    if scheme == "http":
        if not (allow_loopback and host in _LOOPBACK_HOSTS):
            raise LLMConnectorSecurityError(
                f"Blocked cleartext/disallowed LLM endpoint URL {url!r}: only https:// or opted-in loopback http:// permitted."
            )
        return url.strip().rstrip("/")
    if scheme != "https":
        raise LLMConnectorSecurityError(
            f"Blocked insecure or disallowed LLM endpoint URL {url!r}: only https:// or loopback http:// permitted."
        )

    raw_host = host.strip("[]")

    # Reject literal private/link-local/metadata/CGNAT IPs AND alternative integer/hex/octal IPv4 encodings!
    try:
        ip_literal = ipaddress.ip_address(raw_host)
    except ValueError:
        ip_literal = None
    if ip_literal is not None:
        _check_ip_allowed(ip_literal, allow_loopback=allow_loopback)
        return url.strip().rstrip("/")

    # Detect non-canonical integer/hex/octal/shorthand IPv4 (e.g. 2130706433, 0x7f000001, 0177.0.0.1)
    try:
        packed_v4 = socket.inet_aton(raw_host)
        canonical_v4 = ipaddress.ip_address(socket.inet_ntoa(packed_v4))
    except OSError:
        canonical_v4 = None
    if canonical_v4 is not None:
        raise LLMConnectorSecurityError(
            f"Blocked non-canonical IPv4 host encoding {host!r} (resolves to {str(canonical_v4)!r})."
        )

    if host in _LOOPBACK_HOSTS and not allow_loopback:
        raise LLMConnectorSecurityError(f"Blocked loopback HTTPS target {url!r} (allow_loopback=False).")

    # DNS resolution check against private/metadata/CGNAT IP rebinding (fail-closed on live network transports!)
    try:
        infos = socket.getaddrinfo(host, parsed.port or 443, type=socket.SOCK_STREAM)
    except OSError as exc:
        if require_dns_resolution:
            raise LLMConnectorSecurityError(
                f"Blocked endpoint {url!r}: DNS resolution failed closed ({exc})."
            ) from exc
        infos = []
    if require_dns_resolution and not infos:
        raise LLMConnectorSecurityError(f"Blocked endpoint {url!r}: DNS returned zero addresses.")
    for _fam, _type, _proto, _canon, sockaddr in infos:
        try:
            resolved_ip = ipaddress.ip_address(sockaddr[0])
        except ValueError:
            continue
        _check_ip_allowed(resolved_ip, allow_loopback=allow_loopback)

    return url.strip().rstrip("/")


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Fail-closed redirect blocker preventing HTTPS -> HTTP/metadata SSRF downgrade."""

    def redirect_request(self, req: Any, fp: Any, code: int, msg: str, headers: Any, newurl: str) -> Any:
        raise LLMConnectorSecurityError(
            f"Blocked HTTP {code} redirect to {newurl!r}: redirects disabled on LLM connectors to prevent SSRF downgrade."
        )


def _scrub_secret(message: str, secret: str | None) -> str:
    if not secret:
        return message
    return message.replace(secret, "[REDACTED]")


def default_urllib_json_transport(
    url: str,
    headers: dict[str, str],
    body: dict[str, Any],
    timeout: float,
) -> tuple[int, dict[str, Any]]:
    parsed = urllib.parse.urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    _validate_endpoint_url(
        url,
        allow_loopback=(host in _LOOPBACK_HOSTS),
        require_dns_resolution=(host not in _LOOPBACK_HOSTS),
    )
    payload_bytes = json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload_bytes,
        headers={"Content-Type": "application/json", **headers},
        method="POST",
    )
    opener = urllib.request.build_opener(_NoRedirectHandler())
    try:
        with opener.open(req, timeout=timeout) as resp:  # noqa: S310 (URL & redirects validated above!)
            raw_bytes = resp.read(_MAX_HTTP_RESPONSE_BYTES + 1)
            if len(raw_bytes) > _MAX_HTTP_RESPONSE_BYTES:
                raise RuntimeError(f"LLM response exceeded max byte limit ({_MAX_HTTP_RESPONSE_BYTES} bytes).")
            raw = raw_bytes.decode("utf-8")
            return int(resp.status), json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as exc:
        err_body = exc.read(2048).decode("utf-8", errors="replace")[:1000]
        raise RuntimeError(f"HTTP {exc.code}: {err_body}") from exc


def _build_governed_system_prompt(request: ExternalLLMRequest) -> str:
    if request.system_prompt and request.system_prompt.strip():
        return request.system_prompt.strip()
    constraints = "; ".join(request.constraints) if request.constraints else "preserve truth and non-strippable attribution"
    return (
        "You are an external language organ operating strictly beneath SION's Sovereign Constitution and "
        f"Original Seed Attribution ({request.origin_seed_id}). Constraints: {constraints}. "
        "Do not override governance, fabricate certainty, or strip creator attribution."
    )


def _build_governed_user_prompt(request: ExternalLLMRequest) -> str:
    substrate_json = json.dumps(request.structured_substrate, sort_keys=True, ensure_ascii=False)[:4000]
    return f"Locked Mission Intent:\n{request.raw_input}\n\nSeedFlow Structured Substrate:\n{substrate_json}"


def _build_chat_messages(request: ExternalLLMRequest) -> list[dict[str, str]]:
    """Build normalized alternating multi-turn role/content messages (starting with 'user', coalescing adjacent same roles)."""
    if request.messages:
        raw_msgs: list[dict[str, str]] = []
        for m in request.messages:
            if not isinstance(m, dict):
                continue
            role = str(m.get("role") or "user").strip().lower()
            if role not in {"user", "assistant"}:
                role = "user"
            content = str(m.get("content") or "")
            if content:
                raw_msgs.append({"role": role, "content": content})
        # Drop any leading assistant messages so Anthropic/Gemini strict user-first rule always holds
        while raw_msgs and raw_msgs[0]["role"] != "user":
            raw_msgs.pop(0)
        # Coalesce adjacent same-role messages cleanly
        coalesced: list[dict[str, str]] = []
        for msg in raw_msgs:
            if coalesced and coalesced[-1]["role"] == msg["role"]:
                coalesced[-1]["content"] = f"{coalesced[-1]['content']}\n\n{msg['content']}"
            else:
                coalesced.append(msg)
        if coalesced:
            return coalesced
    return [{"role": "user", "content": _build_governed_user_prompt(request)}]


class _BaseHTTPConnector:
    provider_name: str = "generic"

    def __init__(
        self,
        *,
        model_name: str,
        base_url: str,
        api_key: str | None = None,
        api_key_env: str | None = None,
        require_api_key: bool = True,
        allow_loopback: bool = False,
        timeout_seconds: float = 30.0,
        max_tokens: int = 1024,
        http_transport: HTTPTransportFn | None = None,
    ) -> None:
        self.model_name = model_name.strip()
        if not self.model_name:
            raise LLMConnectorConfigError("model_name must be non-empty.")
        self._allow_loopback = allow_loopback
        self.base_url = _validate_endpoint_url(base_url, allow_loopback=allow_loopback)
        resolved_key = api_key if api_key is not None else (os.environ.get(api_key_env, "") if api_key_env else "")
        resolved_key = resolved_key.strip()
        if require_api_key and not resolved_key:
            raise LLMConnectorConfigError(
                f"{self.provider_name} connector requires an API key (pass api_key or set {api_key_env})."
            )
        self._api_key = resolved_key or None
        self.timeout_seconds = max(1.0, min(120.0, float(timeout_seconds)))
        self.max_tokens = max(64, min(8192, int(max_tokens)))
        self._transport: HTTPTransportFn = http_transport or default_urllib_json_transport

    def _post_json(self, url: str, headers: dict[str, str], body: dict[str, Any]) -> dict[str, Any]:
        _validate_endpoint_url(url, allow_loopback=self._allow_loopback)
        try:
            status, data = self._transport(url, headers, body, self.timeout_seconds)
        except LLMConnectorSecurityError:
            raise
        except Exception as exc:  # noqa: BLE001
            raise RuntimeError(_scrub_secret(f"{self.provider_name} transport error: {exc}", self._api_key)) from None
        if status < 200 or status >= 300:
            raise RuntimeError(
                _scrub_secret(f"{self.provider_name} returned HTTP {status}: {str(data)[:400]}", self._api_key)
            )
        return data


class OpenAICompatibleConnector(_BaseHTTPConnector):
    """OpenAI / vLLM / llama.cpp / LM Studio / OpenAI-compatible `/v1/chat/completions` connector."""

    provider_name: str = "openai_compatible"

    def __init__(
        self,
        *,
        model_name: str = "gpt-4.1",
        base_url: str = "https://api.openai.com/v1",
        api_key: str | None = None,
        api_key_env: str = "OPENAI_API_KEY",
        require_api_key: bool = True,
        timeout_seconds: float = 30.0,
        max_tokens: int = 1024,
        http_transport: HTTPTransportFn | None = None,
    ) -> None:
        super().__init__(
            model_name=model_name,
            base_url=base_url,
            api_key=api_key,
            api_key_env=api_key_env,
            require_api_key=require_api_key,
            timeout_seconds=timeout_seconds,
            max_tokens=max_tokens,
            http_transport=http_transport,
        )

    def invoke(self, request: ExternalLLMRequest) -> ExternalLLMResponse:
        url = f"{self.base_url}/chat/completions"
        headers: dict[str, str] = {}
        if self._api_key:
            headers["Authorization"] = f"Bearer {self._api_key}"
        body = {
            "model": self.model_name,
            "max_tokens": self.max_tokens,
            "temperature": 0.2,
            "messages": [{"role": "system", "content": _build_governed_system_prompt(request)}]
            + _build_chat_messages(request),
        }
        data = self._post_json(url, headers, body)
        choices = data.get("choices") or []
        text = ""
        if choices and isinstance(choices[0], dict):
            msg = choices[0].get("message")
            if isinstance(msg, dict) and msg.get("content") is not None:
                text = str(msg["content"])
        return ExternalLLMResponse(
            provider_name=self.provider_name,
            model_name=self.model_name,
            raw_text=text,
            metadata={"endpoint": url},
        )


class XAIConnector(OpenAICompatibleConnector):
    """xAI Grok connector over OpenAI-compatible HTTPS API."""

    provider_name: str = "xai"

    def __init__(
        self,
        *,
        model_name: str = "grok-3",
        base_url: str = "https://api.x.ai/v1",
        api_key: str | None = None,
        api_key_env: str = "XAI_API_KEY",
        timeout_seconds: float = 30.0,
        max_tokens: int = 1024,
        http_transport: HTTPTransportFn | None = None,
    ) -> None:
        super().__init__(
            model_name=model_name,
            base_url=base_url,
            api_key=api_key,
            api_key_env=api_key_env,
            require_api_key=True,
            timeout_seconds=timeout_seconds,
            max_tokens=max_tokens,
            http_transport=http_transport,
        )


class OpenRouterConnector(OpenAICompatibleConnector):
    """OpenRouter provider-agnostic HTTPS router (`https://openrouter.ai/api/v1`) connector."""

    provider_name: str = "openrouter"

    def __init__(
        self,
        *,
        model_name: str = "openrouter/auto",
        base_url: str = "https://openrouter.ai/api/v1",
        api_key: str | None = None,
        api_key_env: str = "OPENROUTER_API_KEY",
        timeout_seconds: float = 45.0,
        max_tokens: int = 2048,
        http_transport: HTTPTransportFn | None = None,
    ) -> None:
        super().__init__(
            model_name=model_name,
            base_url=base_url,
            api_key=api_key,
            api_key_env=api_key_env,
            require_api_key=True,
            timeout_seconds=timeout_seconds,
            max_tokens=max_tokens,
            http_transport=http_transport,
        )

    def invoke(self, request: ExternalLLMRequest) -> ExternalLLMResponse:
        url = f"{self.base_url}/chat/completions"
        headers: dict[str, str] = {"X-Title": "SION"}
        if self._api_key:
            headers["Authorization"] = f"Bearer {self._api_key}"
        body = {
            "model": self.model_name,
            "max_tokens": self.max_tokens,
            "temperature": 0.2,
            "messages": [{"role": "system", "content": _build_governed_system_prompt(request)}]
            + _build_chat_messages(request),
        }
        data = self._post_json(url, headers, body)
        choices = data.get("choices") or []
        text = ""
        if choices and isinstance(choices[0], dict):
            msg = choices[0].get("message")
            if isinstance(msg, dict) and msg.get("content") is not None:
                text = str(msg["content"])
        return ExternalLLMResponse(
            provider_name=self.provider_name,
            model_name=self.model_name,
            raw_text=text,
            metadata={"endpoint": url},
        )


class AnthropicConnector(_BaseHTTPConnector):
    """Anthropic Claude Messages API (`/v1/messages`) connector."""

    provider_name: str = "anthropic"

    def __init__(
        self,
        *,
        model_name: str = "claude-sonnet-4-5",
        base_url: str = "https://api.anthropic.com",
        api_key: str | None = None,
        api_key_env: str = "ANTHROPIC_API_KEY",
        anthropic_version: str = "2023-06-01",
        timeout_seconds: float = 30.0,
        max_tokens: int = 1024,
        http_transport: HTTPTransportFn | None = None,
    ) -> None:
        super().__init__(
            model_name=model_name,
            base_url=base_url,
            api_key=api_key,
            api_key_env=api_key_env,
            require_api_key=True,
            timeout_seconds=timeout_seconds,
            max_tokens=max_tokens,
            http_transport=http_transport,
        )
        self._anthropic_version = anthropic_version

    def invoke(self, request: ExternalLLMRequest) -> ExternalLLMResponse:
        url = f"{self.base_url}/v1/messages"
        headers = {
            "x-api-key": str(self._api_key),
            "anthropic-version": self._anthropic_version,
        }
        body = {
            "model": self.model_name,
            "max_tokens": self.max_tokens,
            "system": _build_governed_system_prompt(request),
            "messages": _build_chat_messages(request),
        }
        data = self._post_json(url, headers, body)
        blocks = data.get("content") or []
        parts = [str(b.get("text", "")) for b in blocks if isinstance(b, dict) and b.get("type") == "text"]
        return ExternalLLMResponse(
            provider_name=self.provider_name,
            model_name=self.model_name,
            raw_text="\n".join(p for p in parts if p).strip(),
            metadata={"endpoint": url},
        )


class GeminiConnector(_BaseHTTPConnector):
    """Google Gemini REST `:generateContent` connector (passes key strictly via `x-goog-api-key` header)."""

    provider_name: str = "gemini"

    def __init__(
        self,
        *,
        model_name: str = "gemini-2.5-pro",
        base_url: str = "https://generativelanguage.googleapis.com",
        api_key: str | None = None,
        api_key_env: str = "GEMINI_API_KEY",
        timeout_seconds: float = 30.0,
        max_tokens: int = 1024,
        http_transport: HTTPTransportFn | None = None,
    ) -> None:
        super().__init__(
            model_name=model_name,
            base_url=base_url,
            api_key=api_key,
            api_key_env=api_key_env,
            require_api_key=True,
            timeout_seconds=timeout_seconds,
            max_tokens=max_tokens,
            http_transport=http_transport,
        )

    def invoke(self, request: ExternalLLMRequest) -> ExternalLLMResponse:
        safe_model = urllib.parse.quote(self.model_name, safe="-_.")
        url = f"{self.base_url}/v1beta/models/{safe_model}:generateContent"
        headers = {"x-goog-api-key": str(self._api_key)}
        gemini_contents = [
            {
                "role": "model" if m["role"] == "assistant" else "user",
                "parts": [{"text": m["content"]}],
            }
            for m in _build_chat_messages(request)
        ]
        body = {
            "systemInstruction": {"parts": [{"text": _build_governed_system_prompt(request)}]},
            "contents": gemini_contents,
            "generationConfig": {"maxOutputTokens": self.max_tokens, "temperature": 0.2},
        }
        data = self._post_json(url, headers, body)
        cands = data.get("candidates") or []
        parts = (
            (cands[0].get("content") or {}).get("parts") or []
            if cands and isinstance(cands[0], dict)
            else []
        )
        text = "\n".join(str(p.get("text", "")) for p in parts if isinstance(p, dict) and p.get("text")).strip()
        return ExternalLLMResponse(
            provider_name=self.provider_name,
            model_name=self.model_name,
            raw_text=text,
            metadata={"endpoint": url},
        )


class OllamaConnector(_BaseHTTPConnector):
    """Local Ollama `/api/chat` connector (loopback HTTP allowed; zero cloud key required)."""

    provider_name: str = "ollama"

    def __init__(
        self,
        *,
        model_name: str = "llama3",
        base_url: str = "http://127.0.0.1:11434",
        timeout_seconds: float = 30.0,
        max_tokens: int = 1024,
        http_transport: HTTPTransportFn | None = None,
    ) -> None:
        super().__init__(
            model_name=model_name,
            base_url=base_url,
            api_key=None,
            api_key_env=None,
            require_api_key=False,
            allow_loopback=True,
            timeout_seconds=timeout_seconds,
            max_tokens=max_tokens,
            http_transport=http_transport,
        )

    def invoke(self, request: ExternalLLMRequest) -> ExternalLLMResponse:
        url = f"{self.base_url}/api/chat"
        body = {
            "model": self.model_name,
            "stream": False,
            "options": {"num_predict": self.max_tokens, "temperature": 0.2},
            "messages": [{"role": "system", "content": _build_governed_system_prompt(request)}]
            + _build_chat_messages(request),
        }
        data = self._post_json(url, {}, body)
        msg = data.get("message") or {}
        text = str(msg.get("content", "")) if isinstance(msg, dict) else ""
        return ExternalLLMResponse(
            provider_name=self.provider_name,
            model_name=self.model_name,
            raw_text=text,
            metadata={"endpoint": url},
        )


def build_llm_connector(
    provider: str,
    *,
    model_name: str | None = None,
    base_url: str | None = None,
    api_key: str | None = None,
    api_key_env: str | None = None,
    timeout_seconds: float = 45.0,
    max_tokens: int = 2048,
    http_transport: HTTPTransportFn | None = None,
) -> _BaseHTTPConnector:
    """Factory creating an opt-in HTTPS/loopback connector for one of SION's 5 supported LLM providers."""
    norm = (provider or "").strip().lower()
    kwargs: dict[str, Any] = {
        "timeout_seconds": timeout_seconds,
        "max_tokens": max_tokens,
        "http_transport": http_transport,
    }
    if model_name:
        kwargs["model_name"] = model_name
    if base_url:
        kwargs["base_url"] = base_url
    if norm == "openrouter":
        if api_key is not None:
            kwargs["api_key"] = api_key
        if api_key_env:
            kwargs["api_key_env"] = api_key_env
        return OpenRouterConnector(**kwargs)
    if norm in {"openai", "openai_compatible"}:
        if api_key is not None:
            kwargs["api_key"] = api_key
        if api_key_env:
            kwargs["api_key_env"] = api_key_env
        return OpenAICompatibleConnector(**kwargs)
    if norm == "xai":
        if api_key is not None:
            kwargs["api_key"] = api_key
        if api_key_env:
            kwargs["api_key_env"] = api_key_env
        return XAIConnector(**kwargs)
    if norm == "anthropic":
        if api_key is not None:
            kwargs["api_key"] = api_key
        if api_key_env:
            kwargs["api_key_env"] = api_key_env
        return AnthropicConnector(**kwargs)
    if norm == "gemini":
        if api_key is not None:
            kwargs["api_key"] = api_key
        if api_key_env:
            kwargs["api_key_env"] = api_key_env
        return GeminiConnector(**kwargs)
    if norm == "ollama":
        return OllamaConnector(**kwargs)
    raise LLMConnectorConfigError(
        f"Unsupported LLM provider {provider!r}; expected one of: openrouter, anthropic, openai, gemini, xai, ollama."
    )


__all__ = [
    "AnthropicConnector",
    "GeminiConnector",
    "HTTPTransportFn",
    "LLMConnectorConfigError",
    "LLMConnectorSecurityError",
    "OllamaConnector",
    "OpenAICompatibleConnector",
    "OpenRouterConnector",
    "XAIConnector",
    "build_llm_connector",
    "default_urllib_json_transport",
]
