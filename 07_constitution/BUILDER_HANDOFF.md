# SCIA — Builder Handoff (start here)

> **Purpose of this file.** You are the engineer(s) who will build SCIA. This is the
> front door. It tells you what the architecture *is*, which documents are law and in
> what order, what is already decided vs. what the creator must still decide, and a
> sane build sequence. It does **not** ask you to invent architecture — where something
> is unresolved, it is marked, and the creator resolves it, not you.
>
> **Prime directives (non-negotiable):**
> 1. **Build to the blueprint, not from memory or assumption.** Authority order is below.
> 2. **Sovereign.** SCIA runs with **no LLM**. An LLM is an optional, governed participant
>    at two named seams only — never the mind, never an authority. (Blueprint §XIV.)
> 3. **No fabrication.** If a spec cell is `MISSING`/`AMBIGUOUS`, you do not fill it with
>    a guess — you flag it and get a creator decision. Discovery is not authority.
> 4. **Nothing is "done" without evidence** (real run, real output). Structural completion
>    ≠ cognitive completion.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 1. What SCIA is (one paragraph)

A sovereign, LLM-agnostic, biologically-aligned intelligence organism: interoperable
organs (harnesses) governed by doctrine. It is a **dual system** — the **Runtime
Organism** (System A, real-time mission execution) and the **Metacognitive &
Autopoietic Engine** (System B, offline growth), separated by the Law of Separation and
rejoined by the Law of Connection. A mission moves through the state machine **S0→S10**
under four behavioral laws: no forward skip · execution gated (S5 before S6) · every
mission ends in memory commit (S8) · SRT-1 can interrupt at any state.

## 2. Authority order — which document wins

Read and obey in this order. A lower item never overrides a higher one.

1. **A folder's own blueprint**, if present — absolute law for that folder.
2. **`COGNITIVE_BLUEPRINT_CANONICAL_SCHEMA.md`** — the *form* every spec must take
   (system topology + per-harness 00–30). Defines what "complete" means.
3. **`SCIA_COGNITIVE_BLUEPRINT.yaml`** — the *instance*: the system-level topology +
   the harness registry. **This is your map of the whole system.**
4. **`harness_authority_specifications/`** — the deep, creator-authored authority spec
   for each harness (the law for that harness) + its 00–30 serialization.
5. **`SCIA_MASTER_ARCHITECTURE.md`** and **`SCIA_CONSTITUTION.md`** — system doctrine.
6. **`SCIA_RUNTIME_WALKTHROUGH.md`** — the 22-step life of a mission (how it all runs).
7. **Code** — implemented *evidence*, never a redefinition of the blueprint. Where code
   and blueprint disagree, the blueprint wins and the code is a bug to fix.

`SOURCE_AUTHORITY_POLICY.md`, `AUTHORITY_PRECEDENCE_LAW.md`, and
`EVIDENCE_PROPORTIONALITY_LAW.md` give the full precedence rules.

## 3. Reading order for a new builder

1. This file.
2. `SCIA_COGNITIVE_BLUEPRINT.yaml` — the whole system on one page.
3. `COGNITIVE_BLUEPRINT_CANONICAL_SCHEMA.md` — so you know the spec shape you're filling.
4. `SCIA_RUNTIME_WALKTHROUGH.md` — how a mission actually flows.
5. The harness you're assigned: its authority spec (+ 00–30) if it exists; otherwise its
   candidate spec in `architecture_stabilization/harness_specifications/` **plus a note
   that its authority spec is still pending from the creator.**
6. `SCIA_BUILD_PROTOCOL.md` — the blueprint→code process + the Phase -1 comprehension gate.

## 4. The system: Master + 8 harnesses + shared systems

**Coordinating spine:** Master Harness (see U-SPINE decision, §6).
**The 8 runtime sub-harnesses** (Cognitive Blueprint §XXVIII):

| # | Harness | Runtime role | Spec status | Where to read |
|---|---------|--------------|-------------|---------------|
| 1 | **Governance** | ALLOW / DENY / REQUIRES_APPROVAL / BLOCKED_BOUNDARY at every checkpoint | **AUTHORITY SPEC + 00–30 (H01)** | `harness_authority_specifications/GOVERNANCE_*` |
| 2 | **Intake** (SION) | S0 — lock intent, classify, Sig-0, governed handoff | candidate; authority spec pending | `…/HARNESS_03_INTAKE.md` |
| 3 | **SeedFlow** | S1 — Understand→Reason→Prepare; 43 deterministic methodologies | candidate (blueprint RATIFIED) | `…/HARNESS_04_SEEDFLOW.md` |
| 4 | **Handoff / Package** | signed, lineage-preserving packages between sections | candidate | `…/HARNESS_05_HANDOFF_PACKAGE.md` |
| 5 | **CSS Registry** | load/index/score the intelligence banks; source SeedLink reads | candidate | `…/HARNESS_06_CSS_REGISTRY.md` |
| 6 | **SeedLink Assembly** | S2 — extract 4-organ DNA, couple to expert-types | candidate | `…/HARNESS_07_SEEDLINK.md` |
| 7 | **Expert Runtime** | S3 — realize personas (PersonaSwarm + APC); build missing capability | candidate | `…/HARNESS_08_EXPERT_RUNTIME.md` |
| 8 | **Execution / Continuity** | S4 plan (via ExecutionGraph) + S6 act under authorization | candidate | `…/HARNESS_09_*` + `…/HARNESS_10_*` |

> **Note on the candidate specs.** `architecture_stabilization/harness_specifications/`
> holds *reconstructions* done from code+blueprints. They are useful starting maps, but
> the **authoritative** version of each harness is the creator-authored authority spec
> (only Governance/H01 exists so far). Do not treat a candidate spec as final law — build
> against it provisionally and expect the creator's authority spec to supersede it (as
> Governance's did — see `HARNESS_02_GOVERNANCE.md`, now marked SUPERSEDED).

**Shared constitutional systems** (NOT harnesses — used by harnesses; Blueprint §VI):
Contracts, MCO, Seed Signature, Runtime Law, Security, Session/State, Artifact
Persistence, **ExecutionGraph**, SRT-1, ACES RM, DataCraft, Reflex/Regenerative Memory,
System Integrity Layer, Constitution Enforcement Bridge, Sovereignty Controls, and the
**Sovereign Defense family** — Original Seed Protocol (= SPDI + SSIU + Guardian), SPDI-A001,
SSIU, MAP (ethical filter), DZK Gate (ethical-sensitivity intake gate). Code locations are
listed in the blueprint's `shared_systems:` block.

## 5. Runtime sequence you are building toward

```
Runtime Init → Governance → Intake(S0) → SeedFlow(S1) → Handoff →
SeedLink ↔ CSS Registry(S2) → Expert Runtime(S3) → Governance/Approval(S5) →
Execution/Continuity(S4 plan → S6 act) → Reflection/Regeneration(S7→S9) →
Completion/Quiescence (ends-in-S8)
```

## 6. Decisions the CREATOR owns (do NOT decide these yourself)

These are open in the blueprint's `unresolved:` and `authority_admission:` blocks. A
builder must **not** resolve them by guessing; they are creator calls. Build around them.

| ID | Decision needed | Status |
|----|-----------------|--------|
| **U-SPINE** | Ratify the single governing spine. **Recommendation on the table:** `StateMachineDriver` (the only impl that enforces the 4 laws); keep `mission_traverse` as its S0–S3 stage; keep `orchestration_engine` as availability scheduler; harvest `mission_runner`'s Output+Reflection+PACE+dual-mode into the spine, then retire it. See `architecture_stabilization/U-SPINE_RESOLUTION.md`. | **blocking** — needs creator sign-off before wiring a single entry |
| U-CONTRACTS | Whether to build a formal typed `contracts/` layer for the inter-harness seams | open |
| U-EVENTS | Event bus vs. sanctioned call-driven design | open |
| U-COUNCIL | Whether/how to build the Consultation Council (S3 deliberation loop) | open |
| U-COUPLING | Wire the deep 14-point profiles into SeedLink/CSS selection (currently shallow) | open |
| U-MEMORY | Verify/complete S8 + the three memory sub-organs end-to-end | open |
| U-MCO | Pin MCO's precise definition | open |
| U-DZK | DZK Gate's acronym expansion + whether it needs a dedicated code module | open |

**Already resolved (so a builder is not confused):**
- ExecutionGraph is a **shared system, not a harness** (Blueprint §VI).
- Execution and Continuity are **one harness**.
- Handoff/Package and CSS Registry **are** harnesses.
- Reflection is **built** (`harness/reflection_processor.py`); it only needs to be wired
  into the ratified spine (folds in with U-SPINE).
- LLM = governed participant at SeedLink (alignment) and Expert Runtime (cognitive) only.

## 7. Recommended build order (for the creator to approve)

1. **Ratify U-SPINE** (creator) → then a builder wires the single governing spine + folds
   in Reflection/Output/PACE. This unblocks a runnable S0→S8 skeleton.
2. **Creator authors the remaining harness authority specs** (H02…H08), one at a time, in
   runtime order (Intake next). Each is then normalized to 00–30 and admitted before build.
3. **Per harness:** build to its admitted 00–30 spec; prove it standalone (real run, real
   output) before integrating; then wire into the spine at its state.
4. **Resolve the non-blocking decisions** (U-CONTRACTS, U-EVENTS, U-COUPLING, …) as their
   harnesses come up — none of them block the skeleton.
5. **System B** (ACES RM, DataCraft, Cognitive Reconstitution) is offline; build after the
   runtime organism (System A) is proven.

## 8. How "done" is judged (per harness)

A harness is done when its 00–30 spec is fully accounted for **and** it has real
implementation evidence (§28: repo files, tests, current-code mapping) **and** its §30
completion gate has no open blocking item. The Governance 00–30 shows the exact shape of
a finished spec — use it as the template for what the creator will hand you next.

---

*This handoff organizes existing artifacts; it does not add architecture. If anything here
conflicts with a higher-authority document (§2), that document wins and this file is the bug.*
