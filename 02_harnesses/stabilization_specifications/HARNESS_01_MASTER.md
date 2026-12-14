# SCIA Harness Blueprint — 01 · MASTER HARNESS (CANDIDATE)

> **Status: CANDIDATE specification.** Produced under the SCIA Harness Expansion
> Directive. Architecture reconstructed from the ratified Cognitive Blueprints +
> repository evidence is CANDIDATE until creator review and admission. Discovery
> is not authority. Where the blueprint (authority) and the code (evidence)
> disagree, both are preserved; the blueprint is not changed to match the code.
>
> **Assertion classes:** `EXPLICIT` (established by supplied authority/evidence) ·
> `DERIVED` (necessarily implied, traceable) · `AMBIGUOUS` (>1 reading) ·
> `MISSING` (not established) · `CONFLICTING` (incompatible definitions exist).
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint
- The Master Harness governs the runtime traverse S0→S10; it sequences, it does not cognize. `EXPLICIT` — SCIA State Machine blueprint (S0–S10, transition rules) + Harness Section Map ("runtime execution spine").
- "Master Harness" as a *named, discrete harness* with `router.py` / `lifecycle.py` is the creator's target packaging of that spine. `DERIVED` — from the State Machine + Harness Section Map + the creator-supplied target tree; not itself a separate ratified organ blueprint.
- Authority chain for this spec: `constitution/blueprints/SCIA STATE MACHINE.webp` > `SCIA_CONSTITUTION.md` (Canonical Runtime Sequence) > repository evidence.

## 01 · Identity
- **Name:** Master Harness. `DERIVED` (target tree; not to be renamed per directive).
- **Kind:** Governing/orchestration harness — the runtime spine. `EXPLICIT` (Harness Section Map).
- **Maps to contract:** `runtime` (contract #2 of 12). `DERIVED` (target contract set; `master↔runtime` is the only non-1:1 harness↔contract mapping).
- **Position:** wraps the whole S0→S10 lifecycle; is entered first, exits last. `EXPLICIT` (State Machine).

## 02 · Purpose
- Sequence a mission through the eleven states S0–S10 in lawful order and route each state to its owning harness. `EXPLICIT` (State Machine: "Linear with Governance").
- Enforce the machine's transition laws as guards; never perform a state's cognition itself. `EXPLICIT` (laws) / `DERIVED` (as this harness's job specifically).

## 03 · Responsibility
- **Owns:** runtime sequencing; transition-law enforcement; dispatch to stage harnesses; the mission-level traverse record. `EXPLICIT`/`DERIVED`.
- **Does NOT own:** intake authority (SION), cognition (SeedFlow), extraction/coupling (SeedLink), realization (Expert Runtime), authorization decision (Governance/S5), execution (Execution Harness), or any cross-cutting organ's internal logic. `EXPLICIT` — Law of Separation; per-organ "does not own" clauses in `SCIA_CONSTITUTION.md`.

## 04 · Inputs
- A mission entry (raw intent + source + optional scope/constraints/success-criteria). `EXPLICIT` (SION intake inputs) — arrives *through* the Intake Harness, not authored here.
- The set of available stage harnesses + cross-cutting systems (registry of what is built). `EXPLICIT` (repo: `orchestration_engine` availability check).

## 05 · Outputs
- A completed, lawful traverse result: the terminal state reached, the ordered state trace, and the mission outcome package (or an honest blocked/halted result). `EXPLICIT` (repo: `GovernedMissionResult`) / `DERIVED` (as the master's canonical output).
- A law-compliance attestation for the cycle. `DERIVED` (repo: `LawComplianceReport`).

## 06 · Components
- Lifecycle (canonical stage order + stage→harness ownership map). `EXPLICIT` (repo: `harness/orchestration/lifecycle.py`).
- Router / dispatcher (state → owning harness). `DERIVED` (target `master/router.py`; **MISSING as a discrete file** — dispatch is currently inline in the driver/traverse).
- Transition guard (no-forward-skip, S5-before-S6, ends-in-S8, SRT-1 interrupt). `EXPLICIT` (State Machine) + implemented (repo: `state_machine_driver._advance`, `_score_laws`).

## 07 · Cross-Harness Systems
- Active across all states the master sequences (the master invokes/permits, does not own): **SRT-1** (omnipresent), **Seed Signature** (SIG chain), **Memory** (Reflex/Regenerative/Lineage), **LLM Interface** (when authorized). `EXPLICIT` (State Machine "Cross-cutting systems active across ALL states").

## 08 · Processing
- S0 Intake → S1 Structured Understanding → S2 Intelligence Commitment → S3 Persona Realization → S4 Execution Planning → **S5 Authorization Gate (must pass)** → S6 Action Execution → S7 Reflection & Enforcement → S8 Memory Commit → S9 Regeneration → S10 Evolution. `EXPLICIT` (State Machine).
- S9/S10 are System B (offline growth) and are NOT in the live runtime traverse the master drives; the runtime master ends at S8. `EXPLICIT` (Law of Separation) — `AMBIGUOUS` whether the Master Harness *hands off to* S9/S10 or a separate growth trigger does. → §29.

## 09 · Contracts
- Consumes/produces the `runtime` contract (target). `DERIVED`.
- Orchestrates the inter-stage contracts it passes between harnesses: Seed Packet (Intake→SeedFlow), UCS→VRM→ERI (within SeedFlow), CSE (SeedLink→Expert Runtime), UIP (Expert Runtime→Execution planning), ExecutionPlan + ApprovedExecutionContract (→Execution), ExecutionOutcomePackage (Execution→Memory). `EXPLICIT` (these artifacts exist in repo + blueprints) / `DERIVED` (as a unified contract set — the formal `contracts/` layer is **MISSING**; today they are scattered dataclasses).

## 10 · State
- **Owns:** mission-traverse state — current state, ordered trace, per-state status, and the mission result. `EXPLICIT` (repo: `MissionState`, `GovernedMissionResult`, `StateRecord`).
- **Does NOT own:** organ-internal state (each organ owns its own), Reflex/Regenerative memory (Memory System), the signature chain (SSP). `EXPLICIT` (per-organ ownership in Constitution).
- **CONFLICTING:** two state holders exist — `harness/scia_state_manager.py` (a 7-state runtime-mode model) and the S0–S10 driver. The 7-state manager is NOT the S0–S10 machine. → §28, §29.

## 11 · Authority
- Authority to enforce sequencing and halt/redirect on law violation, delegating the *interrupt* authority to SRT-1. `EXPLICIT` (State Machine: "SRT1 can interrupt and redirect any state").
- Master authority does NOT supersede: SION mission authority (SIG-0/SIG-1), the S5 Authorization Gate's pass/fail, or the Guardian/Sovereign-Defense override. `EXPLICIT` (SION blueprint; Execution Authority Model; Sovereign Defense "Guardian Layer has final authority").

## 12 · Governance
- Every transition is governed; S5 is a hard gate before S6; every cycle must reach S8. `EXPLICIT` (State Machine transition rules).
- Governance evaluation itself is owned by the **Governance Harness** (S5 support) + SRT-1, not the Master. `DERIVED`.

## 13 · Capabilities
- Sequence, dispatch, guard, attest. `DERIVED`.
- NOT: reason, extract, couple, realize, author content, execute tools, write memory. `EXPLICIT` (Law of Separation).

## 14 · Participants
- The Master Harness routes to harnesses; it does not itself embody a participant. The `participants/` layer (LLM/Codex/Claude Code/Hermes/SION as pluggable participants) is **MISSING** in the repo. Whether the Master invokes participants directly or only via stage harnesses is `AMBIGUOUS`. → §29.

## 15 · Events
- Emits/consumes state-transition events (entered/passed/blocked/halted per state). `DERIVED` (repo: trace records are the de-facto events).
- A formal `event_bus` is **MISSING** — there is no event backbone; transitions are direct calls. → §29.

## 16 · Artifacts
- Produces the traverse artifact (state trace + outcome) and permits artifact production by stage harnesses (e.g., ExecutionGraph plan, execution outcome). `DERIVED`.
- Artifact persistence is owned by the artifact/memory layer, not the Master. `EXPLICIT` (repo: `harness/artifact_layer/`).

## 17 · Memory
- The Master does not read/write memory content; it ensures the cycle reaches S8 where Memory commits. `EXPLICIT` (Memory-is-Mandatory law; repo: driver calls `MemoryProcessor` at S8).
- Memory boundaries (Reflex vs Regenerative vs Lineage) are owned by the Memory System. `EXPLICIT` (Memory blueprint).

## 18 · Regenerative Intelligence
- S9 (ACES RM/DataCraft) and S10 (Cognitive Reconstitution) are downstream of the runtime traverse and belong to System B (offline). The Master ends the *runtime* at S8; regeneration is not driven inside the live traverse. `EXPLICIT` (Law of Separation: "nothing in the live runtime path calls growth-system code").

## 19 · External Interactions
- None directly. External model access is via the LLM Interface (optional, when authorized); external tool/world actions are via the Execution Harness. The Master neither calls providers nor tools. `EXPLICIT` (LLM Interface boundary; SION-executor owns tools).

## 20 · Execution
- The Master does not execute real-world actions. It authorizes progression to S6 (Execution Harness) only after S5 passes. `EXPLICIT`.

## 21 · Failure
- Per-state failure/recovery loops it must honor: S1→S1; S2→S1/S3; S3→APC; S4→S2/S4; S6→retry/replan/rollback to S4; S7→correct/resume S4|S6; S8→resolve+re-attempt. `EXPLICIT` (State Machine failure loops).
- A blocked/halted cycle still commits S8. `EXPLICIT` (repo: verified — gate-block and SRT-1-halt both reach S8).

## 22 · Obligations
- Must not skip forward; must not permit S6 without S5 pass; must reach S8 every cycle; must permit SRT-1 interrupt at any state; must never perform a stage's cognition. `EXPLICIT` (laws) — enforced (repo: `_advance`, gate check, mandatory S8).

## 23 · Security
- Must run beneath the Original Seed / Sovereign Defense enforcement bands (SPDI law, SeedShield, SRT-1 drift, Guardian override) which can halt any state. `EXPLICIT` (Sovereign Defense integration overlay). Wiring of those bands around the Master is **MISSING** in the live path. → §29.

## 24 · Provenance
- Every transition and outcome is traceable; significant transitions are signed via the SIG chain (SIG-0 root → per-stage SIG-N). `EXPLICIT` (Seed Signature; repo: driver threads `SignatureChainEngine`).

## 25 · Observability
- The state trace + law-compliance report are the master's observability surface. `DERIVED` (repo). SRT-1 provides cross-layer observability. `EXPLICIT`.

## 26 · Relationships
- Dispatches to: Intake, SeedFlow, Handoff, CSS Registry, SeedLink, Expert Runtime, Governance (S5), Execution. `DERIVED` (target).
- Bounded by: SION authority, S5 gate, SRT-1, Sovereign Defense. `EXPLICIT`.
- May not redefine another harness's jurisdiction or shared-state ownership. `EXPLICIT` (directive + Law of Separation).

## 27 · Verification
- Verified this session (real registry mission): full S0→S8 with real tool execution; gate authorizes signed plan, denies unsigned; SRT-1 halt path; S8 commit; four laws upheld. `EXPLICIT` (repo evidence, re-run 2026-07-12).
- NOT verified: per-stage-harness dispatch through the target `master/router.py` (doesn't exist); participant routing; event bus. `MISSING`.

## 28 · Implementation (evidence)
- **Repository:** `scia_isolated/` (canonical tree).
- **Entry / mapped components:**
  - `core_architecture/state_machine/state_machine_driver.py` (595 ln) — the governed S0→S10 driver; `run_governed_mission()` is the sovereign entry; enforces the four laws. **Closest implementation of the Master Harness.**
  - `harness/orchestration/orchestration_engine.py` (378 ln) + `lifecycle.py` (281 ln) — self-described "Orchestration Spine / canonical entry point," owns lifecycle order + stage→section map + availability truth; explicitly NOT a runner.
  - `harness/mission_traverse.py` (579 ln) — the consultation-to-execution seam (S0–S3 organ composition + execute).
  - `harness/mission_runner.py` (1570 ln) — the older processor-based spine (reaches S7 reflection + S8 memory).
- **Mapped states:** `SCIAState` S0–S10 (driver). **Mapped contracts:** scattered (no `runtime` contract file). **Mapped events:** trace records (no event bus). **Mapped calls:** driver→traverse (S0-S3), →ExecutionGraph (S4), →S5 gate, →executor (S6), →SRT-1 (S7), →memory (S8).
- **Implementation status:** PARTIAL — governed spine exists and is verified; the clean `master/` (harness.py + router.py + lifecycle.py) folder does not.
- **Constitutional-compliance status:** laws 1/2/3 enforced & verified; law "SRT-1 omnipresent" partially (S7 + interrupt hook, not full per-state sweep); Sovereign-Defense bands not wired.
- **CONFLICTING (preserve both):** three components claim the spine/master role (`state_machine_driver` vs `orchestration_engine` vs `mission_traverse`/`mission_runner`). Blueprint = one master spine; evidence = three. Discrepancy recorded, blueprint unchanged.

## 29 · Unresolved
1. **Canonical master implementation** — which of `state_machine_driver` / `orchestration_engine` / `mission_traverse`+`mission_runner` is THE Master Harness. `CONFLICTING`. Creator decision required.
2. **`master/router.py`** as a discrete dispatcher — does not exist; dispatch is inline. `MISSING`.
3. **State holder** — `scia_state_manager` (7 runtime modes) vs S0–S10 driver: relationship/ownership. `CONFLICTING`.
4. **Event bus** — required by target `runtime/`; absent. `MISSING`.
5. **Participants routing** — does the Master invoke participants directly? `AMBIGUOUS`; participants layer `MISSING`.
6. **S9/S10 handoff** — does the Master hand off to regeneration/evolution, or a separate growth trigger? `AMBIGUOUS`.
7. **Sovereign-Defense enforcement bands** around the Master — `MISSING` in live path.
8. Whether "Master Harness" is admitted as canonical naming (vs "Orchestration Spine" already in code). `AMBIGUOUS` — creator admission required.

## 30 · Completion Gate
- **NOT COMPLETE.** Blocked by unresolved items #1 (canonical master — CONFLICTING), #2, #4 (MISSING router + event bus), and #8 (naming admission). The runtime *sequencing spine* is implemented and verified; the *Master Harness as a clean named component with router + event backbone + participant routing* is not. Per directive, completion is withheld pending creator resolution of §29, not forced.
