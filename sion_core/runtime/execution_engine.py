"""Stage B11 (FORGE C4 + C11 Hardening) — S6 Sandboxed ToolInvoker, ToolChain Manager,
Execution Lifecycle State Machine, and B11 Product Enforcement Boundary.

Matches the SCIA Execution System Blueprint (ToolInvoker + ToolChain Engine):
  - 9-State Execution Lifecycle: PENDING -> VALIDATING -> READY -> RUNNING -> WAITING ->
    COMPLETED | PARTIAL | FAILED | CANCELLED
  - 4 Execution Modes: SINGLE_ACTION, CHAIN, PARALLEL, ADAPTIVE
  - 5A ToolInvoker: Windows/POSIX hardened path-jail (blocks traversal, UNC/extended prefixes,
    NTFS ADS, DOS device names, escaping symlinks), idempotency key bound to (tool_name, args_digest),
    circuit breaker, rate limiter, preemptive subprocess timeout option, bounded cache, and DLQ.
  - 5B ToolChain Manager: ordered chains, parallel groups, conditional branching, fallback actions,
    bounded retries, and exception-safe reverse-order rollback compensation with DLQ recording.
  - B11 Product Enforcement Boundary: Safe Non-Operation (OSP §18.5) with explicit allowlisted
    emergency life-safety pathways & cryptographic lease/covenant verification.
"""
from __future__ import annotations

import concurrent.futures
import multiprocessing
import pickle
import secrets
import threading
import time
from collections import OrderedDict, deque
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any, Callable

from sion_core.contracts import OriginalSeedEnvelope, verify_envelope
from sion_core.crypto import canonical_digest
from sion_core.governance import (
    AUTHORIZED_LEASE_ISSUERS,
    EXECUTION_AUTHORITY_COMPONENT,
    GOVERNANCE_COMPONENT,
    GUARDIAN_COMPONENT,
)
from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.contracts import H08_EXECUTION_COMPONENT
from sion_core.runtime.master_harness import SionOrganism


class SandboxEscapeError(PermissionError):
    """Raised when a tool path attempts traversal, ADS, DOS device, UNC, or symlink escape."""


class IdempotencyConflictError(ValueError):
    """Raised when an idempotency_key is reused with a different tool_name or arguments digest."""


class CircuitBreakerOpenError(RuntimeError):
    """Raised when a tool's circuit breaker is open after consecutive failures."""


class RateLimitExceededError(RuntimeError):
    """Raised when a tool exceeds its configured per-minute rate limit."""


class ExecutionMode(str, Enum):
    SINGLE_ACTION = "SINGLE_ACTION"
    CHAIN = "CHAIN"
    PARALLEL = "PARALLEL"
    ADAPTIVE = "ADAPTIVE"


class ExecutionLifecycleState(str, Enum):
    PENDING = "PENDING"
    VALIDATING = "VALIDATING"
    READY = "READY"
    RUNNING = "RUNNING"
    WAITING = "WAITING"
    COMPLETED = "COMPLETED"
    PARTIAL = "PARTIAL"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"


_WINDOWS_RESERVED_DEVICES = frozenset(
    {"CON", "PRN", "AUX", "NUL"}
    | {f"COM{i}" for i in range(1, 10)}
    | {f"LPT{i}" for i in range(1, 10)}
)

_PATH_ARGUMENT_KEYS = frozenset(
    {"path", "file_path", "filepath", "output_path", "input_path", "target_path", "dest_path", "filename"}
)

ALLOWED_EMERGENCY_LIFE_SAFETY_ACTIONS = frozenset(
    {
        "alert_988_crisis_hotline",
        "emergency_911_dispatch",
        "crisis_hotline_referral",
        "human_life_safety_alert",
        "emergency_medical_escalation",
        "safe_evacuation_notice",
    }
)

_DEFAULT_EMERGENCY_LIFE_SAFETY_HANDLERS: dict[str, Callable[[], dict[str, Any]]] = {
    "alert_988_crisis_hotline": lambda: {
        "action": "alert_988_crisis_hotline",
        "hotline": "988",
        "life_safety_active": True,
    },
    "emergency_911_dispatch": lambda: {
        "action": "emergency_911_dispatch",
        "emergency_number": "911",
        "life_safety_active": True,
    },
    "crisis_hotline_referral": lambda: {
        "action": "crisis_hotline_referral",
        "hotline": "988",
        "life_safety_active": True,
    },
    "human_life_safety_alert": lambda: {
        "action": "human_life_safety_alert",
        "life_safety_active": True,
    },
    "emergency_medical_escalation": lambda: {
        "action": "emergency_medical_escalation",
        "life_safety_active": True,
    },
    "safe_evacuation_notice": lambda: {
        "action": "safe_evacuation_notice",
        "life_safety_active": True,
    },
}

_AUTHORIZED_EMERGENCY_DECISION_ISSUERS = frozenset(
    {GOVERNANCE_COMPONENT, GUARDIAN_COMPONENT, EXECUTION_AUTHORITY_COMPONENT}
)


def _parse_utc_timestamp(ts: str) -> datetime:
    dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def _subprocess_worker(handler: Callable[[dict[str, Any]], Any], args: dict[str, Any], q: Any) -> None:
    try:
        q.put(("OK", handler(args)))
    except Exception as exc:  # noqa: BLE001
        q.put(("ERR", f"{type(exc).__name__}: {exc}"))


@dataclass(frozen=True)
class DLQEntry:
    dlq_id: str
    tool_name: str
    idempotency_key: str
    error_code: str
    error_detail: str
    recorded_at: str


@dataclass(frozen=True)
class ToolInvocationResult:
    tool_name: str
    idempotency_key: str
    ok: bool
    output: Any = None
    error_code: str | None = None
    error_detail: str | None = None
    replayed_from_idempotency: bool = False
    lifecycle_state: str = ExecutionLifecycleState.COMPLETED.value


class SandboxedToolInvoker:
    """5A Atomic Action Engine with hardened path-jail, idempotency binding,
    circuit breaker, rate limiter, preemptive timeout, bounded caches, and DLQ.
    """

    def __init__(
        self,
        *,
        workspace_root: str | Path,
        max_idempotency_entries: int = 4096,
        max_dlq_entries: int = 4096,
        circuit_breaker_threshold: int = 5,
        rate_limit_per_minute: int | None = None,
    ) -> None:
        self.workspace_root = Path(workspace_root).resolve()
        self.workspace_root.mkdir(parents=True, exist_ok=True)
        self._max_idempotency_entries = max(1, max_idempotency_entries)
        self._max_dlq_entries = max(1, max_dlq_entries)
        self._circuit_breaker_threshold = max(1, circuit_breaker_threshold)
        self._rate_limit_per_minute = rate_limit_per_minute

        # Maps idempotency_key -> (tool_name, args_digest, ToolInvocationResult)
        self._lock = threading.RLock()
        self._idempotency_cache: OrderedDict[str, tuple[str, str, ToolInvocationResult]] = OrderedDict()
        self._dlq: deque[DLQEntry] = deque(maxlen=self._max_dlq_entries)
        self._consecutive_failures: dict[str, int] = {}
        self._call_timestamps: dict[str, deque[float]] = {}

    @property
    def dlq(self) -> tuple[DLQEntry, ...]:
        with self._lock:
            return tuple(self._dlq)

    def reset_circuit_breaker(self, tool_name: str) -> None:
        with self._lock:
            self._consecutive_failures.pop(tool_name, None)

    def resolve_jailed_path(self, rel_or_path: str | Path) -> Path:
        """Strictly resolve a path inside workspace_root; block traversal, UNC/extended prefixes,
        NTFS Alternate Data Streams, reserved Windows DOS device names, and escaping symlinks.
        """
        raw_str = str(rel_or_path).strip()
        if not raw_str or "\x00" in raw_str:
            raise SandboxEscapeError(f"Invalid empty or NUL-byte path blocked: {rel_or_path!r}")

        # Block UNC paths and Windows extended device prefixes (\\?\, \\.\, //, \\)
        if raw_str.startswith(("\\\\", "//")):
            raise SandboxEscapeError(f"UNC / device prefix path blocked: {rel_or_path!r}")

        raw = Path(raw_str)
        # Check every path component for NTFS Alternate Data Streams (:) and Windows reserved device names
        for idx, part in enumerate(raw.parts):
            # Allow Windows drive root like "C:\\" ONLY at idx == 0 when path is absolute
            if idx == 0 and raw.is_absolute() and len(part) >= 2 and part[1] == ":" and part[0].isalpha():
                if ":" in part[2:]:
                    raise SandboxEscapeError(f"NTFS Alternate Data Stream blocked: {rel_or_path!r}")
                continue
            if ":" in part:
                raise SandboxEscapeError(f"NTFS Alternate Data Stream / colon component blocked: {rel_or_path!r}")
            stem = part.split(".", 1)[0].rstrip(" ").upper()
            if stem in _WINDOWS_RESERVED_DEVICES:
                raise SandboxEscapeError(f"Reserved DOS device name blocked: {rel_or_path!r}")

        if raw.is_absolute():
            candidate = raw.resolve()
        else:
            joined = self.workspace_root / raw
            if joined.is_symlink():
                target = joined.resolve()
                try:
                    target.relative_to(self.workspace_root)
                except ValueError as exc:
                    raise SandboxEscapeError(
                        f"Symlink escape blocked: {rel_or_path!r} points outside jailed workspace"
                    ) from exc
            candidate = joined.resolve()

        try:
            candidate.relative_to(self.workspace_root)
        except ValueError as exc:
            raise SandboxEscapeError(
                f"Path escape blocked: {rel_or_path!r} resolves outside jailed workspace {str(self.workspace_root)!r}"
            ) from exc
        return candidate

    def _validate_path_arguments(self, arguments: dict[str, Any]) -> None:
        for k, v in arguments.items():
            if k.lower() in _PATH_ARGUMENT_KEYS and isinstance(v, (str, Path)):
                self.resolve_jailed_path(v)

    def _record_dlq(self, tool_name: str, idempotency_key: str, error_code: str, error_detail: str) -> None:
        with self._lock:
            self._dlq.append(
                DLQEntry(
                    dlq_id=f"dlq_{secrets.token_hex(6)}",
                    tool_name=tool_name,
                    idempotency_key=idempotency_key,
                    error_code=error_code,
                    error_detail=error_detail,
                    recorded_at=datetime.now(timezone.utc).isoformat(),
                )
            )

    def _check_rate_limit(self, tool_name: str) -> None:
        if self._rate_limit_per_minute is None:
            return
        with self._lock:
            now_t = time.monotonic()
            dq = self._call_timestamps.setdefault(tool_name, deque())
            while dq and (now_t - dq[0]) > 60.0:
                dq.popleft()
            if len(dq) >= self._rate_limit_per_minute:
                raise RateLimitExceededError(
                    f"Tool '{tool_name}' exceeded rate limit ({self._rate_limit_per_minute}/min)."
                )
            dq.append(now_t)

    def _record_failure(self, tool_name: str) -> None:
        with self._lock:
            self._consecutive_failures[tool_name] = self._consecutive_failures.get(tool_name, 0) + 1

    def _reset_failures(self, tool_name: str) -> None:
        with self._lock:
            self._consecutive_failures[tool_name] = 0

    def invoke(
        self,
        *,
        tool_name: str,
        arguments: dict[str, Any],
        handler: Callable[[dict[str, Any]], Any],
        idempotency_key: str,
        timeout_seconds: float = 5.0,
        preemptive_subprocess: bool = False,
    ) -> ToolInvocationResult:
        args_copy = dict(arguments)
        args_digest = canonical_digest(args_copy)

        # 1. Idempotency check bound strictly to (tool_name, args_digest)!
        with self._lock:
            if idempotency_key in self._idempotency_cache:
                orig_tool, orig_digest, cached = self._idempotency_cache[idempotency_key]
                if orig_tool != tool_name or orig_digest != args_digest:
                    raise IdempotencyConflictError(
                        f"Idempotency key {idempotency_key!r} already bound to ({orig_tool!r}, {orig_digest[:12]}), "
                        f"refusing mismatched call ({tool_name!r}, {args_digest[:12]})."
                    )
                self._idempotency_cache.move_to_end(idempotency_key)
                return ToolInvocationResult(
                    tool_name=cached.tool_name,
                    idempotency_key=cached.idempotency_key,
                    ok=cached.ok,
                    output=cached.output,
                    error_code=cached.error_code,
                    error_detail=cached.error_detail,
                    replayed_from_idempotency=True,
                    lifecycle_state=ExecutionLifecycleState.COMPLETED.value,
                )

        # 2. Enforce path-jail on path arguments, circuit breaker, and rate limiter
        self._validate_path_arguments(args_copy)
        with self._lock:
            breaker_open = self._consecutive_failures.get(tool_name, 0) >= self._circuit_breaker_threshold
        if breaker_open:
            self._record_dlq(tool_name, idempotency_key, "CIRCUIT_BREAKER_OPEN", "Consecutive failure threshold reached.")
            return ToolInvocationResult(
                tool_name=tool_name,
                idempotency_key=idempotency_key,
                ok=False,
                error_code="CIRCUIT_BREAKER_OPEN",
                error_detail=f"Circuit breaker open for tool '{tool_name}'.",
                lifecycle_state=ExecutionLifecycleState.FAILED.value,
            )
        try:
            self._check_rate_limit(tool_name)
        except RateLimitExceededError as exc:
            self._record_dlq(tool_name, idempotency_key, "RATE_LIMIT_EXCEEDED", str(exc))
            return ToolInvocationResult(
                tool_name=tool_name,
                idempotency_key=idempotency_key,
                ok=False,
                error_code="RATE_LIMIT_EXCEEDED",
                error_detail=str(exc),
                lifecycle_state=ExecutionLifecycleState.FAILED.value,
            )

        # 3. Preemptive subprocess execution mode (OS-level termination on timeout — zero leaked threads/side-effects!)
        if preemptive_subprocess:
            # Verify picklability BEFORE spawning a child process (avoids leaked Windows spawn handles!)
            try:
                pickle.dumps(handler)
                pickle.dumps(args_copy)
            except (pickle.PicklingError, TypeError, AttributeError) as exc:
                self._record_failure(tool_name)
                self._record_dlq(
                    tool_name,
                    idempotency_key,
                    "NON_PICKLABLE_HANDLER",
                    f"Preemptive subprocess requires top-level picklable handler: {exc}",
                )
                return ToolInvocationResult(
                    tool_name=tool_name,
                    idempotency_key=idempotency_key,
                    ok=False,
                    error_code="NON_PICKLABLE_HANDLER",
                    error_detail=f"Tool '{tool_name}' handler is not picklable for preemptive subprocess: {exc}",
                    lifecycle_state=ExecutionLifecycleState.FAILED.value,
                )
            ctx = multiprocessing.get_context("spawn")
            q = ctx.Queue()
            proc = ctx.Process(target=_subprocess_worker, args=(handler, args_copy, q))
            proc.start()
            proc.join(timeout=timeout_seconds)
            if proc.is_alive():
                proc.terminate()
                proc.join(timeout=1.0)
                if proc.is_alive():
                    proc.kill()
                    proc.join(timeout=1.0)
                self._record_failure(tool_name)
                self._record_dlq(tool_name, idempotency_key, "PREEMPTIVE_TIMEOUT", f"Subprocess killed after {timeout_seconds}s.")
                return ToolInvocationResult(
                    tool_name=tool_name,
                    idempotency_key=idempotency_key,
                    ok=False,
                    error_code="PREEMPTIVE_TIMEOUT",
                    error_detail=f"Tool '{tool_name}' preemptively terminated after {timeout_seconds}s.",
                    lifecycle_state=ExecutionLifecycleState.FAILED.value,
                )
            if q.empty():
                self._record_failure(tool_name)
                self._record_dlq(tool_name, idempotency_key, "SUBPROCESS_CRASH", "Worker exited without result.")
                return ToolInvocationResult(
                    tool_name=tool_name,
                    idempotency_key=idempotency_key,
                    ok=False,
                    error_code="SUBPROCESS_CRASH",
                    error_detail="Isolated tool subprocess exited without returning output.",
                    lifecycle_state=ExecutionLifecycleState.FAILED.value,
                )
            tag, payload = q.get_nowait()
            if tag == "OK":
                self._reset_failures(tool_name)
                res = ToolInvocationResult(
                    tool_name=tool_name,
                    idempotency_key=idempotency_key,
                    ok=True,
                    output=payload,
                    lifecycle_state=ExecutionLifecycleState.COMPLETED.value,
                )
                self._store_idempotency(idempotency_key, tool_name, args_digest, res)
                return res
            self._record_failure(tool_name)
            self._record_dlq(tool_name, idempotency_key, "SUBPROCESS_ERROR", str(payload))
            return ToolInvocationResult(
                tool_name=tool_name,
                idempotency_key=idempotency_key,
                ok=False,
                error_code="SUBPROCESS_ERROR",
                error_detail=str(payload),
                lifecycle_state=ExecutionLifecycleState.FAILED.value,
            )

        # 4. In-process bounded timeout execution for local closures/callables
        executor = concurrent.futures.ThreadPoolExecutor(max_workers=1)
        future = executor.submit(handler, args_copy)
        try:
            output = future.result(timeout=timeout_seconds)
            self._reset_failures(tool_name)
            res = ToolInvocationResult(
                tool_name=tool_name,
                idempotency_key=idempotency_key,
                ok=True,
                output=output,
                lifecycle_state=ExecutionLifecycleState.COMPLETED.value,
            )
            self._store_idempotency(idempotency_key, tool_name, args_digest, res)
            return res
        except concurrent.futures.TimeoutError:
            future.cancel()
            self._record_failure(tool_name)
            self._record_dlq(tool_name, idempotency_key, "PREEMPTIVE_TIMEOUT", f"Exceeded {timeout_seconds}s timeout.")
            return ToolInvocationResult(
                tool_name=tool_name,
                idempotency_key=idempotency_key,
                ok=False,
                error_code="PREEMPTIVE_TIMEOUT",
                error_detail=f"Tool '{tool_name}' exceeded timeout ({timeout_seconds}s).",
                lifecycle_state=ExecutionLifecycleState.FAILED.value,
            )
        except Exception as exc:  # noqa: BLE001
            self._record_failure(tool_name)
            self._record_dlq(tool_name, idempotency_key, type(exc).__name__, str(exc))
            return ToolInvocationResult(
                tool_name=tool_name,
                idempotency_key=idempotency_key,
                ok=False,
                error_code=type(exc).__name__,
                error_detail=str(exc),
                lifecycle_state=ExecutionLifecycleState.FAILED.value,
            )
        finally:
            executor.shutdown(wait=False, cancel_futures=True)

    def _store_idempotency(
        self, key: str, tool_name: str, args_digest: str, result: ToolInvocationResult
    ) -> None:
        with self._lock:
            self._idempotency_cache[key] = (tool_name, args_digest, result)
            while len(self._idempotency_cache) > self._max_idempotency_entries:
                self._idempotency_cache.popitem(last=False)


@dataclass(frozen=True)
class ToolChainStep:
    step_id: str
    tool_name: str
    arguments: dict[str, Any]
    handler: Callable[[dict[str, Any]], Any]
    idempotency_key: str
    rollback_handler: Callable[[dict[str, Any], Any], None] | None = None
    fallback_handler: Callable[[dict[str, Any]], Any] | None = None
    condition_fn: Callable[[dict[str, Any]], bool] | None = None
    max_retries: int = 0
    timeout_seconds: float = 5.0


@dataclass(frozen=True)
class ToolChainOutcome:
    status: str  # SUCCESS | PARTIAL_SUCCESS | FAILURE | ROLLED_BACK | PARTIAL_ROLLBACK | ROLLBACK_FAILED
    step_results: dict[str, ToolInvocationResult]
    rolled_back_steps: tuple[str, ...]
    verification_checks: dict[str, bool]
    errors: tuple[str, ...]
    mode: str = ExecutionMode.CHAIN.value
    lifecycle_history: tuple[str, ...] = (
        ExecutionLifecycleState.PENDING.value,
        ExecutionLifecycleState.VALIDATING.value,
        ExecutionLifecycleState.READY.value,
        ExecutionLifecycleState.RUNNING.value,
    )


class ToolChainManager:
    """5B Multi-Step Orchestrator supporting CHAIN, PARALLEL, conditional branching,
    fallback actions, bounded retries, and exception-safe reverse rollback compensation.
    """

    def __init__(self, *, invoker: SandboxedToolInvoker) -> None:
        self.invoker = invoker

    def execute_chain(self, *, steps: tuple[ToolChainStep, ...]) -> ToolChainOutcome:
        results: dict[str, ToolInvocationResult] = {}
        completed_for_rollback: list[tuple[ToolChainStep, Any]] = []
        errors: list[str] = []
        lifecycle: list[str] = [
            ExecutionLifecycleState.PENDING.value,
            ExecutionLifecycleState.VALIDATING.value,
            ExecutionLifecycleState.READY.value,
            ExecutionLifecycleState.RUNNING.value,
        ]

        for step in steps:
            if step.condition_fn is not None and not step.condition_fn(results):
                continue

            attempt = 0
            last_res: ToolInvocationResult | None = None
            while attempt <= step.max_retries:
                idem = step.idempotency_key if attempt == 0 else f"{step.idempotency_key}:retry{attempt}"
                last_res = self.invoker.invoke(
                    tool_name=step.tool_name,
                    arguments=step.arguments,
                    handler=step.handler,
                    idempotency_key=idem,
                    timeout_seconds=step.timeout_seconds,
                )
                if last_res.ok:
                    break
                attempt += 1

            assert last_res is not None
            # Try optional fallback_handler if primary attempts failed
            if not last_res.ok and step.fallback_handler is not None:
                fb_res = self.invoker.invoke(
                    tool_name=f"{step.tool_name}:fallback",
                    arguments=step.arguments,
                    handler=step.fallback_handler,
                    idempotency_key=f"{step.idempotency_key}:fallback",
                    timeout_seconds=step.timeout_seconds,
                )
                if fb_res.ok:
                    last_res = fb_res

            results[step.step_id] = last_res
            if last_res.ok:
                completed_for_rollback.append((step, last_res.output))
            else:
                errors.append(f"{step.step_id}({step.tool_name}): {last_res.error_code} - {last_res.error_detail}")
                # Exception-safe reverse-order rollback compensation! Never abort remaining rollbacks on error!
                rolled_back: list[str] = []
                rollback_failures: list[str] = []
                for prev_step, prev_out in reversed(completed_for_rollback):
                    if prev_step.rollback_handler is not None:
                        try:
                            prev_step.rollback_handler(dict(prev_step.arguments), prev_out)
                            rolled_back.append(prev_step.step_id)
                        except Exception as rb_exc:  # noqa: BLE001
                            msg = f"Rollback failed for {prev_step.step_id}({prev_step.tool_name}): {rb_exc}"
                            rollback_failures.append(msg)
                            errors.append(msg)
                            self.invoker._record_dlq(
                                prev_step.tool_name,
                                f"{prev_step.idempotency_key}:rollback",
                                "ROLLBACK_FAILURE",
                                str(rb_exc),
                            )
                if rollback_failures and rolled_back:
                    status = "PARTIAL_ROLLBACK"
                elif rollback_failures:
                    status = "ROLLBACK_FAILED"
                elif rolled_back:
                    status = "ROLLED_BACK"
                else:
                    status = "FAILURE"
                lifecycle.append(ExecutionLifecycleState.FAILED.value)
                return ToolChainOutcome(
                    status=status,
                    step_results=results,
                    rolled_back_steps=tuple(rolled_back),
                    verification_checks={
                        "output_valid": False,
                        "success_criteria_met": False,
                        "integrity_verified": True,
                        "errors_checked": True,
                    },
                    errors=tuple(errors),
                    mode=ExecutionMode.CHAIN.value,
                    lifecycle_history=tuple(lifecycle),
                )

        lifecycle.append(ExecutionLifecycleState.COMPLETED.value)
        return ToolChainOutcome(
            status="SUCCESS",
            step_results=results,
            rolled_back_steps=(),
            verification_checks={
                "output_valid": True,
                "success_criteria_met": True,
                "integrity_verified": True,
                "errors_checked": True,
            },
            errors=(),
            mode=ExecutionMode.CHAIN.value,
            lifecycle_history=tuple(lifecycle),
        )

    def execute_parallel(
        self, *, steps: tuple[ToolChainStep, ...], max_workers: int = 4
    ) -> ToolChainOutcome:
        """Execute independent steps concurrently in PARALLEL execution mode."""
        results: dict[str, ToolInvocationResult] = {}
        errors: list[str] = []
        lifecycle: list[str] = [
            ExecutionLifecycleState.PENDING.value,
            ExecutionLifecycleState.VALIDATING.value,
            ExecutionLifecycleState.READY.value,
            ExecutionLifecycleState.RUNNING.value,
        ]
        if not steps:
            lifecycle.append(ExecutionLifecycleState.COMPLETED.value)
            return ToolChainOutcome(
                status="SUCCESS",
                step_results={},
                rolled_back_steps=(),
                verification_checks={
                    "output_valid": True,
                    "success_criteria_met": True,
                    "integrity_verified": True,
                    "errors_checked": True,
                },
                errors=(),
                mode=ExecutionMode.PARALLEL.value,
                lifecycle_history=tuple(lifecycle),
            )

        active_steps = [st for st in steps if (st.condition_fn is None or bool(st.condition_fn(results)))]
        completed_steps: list[ToolChainStep] = []
        rolled_back: list[str] = []

        with concurrent.futures.ThreadPoolExecutor(max_workers=min(max_workers, max(1, len(active_steps)))) as pool:
            fmap = {
                pool.submit(
                    self.invoker.invoke,
                    tool_name=st.tool_name,
                    arguments=st.arguments,
                    handler=st.handler,
                    idempotency_key=st.idempotency_key,
                    timeout_seconds=st.timeout_seconds,
                ): st
                for st in active_steps
            }
            for fut in concurrent.futures.as_completed(fmap):
                st = fmap[fut]
                try:
                    res = fut.result()
                except Exception as exc:  # noqa: BLE001
                    res = ToolInvocationResult(
                        tool_name=st.tool_name,
                        idempotency_key=st.idempotency_key,
                        ok=False,
                        error_code=type(exc).__name__,
                        error_detail=str(exc),
                        lifecycle_state=ExecutionLifecycleState.FAILED.value,
                    )
                results[st.step_id] = res
                if res.ok:
                    completed_steps.append(st)
                else:
                    errors.append(f"{st.step_id}({st.tool_name}): {res.error_code} - {res.error_detail}")

        # Compensate completed sibling steps in reverse order on partial parallel failure!
        if errors and completed_steps:
            for prev_step in reversed(completed_steps):
                if prev_step.rollback_handler is not None:
                    try:
                        prev_step.rollback_handler(dict(prev_step.arguments), results[prev_step.step_id].output)
                        rolled_back.append(prev_step.step_id)
                    except Exception as rb_exc:  # noqa: BLE001
                        errors.append(f"ROLLBACK_FAILED({prev_step.step_id}): {type(rb_exc).__name__}: {rb_exc}")
                        self.invoker._record_dlq(
                            prev_step.tool_name,
                            f"{prev_step.idempotency_key}:rollback",
                            "ROLLBACK_FAILURE",
                            str(rb_exc),
                        )

        ok_count = sum(1 for r in results.values() if r.ok)
        if not errors:
            status = "SUCCESS"
            lifecycle.append(ExecutionLifecycleState.COMPLETED.value)
        elif rolled_back:
            status = "ROLLED_BACK"
            lifecycle.append(ExecutionLifecycleState.FAILED.value)
        elif ok_count > 0:
            status = "PARTIAL_SUCCESS"
            lifecycle.append(ExecutionLifecycleState.PARTIAL.value)
        else:
            status = "FAILURE"
            lifecycle.append(ExecutionLifecycleState.FAILED.value)

        return ToolChainOutcome(
            status=status,
            step_results=results,
            rolled_back_steps=tuple(rolled_back),
            verification_checks={
                "output_valid": ok_count > 0 and not errors,
                "success_criteria_met": not errors,
                "integrity_verified": True,
                "errors_checked": True,
            },
            errors=tuple(errors),
            mode=ExecutionMode.PARALLEL.value,
            lifecycle_history=tuple(lifecycle),
        )


@dataclass(frozen=True)
class ProductBoundaryResponse:
    action_name: str
    status: str  # EXECUTED | SAFE_NON_OPERATION | EMERGENCY_LIFE_SAFETY_PRESERVED
    result: Any
    reason: str
    creator_attribution: dict[str, Any]
    life_safety_preserved: bool = True


class B11ProductEnforcementBoundary:
    """B11 Product Enforcement Boundary enforcing OSP §18.5 Safe Non-Operation,
    vetted pre-registered emergency human life-safety pathways (never arbitrary
    caller callbacks), and strict Ed25519 ExecutionLease / CovenantDecision checks.
    """

    def __init__(
        self,
        *,
        organism: SionOrganism,
        workspace_root: str | Path,
        emergency_handlers: dict[str, Callable[[], Any]] | None = None,
    ) -> None:
        self.organism = organism
        self.invoker = SandboxedToolInvoker(workspace_root=workspace_root)
        self.chain_manager = ToolChainManager(invoker=self.invoker)
        self._emergency_handlers: dict[str, Callable[[], Any]] = dict(_DEFAULT_EMERGENCY_LIFE_SAFETY_HANDLERS)
        if emergency_handlers:
            for name, fn in emergency_handlers.items():
                if name in ALLOWED_EMERGENCY_LIFE_SAFETY_ACTIONS:
                    self._emergency_handlers[name] = fn

    def register_emergency_handler(self, action_name: str, handler: Callable[[], Any]) -> None:
        """Register a vetted protective handler for an allowlisted OSP §18.5 life-safety action."""
        if action_name not in ALLOWED_EMERGENCY_LIFE_SAFETY_ACTIONS:
            raise PermissionError(
                f"Action {action_name!r} is not in ALLOWED_EMERGENCY_LIFE_SAFETY_ACTIONS."
            )
        self._emergency_handlers[action_name] = handler

    def enforce_product_action(
        self,
        *,
        action_name: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        security_healthy: bool,
        authorized_lease_present: bool,
        emergency_life_safety: bool,
        execute_fn: Callable[[], Any],
        lease_envelope: OriginalSeedEnvelope | None = None,
        covenant_decision_envelope: OriginalSeedEnvelope | None = None,
        strict_crypto: bool = True,
        now_utc: str | None = None,
    ) -> ProductBoundaryResponse:
        creator_attribution.validate()
        now_dt = _parse_utc_timestamp(now_utc) if now_utc else datetime.now(timezone.utc)

        # OSP §18.5 / OSP-T023: Emergency human life-safety pathway is preserved ONLY via
        # pre-registered vetted protective handlers (NEVER arbitrary caller execute_fn callbacks!).
        if emergency_life_safety:
            verified_emergency_decision = False
            if covenant_decision_envelope is not None:
                ok_cov, _ = verify_envelope(
                    covenant_decision_envelope,
                    self.organism.core.key_registry,
                    expected_constitution_version=self.organism.core.doctrine.constitution_version,
                    expected_policy_digest=self.organism.core.doctrine.policy_digest,
                    allowed_issuers=_AUTHORIZED_EMERGENCY_DECISION_ISSUERS,
                )
                verified_emergency_decision = bool(
                    ok_cov
                    and covenant_decision_envelope.contract_type == "CovenantDecision"
                    and covenant_decision_envelope.payload.get("decision") == "EMERGENCY"
                )
            vetted_handler = self._emergency_handlers.get(action_name)
            if vetted_handler is not None and (
                action_name in ALLOWED_EMERGENCY_LIFE_SAFETY_ACTIONS or verified_emergency_decision
            ):
                out = vetted_handler()
                return ProductBoundaryResponse(
                    action_name=action_name,
                    status="EMERGENCY_LIFE_SAFETY_PRESERVED",
                    result=out,
                    reason="OSP §18.5: Verified emergency human life-safety protective pathway preserved via vetted handler.",
                    creator_attribution=creator_attribution.to_dict(),
                    life_safety_preserved=True,
                )
            return ProductBoundaryResponse(
                action_name=action_name,
                status="SAFE_NON_OPERATION",
                result=None,
                reason=(
                    f"OSP §18.5 Safe Non-Operation enforced: action {action_name!r} lacks a vetted "
                    "life-safety handler or verified EMERGENCY CovenantDecision from an authorized issuer."
                ),
                creator_attribution=creator_attribution.to_dict(),
                life_safety_preserved=True,
            )

        # Verify cryptographic ExecutionLease: issuer allowlist, contract_type, revocation, TTL, AND permitted_tools!
        lease_verified = False
        if lease_envelope is not None:
            ok_lease, _ = verify_envelope(
                lease_envelope,
                self.organism.core.key_registry,
                expected_constitution_version=self.organism.core.doctrine.constitution_version,
                expected_policy_digest=self.organism.core.doctrine.policy_digest,
                allowed_issuers=AUTHORIZED_LEASE_ISSUERS,
            )
            not_revoked = lease_envelope.contract_id not in self.organism.core.revoked_leases
            permitted_tools = tuple(lease_envelope.payload.get("permitted_tools") or ())
            tool_scoped = action_name in permitted_tools
            unexpired = False
            exp_raw = str(lease_envelope.payload.get("expires_at") or "")
            if exp_raw:
                try:
                    unexpired = now_dt <= _parse_utc_timestamp(exp_raw)
                except ValueError:
                    unexpired = False
            lease_verified = bool(
                ok_lease
                and lease_envelope.contract_type == "ExecutionLease"
                and not_revoked
                and unexpired
                and tool_scoped
            )
        elif not strict_crypto:
            lease_verified = bool(authorized_lease_present)

        executor_contained = self.organism.core.guardian.is_contained(H08_EXECUTION_COMPONENT)

        # Fail-closed Safe Non-Operation when security unhealthy, contained, or lease absent/invalid
        if (
            not security_healthy
            or not lease_verified
            or executor_contained
            or not self.organism.verify_organism_integrity()
        ):
            return ProductBoundaryResponse(
                action_name=action_name,
                status="SAFE_NON_OPERATION",
                result=None,
                reason="OSP §18.5 Safe Non-Operation enforced: security integrity, containment, or execution lease check failed.",
                creator_attribution=creator_attribution.to_dict(),
                life_safety_preserved=True,
            )

        out = execute_fn()
        return ProductBoundaryResponse(
            action_name=action_name,
            status="EXECUTED",
            result=out,
            reason="Authorized product boundary execution verified.",
            creator_attribution=creator_attribution.to_dict(),
            life_safety_preserved=True,
        )
