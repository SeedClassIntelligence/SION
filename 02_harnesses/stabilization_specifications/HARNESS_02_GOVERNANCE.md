# SCIA Harness Blueprint — 02 · GOVERNANCE HARNESS (CANDIDATE — SUPERSEDED)

> **⚠ SUPERSEDED (2026-08-29) by the founder's authoritative
> `../../harness_authority_specifications/GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md`
> (SCIA-AUTH-H01).** This file was my candidate *reconstruction*; that document is LAW.
> Corrections the authoritative spec makes to what is below:
> 1. **Governance is a decision authority, not a container.** It issues verdicts
>    (**ALLOW / DENY / REQUIRES_APPROVAL / BLOCKED_BOUNDARY**) and *uses* Security,
>    Runtime Law, Seed Signature, and MCO as cross-harness systems — it does not
>    contain or absorb their authority. My "composite of S5 + SRT-1 + Integrity +
>    Sovereign Defense + SSP" framing was too broad.
> 2. **SRT-1 is NOT inside the Governance Harness.** SRT-1 is a Shared Constitutional
>    System (per the Canonical Cognitive Blueprint §VI); the runtime governance-oversight
>    observer named in the authoritative spec is **MCO** (observe/flag/escalate only,
>    never rewrite a verdict).
> 3. **Governance does not perform the action it authorizes** (GH-INV-008) and **may not
>    perform cognitive substitution** (GH-INV-009). "Capability does not confer authority"
>    (GH-INV-011); "absence of denial is not allowance" (GH-INV-012).
> 4. New governance-contained/associated systems the authoritative spec names — **DZK Gate,
>    MAP, SPDI protections, Constitution Enforcement Bridge** — placement preserved, function
>    not invented (reconcile against code).
>
> Retained here only as the reconstruction record. Read the authoritative spec for law.

---

> **Status: CANDIDATE (composite / cross-cutting).** The Governance Harness is not a
> single organ — it is the creator's target packaging of SCIA's cross-cutting
> governance systems. **Law (authority) per constituent:** SRT-1 = `SRT-1.blueprint.md`
> (CB-001, **RATIFIED**); Execution Authority / S5 gate = CB-017 (**provisional**);
> System Integrity Layer = CB-015 (provisional); Sovereign Defense = CB-016
> (provisional); Seed Signature = CB-011 (provisional). Consolidated by
> `../SCIA_MASTER_ARCHITECTURE.md` §11/§12/§18; operationalized by
> `../SCIA_RUNTIME_WALKTHROUGH.md` Steps 4, 7, 12.
>
> **Assertion classes:** `EXPLICIT` · `DERIVED` · `AMBIGUOUS` · `MISSING` · `CONFLICTING`.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint
- Governance is **cross-cutting** — "active across all sections" (SRT-1, Seed Signature, Integrity), plus discrete gates at specific states (S5 Authorization). `EXPLICIT` (Harness Section Map cross-cutting band; State Machine cross-cutting systems).
- "Governance Harness" as a single named harness composing these is the creator's engineering packaging. `DERIVED` (target 9-tree `governance/`: harness.py + evaluator + approval).

## 01 · Identity
- **Name:** Governance Harness. `DERIVED`. **Constituents:** S5 Authorization Gate (Execution Authority Model) · SRT-1 (reflection/enforcement) · System Integrity Layer · Sovereign Defense · Seed Signature verification. `EXPLICIT` (each exists). **Contract:** `governance` (#3). `DERIVED`.

## 02 · Purpose
- Evaluate, authorize, verify, and protect at every governed transition: Original Seed Protection before cognition, Execution Authority before SeedLink and before execution, SRT-1 enforcement across all states, integrity gating, and signature/lineage verification — so no action becomes reality without authority, alignment, and provenance. `EXPLICIT` (Walkthrough Steps 4/7/12; Master Doc §11/§12/§18; Execution Authority Model).

## 03 · Responsibility
- **Owns:** authorization decisions (S5: Risk/Policy/Signature 3-check, A0–A4, PASS/HALT/Replan/Escalate) · integrity gating (10 gates, fail-safe) · Original Seed / Sovereign Defense law enforcement (SPDI-A001, Guardian override, 5-tier escalation) · signature verification. `EXPLICIT` (Execution Authority Model; System Integrity Layer; Sovereign Defense; SSP).
- **Owns via SRT-1 (RATIFIED law):** reflection, drift detection, continuity, false-completion detection, reclamation. `EXPLICIT` (SRT-1.blueprint).
- **Does NOT own:** cognition, coupling, realization, planning, execution — it governs them; it does not perform them. SRT-1 "does not originate runtime decisions." `EXPLICIT` (SRT-1.blueprint §11.5 [Master Doc §11.5]; Law of Separation).

## 04 · Inputs
- Every signal/decision/transition in the runtime (the thing being governed) + the mission's signature chain + policies/constraints + the Original Seed alignment reference. `EXPLICIT` (System Integrity Layer 6-step: "any input from user/system/persona/tool/external"; Sovereign Defense Origin Authority).

## 05 · Outputs
- Gate decisions (authorized / rejected / quarantined / blocked / escalated / repair) · SRT-1 intervention decisions (Allow/Correct/Replan/Rollback/Escalate/Halt) · SRT-1 reflection artifacts (Seed/Drift/SRTReport) · integrity commit records · Guardian override records · signature verifications. `EXPLICIT` (constituent blueprints + verified code).

## 06 · Components
- **S5 Authorization Gate** (Risk/Policy/Signature checks; A0–A4; Hard-Stop/Replan/Escalation). `EXPLICIT`.
- **SRT-1** — enforcement (6 injection points, 5 actions, 6 outcomes) AND the RATIFIED reflection organ (Modes A–F, 19-step pipeline, false-completion). `EXPLICIT`/`CONFLICTING` (two SRT-1 models coexist — enforcer code vs ratified reflection organ; see §29).
- **System Integrity Layer** — 6-step immune flow + 4 sub-engines (SRT-1, Seed Signature, Policy & Constraint, Validation Gate) + 10 gates + fail-safe. `EXPLICIT` (built this session).
- **Sovereign Defense** — 7-stage SPDI-A001, Guardian override, 5-tier escalation, 4 global enforcement bands. `EXPLICIT`.
- **Seed Signature verification** — SIG chain validation/lineage/tamper. `EXPLICIT`.

## 07 · Cross-Harness Systems
- Governance IS the cross-cutting layer — it wraps every other harness. It uses Seed Signature (verify), Memory (policy/lineage), and SION (human-approval routing at Step 12). `EXPLICIT`.

## 08 · Processing
- Per the Integrity 6-step + Walkthrough seams: **Original Seed Protection (pre-cognition, Step 4: ALLOW/DENY/REQUIRES_APPROVAL/REQUIRES_CLARIFICATION)** → Pre-Validation Gates → Permission & Policy → **Execution Authority (Step 7, before SeedLink; S5 before S6)** → Post-Validation Gates → Commit & Record; SRT-1 omnipresent (can interrupt any state); Sovereign Defense bands always-on; **human approval at Step 12** (SION executive review). `EXPLICIT` (Walkthrough; System Integrity Layer; State Machine).

## 09 · Contracts
- Consumes the `governance` contract (the action/signal to authorize) at each seam; produces gate decisions/attestations. `EXPLICIT` (artifacts exist) / `DERIVED` (formal `contracts/` layer MISSING).

## 10 · State
- **Owns:** authorization decisions, integrity reports, SRT-1 decision log + reflection artifacts, Guardian override state, signature-verification results. Does NOT own mission cognitive/execution state. `EXPLICIT`.
- **CONFLICTING:** `constitution.py`/`constitution_contract.py` encode a retired 3-check governance stub (registry I1/I6) vs the fuller layers now built. → §29.

## 11 · Authority
- **Supreme within its remit:** SRT-1 "authority supersedes all lower layers when a violation/risk is detected"; the S5 gate is a hard PASS/HALT before S6; the **Guardian Layer has final authority** (Sovereign Defense). Fail-safe: when in doubt, block. `EXPLICIT` (SRT-1; Execution Authority Model; Sovereign Defense law 5; Integrity fail-safe).
- Does NOT originate runtime cognition/execution — it authorizes/blocks/corrects. `EXPLICIT`.

## 12 · Governance
- This harness *is* governance. Its own governing laws: no action without alignment; every action verifiable/traceable; identity unfakeable, lineage unbreakable; protection continuous, enforcement universal; SCIA's accord sovereign. `EXPLICIT` (System Integrity Layer core doctrine; Master Doc §23 laws 8–10, 15).

## 13 · Capabilities
- Authorize (A0–A4 + 3-check), enforce (SRT-1 6 actions), reflect/detect-drift/false-completion (SRT-1 ratified), integrity-gate (10 gates), defend (SPDI/Guardian/5-tier), verify signatures/lineage. `EXPLICIT`. NOT: cognize, couple, realize, plan, execute. `EXPLICIT`.

## 14 · Participants
- Governs participant/LLM boundaries: LLM output must pass the 8 guardrail gates + SRT-1 before use; no participant controls runtime decisions/memory/authority/execution. `EXPLICIT` (LLM Interface doctrine; Master Doc §17.4). Participants layer itself `MISSING`.

## 15 · Events
- Emits: gate-decision, intervention, drift/false-completion finding, integrity-commit, guardian-override, signature-verified. `DERIVED`. No event bus. `MISSING`.

## 16 · Artifacts
- GateDecision · SRTReport/Seed/Drift findings · IntegrityReport · GuardianOverrideRecord · signature verifications. `EXPLICIT` (verified code).

## 17 · Memory
- Reads policy/lineage/history; SRT-1 writes temporary markers (Reflex) + confirmed lessons (Regenerative) — governed, validated, attributed only. `EXPLICIT` (SRT-1.blueprint §10).

## 18 · Regenerative Intelligence
- SRT-1 identifies reusable intelligence → governance-pending candidates → ACES RM (System B). SRT-1 does not itself regenerate; it qualifies what is worth preserving. `EXPLICIT` (SRT-1.blueprint §7, §10; Master Doc §11.5).

## 19 · External Interactions
- None directly; governs the LLM-Interface boundary and external-tool authorization. `EXPLICIT`.

## 20 · Execution
- None — governs execution (authorizes/blocks), never performs it. `EXPLICIT`.

## 21 · Failure
- Fail-safe: uncertain → block/quarantine; S5 fail → Hard-Stop/Replan/Escalate; Sovereign Defense violation → Guardian override (halt/sever/isolate/purge) + 5-tier escalation. `EXPLICIT`.

## 22 · Obligations
- Must run Original Seed Protection before cognition; must gate S5 before S6; must keep SRT-1 omnipresent; must block on integrity failure; must verify signatures; must route human approval when required. `EXPLICIT` (Walkthrough; laws).

## 23 · Security
- Governance IS the immune system + sovereign defense. Highest constitutional authority (Guardian final). `EXPLICIT`.

## 24 · Provenance
- Verifies the SIG chain (SIG-0→SIG-N); every governance decision signed/logged (immutable audit). `EXPLICIT` (SSP; Integrity audit).

## 25 · Observability
- Integrity observability (SRT-1): real-time dashboards, health/risk scores, alerts, trend/drift analysis, audit/forensics, compliance reporting, uptime. `EXPLICIT` (System Integrity Layer).

## 26 · Relationships
- Wraps: **all harnesses** (cross-cutting). Discrete seams: S5 (before S6 + before SeedLink per Walkthrough Step 7), Original Seed Protection (before cognition, Step 4), human approval (Step 12, via SION). Uses: Seed Signature, Memory, SION. `EXPLICIT`.
- **⚠ Consolidation:** SRT-1 + Seed Signature + Sovereign Defense currently share the `security/` folder — three distinct systems in one folder (per `security/CLAUDE.md`). `EXPLICIT`.

## 27 · Verification
- Verified (repo, this session): S5 gate authorizes signed low-risk plan / denies unsigned (Hard-Stop); Integrity Layer immune cycle (benign→committed, hostile→quarantine, forbidden-role→escalate, out-of-scope→reject, uncertain→repair); Sovereign Defense (benign→safe-pass, hostile→Guardian override Tier-5); SRT-1 enforcer per-state + ratified reflection organ (drift/false-completion, signed reports). `EXPLICIT`.
- NOT wired as a unified Governance Harness into the live path (the live traverse uses `boundary_gate.py`'s 4-authority model + contract-time authority, not the S5 gate or the full layers). `CONFLICTING`/`MISSING` → §29.

## 28 · Implementation (evidence)
- **Repository:** `scia_isolated/`.
- **Mapped code:** `security/s5_gate_engine.py` + `s5_authorization_gate.py` (S5, A0–A4, verified); `security/srt1_engine.py` (enforcer) + `core_architecture/srt1_reflection/` (RATIFIED reflection organ, this session); `integrity_domain/integrity_layer.py` + `integrity_engines.py` (immune layer, this session); `security/sovereign_defense_engine.py` + `spdi_protocol.py` (SPDI/Guardian, verified); `security/signature_chain_engine.py` (SSP). Live governance in the traverse: `harness/boundary_gate.py` + `harness/sovereignty_controls/` (a different 4-authority model).
- **Mapped contracts:** GateDecision/IntegrityReport/SRTReport/GuardianOverrideRecord (no formal `governance` contract file). **States:** cross-cutting + S5. **Events:** none. **Calls:** action → S5.evaluate / IntegrityLayer.run / SovereignDefensePipeline.run / SRT-1.
- **Implementation status:** PARTIAL — the constituent engines are built & verified standalone; a unified Governance Harness that wires Original-Seed-Protection-at-intake + Execution-Authority-before-SeedLink + omnipresent-SRT-1 + integrity + defense into the live path does NOT exist.
- **Constitutional-compliance status:** engines compliant standalone; **CONFLICTING** live path (`boundary_gate` 4-authority vs S5 gate; `constitution.py` retired 3-check stub I1/I6).

## 29 · Unresolved
1. **SRT-1 duality** — enforcer (`srt1_engine`) vs the RATIFIED reflection organ (`srt1_reflection`): which is "SRT-1" in governance, and how they relate to MCO. `CONFLICTING` (CB-001 ratified reflection; enforcer is the superseded-webp model). → registry.
2. **Live governance path** — `boundary_gate.py` 4-authority + contract-time authority vs the S5 gate + full layers. `CONFLICTING`.
3. **Retired governance code** — `constitution.py`/`constitution_contract.py` 3-check stub. `CONFLICTING` (I1/I6).
4. **Unwired seams** — Original Seed Protection at intake (Step 4); Execution Authority before SeedLink (Step 7). `MISSING`.
5. **CB-017/CB-015/CB-016 provisional** — no ratified MDs (only SRT-1 + SSP-adjacent are further along). `MISSING`.
6. **`security/` folder holds 3 systems** — consolidation needed. `EXPLICIT` (flagged).
7. **`governance` contract** + clean `governance/` harness folder — `MISSING`.

## 30 · Completion Gate
- **NOT COMPLETE.** All five constituent engines are built and verified standalone (S5 gate, SRT-1 enforcer + ratified reflection, Integrity Layer, Sovereign Defense, SSP), which is substantial. But as a *harness* it is not: the constituents are not unified/wired into the live governed path; the live path still uses a different authority model and retired stubs; the SRT-1 duality and the CB-017/015/016 ratifications are open; key seams (Steps 4, 7) are unwired. Completion withheld on those, not on the constituent doctrine.
