# SCIA Cognitive Blueprint Registry

**Status:** authoritative registry of Cognitive Blueprints (founder-directed,
2026-07-10). Governed by `../SOURCE_AUTHORITY_POLICY.md`,
`../AUTHORITY_PRECEDENCE_LAW.md`, `../EVIDENCE_PROPORTIONALITY_LAW.md`. This registry
**exposes gaps; it does not fill them.** No component is treated as authoritative
until it has a **RATIFIED** Cognitive Blueprint here.

**Phase:** architecture reclamation. No wiring, merging, renaming, or module
resolution. Design-only.

**CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## Status legend

- **RATIFIED** — Cognitive Blueprint built from a tier-1/2 authoritative source and
  founder-ratified. Authoritative.
- **CONVERTED — PENDING FOUNDER CONFIRMATION** — Cognitive Blueprint drafted from the
  organ's `.webp` (working source, 90–95% correct per founder) + any tier-3
  corrections. Becomes RATIFIED on the founder's per-organ confirmation.
- **AWAITING AUTHORITATIVE SOURCE** — no `.webp` read/converted yet.
- **PARTIAL SOURCE** — some authoritative material exists but is incomplete (e.g. a
  referenced blueprint is missing).
- **DISCOVERY ONLY** — system-level map; used for orientation, never per-organ authority.

## A. RATIFIED Cognitive Blueprints

| ID | Component | Blueprint path | Source (tier) | Supersedes (.webp) | Known code contradictions (reclamation, not this phase) |
|---|---|---|---|---|---|
| CB-001 | **SRT-1 (Seed Reflection Tool)** | `SRT-1.blueprint.md` | Canonical Developer Arch PDF (tier 2) → ratified (tier 1) | `SRT1 ENFORCEMENT SYSTEM.webp` | name collision: `security/srt1.py` vs `memory/srt.py` vs dead code; no single canonical impl; 2026-03-28 code under-scopes it |
| CB-002 | **ACES RM + DataCraft** | `ACES_RM_AND_DATACRAFT.blueprint.md` | Canonical Developer Arch PDF (tier 2) → ratified (tier 1) | `ACES RM AND DATACRAFT.webp` | ACES RM has no production callers; DataCraft not called by pipeline; extractors stubbed; import-broken parts; no governed activation path |

## B. Core organs — CONVERTING from `.webp` (working source), pending founder confirmation

Founder decision (2026-07-10): **use each organ's `.webp` as the working
authoritative source** (90–95% correct) to convert its Cognitive Blueprint; the
founder confirms/corrects each **one at a time**, and on confirmation it becomes
RATIFIED. Rows marked **CONVERTED** have a drafted blueprint pending confirmation;
the rest are queued for conversion.

| ID | Component | Provisional source `.webp` | Provisional notes / known issues (unresolved) |
|---|---|---|---|
| CB-003 | **SION** — **creator + executor** (knowledgeable executor who writes code and acts in the world when the user requests / the system asks, once **greenlit**). Canonical name **SION** (S‑I‑O‑N); "SCION" image label inaccurate (N2 RESOLVED → SION). | `SCION - EXECUTION BLUEPRINT (FOCUS BUILD).webp` (executor focus; image title mislabels the organ) | **CONVERTED → `SION.blueprint.md` (pending confirmation).** **OPEN — intake/mission-authority ownership not affirmed** (FC1; founder unsure it was intended). A **usable SION reference will be uploaded.** The "SION — Mission Authority & Entry Organ" blueprint is not in-repo (N1). Enforcement code encodes the retired 2026-03-28 "subordinate executor" SION (I1). Awaiting authoritative SION source before ratification. |
| CB-004 | **SeedFlow** (Cognitive Structuring Engine) | `SEEDFLOW - COGNITIVE STRUCTURING ENGINE.webp` | **RATIFIED → `SEEDFLOW.blueprint.md` (founder-confirmed 2026-07-10, "SeedFlow is correct").** S1 owner. Runs the **43 deterministic methodologies** (13 P1 + 17 P2 + 13 P3), a **subset of the 510** bank (FC5). |
| CB-005 | **SeedLink** (Methodology Intelligence & Coupling) | `SEEDLINK - METHODOLOGY INTELLIGENCE AND COUPLING ENGINE.webp` | **CONVERTED → `SEEDLINK.blueprint.md` (pending confirmation).** S2. `universal_module_standard/` Module/Profile/Graph taxonomy is derived-additive, NOT in the `.webp`; live bank-selection code is an incomplete encoding. |
| CB-006 | **PersonaSwarm** (Specialist Realization) | `PERSONASWARM - SPECIALIST REALIZATION AND COLLABORATION ENGINE.webp` | **CONVERTED → `PERSONASWARM.blueprint.md` (pending confirmation).** S3. **Founder-flagged overlap with SeedLink** ("Expert-Type Coupling" vs "Expert-Type Determination") — proposed boundary (SeedLink determines/aligns; PersonaSwarm realizes/orchestrates) awaiting confirmation (blueprint §7a). |
| CB-007 | **Auto Persona Constructor (APC)** | `AUTO PERSONA CONSTRUCTOR (APC).webp` | provisional; within S3. APC input contract = expert-type requirement. |
| CB-008 | **ExecutionGraph** (Planning Skeleton & Traceability) | `EXECUTIONGRAPH.webp` | provisional; S4. |
| CB-009 | **Execution System** (ToolInvoker + ToolChain) | `EXECUTION SYSTEM.webp` | provisional; S6. Canonical doc `tool_ecosystem/CLAUDE.md`; live actuation `world_actions/`. |
| CB-010 | **Memory + Regeneration System** | `SCIA MEMORY AND REGENERATION SYSTEM.webp` | provisional; S8/S9/S10. Its "DataCraft = Expansion Engine" label conflicts with CB-002 phrasing — **defer to CB-002 (ratified) + the founder-confirmed sequence** (ACES structures; DataCraft regenerates+expands). |
| CB-011 | **Seed Signature Protocol (SSP)** | `SEED SIGNATURE PROTOCOL (SSP).webp` | provisional; cross-cutting; sequential-vs-cross-cutting placement flagged. |
| CB-012 | **SCM (Seed Co-Creation Mode)** | `SCM - SEED CO-CREATION MODE.webp` | provisional. Contains CIM (Conversation Ideation) + Teams Mode. |
| CB-013 | **LLM Interface** (Agnostic Intelligence Layer) | `LLM INTERFACE - AGNOSTIC INTELLIGENCE LAYER.webp` | provisional. |
| CB-014 | **UIE (Universal Intelligence Engine)** | `UNIVERSAL INTELLIGENCE ENGINE (UIE).webp` | provisional. SeedLink↔UIE extraction ownership deferred (D3). |
| CB-015 | **System Integrity Layer** | `SYSTEM INTEGRITY LAYER.webp` | provisional. |
| CB-016 | **Sovereign Defense System** (Original Seed Protocol) | `SCIA ORIGINAL SEED PROTOCOL - SOVEREIGN DEFENSE SYSTEM.webp` (+ V2) | provisional; two versions (v1/v2). |
| CB-017 | **Execution Authority Model** (S5 gate) | `SCIA EXECUTION AUTHORITY MODEL.webp` | provisional; S5 authorization gate. |
| CB-018 | **State Machine** (Behavioral Law) | `SCIA STATE MACHINE.webp` | provisional; owns the S0–S10 lifecycle. |
| CB-019 | **Metacognitive & Autopoietic Engine** — founder: **complete system oversight** (FC3), distinct from SRT-1 (the "MCO"). | `SCIA METACOGNITIVE AND AUTOPOIETIC ENGINE.webp` | **CODE FOUND (main repo root):** `metacognitive_autopoietic_engine.py` (canonical) + copies in `scia_isolated/genesis/` and `scia_isolated/recursive_learning/`. **Tier-4 assessment (false-completion check):** SUBSTANTIVE (892 lines, 11 real methods, no stubs) — implements methodology genetic recombination (Genome→Seedling→embodied), ReflectionMatrix, `propose_architectural_evolution`, `execute_metacognitive_cycle`. **BUT NOT WIRED/REACHABLE** — only importer is `post_mission_feedback_loop.py`, which nothing calls (engine ← feedback_loop ← nothing = orphaned). **postgres-dependent** (psycopg2/"Griot"; "Epic 7 / SeedFlow Phase 2" — older build gen, off the sovereign/offline direction). **Duplicated** (root + genesis + recursive_learning). **Code↔blueprint gap:** code implements the *autopoietic self-evolution* half, not the "complete system oversight / real-time MCO" function the founder described. Framing + oversight-vs-autopoiesis split awaits founder detail. Not a working live organ. |
| CB-020 | **Harness / Six Sections** | `SCIA HARNESS SECTION MAP (THE SIX SECTIONS).webp` | provisional; runtime substrate. |
| CB-021 | **Runtime Organism** (Execution & Delivery) | `SCIA RUNTIME ORGANISM - EXECUTION AND DELIVERY SYSTEM.webp` | provisional; system-level runtime view. |
| CB-022 | **Cognitive Reconstitution** (S10 Evolution) | (no dedicated `.webp`; folded into Metacognitive/Runtime) | provisional; S10 owner. |

## C. System-level maps — DISCOVERY ONLY (never per-organ authority)

`SCIA - THE LIVING INTELLIGENCE ECOSYSTEM (+V2)` · `SCIA ECOSYSTEM ARCHITECTURE
(+V2)` · `SCIA FULL ORGANISM MAP` · `SCIA ORGANISM MAP (FULL SYSTEM) (+V2)` · `SCIA
INTELLIGENT ARCHITECTURE - FULL ORGANISM MAP v2.0` · `SCIA … DOCTRINAL ARCHITECTURE
MAP`. Multiple overlapping full-organism maps (v1/v2) — canonical selection is a
reconciliation task (D2), not a fiat.

## D. Exposed gaps (registry does not fill these)

1. **Conversion status:** **3 RATIFIED** (CB-001 SRT-1, CB-002 ACES RM+DataCraft,
   CB-004 SeedFlow) · **3 CONVERTED-pending** (CB-003 SION [creator aspect + FC1
   open], CB-005 SeedLink, CB-006 PersonaSwarm [overlap boundary pending]) · 16 queued
   for conversion. Converting from `.webp` (working source); founder confirms/corrects
   one at a time.
7. **Scope expanded — the "main repo" root layer.** Architecture-bearing code/docs also
   live at the **repo root** (`/home/user/THE-SEED/`), not only in `scia_isolated/` —
   e.g. `metacognitive_autopoietic_engine.py`, `complete_methodology_bank_510_FINAL.py`,
   `auto_persona_constructor.py`, and many founder PDFs/analyses. The Batch-1..4 audit
   was scoped to `scia_isolated/`; the root layer must be inventoried too.
2. **CB-003 SION** has a *missing* referenced blueprint (entry/mission-authority half).
3. **SION vs SCION** naming — resolve only from an authoritative source.
4. **SRT-1 name collision** — do not merge `security/srt1.py`, `memory/srt.py`, dead
   code by filename; compare by behavior first (future).
5. **Multiple full-organism maps** — canonical map unresolved (D2).
6. **False-completion:** prior "complete / integrated / deployment-ready" claims are
   not validated implementation evidence (tier 4). Existence of files/stubs/classes
   ≠ implemented authoritative architecture.

## E. Next reclamation steps (post this registry — sequenced, gated)

1. ✅ Ratify CB-001 (SRT-1) and CB-002 (ACES RM+DataCraft).
2. ✅ Enter both into this registry.
3. ✅ Mark the two corresponding `.webp` superseded (`../blueprints/SUPERSEDED.md`).
4. Preserve SRT-1 implementations separately; compare by behavior (not filename) later.
5. Resolve SION vs SCION only from authoritative sources.
6. Produce remaining core-organ Cognitive Blueprints **from authoritative material
   wherever available** (blocked until sources are provided per organ).
7. Audit code against ratified blueprints **only after** the doctrinal layer is stable.
