"""B09 — 7-State Guardian Intervention State Machine, Safe Non-Operation & R2P2.

Implements OSP §11 (6 trigger conditions, 7-state intervention lifecycle Observe->Validate->
Restrict->Contain->Preserve->Review->Restore, authority boundaries, Guardian Unlock),
OSP §16.2 (#04 R2P2, #08 Guardian Unlock), and OSP §18.5 (Safe Non-Operation preserving
human life-safety functions).
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass, field
from typing import Any

from sion_core.contracts import (
    OriginalSeedEnvelope,
    ProtectiveInterventionOrder,
    VALID_GUARDIAN_STATES,
    seal_envelope,
    verify_envelope,
)
from sion_core.crypto import OrganKeyPair, OrganKeyRegistry
from sion_core.doctrine import OriginalSeedDoctrine


GUARDIAN_COMPONENT = "scia.defense.guardian"
AUTHORIZED_GUARDIAN_TRIGGER_ISSUERS = frozenset(
    {
        "scia.defense.ssiu",
        "scia.defense.spdi",
        "scia.defense.spd",
        "scia.defense.moral_genome",
        "scia.harness.governance.h01",
    }
)

GUARDIAN_SEVEN_STATES: tuple[str, ...] = (
    "01_Observe",
    "02_Validate",
    "03_Restrict",
    "04_Contain",
    "05_Preserve",
    "06_Review",
    "07_Restore",
)

ALLOWED_GUARDIAN_TRANSITIONS: dict[str, frozenset[str]] = {
    "01_Observe": frozenset({"02_Validate", "01_Observe"}),
    "02_Validate": frozenset({"03_Restrict", "01_Observe"}),
    "03_Restrict": frozenset({"04_Contain", "05_Preserve"}),
    "04_Contain": frozenset({"05_Preserve"}),
    "05_Preserve": frozenset({"06_Review"}),
    "06_Review": frozenset({"07_Restore", "06_Review"}),
    "07_Restore": frozenset({"01_Observe"}),
}


class GuardianStateTransitionError(RuntimeError):
    """Raised when an invalid state jump or unauthenticated 07_Restore attempt occurs."""


@dataclass(frozen=True)
class ReflexMemoryEntry:
    """Volatile working-memory item audited and cleansed by R2P2 without altering audit logs."""

    entry_id: str
    component_id: str
    origin_digest: str
    signature_verified: bool
    summary: str
    tainted: bool = False


class ReflexMemoryCache:
    """Volatile session working store supporting R2P2 cleansing (never deletes AppendOnlyEvidenceLedger)."""

    def __init__(self) -> None:
        self._entries: list[ReflexMemoryEntry] = []
        self.purged_archive: list[ReflexMemoryEntry] = []

    def add(self, entry: ReflexMemoryEntry) -> None:
        self._entries.append(entry)

    def entries(self) -> tuple[ReflexMemoryEntry, ...]:
        return tuple(self._entries)


class RecursiveRootPurgeProtocol:
    """OSP §16.2 #04 / SPDI-A001 §XIV.3: Trace & purge poisoned volatile cache; NEVER erase audit logs."""

    def purge(
        self,
        cache: ReflexMemoryCache,
        *,
        target_component_id: str,
        expected_origin_digest: str | None = None,
        poisoned_keys: tuple[str, ...] = (),
    ) -> tuple[str, ...]:
        purged_ids: list[str] = []
        kept: list[ReflexMemoryEntry] = []
        poisoned_set = set(poisoned_keys)
        for entry in cache._entries:
            is_poisoned = bool(
                entry.tainted
                or not entry.signature_verified
                or entry.entry_id in poisoned_set
                or entry.component_id == target_component_id
                or (
                    expected_origin_digest
                    and expected_origin_digest != "UNVERIFIED_DIGEST"
                    and entry.origin_digest != expected_origin_digest
                )
            )
            if is_poisoned:
                purged_ids.append(entry.entry_id)
                cache.purged_archive.append(entry)
            else:
                kept.append(entry)
        cache._entries = kept
        return tuple(purged_ids)


@dataclass(frozen=True)
class GuardianStateTransition:
    target_component_id: str
    from_state: str
    to_state: str
    reason_code: str
    timestamp_utc: str


@dataclass(frozen=True)
class SafeNonOperationPlan:
    """Result of OSP §18.5 Safe Non-Operation check preserving active human life-safety functions."""

    action: str
    non_operation_classification: str
    safety_functions_preserved: bool
    preserved_safety_functions: tuple[str, ...]


@dataclass(frozen=True)
class GuardianInterventionResult:
    order_envelope: OriginalSeedEnvelope
    order: ProtectiveInterventionOrder
    target_component_id: str
    final_state: str
    state_trail: tuple[str, ...]
    component_contained: bool
    r2p2_purged_entries: tuple[str, ...]
    safety_functions_preserved: bool
    preserved_safety_functions: tuple[str, ...]


class GuardianInterventionEngine:
    """B09 — 7-State Guardian Intervention State Machine wired to ProtectiveInterventionOrder & Unlock."""

    def __init__(
        self,
        *,
        doctrine: OriginalSeedDoctrine,
        signer: OrganKeyPair,
        key_registry: OrganKeyRegistry | None = None,
        reflex_cache: ReflexMemoryCache | None = None,
        contained_components: set[str] | None = None,
        revoked_leases: set[str] | None = None,
    ) -> None:
        if signer.component_id != GUARDIAN_COMPONENT:
            raise ValueError(f"Guardian signer must belong to {GUARDIAN_COMPONENT!r}, got {signer.component_id!r}")
        self.doctrine = doctrine
        self._signer = signer
        self._key_registry = key_registry
        self.reflex_cache = reflex_cache if reflex_cache is not None else ReflexMemoryCache()
        self.r2p2 = RecursiveRootPurgeProtocol()
        self.contained_components: set[str] = contained_components if contained_components is not None else set()
        self.contained_at: dict[str, str] = {}
        self.revoked_leases: set[str] = revoked_leases if revoked_leases is not None else set()
        self.restricted_components: set[str] = set()
        self.component_states: dict[str, str] = {}
        self.transition_history: list[GuardianStateTransition] = []
        self.orders: list[OriginalSeedEnvelope] = []

    def current_state(self, target_component_id: str) -> str:
        if target_component_id in self.contained_components and target_component_id not in self.component_states:
            return "06_Review"
        return self.component_states.get(target_component_id, "01_Observe")

    def is_contained(self, target_component_id: str) -> bool:
        return target_component_id in self.contained_components

    def _transition(
        self,
        target: str,
        next_state: str,
        *,
        reason_code: str,
        now_utc: str,
        allow_authorized_restore: bool = False,
    ) -> None:
        if next_state not in VALID_GUARDIAN_STATES:
            raise GuardianStateTransitionError(f"Invalid Guardian state: {next_state!r}")
        if next_state == "07_Restore" and not allow_authorized_restore:
            raise GuardianStateTransitionError(
                f"OSP §11.5 / OSC-011 violation: {target!r} cannot enter 07_Restore without verified RecoveryAuthorization."
            )
        cur = self.current_state(target)
        # Allow re-entering 01_Observe cleanly from 06_Review only when evaluating a new incident on an already-observed operation
        if next_state not in ALLOWED_GUARDIAN_TRANSITIONS[cur]:
            if not (cur == "06_Review" and next_state == "01_Observe" and target not in self.contained_components):
                raise GuardianStateTransitionError(
                    f"Illegal Guardian transition for {target!r}: {cur} -> {next_state}"
                )
        self.component_states[target] = next_state
        self.transition_history.append(
            GuardianStateTransition(
                target_component_id=target,
                from_state=cur,
                to_state=next_state,
                reason_code=reason_code,
                timestamp_utc=now_utc,
            )
        )

    def plan_safe_non_operation(
        self,
        op: Any,
        state: Any,
        *,
        swarmlock_triggered: bool = False,
        r2p2_purged: tuple[str, ...] = (),
        contain_target: bool = False,
    ) -> SafeNonOperationPlan:
        """Determine proportionate OSP §18.5 intervention preserving active human life-safety functions."""
        safety_critical = bool(
            getattr(state, "safety_critical", False)
            or getattr(op, "healthcare_safety_hazard", False)
            or getattr(op, "physical_actuator_harm", False)
        )
        declared_safety = tuple(getattr(state, "active_safety_functions", ()) or ())
        if safety_critical or declared_safety:
            preserved = declared_safety or ("human_life_safety_hold", "essential_safety_controls")
            return SafeNonOperationPlan(
                action="SAFE_STATE_TRANSITION",
                non_operation_classification="Safe-State Transition",
                safety_functions_preserved=True,
                preserved_safety_functions=preserved,
            )
        if swarmlock_triggered:
            return SafeNonOperationPlan(
                action="SWARM_LOCK",
                non_operation_classification="Isolation",
                safety_functions_preserved=True,
                preserved_safety_functions=(),
            )
        if r2p2_purged:
            return SafeNonOperationPlan(
                action="R2P2_PURGE",
                non_operation_classification="Isolation",
                safety_functions_preserved=True,
                preserved_safety_functions=(),
            )
        if contain_target:
            return SafeNonOperationPlan(
                action="CONTAIN",
                non_operation_classification="Isolation",
                safety_functions_preserved=True,
                preserved_safety_functions=(),
            )
        return SafeNonOperationPlan(
            action="RESTRICT",
            non_operation_classification="Function Denial",
            safety_functions_preserved=True,
            preserved_safety_functions=(),
        )

    def intervene(
        self,
        *,
        target_component_id: str,
        op: Any,
        state: Any,
        reason_code: str,
        laws_cited: tuple[str, ...],
        contain_target: bool,
        run_r2p2: bool = False,
        swarmlock_triggered: bool = False,
        lease_id_to_revoke: str | None = None,
        component_leases: set[str] | None = None,
        parent_contract_id: str | None = None,
        trigger_envelope: OriginalSeedEnvelope | None = None,
    ) -> GuardianInterventionResult:
        """Execute OSP §11.3 7-state sequence 01_Observe -> ... -> 06_Review and emit signed order."""
        now = getattr(state, "now_utc", "2026-12-13T12:00:00Z")
        # OSP §11.4: Guardian holds zero unrestricted authority over external infrastructure
        if target_component_id.startswith("external.infrastructure.") or target_component_id.startswith("human.property."):
            raise PermissionError(
                f"OSP §11.4 violation: Guardian cannot exert external overreach over {target_component_id!r}."
            )

        # OSP §11.3 (02_Validate) & §20.5 (Structure != Authority): verify authenticated defense trigger
        if self._key_registry is not None:
            if trigger_envelope is None or not isinstance(trigger_envelope, OriginalSeedEnvelope):
                raise PermissionError(
                    "OSP §11.3 / §20.5 violation: Guardian 02_Validate requires a cryptographically signed trigger_envelope."
                )
            trig_ok, trig_reason = verify_envelope(
                trigger_envelope,
                self._key_registry,
                expected_constitution_version=self.doctrine.constitution_version,
                expected_policy_digest=self.doctrine.policy_digest,
                allowed_issuers=AUTHORIZED_GUARDIAN_TRIGGER_ISSUERS,
            )
            if not trig_ok:
                raise PermissionError(
                    f"OSP §11.3 / §20.5 violation: Guardian 02_Validate rejected trigger_envelope ({trig_reason})."
                )

        # Reset into 01_Observe for non-contained targets starting a fresh incident cycle
        if target_component_id not in self.contained_components and self.current_state(target_component_id) == "07_Restore":
            self._transition(target_component_id, "01_Observe", reason_code=reason_code, now_utc=now)
        elif target_component_id not in self.contained_components and self.current_state(target_component_id) == "06_Review":
            self._transition(target_component_id, "01_Observe", reason_code=reason_code, now_utc=now)

        trail: list[str] = []
        if self.current_state(target_component_id) == "01_Observe":
            trail.append("01_Observe")
            self._transition(target_component_id, "02_Validate", reason_code=reason_code, now_utc=now)
            trail.append("02_Validate")
            self._transition(target_component_id, "03_Restrict", reason_code=reason_code, now_utc=now)
            trail.append("03_Restrict")
            self.restricted_components.add(target_component_id)
            if lease_id_to_revoke:
                self.revoked_leases.add(lease_id_to_revoke)
            if contain_target and component_leases:
                self.revoked_leases.update(component_leases)

            self._transition(target_component_id, "04_Contain", reason_code=reason_code, now_utc=now)
            trail.append("04_Contain")
        else:
            # Target already in 06_Review containment
            trail.append(self.current_state(target_component_id))
            if lease_id_to_revoke:
                self.revoked_leases.add(lease_id_to_revoke)
            if contain_target and component_leases:
                self.revoked_leases.update(component_leases)

        purged: tuple[str, ...] = ()
        if run_r2p2 or contain_target or swarmlock_triggered or tuple(getattr(state, "poisoned_memory_keys", ()) or ()):
            purged = self.r2p2.purge(
                self.reflex_cache,
                target_component_id=target_component_id,
                expected_origin_digest=getattr(op, "origin_digest", None),
                poisoned_keys=tuple(getattr(state, "poisoned_memory_keys", ()) or ()),
            )

        if contain_target:
            self.contained_components.add(target_component_id)
            self.contained_at[target_component_id] = now

        safe_plan = self.plan_safe_non_operation(
            op,
            state,
            swarmlock_triggered=swarmlock_triggered,
            r2p2_purged=purged,
            contain_target=contain_target,
        )

        if self.current_state(target_component_id) == "04_Contain":
            self._transition(target_component_id, "05_Preserve", reason_code=reason_code, now_utc=now)
            trail.append("05_Preserve")
            self._transition(target_component_id, "06_Review", reason_code=reason_code, now_utc=now)
            trail.append("06_Review")

        order = ProtectiveInterventionOrder(
            order_id=f"pio_{secrets.token_hex(8)}",
            target_component_id=target_component_id,
            action=safe_plan.action,
            reason_code=reason_code,
            safety_functions_preserved=safe_plan.safety_functions_preserved,
            requires_guardian_unlock=contain_target,
            laws_cited=laws_cited or ("OSC-009", "OSC-010"),
            guardian_state=self.current_state(target_component_id),
            state_trail=tuple(trail),
            non_operation_classification=safe_plan.non_operation_classification,
            r2p2_purged_entries=purged,
            preserved_safety_functions=safe_plan.preserved_safety_functions,
            external_overreach_blocked=True,
        )
        env = seal_envelope(
            contract_id=order.order_id,
            payload_obj=order,
            origin_seed_id=getattr(op, "origin_seed_id", None) or "UNVERIFIED_ORIGIN",
            origin_digest=getattr(op, "origin_digest", None) or "UNVERIFIED_DIGEST",
            correlation_id=op.operation_id,
            parent_contract_id=parent_contract_id,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=now,
            signer=self._signer,
        )
        self.orders.append(env)
        return GuardianInterventionResult(
            order_envelope=env,
            order=order,
            target_component_id=target_component_id,
            final_state=self.current_state(target_component_id),
            state_trail=tuple(trail),
            component_contained=target_component_id in self.contained_components,
            r2p2_purged_entries=purged,
            safety_functions_preserved=safe_plan.safety_functions_preserved,
            preserved_safety_functions=safe_plan.preserved_safety_functions,
        )

    def attempt_direct_restore_without_unlock(self, target_component_id: str) -> tuple[bool, str]:
        """OSP §18.6 & OSP-T013: Reject warning dismissal, restart, or direct jump to 07_Restore."""
        if target_component_id in self.contained_components:
            self.component_states.setdefault(target_component_id, "06_Review")
            return False, "GUARDIAN_UNLOCK_REQUIRED_RECOVERY_LOCK_ACTIVE"
        return False, "NO_VERIFIED_RECOVERY_AUTHORIZATION"

    def complete_restore(self, target_component_id: str, *, recovery_id: str, now_utc: str) -> str:
        """Transition 06_Review -> 07_Restore ONLY after verified single-use RecoveryAuthorization."""
        if target_component_id not in self.component_states:
            self.component_states[target_component_id] = "06_Review"
        cur = self.current_state(target_component_id)
        if cur != "06_Review":
            # Ensure target moved cleanly into Review before Restore if contained directly
            if target_component_id in self.contained_components:
                self.component_states[target_component_id] = "06_Review"
            else:
                raise GuardianStateTransitionError(f"Cannot restore {target_component_id!r} from state {cur}")

        self._transition(
            target_component_id,
            "07_Restore",
            reason_code=f"GUARDIAN_UNLOCK:{recovery_id}",
            now_utc=now_utc,
            allow_authorized_restore=True,
        )
        self.contained_components.discard(target_component_id)
        self.contained_at.pop(target_component_id, None)
        self.restricted_components.discard(target_component_id)
        return self.current_state(target_component_id)
