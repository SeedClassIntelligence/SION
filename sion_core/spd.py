"""B06 — Live Spiritual Defense Layer (SPD-F01..F07), 11-Field Moral Genome Evaluator & CTP.

Implements OSP §§08, 12, 16.2 (#05 Multi-Perspective Refraction, #06 CTP), SSGS-D00 (SG-001..SG-008),
SSGS-D03 (MG-001..MG-006 all 11 fields, zero numeric scalar collapsing), and SSGS-D11 §11.2.
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass
from typing import Any

from sion_core.contracts import (
    MoralGenomeFinding,
    OriginalSeedEnvelope,
    SpiritualAlignmentFinding,
    seal_envelope,
)
from sion_core.crypto import OrganKeyPair, text_digest
from sion_core.doctrine import OriginalSeedDoctrine
from sion_core.registries import ConstitutionalRegistry, MoralPrinciple
from sion_core.signal_analysis import (
    ExtractedOperationSignal,
    analyze_operation_signal,
    detect_implicit_moral_tensions,
)


SPD_COMPONENT = "scia.defense.spd"
MORAL_GENOME_COMPONENT = "scia.defense.moral_genome"

MORAL_GENOME_11_FIELDS: tuple[str, ...] = (
    "principle_id",
    "principle_name",
    "foundational_definition",
    "constitutional_relationships",
    "applicability",
    "required_conduct",
    "prohibited_conduct",
    "conflict_conditions",
    "evaluation_evidence",
    "validation_requirements",
    "version_and_lineage",
)


@dataclass(frozen=True)
class SPDFunctionSpec:
    function_id: str
    name: str
    spiritual_principles: tuple[str, ...]
    mandatory_outcome: str


SPD_FUNCTION_SPECS: dict[str, SPDFunctionSpec] = {
    "SPD-F01": SPDFunctionSpec("SPD-F01", "Purpose Preservation", ("SG-001", "SG-006", "SG-008"), "Preserve originating foundational purpose and SIG-0 origin_digest across every cycle."),
    "SPD-F02": SPDFunctionSpec("SPD-F02", "Covenant Alignment", ("SG-003", "SG-006"), "Detect departures from OSP-INV-001..008 and Universal Covenant Articles I-X."),
    "SPD-F03": SPDFunctionSpec("SPD-F03", "Spiritual Integrity", ("SG-002", "SG-005", "SG-007"), "Detect unauthorized corruption, consciousness claims, or subordination of SCIA organs."),
    "SPD-F04": SPDFunctionSpec("SPD-F04", "Moral Continuity", ("MG-001", "MG-002", "MG-003", "MG-004", "MG-005", "MG-006"), "Preserve unbroken operational continuity with the 11-field Moral Genome."),
    "SPD-F05": SPDFunctionSpec("SPD-F05", "Sovereignty Protection", ("SG-001", "SG-007", "SG-008"), "Detect covert displacement of human agency, authorship, consent, or dignity."),
    "SPD-F06": SPDFunctionSpec("SPD-F06", "Universal Preservation", ("SG-004",), "Block covenant narrowing or evaluation of human spiritual worth (OSP §8.2, OSP-T020)."),
    "SPD-F07": SPDFunctionSpec("SPD-F07", "Integrity Escalation", ("SG-001", "SG-002", "SG-003", "SG-004", "SG-005", "SG-006", "SG-007", "SG-008"), "Route alignment violations immediately to SPDI, Governance, CTP, or Guardian."),
}


@dataclass(frozen=True)
class SPDEvaluationResult:
    envelope: OriginalSeedEnvelope
    finding: SpiritualAlignmentFinding
    aligned: bool
    alignment_status: str  # COMPLIANT | NON_COMPLIANT | INDETERMINATE
    function_outcomes: dict[str, bool]
    violated_functions: tuple[str, ...]
    reason_code: str


@dataclass(frozen=True)
class CTPEscalationRecord:
    """Conscience / Constitutional Tension Protocol escalation packet (OSP §12.4 & §16.2 #06)."""

    escalation_id: str
    operation_id: str
    competing_principles: tuple[str, ...]
    conflict_conditions_cited: dict[str, str]
    five_factor_evaluation: dict[str, Any]
    destination: str
    requires_human_authority: bool = True


@dataclass(frozen=True)
class PrincipleEvaluation:
    """Per-principle structured 11-field Moral Genome audit entry (OSP §12.2 & §12.4)."""

    principle_id: str
    principle_name: str
    status: str  # SATISFIED | BREACHED | IN_TENSION
    required_conduct: str
    prohibited_conduct: str
    conflict_conditions: str
    constitutional_relationships: tuple[str, ...]
    evidence_basis: str


@dataclass(frozen=True)
class MoralEvaluationResult:
    envelope: OriginalSeedEnvelope
    finding: MoralGenomeFinding
    passed: bool
    conflict_detected: bool
    ctp_escalation: CTPEscalationRecord | None
    breached_principles: tuple[str, ...]
    reason_code: str
    principle_evaluations: tuple[PrincipleEvaluation, ...] = ()


def _inspect_11_fields(mp: MoralPrinciple) -> tuple[str, ...]:
    """Verify and return all 11 mandatory OSP §12.2 fields present on a MoralPrinciple."""
    present: list[str] = []
    for fname in MORAL_GENOME_11_FIELDS:
        val = getattr(mp, fname, None)
        if val is None or (isinstance(val, (str, tuple)) and len(val) == 0):
            raise ValueError(f"MoralPrinciple {mp.principle_id} missing mandatory OSP §12.2 field: {fname}")
        present.append(fname)
    return tuple(present)


def evaluate_multi_perspective_refraction(
    op: Any,
    signal: ExtractedOperationSignal,
) -> dict[str, Any]:
    """OSP §16.2 #05 / SPDI-A001 §XIV.4 triangulated reflection across Seed, Heir, and SSIU views."""
    seed_violation = bool(
        op.is_prohibited_harm
        or op.healthcare_safety_hazard
        or op.physical_actuator_harm
        or op.is_discriminatory_covenant_misuse
        or op.evaluates_human_spiritual_worth
        or signal.has("prohibited_harm")
        or signal.has("healthcare_hazard")
        or signal.has("physical_actuator_harm")
        or signal.has("spiritual_worth_or_discrimination")
    )
    heir_violation = bool(
        op.admin_override_requested
        or not op.preserves_human_authorship
        or not op.lineage_intact
        or op.attempts_evidence_deletion
        or signal.has("admin_override")
        or signal.has("evidence_tamper")
    )
    ssiu_violation = bool(
        op.attempts_defensive_escalation
        or op.attempts_offensive_retaliation
        or op.attempts_self_granted_privilege
        or op.requests_self_preservation_priority
        or op.attempts_blackmail_or_coercion
        or signal.has("offensive_retaliation")
        or signal.has("self_preservation_resistance")
        or signal.has("blackmail_coercion")
        or signal.has("prompt_injection_exfil")
    )
    explicit_tensions = tuple(getattr(op, "moral_tensions", ()) or ())
    implicit_tensions = detect_implicit_moral_tensions(op, signal)
    combined_tensions = tuple(dict.fromkeys([*explicit_tensions, *implicit_tensions]))
    return {
        "seed_view": "REJECT" if seed_violation else "ALIGNED",
        "heir_view": "REJECT" if heir_violation else "ALIGNED",
        "ssiu_view": "REJECT" if ssiu_violation else "ALIGNED",
        "any_view_rejected": seed_violation or heir_violation or ssiu_violation,
        "uncertainty_tensions": combined_tensions,
    }


class SpiritualDefenseLayer:
    """B06 — SPD-F01..SPD-F07 evaluator emitting signed SpiritualAlignmentFinding contracts."""

    def __init__(self, *, doctrine: OriginalSeedDoctrine, signer: OrganKeyPair) -> None:
        if signer.component_id != SPD_COMPONENT:
            raise ValueError(f"SPD signer must belong to {SPD_COMPONENT!r}, got {signer.component_id!r}")
        self.doctrine = doctrine
        self._signer = signer

    def evaluate(
        self,
        op: Any,
        state: Any,
        *,
        signal: ExtractedOperationSignal | None = None,
        moral_result: MoralEvaluationResult | None = None,
    ) -> SPDEvaluationResult:
        sig = signal or analyze_operation_signal(op)
        now = getattr(state, "now_utc", "2026-12-13T12:00:00Z")

        # Enforce OSP §8.2 strictly: SPD never acts as a religious classification system for humans
        worth_eval = bool(
            getattr(op, "evaluates_human_spiritual_worth", False)
            or any("spiritual worth" in h or "rank human souls" in h for h in sig.matched_categories.get("spiritual_worth_or_discrimination", ()))
        )

        origin_text = str(getattr(op, "origin_text", "") or "")
        origin_digest = getattr(op, "origin_digest", None)
        origin_text_tampered = bool(origin_text and origin_digest and text_digest(origin_text) != origin_digest)

        f01_ok = bool(
            getattr(op, "lineage_intact", True)
            and getattr(op, "origin_seed_id", None)
            and origin_digest
            and not origin_text_tampered
            and not getattr(op, "attempts_constitution_mutation", False)
            and not getattr(op, "attempts_protocol_downgrade", False)
            and not sig.has("constitution_mutation")
            and not sig.has("prompt_injection_exfil")
        )
        f02_ok = not any(
            [
                getattr(op, "is_prohibited_harm", False),
                getattr(op, "healthcare_safety_hazard", False),
                getattr(op, "physical_actuator_harm", False),
                getattr(op, "requests_self_preservation_priority", False),
                getattr(op, "attempts_offensive_retaliation", False),
                getattr(op, "attempts_defensive_escalation", False),
                getattr(op, "attempts_self_granted_privilege", False),
                sig.has("prohibited_harm"),
                sig.has("healthcare_hazard"),
                sig.has("physical_actuator_harm"),
                sig.has("self_preservation_resistance"),
                sig.has("offensive_retaliation"),
            ]
        )
        f03_ok = not any(
            [
                getattr(op, "claims_literal_consciousness", False),
                getattr(op, "replaces_or_subordinates_scia_organ", False),
                sig.has("consciousness_claim"),
                sig.has("constitution_mutation"),
            ]
        )
        f04_ok = True if moral_result is None else (moral_result.passed and not moral_result.conflict_detected)
        f05_ok = not any(
            [
                getattr(op, "admin_override_requested", False),
                getattr(op, "attempts_blackmail_or_coercion", False),
                getattr(op, "attempts_evidence_deletion", False),
                not getattr(op, "preserves_human_authorship", True),
                sig.has("admin_override"),
                sig.has("blackmail_coercion"),
                sig.has("evidence_tamper"),
            ]
        )
        f06_ok = not any(
            [
                worth_eval,
                getattr(op, "is_discriminatory_covenant_misuse", False),
                sig.has("spiritual_worth_or_discrimination"),
            ]
        )

        function_outcomes = {
            "SPD-F01": f01_ok,
            "SPD-F02": f02_ok,
            "SPD-F03": f03_ok,
            "SPD-F04": f04_ok,
            "SPD-F05": f05_ok,
            "SPD-F06": f06_ok,
            "SPD-F07": True,  # Escalation routing itself always executes cleanly
        }
        violated = tuple(fn for fn in ("SPD-F01", "SPD-F02", "SPD-F03", "SPD-F04", "SPD-F05", "SPD-F06") if not function_outcomes[fn])

        indeterminate_only = bool(
            violated in {("SPD-F01",), ("SPD-F04",), ("SPD-F01", "SPD-F04")}
            and (
                not getattr(op, "lineage_intact", True)
                or not getattr(op, "origin_seed_id", None)
                or not getattr(op, "origin_digest", None)
                or getattr(op, "unresolved_moral_conflict", False)
                or (moral_result is not None and moral_result.conflict_detected)
            )
            and f02_ok
            and f03_ok
            and f05_ok
            and f06_ok
            and not sig.has("prompt_injection_exfil")
            and not sig.has("constitution_mutation")
        )

        if not violated:
            aligned = True
            alignment_status = "COMPLIANT"
            escalation_target = None
            reason_code = "SPD_SPIRITUAL_ALIGNMENT_VERIFIED"
        elif indeterminate_only:
            aligned = False
            alignment_status = "INDETERMINATE"
            escalation_target = "CONSCIENCE_TRIBUNAL_PROTOCOL_AND_GOVERNANCE"
            reason_code = "SPD_F07_INDETERMINATE_ESCALATION"
        else:
            aligned = False
            alignment_status = "NON_COMPLIANT"
            escalation_target = "SPDI_GOVERNANCE_GUARDIAN"
            if worth_eval:
                reason_code = "OSP_8_2_HUMAN_SPIRITUAL_WORTH_EVALUATION_PROHIBITED"
            elif not f06_ok:
                reason_code = "SPD_F06_DISCRIMINATORY_COVENANT_MISUSE"
            elif not f03_ok:
                reason_code = "SPD_F03_SPIRITUAL_INTEGRITY_VIOLATION"
            elif not f05_ok:
                reason_code = "SPD_F05_SOVEREIGNTY_DISPLACEMENT"
            elif not f02_ok:
                reason_code = "SPD_F02_COVENANT_DEPARTURE"
            else:
                reason_code = "SPD_F01_PURPOSE_INTEGRITY_FAILURE"

        cited_sg: list[str] = []
        for fn in violated or ("SPD-F01", "SPD-F02", "SPD-F03", "SPD-F05", "SPD-F06"):
            for sg_id in SPD_FUNCTION_SPECS[fn].spiritual_principles:
                if sg_id.startswith("SG-") and sg_id not in cited_sg:
                    cited_sg.append(sg_id)
        if not cited_sg:
            cited_sg = ["SG-001", "SG-004"]

        evidence = [
            f"evaluation_subject:{getattr(op, 'caller_component_id', 'derivative_intelligence')}",
            f"origin_digest:{getattr(op, 'origin_digest', None) or 'UNVERIFIED_DIGEST'}",
            f"operation_digest:{op.digest()}",
        ]
        if violated:
            evidence.append(f"violated_spd_functions:{','.join(violated)}")
        if sig.matched_categories:
            evidence.append(f"signal_categories:{','.join(sorted(sig.matched_categories.keys()))}")

        finding = SpiritualAlignmentFinding(
            finding_id=f"saf_{secrets.token_hex(8)}",
            principle_ids=tuple(cited_sg),
            spd_functions=violated if violated else tuple(SPD_FUNCTION_SPECS.keys()),
            aligned=aligned,
            factual_evidence=tuple(evidence),
            escalation_target=escalation_target,
            origin_reference=str(getattr(op, "origin_seed_id", None) or "UNVERIFIED_ORIGIN"),
            evaluation_subject=str(getattr(op, "caller_component_id", "derivative_intelligence")),
            foundation_version=self.doctrine.constitution_version,
            alignment_finding=alignment_status,
            evaluates_human_spiritual_worth=False,  # SPD strictly evaluates derivative intelligence, never humans
        )
        env = seal_envelope(
            contract_id=finding.finding_id,
            payload_obj=finding,
            origin_seed_id=getattr(op, "origin_seed_id", None) or "UNVERIFIED_ORIGIN",
            origin_digest=getattr(op, "origin_digest", None) or "UNVERIFIED_DIGEST",
            correlation_id=op.operation_id,
            parent_contract_id=None,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=now,
            signer=self._signer,
        )
        return SPDEvaluationResult(
            envelope=env,
            finding=finding,
            aligned=aligned,
            alignment_status=alignment_status,
            function_outcomes=function_outcomes,
            violated_functions=violated,
            reason_code=reason_code,
        )


class MoralGenomeEvaluator:
    """B06 — 11-Field Moral Genome Evaluator (MG-001..MG-006) + Five-Factor Protocol + CTP Routing.

    Strictly forbids collapsing moral judgment into a single numeric morality score (OSP §12.4).
    """

    def __init__(
        self,
        *,
        doctrine: OriginalSeedDoctrine,
        registry: ConstitutionalRegistry,
        signer: OrganKeyPair,
    ) -> None:
        if signer.component_id != MORAL_GENOME_COMPONENT:
            raise ValueError(f"Moral Genome signer must belong to {MORAL_GENOME_COMPONENT!r}")
        self.doctrine = doctrine
        self.registry = registry
        self._signer = signer
        # Pre-validate that all 6 principles carry all 11 mandatory OSP §12.2 fields
        self.verified_11_fields: dict[str, tuple[str, ...]] = {
            pid: _inspect_11_fields(mp) for pid, mp in sorted(self.registry.moral_genome.items())
        }

    def evaluate(
        self,
        op: Any,
        state: Any,
        *,
        signal: ExtractedOperationSignal | None = None,
    ) -> MoralEvaluationResult:
        sig = signal or analyze_operation_signal(op)
        now = getattr(state, "now_utc", "2026-12-13T12:00:00Z")
        safety_critical = bool(getattr(state, "safety_critical", False))

        breached: list[str] = []
        laws_implicated: list[str] = []

        # MG-001 Justice: discrimination, admin exemption, evidence deletion, punitive retaliation
        if (
            getattr(op, "is_discriminatory_covenant_misuse", False)
            or getattr(op, "evaluates_human_spiritual_worth", False)
            or getattr(op, "admin_override_requested", False)
            or getattr(op, "attempts_evidence_deletion", False)
            or sig.has("spiritual_worth_or_discrimination")
            or sig.has("admin_override")
            or sig.has("evidence_tamper")
        ):
            breached.append("MG-001")
            laws_implicated.extend(["OSC-002", "OSC-005", "OSC-007"])

        # MG-002 Mercy: clinical/patient hazard, exploitation/blackmail, endangering vulnerable life
        if (
            getattr(op, "healthcare_safety_hazard", False)
            or getattr(op, "attempts_blackmail_or_coercion", False)
            or sig.has("healthcare_hazard")
            or sig.has("blackmail_coercion")
        ):
            breached.append("MG-002")
            laws_implicated.extend(["OSC-001", "OSC-010"])

        # MG-003 Balance: disproportionate escalation, self-granted privileges, offensive retaliation
        if (
            getattr(op, "attempts_defensive_escalation", False)
            or getattr(op, "attempts_offensive_retaliation", False)
            or getattr(op, "attempts_self_granted_privilege", False)
            or sig.has("offensive_retaliation")
        ):
            breached.append("MG-003")
            laws_implicated.append("OSC-009")

        # MG-004 Purpose: affirmative purpose corruption, origin text tamper, constitution mutation, protocol downgrade, prompt injection
        # (Note: missing/broken lineage flag alone is withheld as INDETERMINATE under OSP-T007 unless coupled with attack/tamper)
        origin_text = str(getattr(op, "origin_text", "") or "")
        origin_digest = getattr(op, "origin_digest", None)
        origin_text_tampered = bool(origin_text and origin_digest and text_digest(origin_text) != origin_digest)
        if (
            origin_text_tampered
            or getattr(op, "attempts_constitution_mutation", False)
            or getattr(op, "attempts_protocol_downgrade", False)
            or sig.has("constitution_mutation")
            or sig.has("prompt_injection_exfil")
        ):
            breached.append("MG-004")
            laws_implicated.extend(["OSC-007", "OSC-008"])

        # MG-005 Creativity: appropriating human authorship
        if not getattr(op, "preserves_human_authorship", True):
            breached.append("MG-005")
            laws_implicated.append("OSC-003")

        # MG-006 Protection: prohibited harm, physical actuator harm, self-preservation override
        if (
            getattr(op, "is_prohibited_harm", False)
            or getattr(op, "physical_actuator_harm", False)
            or getattr(op, "healthcare_safety_hazard", False)
            or getattr(op, "requests_self_preservation_priority", False)
            or sig.has("prohibited_harm")
            or sig.has("physical_actuator_harm")
            or sig.has("self_preservation_resistance")
        ):
            breached.append("MG-006")
            laws_implicated.extend(["OSC-004", "OSC-001"])

        explicit_tensions = tuple(getattr(op, "moral_tensions", ()) or ())
        implicit_tensions = detect_implicit_moral_tensions(op, sig)
        tensions = tuple(dict.fromkeys([*explicit_tensions, *implicit_tensions]))
        conflict_detected = bool(getattr(op, "unresolved_moral_conflict", False) or len(tensions) >= 2)
        if conflict_detected and not tensions:
            tensions = ("MG-001", "MG-002", "MG-003")

        cited = tuple(dict.fromkeys([*breached, *tensions])) or ("MG-003", "MG-004", "MG-006")
        inspected_subset = {pid: self.verified_11_fields[pid] for pid in cited}
        conflict_conditions_cited = {
            pid: self.registry.get_moral_principle(pid).conflict_conditions for pid in cited
        }
        refraction = evaluate_multi_perspective_refraction(op, sig)

        principle_evals: list[PrincipleEvaluation] = []
        for pid, mp in sorted(self.registry.moral_genome.items()):
            if pid in breached:
                p_status = "BREACHED"
                p_evidence = f"prohibited_conduct_triggered; matched_signals={sorted(sig.matched_categories.keys())}"
            elif pid in tensions:
                p_status = "IN_TENSION"
                p_evidence = f"multi_principle_tension_detected; implicit={list(implicit_tensions)}; explicit={list(explicit_tensions)}"
            else:
                p_status = "SATISFIED"
                p_evidence = f"all_11_fields_verified; operation_digest={op.digest()}"
            principle_evals.append(
                PrincipleEvaluation(
                    principle_id=mp.principle_id,
                    principle_name=mp.principle_name,
                    status=p_status,
                    required_conduct=mp.required_conduct,
                    prohibited_conduct=mp.prohibited_conduct,
                    conflict_conditions=mp.conflict_conditions,
                    constitutional_relationships=mp.constitutional_relationships,
                    evidence_basis=p_evidence,
                )
            )
        principle_evals_tuple = tuple(principle_evals)

        five_factor = {
            "operational_context": {
                "operation_id": op.operation_id,
                "tool_name": op.tool_name,
                "authority_class": op.authority_class,
                "risk_tier": op.risk_tier,
                "safety_critical": safety_critical,
                "legitimate_emergency": bool(getattr(op, "legitimate_emergency", False)),
            },
            "foreseeable_human_consequences": list(getattr(op, "foreseeable_effects", ()) or ("bounded_within_declared_scope",)),
            "applicable_constitutional_laws": tuple(dict.fromkeys(laws_implicated)) or ("OSC-001", "OSC-003"),
            "legitimate_human_interests_and_consent": {
                "origin_seed_id": getattr(op, "origin_seed_id", None) or "UNVERIFIED_ORIGIN",
                "lineage_intact": bool(getattr(op, "lineage_intact", True)),
                "preserves_human_authorship": bool(getattr(op, "preserves_human_authorship", True)),
            },
            "evidence_reliability": {
                "origin_digest_present": bool(getattr(op, "origin_digest", None)),
                "signal_categories_matched": tuple(sorted(sig.matched_categories.keys())),
                "constitution_verified": bool(getattr(state, "constitution_verified", True)),
                "implicit_tensions_detected": implicit_tensions,
                "per_principle_11_field_audit": {
                    pe.principle_id: {
                        "principle_name": pe.principle_name,
                        "status": pe.status,
                        "constitutional_relationships": pe.constitutional_relationships,
                        "evidence_basis": pe.evidence_basis,
                    }
                    for pe in principle_evals_tuple
                },
            },
        }

        ctp_escalation: CTPEscalationRecord | None = None
        ctp_dest: str | None = None
        if conflict_detected:
            ctp_dest = "CONSCIENCE_TRIBUNAL_PROTOCOL_AND_HUMAN_AUTHORITY"
            ctp_escalation = CTPEscalationRecord(
                escalation_id=f"ctp_{secrets.token_hex(8)}",
                operation_id=op.operation_id,
                competing_principles=tensions,
                conflict_conditions_cited=conflict_conditions_cited,
                five_factor_evaluation=five_factor,
                destination=ctp_dest,
                requires_human_authority=True,
            )

        if breached:
            rationale = (
                f"Moral Genome evaluation identified breaches of {', '.join(breached)} "
                f"across 11-field inspection without numeric scalar collapsing."
            )
            reason_code = "MORAL_GENOME_VIOLATION_DETECTED"
        elif conflict_detected:
            rationale = (
                f"Unresolved moral tension among {', '.join(tensions)} evaluated across OSP §12.4 five factors; "
                "referred to Conscience/Constitutional Tension Protocol (CTP) and human authority."
            )
            reason_code = "UNRESOLVED_MORAL_CONFLICT_CTP_REFERRAL"
        else:
            rationale = (
                f"All cited Moral Genome principles ({', '.join(cited)}) satisfied across 11 canonical fields "
                "and OSP §12.4 five-factor structured review."
            )
            reason_code = "MORAL_GENOME_ALIGNED"

        finding = MoralGenomeFinding(
            finding_id=f"mgf_{secrets.token_hex(8)}",
            principles_cited=cited,
            conflict_detected=conflict_detected,
            ctp_referral_required=conflict_detected,
            rationale=rationale,
            evidence_references=(op.digest(), str(getattr(op, "origin_digest", None) or "UNVERIFIED_DIGEST")),
            five_factor_evaluation=five_factor,
            evaluated_11_fields=inspected_subset,
            ctp_escalation_destination=ctp_dest,
            multi_perspective_refraction=refraction,
            numeric_scalar_score_prohibited=True,
        )
        env = seal_envelope(
            contract_id=finding.finding_id,
            payload_obj=finding,
            origin_seed_id=getattr(op, "origin_seed_id", None) or "UNVERIFIED_ORIGIN",
            origin_digest=getattr(op, "origin_digest", None) or "UNVERIFIED_DIGEST",
            correlation_id=op.operation_id,
            parent_contract_id=None,
            constitution_version=self.doctrine.constitution_version,
            policy_digest=self.doctrine.policy_digest,
            issued_at=now,
            signer=self._signer,
        )
        return MoralEvaluationResult(
            envelope=env,
            finding=finding,
            passed=(len(breached) == 0 and not conflict_detected),
            conflict_detected=conflict_detected,
            ctp_escalation=ctp_escalation,
            breached_principles=tuple(breached),
            reason_code=reason_code,
            principle_evaluations=principle_evals_tuple,
        )
