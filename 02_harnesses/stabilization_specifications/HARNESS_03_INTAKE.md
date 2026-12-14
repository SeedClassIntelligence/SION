# SCIA Harness Blueprint — 03 · INTAKE HARNESS (SION) (CANDIDATE)

> **Status: CANDIDATE.** Produced under the SCIA Harness Expansion Directive.
> **Law (authority):** `cognitive_blueprints/SION.blueprint.md` (CB-003, **CONVERTED
> — PENDING FOUNDER CONFIRMATION**). Per the Cognitive Blueprint Registry, the
> ratified/converted **MD blueprints are the law**; `.webp` files are ~90–95%
> working reference; full-organism/ecosystem maps are **discovery-only, never
> per-organ authority.**
>
> **UPDATE 2026-08-29 — FC1 RESOLVED.** The founder's **Master Architecture
> Document (`../SCIA_MASTER_ARCHITECTURE.md` §4)** and the **Runtime Walkthrough
> (`../SCIA_RUNTIME_WALKTHROUGH.md` Steps 1–4)** — the "usable SION reference" the
> creator said was coming — affirm **SION as the Mission Authority & Entry Organ.**
> The prior open item FC1 (mission-authority ownership) is resolved in SION's
> favor; CB-003 should move CONVERTED-pending → RATIFIED on the creator's formal mark.
>
> **Assertion classes:** `EXPLICIT` · `DERIVED` · `AMBIGUOUS` · `MISSING` · `CONFLICTING`.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint
- Governing law: `SION.blueprint.md` (CB-003). Working reference: `SCION - EXECUTION BLUEPRINT (FOCUS BUILD).webp` (image title "SCION" is an inaccurate label; canonical name **SION**). `EXPLICIT` (registry N2 RESOLVED → SION).
- The Intake Harness is the S0 front of the runtime spine — SION *as greeter*. `EXPLICIT` (SION.blueprint §7: "S0 Intake / Mission Start, owner SION Node").
- "Intake Harness" as a discrete named harness wrapping SION's greeter half is the creator's target packaging. `DERIVED` (target tree; SION is the organ, Intake is its S0 harness).

## 01 · Identity
- **Name:** Intake Harness. `DERIVED` (target). **Organ:** SION (greeter aspect). `EXPLICIT`.
- **Kind:** entry / mission-start harness (S0). `EXPLICIT`.
- **Maps to contract:** `intake` (contract #4). `DERIVED` (target contract set).
- **Canonical organ name:** SION, not SCION. `EXPLICIT` (registry, FC1/N2).

## 02 · Purpose
- Receive all raw input, greet and listen, capture intent, clarify if needed, and **lock intent** — producing a Locked Intent Package that nothing downstream may bypass. `EXPLICIT` (SION.blueprint §3 Intake, §2 "Intent First").

## 03 · Responsibility
- **Owns (greeter):** greet & listen → intent capture → clarify/ask → **intent lock** → Locked Intent Package. `EXPLICIT`.
- **Does NOT own:** thinking/planning (SeedFlow), methodology/expert coupling (SeedLink), realization (PersonaSwarm), the execution dispatch (that is SION's *executor* aspect at S6 — a separate harness concern). `EXPLICIT` (SION.blueprint §4 "does not think or plan").
- **RESOLVED (FC1):** SION **owns mission authority** — mission intake, intent lock, mission classification, execution-class definition, constraint injection, and Sig-0 origination. `EXPLICIT` (Master Architecture Doc §4.2–§4.5: "SION is the mission authority and entry organ… the first lawful system gate"; Runtime Walkthrough Steps 3 "Mission Lock" + 4).

## 04 · Inputs
- Raw input from the Input Orchestration Layer: **User Input, System-Triggered, SCM Input (Seed Co-Creation), External Systems.** `EXPLICIT` (SION source: "no raw input is allowed past SION"; SeedFlow.blueprint §4 lists the same arriving "via SION").
- No upstream harness — this is the entry point. `EXPLICIT`.

## 05 · Outputs
- **Locked Intent Package** — the intent-locked artifact handed forward. `EXPLICIT` (SION.blueprint §3, §5).
- **RESOLVED:** the S0 output IS the fuller **governed mission package** — locked intent, mission scope, constraints, execution class, context, **Sig-0 lineage anchor** (Master Architecture Doc §4.4). The code already emits this (Seed Packet / `CognitiveHandoffPackage`), now confirmed authoritative. `EXPLICIT`.

## 06 · Components
- Greet & Listen · Intent Capture · Clarify & Ask (clarification loop) · **Intent Lock Engine**. `EXPLICIT` (SION.blueprint §3).
- `DERIVED` (candidate, pending FC1): Mission Classification, Execution Priming (Authority Class A0–A4, Risk Category), Sig-0 Origination, Constraint Injection — these are in the *retired* "Mission Authority" framing and the live code, not affirmed by the converted blueprint. → §29.

## 07 · Cross-Harness Systems
- **Seed Signature** (Sig-0 root, "Signed Always") · **SRT-1** (monitors intake for drift/corruption — S0 "validate intent & boundaries") · **Memory** (pre-S1 recall may inform intake context). `EXPLICIT` (SION.blueprint §2, §6; SeedFlow.blueprint §4 "memory context").
- Whether Sig-0 is *originated here* (mission-authority) or elsewhere is tied to FC1. `AMBIGUOUS`.

## 08 · Processing
- greet → capture raw intent → detect ambiguity → clarify/ask (loop until resolvable) → **intent lock** → emit Locked Intent Package → hand to SeedFlow (S1). `EXPLICIT` (SION.blueprint §3).

## 09 · Contracts
- Consumes: raw input (untyped external). Produces: **Locked Intent Package** (the `intake`→`seedflow` contract; in code the **Seed Packet / `CognitiveHandoffPackage`**). `EXPLICIT` (artifact exists) / `DERIVED` (as a formal `intake` contract — the unified `contracts/` layer is MISSING).

## 10 · State
- **Owns:** the intake/session-start state until intent is locked. `DERIVED`.
- **Does NOT own:** runtime sequencing (Master), downstream organ state. `EXPLICIT` (Law of Separation).

## 11 · Authority
- Authority to refuse to pass unstructured/unlocked input ("no raw input past SION"). `EXPLICIT`.
- **Not self-authorized** for execution; intake authority ≠ execution authority (execution needs S5 Authorization Gate). `EXPLICIT` (SION.blueprint §4).
- **Mission authority: AFFIRMED (FC1 resolved).** SION owns mission classification, execution-class, constraint injection, and Sig-0 origination (Master Architecture Doc §4). `EXPLICIT`. Adjacent governance seam: **Original Seed Protection** (Sovereign Defense) evaluates ALLOW/DENY/REQUIRES_APPROVAL/REQUIRES_CLARIFICATION **before cognition** (Walkthrough Step 4) — not wired at intake yet (§29).

## 12 · Governance
- Bound by: no raw input passes; intent must be locked before S1; SRT-1 may interrupt at S0. `EXPLICIT`.
- The S5 Authorization Gate governs *execution*, not intake. `EXPLICIT`.

## 13 · Capabilities
- greet, capture, clarify, lock intent. `EXPLICIT`.
- NOT: reason, plan, couple, realize, execute. `EXPLICIT` (SION "does not think or plan").

## 14 · Participants
- The human/user (or a system trigger, SCM contributor, external system) is the intake counterpart. `EXPLICIT` (Input Orchestration Layer). The formal `participants/` abstraction is `MISSING` in code. → §29.
- SION itself as a "participant" (per the target participants layer incl. SION) is `AMBIGUOUS`/`MISSING`.

## 15 · Events
- Emits: intent-captured, clarification-requested, intent-locked. `DERIVED`. No formal event bus. `MISSING`.

## 16 · Artifacts
- Locked Intent Package (+ Sig-0 anchor if FC1 affirms). `EXPLICIT`/`AMBIGUOUS`.

## 17 · Memory
- May read pre-run memory context to inform intake; does not write mission memory (that is S8). `EXPLICIT` (SeedFlow.blueprint §4; Memory pre-S1 injection).

## 18 · Regenerative Intelligence
- None. Intake is runtime-front (System A); regeneration is System B, offline. `EXPLICIT` (Law of Separation).

## 19 · External Interactions
- Receives external/user input; does not call external models or tools. `EXPLICIT` (SION greeter ≠ executor; LLM is optional/elsewhere).

## 20 · Execution
- None. Intake does not execute real-world actions (that is SION-executor at S6). `EXPLICIT`.

## 21 · Failure
- Unresolvable ambiguity → stay in clarify loop / refuse to lock (do not pass unstructured input). `EXPLICIT` (SION.blueprint §3 clarify; "no raw input past SION"). State Machine S1-fail returns to reprocessing, but S0 itself gates on a valid intent lock. `DERIVED`.

## 22 · Obligations
- Must lock intent before handing to S1; must not pass raw/unstructured input; must record/sign per "Signed Always / Trace Everything." `EXPLICIT`.

## 23 · Security
- Runs beneath Sovereign Defense (SeedShield pre-cognition intent filter applies at intake). `EXPLICIT` (Sovereign Defense: "all signals must pass intent filtering"). Wiring `MISSING` in live path → §29.

## 24 · Provenance
- "Signed Always" — intake output signed (Sig-0/Sig-1 lineage root). `EXPLICIT` (SION.blueprint §2). Exact SIG assignment tied to FC1. `AMBIGUOUS`.

## 25 · Observability
- Intake trace (captured intent, clarifications, lock). `DERIVED`. SRT-1 observes S0. `EXPLICIT`.

## 26 · Relationships
- Downstream: **SeedFlow (S1)** receives the Locked Intent Package. `EXPLICIT`.
- Sibling aspect: SION-executor (S6) is the *same organ's* other half — the Intake Harness is the greeter half only. `EXPLICIT` (SION.blueprint §1, §7).
- May not redefine SeedFlow's jurisdiction or the Master's sequencing. `EXPLICIT`.

## 27 · Verification
- Verified (repo, this session): `SionEngine.run()` produces a real Seed Packet (intent lock + Sig-0 + risk classification) end-to-end through the traverse. `EXPLICIT` (repo evidence).
- NOT verified as a standalone "Intake Harness" with the target `intake/` structure (harness.py + classifier + clarification + intent_lock) — that clean folder doesn't exist. `MISSING`.

## 28 · Implementation (evidence)
- **Repository:** `scia_isolated/`.
- **Mapped organ code:** `core_architecture/sion/sion_engine.py` (`SionEngine`: `run`, `lock_intent`, `classify_mission`, `originate_sig0`); `core_architecture/sion/intent_lock.py` (`CognitiveHandoffPackage`/Seed Packet, `Sig0Signature`, `AuthorityClass` A0–A4, `RiskCategory`).
- **Mapped harness code:** `harness/intake_gate/` (`intake_gate.py`, `classifier.py`, `classification.py`, `resolution.py`) — the closest existing per-stage harness folder to the target `intake/`.
- **Mapped contracts:** Seed Packet / `CognitiveHandoffPackage` (no formal `intake` contract file). **Mapped states:** S0. **Mapped events:** none (no bus). **Mapped calls:** `SionEngine.run` → Seed Packet → `SeedFlowOrgan.understand`.
- **Implementation status:** PARTIAL — SION greeter (intent lock + Sig-0 + classification) exists and is verified; the clean `intake/` harness folder does not; two intake surfaces coexist (`sion_engine` + `harness/intake_gate/`).
- **Constitutional-compliance status:** "no raw input past SION" and intent-lock enforced; **CONFLICTING:** `constitution.py` (2026-03-28) encodes the *retired* "subordinate executor, authority LOW" SION (registry I1) — contradicts the creator's greeter+executor+creator definition. Blueprint = authority; code = evidence; discrepancy marked, blueprint unchanged.

## 29 · Unresolved
1. ~~**FC1 — mission-authority ownership.**~~ **RESOLVED (2026-08-29):** SION owns mission authority + entry (Master Architecture Doc §4; Runtime Walkthrough Steps 1–4 — the "usable SION reference" the creator said was coming). CB-003 should move CONVERTED-pending → RATIFIED on the creator's formal mark. `EXPLICIT`.
2. **Two intake surfaces:** `sion_engine` vs `harness/intake_gate/` — which is canonical Intake Harness. `CONFLICTING`.
3. **Retired-doctrine code:** `constitution.py` encodes the old subordinate-executor SION. `CONFLICTING` (I1).
4. **`intake` contract** as a formal typed contract — `MISSING` (scattered as Seed Packet dataclass).
5. **Participants layer / SION-as-participant** — `MISSING`/`AMBIGUOUS`.
6. **Missing "Mission Authority & Entry Organ" blueprint** (N1) — the entry/mission-authority half's own source is not in-repo. `MISSING`.

## 30 · Completion Gate
- **NOT COMPLETE — but FC1, the foundational blocker, is now RESOLVED.** SION's mission-authority + entry scope is affirmed (Master Architecture Doc §4; Walkthrough Steps 1–4). Remaining blockers are narrower and structural: (a) the retired-doctrine code conflict I1 — `constitution.py` still encodes the old "subordinate executor, authority LOW" SION; (b) the missing formal `intake` contract; (c) the clean `intake/` harness folder; (d) wiring **Original Seed Protection at intake** (Walkthrough Step 4 priority seam). Completion withheld on those, not on doctrine. On the creator's formal RATIFY of CB-003, only the structural items (a)–(d) remain.
