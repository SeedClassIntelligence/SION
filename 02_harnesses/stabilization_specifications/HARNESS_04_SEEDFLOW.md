# SCIA Harness Blueprint — 04 · SEEDFLOW COGNITIVE HARNESS (CANDIDATE)

> **Status: CANDIDATE harness spec over a RATIFIED organ.** Produced under the SCIA
> Harness Expansion Directive. **Law (authority):** `cognitive_blueprints/SEEDFLOW.blueprint.md`
> (CB-004, **RATIFIED — founder-confirmed 2026-07-10, "SeedFlow is correct"**). The
> organ law is settled; only the *harness packaging* around it is candidate. MD = law;
> `.webp` = ~90–95% reference; full-organism maps = discovery-only.
>
> **Assertion classes:** `EXPLICIT` · `DERIVED` · `AMBIGUOUS` · `MISSING` · `CONFLICTING`.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint
- Governing law: `SEEDFLOW.blueprint.md` (CB-004, RATIFIED). `EXPLICIT`.
- SeedFlow is the **thinking engine** — raw input → execution-ready intelligence, at **S1 Structured Understanding**. `EXPLICIT` (SeedFlow.blueprint §1, §6).
- "SeedFlow Cognitive Harness" as a named harness wrapping the S1 organ is target packaging. `DERIVED`.

## 01 · Identity
- **Name:** SeedFlow Cognitive Harness. `DERIVED` (target). **Organ:** SeedFlow. `EXPLICIT`.
- **Kind:** cognition harness (S1). `EXPLICIT`. **Contract:** `seedflow` (#5). `DERIVED`.

## 02 · Purpose
- Transform raw, ambiguous, authorized input into structured understanding, validated reasoning, and execution-ready intent — enforcing truth at every step; **nothing unprocessed enters deeper layers.** `EXPLICIT` (SeedFlow.blueprint §1).

## 03 · Responsibility
- **Owns:** the 3-phase pipeline — **UNDERSTAND → UCS**, **REASON → VRM**, **PREPARE → ERI**; running the **43 deterministic methodologies (13 P1 + 17 P2 + 13 P3)**, a subset of the 510 bank. `EXPLICIT` (SeedFlow.blueprint §2, FC5).
- **Does NOT own:** intake (SION), methodology/expert coupling (SeedLink), realization (PersonaSwarm), execution. It is *not* a knowledge lookup, solver, guesser, yes/no router, executor, or truth-bypass. `EXPLICIT` (SeedFlow.blueprint §3).

## 04 · Inputs
- **Only authorized, locked input via SION** (S0 output): user input · system-triggered · SCM input · external systems · environment signals · memory context. **Rule: no raw input passes SeedFlow.** `EXPLICIT` (SeedFlow.blueprint §4, §3).

## 05 · Outputs
- **UCS (Understood Context Structure)** → **VRM (Validated Reasoning Map)** → **ERI (Execution-Ready Intent)**. ERI (Structured Need Profile + context + constraints + objectives + prioritized action frames + expert/expertise needs + risk) → **SeedLink**. Also feeds Memory, SRT-1, State Machine. `EXPLICIT` (SeedFlow.blueprint §2, §4).

## 06 · Components
- **Phase 1 UNDERSTAND:** context acquisition · decomposition · intent inference · ambiguity detection · information structuring · understanding check. `EXPLICIT`.
- **Phase 2 REASON:** relationship mapping · causal & logical analysis · constraint identification · scenario exploration · evidence evaluation · truth validation. `EXPLICIT`.
- **Phase 3 PREPARE:** objective clarification · prioritization · action-frame generation · expert/expertise-needs · risk assessment · execution-intent formation. `EXPLICIT`.
- The **43 deterministic methodologies** run within these phases (13/17/13). `EXPLICIT` (FC5).

## 07 · Cross-Harness Systems
- **SRT-1** (truth validation at every reasoning step; "everything monitored by SRT-1") · **Memory** (history/patterns/lessons in; understanding out) · **Seed Signature** (SIG-2 "Blueprint Created" on the structured output) · **State Machine** (transition context). `EXPLICIT` (SeedFlow.blueprint §4, §7; Harness Section Map SIG-2).

## 08 · Processing
- UNDERSTAND (loop: ambiguity > threshold → back to decomposition) → REASON (loop: truth score < threshold → re-evaluate) → PREPARE (loop: risk > threshold → refine strategy) → emit ERI to SeedLink. `EXPLICIT` (SeedFlow.blueprint §2, §7).

## 09 · Contracts
- Consumes the `intake` contract (Locked Intent Package/Seed Packet). Produces the `seedflow` contract — carrying UCS/VRM/ERI (the ERI is the SeedFlow→SeedLink handoff). `EXPLICIT` (artifacts exist) / `DERIVED` (formal `contracts/` layer MISSING).

## 10 · State
- **Owns:** the per-mission cognitive state across P1→P3 (UCS, VRM, ERI). `EXPLICIT` (repo: SeedFlowOrgan holds these). **Does NOT own** sequencing or downstream state. `EXPLICIT`.

## 11 · Authority
- Authority to **block progression** when truth/understanding/risk thresholds are not met ("truth score below threshold blocks progression"). `EXPLICIT` (SeedFlow.blueprint §7). No execution authority. `EXPLICIT`.

## 12 · Governance
- Enforcement rules (all `EXPLICIT`, SeedFlow.blueprint §7): no output without a full understanding attempt · no reasoning without truth validation · no intent finalized with unresolved critical ambiguity · all assumptions surfaced/validated · confidence scored per conclusion · all steps logged/traceable · SRT-1 monitors all.

## 13 · Capabilities
- Understand, reason, validate truth, prepare execution-ready intent, determine expert/expertise needs. `EXPLICIT`.
- NOT: look up knowledge, solve, guess, route yes/no, execute. `EXPLICIT`.

## 14 · Participants
- SeedFlow is deterministic sovereign cognition — **no participant/LLM required**; any LLM is optional voice, never the reasoner. `EXPLICIT` (sovereignty; SeedFlow runs the 43 deterministic methodologies). Participants layer `MISSING`/not applicable here.

## 15 · Events
- Emits: phase-complete (UCS/VRM/ERI ready), ambiguity/truth/risk-threshold loop events. `DERIVED`. No event bus. `MISSING`.

## 16 · Artifacts
- UCS, VRM, ERI — signed SIG-2 ("Structured Blueprint"). `EXPLICIT`.

## 17 · Memory
- Reads memory context (history/patterns); writes understanding/reasoning/lessons to Memory (not the S8 mission commit). `EXPLICIT` (SeedFlow.blueprint §4).

## 18 · Regenerative Intelligence
- None in-line; SeedFlow outputs are *used by* ACES RM/DataCraft downstream (System B), but SeedFlow itself does not regenerate. `EXPLICIT` (SeedFlow.blueprint §5).

## 19 · External Interactions
- None required (sovereign). Optional LLM only via the LLM Interface, when authorized — never as the reasoner. `EXPLICIT`.

## 20 · Execution
- None. SeedFlow prepares intent; it does not act. `EXPLICIT` (SeedFlow.blueprint §3 "not an executor").

## 21 · Failure
- ambiguity > threshold → return to decomposition; truth < threshold → re-evaluate / request info; risk > threshold → refine strategy. State Machine: S1 fail → return to S1 (reprocess). `EXPLICIT` (SeedFlow.blueprint §7; State Machine).

## 22 · Obligations
- Must fully attempt understanding, validate truth, surface assumptions, score confidence, block on sub-threshold truth, and pass only execution-ready intent forward. `EXPLICIT`.

## 23 · Security
- Beneath Sovereign Defense; SRT-1 truth validation is intrinsic to every phase. `EXPLICIT`.

## 24 · Provenance
- SIG-2 on the structured output; all cognitive steps logged/traceable. `EXPLICIT`.

## 25 · Observability
- Quality metrics (SRT-1-monitored): Understanding Depth, Reasoning Coherence, Truth Validation, Ambiguity Resolution, Execution Readiness. `EXPLICIT` (SeedFlow source).

## 26 · Relationships
- Upstream: **Intake/SION (S0)**. Downstream: **SeedLink (S2)** consumes the ERI. Also → Memory, SRT-1, State Machine. `EXPLICIT`.
- May not redefine SION's intake or SeedLink's coupling jurisdiction. `EXPLICIT`.

## 27 · Verification
- Verified (repo, this session): `SeedFlowOrgan.understand/reason/prepare` runs S1 end-to-end producing UCS→VRM→ERI within the traverse on real missions. `EXPLICIT`.
- Honest depth caveat: current phase cognition is **structural/registry-driven**, not deep semantic authoring — sovereign but shallow (see the sovereign-synthesis finding). Deepening it is sovereign work (no LLM). `EXPLICIT` (repo evidence).
- NOT verified as a clean `seedflow/` harness (harness.py + phase_1/2/3a + readiness) — the target folder doesn't exist; logic is in `core_architecture/seedflow/`. `MISSING`.

## 28 · Implementation (evidence)
- **Repository:** `scia_isolated/`.
- **Mapped organ code:** `core_architecture/seedflow/seedflow_organ.py` (`understand`→UCS, `reason`→VRM, `prepare`→ERI); phase modules under `core_architecture/seedflow/`.
- **Mapped harness code:** `harness/` seedflow processing is invoked via `mission_traverse` (S1) / `mission_runner`; the 43-methodology deterministic filter is defined in `intelligence_banks/cognitive_skills/cognitive_skills/seedflow_skills/seedflow_three_phase_filter.skillset` (13/17/13, verified) and executed sovereignly via `css_registry.execute_methodology`.
- **Mapped contracts:** UCS/VRM/ERI dataclasses (no formal `seedflow` contract file). **States:** S1. **Events:** none (no bus). **Calls:** Seed Packet → understand → reason → prepare → ERI → SeedLink.
- **Implementation status:** SUBSTANTIVE + wired (S1 runs in the live traverse) — but cognition depth is structural (sovereign, shallow); clean `seedflow/` harness folder absent.
- **Constitutional-compliance status:** 3-phase pipeline + 43-methodology structure present and verified; truth-threshold blocking present; no-raw-input-past-SeedFlow honored.

## 29 · Unresolved
1. **Sovereign cognition depth** — phases apply methodologies via word-overlap/registry matching, not deep reasoning; deepening (still no LLM) is real work. `DERIVED` (gap, not conflict).
2. **`seedflow` contract** as a formal typed contract — `MISSING`.
3. **Clean `seedflow/` harness folder** (harness.py + phase_1/2/3a + readiness) — `MISSING`; logic lives in `core_architecture/seedflow/`.
4. **Event bus** — `MISSING` (shared across harnesses).

## 30 · Completion Gate
- **NEAR-COMPLETE on doctrine, PARTIAL on structure.** The organ law is RATIFIED and the S1 pipeline is implemented, wired, and verified — so this is the strongest-grounded harness in the set. It is **not** COMPLETE as a *harness* because: no clean `seedflow/` harness wrapper, no formal `seedflow` contract, and the sovereign-cognition depth gap (§29.1) remains. Completion withheld on those structural items, not on doctrine.
