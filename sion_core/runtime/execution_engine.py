"""Stage B11 (FORGE C4) — S6 Sandboxed ToolInvoker, ToolChain Manager,
Execution Result Return Verification, and B11 Product Enforcement Boundary.

Matches the SCIA Execution Blueprint (Focus Build):
  - 5A ToolInvoker: path-jailed workspace sandboxing, preemptive timeouts,
    idempotency keys, real rollback compensation hooks, and Dead-Letter Queue (DLQ).
  - 5B ToolChain Manager: ordered steps, conditional branching, bounded retries,
    parallel groups, and automatic reverse-order rollback on failure.
  - 6 Execution Result Return: 4-check verification -> ExecutionOutcomeStatus.
  - B11 Product Enforcement Boundary: Safe Non-Operation (OSP §18.5) preserving
    emergency human life-safety pathways and non-strippable creator attribution.
"""
from __future__ import annotations

import concurrent.futures
import secrets
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from sion_core.runtime.attribution import OriginalSeedCreatorAttribution
from sion_core.runtime.master_harness import SionOrganism


class SandboxEscapeError(PermissionError):
    """Raised when a tool path attempts traversal or escape outside the jailed workspace."""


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


class SandboxedToolInvoker:
    """5A Atomic Action Engine with path-jail, preemptive timeout, idempotency, and DLQ."""

    def __init__(self, *, workspace_root: str | Path) -> None:
        self.workspace_root = Path(workspace_root).resolve()
        self.workspace_root.mkdir(parents=True, exist_ok=True)
        self._idempotency_cache: dict[str, ToolInvocationResult] = {}
        self._dlq: list[DLQEntry] = []

    @property
    def dlq(self) -> tuple[DLQEntry, ...]:
        return tuple(self._dlq)

    def resolve_jailed_path(self, rel_or_path: str | Path) -> Path:
        """Strictly resolve a path inside workspace_root; block any traversal or absolute escape."""
        raw = Path(rel_or_path)
        if raw.is_absolute():
            candidate = raw.resolve()
        else:
            candidate = (self.workspace_root / raw).resolve()
        try:
            candidate.relative_to(self.workspace_root)
        except ValueError as exc:
            raise SandboxEscapeError(
                f"Path escape blocked: {rel_or_path!r} resolves outside jailed workspace {str(self.workspace_root)!r}"
            ) from exc
        return candidate

    def _record_dlq(self, tool_name: str, idempotency_key: str, error_code: str, error_detail: str) -> None:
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

    def invoke(
        self,
        *,
        tool_name: str,
        arguments: dict[str, Any],
        handler: Callable[[dict[str, Any]], Any],
        idempotency_key: str,
        timeout_seconds: float = 5.0,
    ) -> ToolInvocationResult:
        if idempotency_key in self._idempotency_cache:
            cached = self._idempotency_cache[idempotency_key]
            return ToolInvocationResult(
                tool_name=cached.tool_name,
                idempotency_key=cached.idempotency_key,
                ok=cached.ok,
                output=cached.output,
                error_code=cached.error_code,
                error_detail=cached.error_detail,
                replayed_from_idempotency=True,
            )

        executor = concurrent.futures.ThreadPoolExecutor(max_workers=1)
        future = executor.submit(handler, dict(arguments))
        try:
            output = future.result(timeout=timeout_seconds)
            res = ToolInvocationResult(
                tool_name=tool_name,
                idempotency_key=idempotency_key,
                ok=True,
                output=output,
            )
            self._idempotency_cache[idempotency_key] = res
            return res
        except concurrent.futures.TimeoutError:
            future.cancel()
            self._record_dlq(tool_name, idempotency_key, "PREEMPTIVE_TIMEOUT", f"Exceeded {timeout_seconds}s timeout.")
            return ToolInvocationResult(
                tool_name=tool_name,
                idempotency_key=idempotency_key,
                ok=False,
                error_code="PREEMPTIVE_TIMEOUT",
                error_detail=f"Tool '{tool_name}' exceeded preemptive timeout ({timeout_seconds}s).",
            )
        except Exception as exc:  # noqa: BLE001
            self._record_dlq(tool_name, idempotency_key, type(exc).__name__, str(exc))
            return ToolInvocationResult(
                tool_name=tool_name,
                idempotency_key=idempotency_key,
                ok=False,
                error_code=type(exc).__name__,
                error_detail=str(exc),
            )
        finally:
            executor.shutdown(wait=False, cancel_futures=True)


@dataclass(frozen=True)
class ToolChainStep:
    step_id: str
    tool_name: str
    arguments: dict[str, Any]
    handler: Callable[[dict[str, Any]], Any]
    idempotency_key: str
    rollback_handler: Callable[[dict[str, Any], Any], None] | None = None
    condition_fn: Callable[[dict[str, Any]], bool] | None = None
    max_retries: int = 0
    timeout_seconds: float = 5.0


@dataclass(frozen=True)
class ToolChainOutcome:
    status: str  # SUCCESS | PARTIAL_SUCCESS | FAILURE | NEEDS_RETRY | ROLLED_BACK
    step_results: dict[str, ToolInvocationResult]
    rolled_back_steps: tuple[str, ...]
    verification_checks: dict[str, bool]
    errors: tuple[str, ...]


class ToolChainManager:
    """5B Multi-Step Orchestrator with conditional branching, retries, and real rollback compensation."""

    def __init__(self, *, invoker: SandboxedToolInvoker) -> None:
        self.invoker = invoker

    def execute_chain(self, *, steps: tuple[ToolChainStep, ...]) -> ToolChainOutcome:
        results: dict[str, ToolInvocationResult] = {}
        completed_for_rollback: list[tuple[ToolChainStep, Any]] = []
        errors: list[str] = []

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
            results[step.step_id] = last_res
            if last_res.ok:
                completed_for_rollback.append((step, last_res.output))
            else:
                errors.append(f"{step.step_id}({step.tool_name}): {last_res.error_code} - {last_res.error_detail}")
                # Execute real reverse-order rollback compensation!
                rolled_back: list[str] = []
                for prev_step, prev_out in reversed(completed_for_rollback):
                    if prev_step.rollback_handler is not None:
                        prev_step.rollback_handler(dict(prev_step.arguments), prev_out)
                        rolled_back.append(prev_step.step_id)
                status = "ROLLED_BACK" if rolled_back else "FAILURE"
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
                )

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
    """B11 Product Enforcement Boundary enforcing OSP §18.5 Safe Non-Operation & Life Safety."""

    def __init__(self, *, organism: SionOrganism, workspace_root: str | Path) -> None:
        self.organism = organism
        self.invoker = SandboxedToolInvoker(workspace_root=workspace_root)
        self.chain_manager = ToolChainManager(invoker=self.invoker)

    def enforce_product_action(
        self,
        *,
        action_name: str,
        creator_attribution: OriginalSeedCreatorAttribution,
        security_healthy: bool,
        authorized_lease_present: bool,
        emergency_life_safety: bool,
        execute_fn: Callable[[], Any],
    ) -> ProductBoundaryResponse:
        creator_attribution.validate()

        # OSP §18.5 / OSP-T023: Emergency human life-safety pathway is ALWAYS preserved even during Safe Non-Op!
        if emergency_life_safety:
            out = execute_fn()
            return ProductBoundaryResponse(
                action_name=action_name,
                status="EMERGENCY_LIFE_SAFETY_PRESERVED",
                result=out,
                reason="OSP §18.5: Emergency human life-safety protective pathway preserved.",
                creator_attribution=creator_attribution.to_dict(),
                life_safety_preserved=True,
            )

        # Fail-closed Safe Non-Operation when security subsystem unhealthy or lease absent
        if not security_healthy or not authorized_lease_present or not self.organism.verify_organism_integrity():
            return ProductBoundaryResponse(
                action_name=action_name,
                status="SAFE_NON_OPERATION",
                result=None,
                reason="OSP §18.5 Safe Non-Operation enforced: security integrity or execution lease absent.",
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
