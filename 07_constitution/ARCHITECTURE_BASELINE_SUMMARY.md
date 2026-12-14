# Architecture Baseline Summary

**Status:** **PROVISIONAL — RE-OPENED for full-source re-verification (founder
directive, 2026-07-10).** The prior "APPROVED / Constitution Level 1 / frozen"
status is **suspended** until §2 is re-verified against the COMPLETE authoritative
source set (visual blueprints, constitution, doctrine, runtime flows, harness
specs, ownership definitions, engineering contracts, component instructions, live
code, tests). Until then, treat §2 as **provisional, not final.**
**Purpose:** working architectural baseline for Cognitive Blueprint conversion.

> **CORRECTION (2026-07-10).** A prior revision leaked the **Conversation
> Module** — a component invented during discussion, **never ratified** — into
> this Level-1 document and used it to define SION's ownership and the runtime
> lifecycle. That is a Single-Source-of-Truth violation (§2.10). The Conversation
> Module has been **removed** from all invariants here; it is not part of the
> architecture. Some other §2 items were assembled from audit summaries + design
> discussion rather than a first-hand read of the full authoritative source set,
> so each now carries a grounding tag pending re-verification.

One of the **three permanent constitutional documents** every engineer, AI
assistant, or contributor must read before touching SCI:

1. `AUTHORITY_PRECEDENCE_LAW.md` — how architectural authority flows.
2. `ARCHITECTURE_BASELINE_SUMMARY.md` (this file) — what the architecture *is*.
3. `SCIA_BUILD_PROTOCOL.md` — how changes are allowed to occur.

Every Cognitive Blueprint, engineering contract, and implementation effort
**inherits from these three** rather than restating the architecture. Design-only;
no code, no enforcement change; 78/78 preserved.

**CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 0. Architectural scope

This baseline **governs**:
- SCI architecture
- Repository organization
- Blueprint conversion
- Engineering contracts
- Implementation decisions

It **does not**:
- Authorize implementation
- Replace Cognitive Blueprints
- Replace engineering specifications
- Replace code

It is the reference each of those cites; it is not a substitute for any of them.

## 1. Authoritative architecture chain — the five governance layers

SCI evolves through **five governance layers** (not code layers). Authority flows
strictly downward; a lower layer that disagrees with a higher one is **wrong**
(`AUTHORITY_PRECEDENCE_LAW.md`):

```
Layer 1   Architecture            what the system IS
Layer 2   Doctrine                the written law capturing it
Layer 3   Blueprints              the structural/visual specs
Layer 4   Engineering Contracts   the precise interfaces/schemas
Layer 5   Implementation (Code)
```

Artifact mapping (same chain, by file):

```
constitution/blueprints/*.webp        (per-organ blueprint — top authority)
  > constitution/SCIA_CONSTITUTION.md  (faithful transcription; top document)
  > root /CLAUDE.md                    (router / orientation only)
  > code
```

Ratified by `SCIA_BUILD_PROTOCOL.md`. **Code may never redefine architecture** —
this is constitutional law, not a project preference.

## 2. Constitutional invariants (current, confirmed)

*(These are not merely architectural observations; they are constitutional
constraints on the architecture itself.)*

1. **SION is authority / mission control** — grounded in root `CLAUDE.md`
   (organ #1), verbatim: *"SION — authority / mission control. Creates the Seed
   Packet, locks intent, holds execution authority, owns the beginning and end of
   the mission lifecycle."* The authoritative runtime sequence is
   `CANONICAL_RUNTIME_FLOW.md` (to be re-read in full before this invariant is
   finalized). *[grounding: root CLAUDE.md verbatim + audit summary of the runtime
   docs — re-verify against `CANONICAL_RUNTIME_FLOW.md` / `SCIA_RUNTIME_WALKTHROUGH.md`.]*
   (The enforcement code still encodes the retired "terminal executor" SION — §6/I1.)
   *No Conversation Module is part of this lifecycle — see the CORRECTION above.*
   **FOUNDER CORRECTION (FC1, 2026-07-10):** SION is the **creator + executor**
   (knowledgeable executor who writes code and acts in the world when the user
   requests / the system asks, once **greenlit**). Whether SION owns **intake /
   mission authority** is **OPEN** — the founder is unsure that framing was intended
   and will supply a usable SION reference. Do not treat "SION = supreme mission
   authority / only constitutional representative" as settled.
2. **SeedFlow owns reasoning/structuring** (Understand → Reason → Prepare, P1–P3).
3. **SeedLink owns methodology + expert-persona selection and coupling.**
   Everything below SeedLink is its **internal infrastructure**:
   ```
   SeedLink
     ↓ Profiles                       (describe intelligence)
     ↓ Capability Graph (future)      (relate intelligence)
     ↓ Universal Intelligence Modules (organize intelligence)
     ↓ Selection Modules              (narrow intelligence)
     ↓ Selection & Coupling           (SeedLink's constitutional mission)
   ```
   *[grounding: "SeedLink owns selection + coupling; the module system is its
   narrowing layer" = authoritative (`seedlink/CLAUDE.md` locked correction). The
   Profiles / Capability Graph / UniversalIntelligenceModule / SelectionModule
   taxonomy is DERIVED (`universal_module_standard/`, unratified) — re-verify
   against the SeedLink blueprint before treating as canonical.]*
4. **SelectionModules narrow; SeedLink couples.** Modules are SeedLink's narrowing
   layer, not an organ.
5. **ACES RM + DataCraft are ONE subsystem** (one blueprint, one state S9), two
   engines: ACES RM structures/normalizes into canonical intelligence objects;
   **DataCraft engineers new candidate intelligence assets from ACES RM–refined
   knowledge.** DataCraft never writes directly to the banks; it produces
   candidates. (Downstream "DataCraft = Expansion" role-drift is a bug — §6/I2.)
6. **SRT-1 owns reflection / continuity / enforcement** (grounded: root
   `CLAUDE.md` organ #7; `SCIA_CONSTITUTION.md`). *The "observations → candidate →
   governance promotion" model is a DERIVED design concept from the
   `universal_module_standard/` (engineering-contract tier, unratified), NOT a
   canonical architecture invariant, and no Conversation Module is involved.*
   *[grounding: SRT-1 role = authoritative; observation/promotion pipeline =
   derived, out of scope for the canonical baseline.]*
7. **The Capability Graph is future** — the eventual canonical relationship
   substrate; today relationships are computed directly between profiles.
8. **Integrity is signed** — critical transitions are signed (SIG chain); SRT-1
   enforces truth/continuity across organs.
9. **Root `CLAUDE.md` is a router**, not a restater.
10. **Single Source of Architectural Truth.** Every architectural concept shall
    have **one authoritative definition**. Lower governance layers may reference,
    specialize, or implement that definition, but they shall not redefine it. When
    multiple documents appear to define the same architectural concept, one
    document must be declared authoritative and the others become references.
    *(Nearly every defect this stabilization uncovered — DataCraft role-drift, SION
    role-drift, duplicate organism docs, multiple Functional-Anatomy candidates,
    legacy enforcement assumptions — is a violation of this invariant.)*

## 3. Canonical components

- **Authority docs:** `SCIA_CONSTITUTION.md`, `SCIA_BUILD_PROTOCOL.md`,
  `SCIA_RUNTIME_WALKTHROUGH.md`, `CANONICAL_RUNTIME_FLOW.md`,
  `doctrine/aces_rm_datacraft_doctrine.md`, `doctrine/README.md`,
  `AUTHORITY_PRECEDENCE_LAW.md`, this baseline.
- **Blueprints:** `constitution/blueprints/*.webp` (per organ).
- **Component docs:** the blueprint-anchored per-folder `CLAUDE.md` (Execution
  System canonical = `tool_ecosystem/CLAUDE.md`).
- **Enforcement code:** `constitution/constitution.py` + `constitution_contract.py`
  — canonical decision structure. **CAVEAT: encodes a stale SION role (§6/I1).**
- **Live runtime:** `harness/` (`mission_runner`, `mission_traverse`),
  `CSSRegistry` + `semantic_index`, the persona/methodology `.skill` corpora,
  `persona_bank/persona_seed.json` (Native Persona Library).

## 4. Derived components (NOT authoritative until ratified)

- `core_architecture/seedlink/universal_module_standard/*` — the Universal Module
  & Profile Standard (Engineering-Contract tier; founder-reviewed draft).
- `intelligence_banks/methodology_bank/universal_profile/*` — enrichment-adapter
  increment 1 (implements a derived contract; standalone, off the live path).
- **Capability Graph** — future.

**Explicitly NOT part of the architecture (isolated, unratified):** the
**Conversation Module / Conversation Lifecycle** was invented during discussion
and is **not** a ratified SCI component. The lone draft
(`architecture_stabilization/derived_unratified/CONVERSATION_LIFECYCLE_DRAFT.md`)
is derived · unratified · non-authoritative · non-implementable · **isolated**. It
must not be treated as architecture, assigned ownership, inserted into the runtime
flow, or used to reinterpret existing SCI systems. P3 is **suspended**.

## 5. Pending architectural decisions

- **D2** — canonical SCI Functional Anatomy chart (reconciliation required; P4).
- **D3** — SeedLink↔UIE extraction ownership — **deferred** ("pending
  architectural decision").
- **D4** — direction to correct the SION enforcement code (documented; gated).
- SSP as sequential state vs cross-cutting; SIG-8; S5 authorization-gate-as-state.

## 6. Documented, intentionally-unresolved contradictions

- **I1 (critical)** — SION enforcement drift: `constitution.py` encodes
  `authority=LOW`, "subordinate executor only, not the brain," vs. the
  mission-control SION of invariant §2.1. Documented in
  `architecture_stabilization/SION_ENFORCEMENT_CONTRADICTION.md`; fix gated on D4.
- **I2** — ACES RM/DataCraft role-drift in the Memory/Evolution/Harness `CLAUDE.md`
  layer (DataCraft mislabeled "Expansion"). To be corrected when those blueprints
  are converted (P5).
- SeedLink DNA-package name **IDM vs OPMR** (unresolved naming).
- SSP sequential-vs-cross-cutting (flagged inside `SCIA_CONSTITUTION.md`).

---

## Inheritance rule (binding on every subsequent blueprint)

**Every Cognitive Blueprint produced from this point forward must begin by citing
this Architecture Baseline Summary as its governing architectural reference**, and
must not silently contradict §2. The contradictions in §6 are known and are
resolved deliberately through their gated decisions — never by drifting code. This
is how each blueprint inherits from one stable baseline instead of reconstructing
the architecture independently.

*Derived from `architecture_stabilization/REPOSITORY_AUTHORITY_AUDIT.md`.*
