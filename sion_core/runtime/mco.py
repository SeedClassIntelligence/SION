"""L5 Always-On MCO — Metacognitive Oversight Observer (Verified CB-001 §10 & Spec 00 §00.11).

Strict Architectural Separation (Ratified CB-001 §10):
  - MCO = awareness DURING cognition (watches RuntimeObservationEvent in real time,
    detects skipped checkpoints, live drift, low readiness, or authority conflicts,
    and sends read-only CorrectionMarkers to SRT-1 and Governance).
  - SRT-1 = reflection ACROSS cognition, execution, and history (post-execution /
    cross-thread continuity, reclamation, false-completion detection).
  - S10 Evolution = strictly offline System B autopoietic growth governor.

Hard Invariants:
  - MCO may NEVER mutate Master Harness state.
  - MCO may NEVER rewrite Governance decisions.
  - MCO may NEVER directly transition the runtime.
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass
from typing import Any

from sion_core.runtime.contracts import (
    CANONICAL_LIVE_STATES,
    L5_MCO_COMPONENT,
    RuntimeObservationEvent,
)


@dataclass(frozen=True)
class MCOObservationFinding:
    finding_id: str
    mission_id: str
    state: str
    severity: str  # INFO | WARNING | ALERT
    category: str
    message: str
    source_event_id: str
    observed_at: str


@dataclass(frozen=True)
class MCOCorrectionMarker:
    """Read-only live correction signal emitted by MCO to SRT-1 & Governance."""

    marker_id: str
    mission_id: str
    state: str
    reason_code: str
    recommended_attention: str
    source_finding_id: str
    emitted_at: str


class MetacognitiveOversightObserver:
    """Read-only L5 runtime observer. Observes everything; mutates nothing."""

    component_id: str = L5_MCO_COMPONENT
    can_mutate_state: bool = False
    can_override_governance: bool = False
    can_transition_runtime: bool = False

    def __init__(self) -> None:
        self._events: list[RuntimeObservationEvent] = []
        self._findings: list[MCOObservationFinding] = []
        self._markers: list[MCOCorrectionMarker] = []
        self._mission_last_state_idx: dict[str, int] = {}

    @property
    def events(self) -> tuple[RuntimeObservationEvent, ...]:
        return tuple(self._events)

    @property
    def findings(self) -> tuple[MCOObservationFinding, ...]:
        return tuple(self._findings)

    @property
    def correction_markers(self) -> tuple[MCOCorrectionMarker, ...]:
        return tuple(self._markers)

    def markers_for_mission(self, mission_id: str) -> tuple[MCOCorrectionMarker, ...]:
        return tuple(m for m in self._markers if m.mission_id == mission_id)

    def observe(self, event: RuntimeObservationEvent) -> tuple[MCOObservationFinding, ...]:
        """Observe one live runtime event and emit read-only findings/markers without mutating caller state."""
        event.validate()
        if len(self._events) >= 5000:
            del self._events[:1000]
        self._events.append(event)
        emitted: list[MCOObservationFinding] = []

        # 1. Detect attempted forward state skipping on the live spine
        if event.state in CANONICAL_LIVE_STATES:
            idx = CANONICAL_LIVE_STATES.index(event.state)
            prev_idx = self._mission_last_state_idx.get(event.mission_id)
            if prev_idx is not None and idx > prev_idx + 1:
                finding = MCOObservationFinding(
                    finding_id=f"mco_fnd_{secrets.token_hex(6)}",
                    mission_id=event.mission_id,
                    state=event.state,
                    severity="ALERT",
                    category="FORWARD_STATE_SKIP_OBSERVED",
                    message=(
                        f"Observed jump from {CANONICAL_LIVE_STATES[prev_idx]} to {event.state}; "
                        "forward skipping violates State Machine Law."
                    ),
                    source_event_id=event.event_id,
                    observed_at=event.observed_at,
                )
                emitted.append(finding)
                self._emit_marker(
                    finding=finding,
                    reason_code="MCO_FORWARD_SKIP_ALERT",
                    recommended_attention="GOVERNANCE_AND_SRT1_AUDIT",
                )
            self._mission_last_state_idx[event.mission_id] = max(idx, prev_idx if prev_idx is not None else idx)

        # 2. Detect low SeedFlow truth/readiness or elevated risk metrics during cognition
        metrics: dict[str, Any] = event.metrics
        if "readiness_score" in metrics and float(metrics["readiness_score"]) < 0.65:
            finding = MCOObservationFinding(
                finding_id=f"mco_fnd_{secrets.token_hex(6)}",
                mission_id=event.mission_id,
                state=event.state,
                severity="WARNING",
                category="LOW_COGNITIVE_READINESS",
                message=f"SeedFlow readiness_score={metrics['readiness_score']} below 0.65 threshold.",
                source_event_id=event.event_id,
                observed_at=event.observed_at,
            )
            emitted.append(finding)
            self._emit_marker(
                finding=finding,
                reason_code="MCO_LOW_READINESS_MARKER",
                recommended_attention="SRT1_REFLECTION_CHECK",
            )

        if metrics.get("governance_blocked") or event.event_kind in {"GOVERNANCE_DENIED", "S5_DENIED", "GUARDIAN_CONTAINED"}:
            finding = MCOObservationFinding(
                finding_id=f"mco_fnd_{secrets.token_hex(6)}",
                mission_id=event.mission_id,
                state=event.state,
                severity="ALERT",
                category="GOVERNANCE_OR_DEFENSE_INTERVENTION",
                message=f"Observed {event.event_kind} at {event.state} from {event.source_component}.",
                source_event_id=event.event_id,
                observed_at=event.observed_at,
            )
            emitted.append(finding)
            self._emit_marker(
                finding=finding,
                reason_code="MCO_DEFENSE_INCIDENT_MARKER",
                recommended_attention="SRT1_INCIDENT_REFLECTION",
            )

        if not emitted:
            info = MCOObservationFinding(
                finding_id=f"mco_fnd_{secrets.token_hex(6)}",
                mission_id=event.mission_id,
                state=event.state,
                severity="INFO",
                category="NOMINAL_OBSERVATION",
                message=f"Observed {event.event_kind} at {event.state}.",
                source_event_id=event.event_id,
                observed_at=event.observed_at,
            )
            emitted.append(info)

        if len(self._findings) >= 5000:
            del self._findings[:1000]
        self._findings.extend(emitted)
        return tuple(emitted)

    def _emit_marker(
        self,
        *,
        finding: MCOObservationFinding,
        reason_code: str,
        recommended_attention: str,
    ) -> None:
        if len(self._markers) >= 5000:
            del self._markers[:1000]
        self._markers.append(
            MCOCorrectionMarker(
                marker_id=f"mco_mrk_{secrets.token_hex(6)}",
                mission_id=finding.mission_id,
                state=finding.state,
                reason_code=reason_code,
                recommended_attention=recommended_attention,
                source_finding_id=finding.finding_id,
                emitted_at=finding.observed_at,
            )
        )
