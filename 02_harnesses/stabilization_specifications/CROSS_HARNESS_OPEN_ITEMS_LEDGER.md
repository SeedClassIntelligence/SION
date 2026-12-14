# SCIA — Cross-Harness Open-Items Ledger

> **Purpose.** One place to see every unresolved item across all 8 harness 00-30
> serializations + the system-level Cognitive Blueprint. Built by extracting the §29
> Unresolved / `authority_admission` blocks from each spec — nothing new invented; this
> only *aggregates* what each spec already recorded. Use it to work decisions in priority
> order and to see which gaps are the same gap repeated across harnesses (systemic) vs.
> unique to one harness.
>
> **Source specs:** `constitution/harness_authority_specifications/*_00-30_SERIALIZATION.md`
> and `constitution/SCIA_COGNITIVE_BLUEPRINT.yaml` (§XXV unresolved).
> **Prep only — no code altered. Every item awaits creator decision (§XIX admission).**
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

**Totals:** 81 harness-level items + 9 system-level = **90 open items**, of which **~30 are
blocking**. But they collapse into **~10 recurring decisions** (below) — resolve those and
most of the 90 close together.

---

## Part 1 — The recurring decisions (resolve these first; each closes many items)

These are the *same gap repeated across harnesses*. Deciding each one, once, closes the
whole row.

| # | Recurring decision | Appears in | Kind | Who decides |
|---|--------------------|-----------|------|-------------|
| R1 | **Author the deep A–T authority spec** (Governance-style) for each harness | Intake IH-U11 · SeedFlow SF-U9 · Handoff HP-U1 · CSS CSR-U9 · SeedLink SL-U8 · Expert ER-U7 · Exec/Cont EC-U1 (**7 harnesses**) | MISSING · **blocking** | **Creator authors** |
| R2 | **Canonicalize duplicate implementations** — pick the one true impl, retire the rest | Intake IH-U2 (3 intake surfaces) · Expert ER-U4 (2 APCs), ER-U5 (2 swarm engines) · Exec EC-U12 (2 S5 gates) · System U-SPINE (3–4 drivers) | CONFLICTING · **blocking** | Creator ratifies, builder wires |
| R3 | **Formal typed `contracts/` layer** — one schema home for all seam contracts | GH-U4 · IH-U4 · SF-U2 · HP-U3 · CSR-U5 · SL-U5 · ER-U6 · EC-U7 (**all 8**) + System U-CONTRACTS | MISSING | Creator scopes, builder builds |
| R4 | **Event topology** — event bus vs. sanctioned call-driven; then a canonical event registry | GH-U7 · IH-U8 · SF-U5 · CSR-U6 · SL-U9 · ER-U8 · EC-U9 (**7**) + System U-EVENTS | MISSING/DERIVED | Creator decides design |
| R5 | **Admit the obligations/quiescence normalization** (I derived it; make it law) | GH-U8 · IH-U9 · SF-U6 · CSR-U7 · SL-U10 · ER-U9 · EC-U11 (**7**) | DERIVED | Creator admits |
| R6 | **Observability standard** — define metrics + traces (audit fields exist; metrics/traces MISSING) | GH-U9 · IH-U10 · SF-U7 · HP-U6 · CSR-U8 · ER-U8 · EC-U10 (**7**) | MISSING | Creator scopes |
| R7 | **Clean per-harness folder** (`harness.py` + named stage modules) vs. current scattered code | SF-U3 · SL-U6 · ER-U6 | MISSING | Creator/builder |
| R8 | **Ratify the organ blueprints** (CONVERTED/provisional → RATIFIED) | Intake CB-003 (IH-U1) · SeedLink CB-005 (SL-U7) · Expert CB-006 (ER-U1) · Exec CB-008/009 (EC-U13) | pending | **Creator ratifies** |
| R9 | **Deep cognition / coupling depth** — wire the deep 14-point profiles + real reasoning, not shallow fields | SeedLink SL-U4 · CSS CSR-U3 · Expert ER-U3 · SeedFlow SF-U4 + System U-COUPLING | DERIVED · mostly blocking | Creator (sovereign work) |
| R10 | **Naming / count reconciliations** | SeedFlow SF-U1 (43 vs 44) · CSS CSR-U2 (511/1069 vs stale manifests) · SeedLink SL-U1 (CSE vs SeedLinkExecutionStack), SL-U2 (IDM vs OPMR) · Handoff HP-U4 (seam names) | CONFLICTING/AMBIGUOUS | Creator picks canonical |

---

## Part 2 — Blocking critical path (blocks_completion: true)

Nothing is architecturally "done" while these stand. Grouped by what unblocks them.

**System spine (unblocks the runnable skeleton):**
- **U-SPINE** — ratify the single governing spine (recommendation on the table: StateMachineDriver). *System.*
- **IH-U2** — pick the canonical intake surface (3 coexist). *Intake.*
- **EC-U12** — pick the canonical S5 gate (`s5_gate_engine.py` vs `harness/boundary_gate.py`). *Exec/Cont.*
- **ER-U4 / ER-U5** — pick the canonical APC and swarm engine (2 each). *Expert Runtime.*

**Creator-authored law (unblocks each harness's admission):**
- **IH-U11 · SF-U9 · HP-U1 · CSR-U9 · SL-U8 · ER-U7 · EC-U1** — the 7 deep A–T authority specs (R1).

**Safety / integrity:**
- **EC-U5** — world_actions command-injection: blueprint flags it CONFLICTING; code shows a fix (shell=False + argv). Confirm + close.
- **IH-U3** — retired "subordinate executor" SION still encoded in `constitution.py` (contradicts current SION authority).
- **IH-U6** — Original Seed Protection not wired at intake (Walkthrough Step 4).

**Depth (sovereign work, not a heuristic):**
- **CSR-U3 · SL-U4 · ER-U3** — deep profiles / real cognition unwired (R9).

**Reconciliation blocking one harness each:**
- **CSR-U2** — authoritative corpus counts (511/1069 on disk vs. stale manifests).
- **IH-U4 / SL-U5** — formal typed contract files missing for those seams.

---

## Part 3 — Full per-harness ledger

### Governance (H01 — has creator authority spec; the template)
| ID | Scope | Item | State | Blocking |
|----|-------|------|-------|----------|
| GH-U1 | Component | DZK Gate acronym expansion (role resolved: ethical-sensitivity intake gate) | AMBIGUOUS | no |
| GH-U2 | Component | MAP definition — **RESOLVED** = Methodology Abstraction / Ethical Filter | EXPLICIT | closed |
| GH-U3 | Component | SPDI internal operation — **RESOLVED** = SPDI-A001 Seed Protocol Defense Initiative | EXPLICIT | closed |
| GH-U4 | Contract | exact governance contract/class code names | MISSING | — |
| GH-U5 | System | repository folder placement | MISSING | — |
| GH-U6 | System | current-code mapping (files/tests/interfaces) | MISSING | — |
| GH-U7 | Event | canonical event idempotency/ordering/replay | DERIVED | — |
| GH-U8 | Harness | obligations/quiescence registry (admit) | DERIVED | — |
| GH-U9 | Harness | observability metrics/traces | MISSING | — |

### Intake (SION, S0)
| ID | Scope | Item | State | Blocking |
|----|-------|------|-------|----------|
| IH-U1 | Harness | mission-authority scope vs CB-003 (FC1 resolved via Master Arch) | CONFLICTING | no |
| IH-U2 | Component | **canonical intake surface (3 coexist)** | CONFLICTING | **yes** |
| IH-U3 | System | **retired subordinate-executor SION still in `constitution.py`** | CONFLICTING | **yes** |
| IH-U4 | Contract | formal intake→seedflow contract | MISSING | **yes** |
| IH-U5 | Other | participants layer + SION-as-participant | MISSING | no |
| IH-U6 | System | **Original Seed Protection not wired at intake** | MISSING | **yes** |
| IH-U7 | State | SIG-0 vs SIG-1 assignment | AMBIGUOUS | no |
| IH-U8 | Event | canonical event registry | DERIVED | no |
| IH-U9 | Harness | obligations/quiescence registry | DERIVED | no |
| IH-U10 | Harness | observability metrics/traces | MISSING | no |
| IH-U11 | Harness | **deep A–T authority spec** | MISSING | **yes** |
| IH-U12 | Other | missing "Mission Authority & Entry Organ" blueprint | MISSING | no |

### SeedFlow (S1 — blueprint RATIFIED CB-004)
| ID | Scope | Item | State | Blocking |
|----|-------|------|-------|----------|
| SF-U1 | Component | **methodology count: blueprint 43 vs code 44** (blueprint wins) | CONFLICTING | no |
| SF-U2 | Contract | formal typed `seedflow` contract | MISSING | — |
| SF-U3 | System | clean `seedflow/` harness folder | MISSING | — |
| SF-U4 | Harness | sovereign cognition depth (structural, not deep) | DERIVED | no |
| SF-U5 | Event | event registry + bus | DERIVED/MISSING | — |
| SF-U6 | Harness | obligations/quiescence registry | DERIVED | — |
| SF-U7 | Harness | observability audit fields + traces | DERIVED/MISSING | — |
| SF-U8 | Component | SIG-2 signature stage | DERIVED | — |
| SF-U9 | Harness | **deep A–T authority spec** | MISSING | **yes** |

### Handoff / Package
| ID | Scope | Item | State | Blocking |
|----|-------|------|-------|----------|
| HP-U1 | Harness | **deep A–T authority spec** | MISSING | **yes** |
| HP-U2 | Harness | granted/prohibited authority + parent chain + master relationship | MISSING | — |
| HP-U3 | Contract | formal unified `contracts/` schema layer | MISSING | — |
| HP-U4 | Contract | seam naming (CognitiveHandoffPackage vs CoupledStackEntry vs *HandoffPackage) | AMBIGUOUS | — |
| HP-U5 | System | uniform SIG-N coverage + verification across every seam | AMBIGUOUS | — |
| HP-U6 | Harness | observability metrics/traces/dashboard | MISSING | — |
| HP-U7 | System | numbered harness vs cross-cutting seam standard (schema §XXVIII admits as harness) | AMBIGUOUS | — |

### CSS Registry
| ID | Scope | Item | State | Blocking |
|----|-------|------|-------|----------|
| CSR-U1 | System | harness-vs-source status (schema §XXVIII admits as harness) | AMBIGUOUS | no |
| CSR-U2 | System | **authoritative corpus counts** (511/1069 disk vs stale manifests) | CONFLICTING | **yes** |
| CSR-U3 | Component | **deep 14-point profile wiring** (registry imports none) | EXPLICIT (gap) | **yes** |
| CSR-U4 | State | writeback lineage (System B → banks) | DERIVED | — |
| CSR-U5 | Contract | formal `registry` contract | MISSING | — |
| CSR-U6 | Harness | event registry + bus | MISSING | — |
| CSR-U7 | Harness | obligations/quiescence registry | DERIVED | — |
| CSR-U8 | Harness | observability metrics/traces | MISSING | — |
| CSR-U9 | System | **deep A–T authority spec** | MISSING | **yes** |

### SeedLink (S2 — blueprint CONVERTED CB-005)
| ID | Scope | Item | State | Blocking |
|----|-------|------|-------|----------|
| SL-U1 | Contract | output artifact name (CoupledStackEntry vs SeedLinkExecutionStack) | AMBIGUOUS | — |
| SL-U2 | Artifact | DNA package acronym (IDM vs OPMR) | AMBIGUOUS | — |
| SL-U3 | Component | module-first router disposition (off-path additive) | AMBIGUOUS | — |
| SL-U4 | Harness | **coupling depth (deep profiles/DNA organs unwired)** | DERIVED | **yes** |
| SL-U5 | Contract | formal typed `seedlink` contract | MISSING | **yes** |
| SL-U6 | Harness | clean `seedlink/` harness folder | MISSING | — |
| SL-U7 | System | CB-005 ratification | pending | — |
| SL-U8 | System | **deep A–T authority spec** | MISSING | — |
| SL-U9 | Event | canonical event registry | DERIVED | no |
| SL-U10 | Harness | obligations/quiescence + observability | DERIVED | no |
| SL-U11 | Component | anti-correlation scope (blueprint "must apply" vs code not-on-methodology) | CONFLICTING | — |

### Expert Runtime (S3 — blueprint CONVERTED CB-006)
| ID | Scope | Item | State | Blocking |
|----|-------|------|-------|----------|
| ER-U1 | Harness | CB-006 ratification | AMBIGUOUS | **yes** |
| ER-U2 | Component | **Consultation Council UNBUILT** (Walkthrough Step 10; stub at mission_traverse.py:343) | MISSING | **yes** |
| ER-U3 | Harness | **UIP depth (composed-but-shallow)** | DERIVED | **yes** |
| ER-U4 | Component | **live APC swap (2 APCs — retire simulated genesis/)** | CONFLICTING | **yes** |
| ER-U5 | Component | **canonical swarm engine (2 engines)** | CONFLICTING | **yes** |
| ER-U6 | Contract | `expert_runtime` contract + clean harness folder | MISSING | **yes** |
| ER-U7 | Harness | **deep A–T authority spec** | MISSING | **yes** |
| ER-U8 | Event | event registry + observability traces | DERIVED | no |
| ER-U9 | Harness | obligations/quiescence registry | DERIVED | no |
| ER-U10 | State | test-code binding | MISSING | no |

### Execution / Continuity (S4 plan via ExecutionGraph shared system + S6 act)
| ID | Scope | Item | State | Blocking |
|----|-------|------|-------|----------|
| EC-U1 | Harness | **deep A–T authority spec** | MISSING | **yes** |
| EC-U2 | Harness | **continuity scope never formally defined** | AMBIGUOUS | **yes** |
| EC-U3 | System | ExecutionGraph reclassification (harness→shared system) admission | DERIVED | — |
| EC-U4 | System | Execution+Continuity merge admission | DERIVED | — |
| EC-U5 | Other | **world_actions command-injection** (blueprint CONFLICTING vs code fix) | CONFLICTING | **yes** |
| EC-U6 | Component | safeguard gaps (timeout, rate/resource limits, DLQ, unified sandbox) | MISSING | — |
| EC-U7 | Contract | contract split (one `execution` vs planning/actuation) + contracts layer | AMBIGUOUS | — |
| EC-U8 | Component | participants-as-executors (Codex/Claude Code/Hermes under SION) | MISSING | — |
| EC-U9 | Event | first-class event bus / registry | MISSING | — |
| EC-U10 | Harness | observability metrics/dashboards | MISSING | — |
| EC-U11 | Harness | obligations/quiescence — is continuity handoff blocking? | DERIVED | — |
| EC-U12 | Component | **S5 dual implementation authority** (s5_gate_engine vs boundary_gate) | AMBIGUOUS | — |
| EC-U13 | System | CB-008/009 no ratified MD (provisional .webp only) | MISSING | — |
| EC-U14 | System | continuity/archive into ExecutionGraph organ proper | MISSING | — |

---

## Part 4 — System-level items (Cognitive Blueprint §XXV)

| ID | Item | State | Blocking |
|----|------|-------|----------|
| U-SPINE | Single governing spine (recommendation: StateMachineDriver; see U-SPINE_RESOLUTION.md) | DERIVED | **yes** |
| U-REFLECTION | Reflection in the governed spine — **corrected: Reflection IS built** (reflection_processor.py); fold into spine | DERIVED | no |
| U-CONTRACTS | Formal typed `contracts/` layer | MISSING | no |
| U-EVENTS | Event bus vs call-driven design | MISSING | no |
| U-COUNCIL | Consultation Council (S3) — same as ER-U2 | MISSING | no |
| U-MEMORY | S8 + three memory sub-organs end-to-end | DERIVED | no |
| U-COUPLING | Deep 14-point profiles into selection — same as R9 | DERIVED | no |
| U-MCO | MCO precise definition | AMBIGUOUS | no |
| U-DZK | DZK Gate acronym + code module — same as GH-U1 | AMBIGUOUS | no |

---

## Part 5 — Already resolved (closed — for completeness)

- **GH-U2 / GH-U3** — MAP and SPDI identified (Methodology Abstraction / Seed Protocol Defense Initiative).
- **DZK Gate role** — identified (ethical-sensitivity intake gate); only the acronym expansion remains (GH-U1/U-DZK).
- **Original Seed Protocol** — identified (Sovereign Defense = SPDI + SSIU + Guardian).
- **FC1** (SION = mission authority) — resolved via Master Architecture §4 (IH-U1 direction set).
- **ExecutionGraph classification** — shared system, not a harness (schema §VI); pending formal admission (EC-U3).
- **Handoff & CSS Registry** — admitted as harnesses (schema §XXVIII); framing notes remain (HP-U7, CSR-U1).
- **U-REFLECTION** — Reflection is built; only needs folding into the ratified spine.

---

## Part 6 — Suggested resolution order

1. **R8** ratify the organ blueprints (fast; unlocks EXPLICIT status for Intake/SeedLink/Expert/Exec).
2. **R2 + U-SPINE** canonicalize the duplicate implementations (spine, intake surface, APC, swarm engine, S5 gate) — the single biggest source of blocking CONFLICTING items.
3. **R1** author the 7 deep A–T authority specs (creator) — I normalize each into 00-30 as they land.
4. **Safety:** close EC-U5 (confirm cmd-injection fix), IH-U3 (remove retired SION code), IH-U6 (wire Original Seed Protection).
5. **R10** reconcile counts/names (fast, removes ambiguity).
6. **R3–R6** the systemic build decisions (contracts layer, events, obligations admission, observability) — scope once, apply everywhere.
7. **R9** deep cognition/coupling depth — the sovereign work, done per harness as it's built.

*This ledger aggregates existing spec records only. It decides nothing and changes no
architecture. Items move to "resolved" only on creator admission (§XIX).*
