# SION — Canonical Unified Architecture & Forensic Reconciliation Map

> [!IMPORTANT]
> **Purpose:** One organized, reconciled, canonical reference of your entire **SION + SCIA** architecture — synthesized from visually inspecting **all 31 `.webp` blueprint charts** (no skimming), correlating **all harness authority & stabilization specs**, **all `S0–S10` organ specs**, **the `MI / MKH / MIKH` construction standards**, **the 43-methodology SeedFlow genome**, **`00_genome` (`SSGS-1.1`)**, **`01_architecture` (`REC-01..REC-07`)**, **the frozen `target_architecture` authority specs**, and **the verified `sion_core/` B01–B09 codebase**.
>
> **Authority Precedence Law:** `Original Seed Protocol v1.0 & SION Doctrine → Ratified Cognitive Blueprints (CB-001, CB-002, CB-004) → Master/Governance Harness Authority Specs (Spec 00, H01) → Candidate Harness Serializations & Visual Blueprints → Code (evidence only, never authority).`

---

## 1. The Unified Organism: SION Is the Body, SCIA Is the Internal Physiology

Everything across your documents and blueprints snaps into one coherent structure under your **2026-12-13 SION-as-Body architecture** (`REC-01`–`REC-07`):

- **SION = WHO (The Embodied Autonomous Organism / Body):** Persistent identity, mission custodian, covenant bearer, carrying the conversation across three embodied states: **Greeter (`S0`)**, **Expert Team (`S3`)**, and **Executor (`S6`)**.
- **SCIA = HOW (SION's Internal Cognitive & Operational Physiology):** The locked organs, harnesses, contracts, signature chain, memory, and metabolism that constitute how SION thinks, selects/creates competence, plans, governs itself, remembers, and evolves.
- **Rule of the Body (`REC-01` & `REC-02`):** Structural containment is **not** constitutional subordination. Every organ keeps its own locked harness boundary, its own Ed25519 signing identity, and its own authority. SION's outward states (`S0`/`S3`/`S6`) can never reach inside an organ, bypass SeedFlow/Governance/S5, or self-authorize execution (`FW-01`–`FW-04`).
- **Two Decoupled Loops (`REC-04`):**
  1. **Live Synchronous Loop (`S0 → S6` → user delivery, then `S7 → S8` in `finally`):** Real-time mission execution. Never blocks user delivery on offline learning.
  2. **Offline Asynchronous Metabolism (`S9 → S10`, System B):** Structured regeneration (`ACES RM → DataCraft`) and autopoietic evolution. Separated from live runtime by the **Law of Separation** and **Law of Connection** (all cross-boundary transfers signed, SRT-1 validated, immutable, policy-authorized).

```mermaid
flowchart TB
    subgraph OUTSIDE["OUTSIDE SION (Strictly External — Accessed Only via Governed Taps & Contracts)"]
        HUMAN["Human User / Co-Creators<br/>Platform: SCM · CIM · Teams Mode"]
        BIONETIKS["BIONETIKS External Team<br/>Pulse + BIO-01..BIO-36<br/>(Read-Only Genome · MI · MKH · MIKH)"]
        EXTLLM["External LLMs & World Tools<br/>OpenAI · Anthropic · Gemini · Local · APIs · FS"]
    end

    subgraph SION["SION — THE EMBODIED SOVEREIGN BODY (SCIA = Internal Physiology)"]
        subgraph L0L1["L0–L1: Constitutive Covenant, Moral Genome & Immune Defense Systems (Within SION) [BUILT & VERIFIED: sion_core/ B01–B09, OSP-C1]"]
            OSP["L0: OSP v1.0 · OSC-001..012 · INV-001..008<br/>Moral Genome MG-001..006 · ExecutionLease · MergeLease"]
            DEF["L1: SPD + CTP · SPDI-A001 + SeedShield<br/>SSIU L0–L4 Defense-Only · Guardian 7-State + R2P2"]
            INT["L2: System Integrity Layer · SSP Ed25519 Chain (SIG-0..SIG-N)<br/>Original Seed Creator Attribution · Append-Only Ledger · 10 Gates"]
        end

        subgraph MASTER["L3: INTERNAL COORDINATION ANATOMY — Master Meta-Harness H00 (9 Components · State Machine S0–S10 · Coordinates Physiology, Never Owns Identity)"]
            H01["H01 Governance Harness<br/>(Entry · Registry · S5 Gate · S8 Admission)"]
            H04["H04 Handoff / Package Harness<br/>(Validates & Freezes Contracts at Every Seam)"]
        end

        subgraph LIVE["L4: LIVE SYNCHRONOUS SPINE (System A — S0 to S8)"]
            S0["S0: SION Greeter · Q&A · Intent Lock<br/>(H02 Intake · SIG-0/SIG-1)"]
            S1["S1: SeedFlow — 43 Deterministic Processors<br/>(H03 · ZERO LLM · 13→17→13 · UCS/VRM/ERI · SIG-2)"]
            S2["S2: SeedLink — REUSE → COMPOSE → CONSTRUCT (Auto MIKH Constructor)<br/>(H06 + H05 CSS Registry · MI/MKH/MIKH · SIG-3)"]
            S3["S3: SION Expert Team + BIONETIKS (37 Agents replace PersonaSwarm)<br/>(H07 Expert Runtime · Same Boundary · UIP · SIG-4)"]
            S4["S4: ExecutionGraph — DAG Plan · Risk · Rollback<br/>(H08 Shared System · SIG-5)"]
            S5["S5: AUTHORIZATION GATE (ENFORCED)<br/>(Risk · Policy · Signature · A0–A4 · Human Approval → ExecutionLease)"]
            S6["S6: SION Executor → ToolInvoker / ToolChain<br/>(H08 Execution · 4-Check Boundary · SIG-6 → User Delivery)"]
            S7["S7: SRT-1 Reflection & Continuity (finally)<br/>(CB-001 Ratified · Drift · Reclamation · False-Completion)"]
            S8["S8: Memory Commit (finally)<br/>(Reflex · Regenerative · Lineage · Griot · SIG-7 · MergeLease)"]
        end

        subgraph TAPS["L6: GOVERNED TAPS (Inside SION Boundary)"]
            TAP_IN["Input Orchestration<br/>(No Raw Input Past S0)"]
            TAP_LLM["LLM Interface Gate + KAL<br/>(8 SRT-1 Gates · Return Filter + SeedFlow P3)"]
            TAP_TOOL["ToolInvoker / ToolChain + Tool Registry"]
        end

        subgraph OFFLINE["L7: OFFLINE METABOLISM (System B — S9 to S10, Asynchronous)"]
            S9["S9: ACES RM (Canonical Structuring) → DataCraft (Regeneration & Expansion)<br/>(CB-002 Ratified · Alternative to Fine-Tuning)"]
            S10["S10: Metacognitive & Autopoietic Evolution<br/>(Growth Governor · Seedlings → Trial → Maturation Gate)"]
        end

        ALWAYSON["L5: ALWAYS-ON CROSS-CUTTING ORGANS<br/>Governance · Sovereign Defense · SSP · SRT-1 · Memory · MCO (Real-Time Oversight) · Runtime Law"]
    end

    HUMAN <--> TAP_IN
    TAP_IN --> S0
    S0 --> S1 --> S2 --> S3 --> S4 --> S5 --> S6
    S6 --> HUMAN
    S6 -.->|"finally"| S7 --> S8
    S3 <-.->|"Employment Contract"| BIONETIKS
    TAP_LLM <--> EXTLLM
    TAP_TOOL <--> EXTLLM
    S6 --> TAP_TOOL
    S8 -.->|"Law of Connection<br/>(Signed + SRT-1 Validated)"| S9 --> S10
    S10 -.->|"Governed Reintegration<br/>(Embodied Only)"| S2
```

---

## 2. Master 1:1 Taxonomy Reconciliation (Eliminating All Numbering Drift)

Across your repository, **four different numbering systems** accumulated over time (`10` stabilization harnesses, `9` target-authority harnesses, `6` visual runtime sections, and `11` state-machine states). They are **different views of the exact same organism** — reconciled 1:1 below:

| Canonical Harness (`H00` + `H01..H08`) | Stabilization Spec (`HARNESS_01..10`) | Visual Harness Map (`6 Sections`) | State Machine (`S0–S10`) | Canonical Signature | Organ / Owner & Locked Boundary |
|---|---|---|---|---|---|
| **`H00` Master Meta-Harness** | `HARNESS_01_MASTER` | *(Spans §1–§6)* | `S0 → S10` Spine | Verifies `SIG-0..7` | **Internal coordination anatomy** (9 components: Session, State, Lifecycle, Router, DI, Artifacts, Failure, Loop Re-entry, Finalizer). **Coordinates internal runtime physiology; never owns organs or organism identity (SION owns organism identity).** |
| **`H01` Governance Harness** | `HARNESS_02_GOVERNANCE` | *(Cross-cutting / S5)* | Entry, `S2`, **`S5`**, `S8` | Signs Decisions | Constitution, Runtime Law, Sovereignty Controls, Security, DZK/MAP, S5 Gate, `ExecutionLease` / `MergeLease`. **Never executes what it authorizes.** |
| **`H02` Intake Harness** | `HARNESS_03_INTAKE` | **§1 Mission Authority** | **`S0`** | **`SIG-0`** (Root), **`SIG-1`** | **SION Greeter** · Q&A · Intent Lock · Input Orchestration (`No raw input past S0`) → `OriginalSeedEnvelope` + `CognitiveHandoffPackage` (`Intent Seed Packet`). |
| **`H03` SeedFlow Cognitive Harness** | `HARNESS_04_SEEDFLOW` | **§2 Cognitive Structuring** | **`S1`** | **`SIG-2`** | **SeedFlow (`CB-004` Ratified)** — **43 deterministic zero-LLM processors** (`13` Understand → `UCS`, `17` Reason → `VRM`, `13` Prepare → `ERI` / Mission Intelligence Profile). |
| **`H04` Handoff / Package Harness** | `HARNESS_05_HANDOFF_PACKAGE` | *(Cross-cutting seam)* | Every seam (`S0→S8`) | Verifies seam sigs | Validates, freezes, and enforces typed, Ed25519-signed contracts at every organ boundary (`No contract, no crossing`). |
| **`H05` CSS Registry Harness** | `HARNESS_06_CSS_REGISTRY` | *(Lateral to §3)* | Lateral (`S2` / `S3`) | Audited access | Dual-tier catalog: Foundational banks (`510/511` methodologies, `1,067–1,078` personas) + Composed registries (`MI`, `MKH`, `MIKH`). Read-only lookup; **never selects.** |
| **`H06` SeedLink Assembly Harness** | `HARNESS_07_SEEDLINK` | **§3 Intelligence Extraction** | **`S2`** | **`SIG-3`** | **SeedLink + Auto MIKH Constructor** — **`REUSE → COMPOSE → CONSTRUCT`** `MI / MKH / MIKH` (replaces legacy APC; dual-compliant v2 26-section nested inside 79-section, `REC-05`), 4-Organ DNA extraction, fit scoring, anti-correlation → `CSE` / `SeedLinkExecutionStack`. |
| **`H07` Expert Runtime Harness** | `HARNESS_08_EXPERT_RUNTIME` | **§4 Intelligence Realization** | **`S3`** | **`SIG-4`** | **SION as Expert Team + BIONETIKS (37 Agents)** — BIONETIKS replaces legacy PersonaSwarm while preserving the exact `H07` boundary; SION works with SeedLink's `MIKH`s and employs BIONETIKS agents as needed → `UnifiedIntelligencePackage (UIP)`. |
| **`H08` Execution / Continuity Harness** | **Split:**<br>`HARNESS_09_EXECUTIONGRAPH` (`S4`) +<br>`HARNESS_10_EXECUTION` (`S6`) | **Split:**<br>**§5 Planning (`ExecutionGraph`)** +<br>**§6 Execution (`ToolInvoker/Chain`)** | **`S4`**, (`S5` Gate), **`S6`** | **`SIG-5`** (`S4` Plan)<br>**`SIG-6`** (`S6` Exec) | `S4`: ExecutionGraph DAG + risk tags + mandatory rollback (`SIG-5`).<br>`S5`: Governance Gate (`A0–A4`, Risk/Policy/Sig + Human Approval → `ExecutionLease`).<br>`S6`: **SION Executor** → `ToolInvoker` / `ToolChain` → verified delivery (`SIG-6`). **Unreachable unless S5 authorizes.** |
| *(Own Authority — Live `finally`)* | *(Post-Execution)* | *(Cross-cutting / §6 V2)* | **`S7`**, **`S8`** | **`SIG-7`** (`S8` Memory) | `S7`: **SRT-1 (`CB-001` Ratified)** reflective continuity, drift, reclamation, false-completion.<br>`S8`: **Memory** (Reflex, Regenerative, Lineage, Signature Anchor, Griot Wisdom) via `MergeLease`. |
| *(Own Authority — Offline System B)* | *(Offline Loop)* | *(Closed-Loop System B)* | **`S9`**, **`S10`** | Signed Lineage | `S9`: **ACES RM** (canonical structuring) → **DataCraft** (regeneration & synthetic expansion) (`CB-002` Ratified, `REC-03`).<br>`S10`: **Metacognitive/Autopoietic Evolution** (Genome Distillation → Seedlings → Trial → Maturation Gate). |

> [!NOTE]
> **`SIG-6` Collision Resolved:** `SCIA HARNESS SECTION MAP.webp` assigns `SIG-6` to **Execution Completed (`S6`)**, whereas `FULL ORGANISM MAP v2.0.webp` bundled `S4+S6` under `SIG-5` and put `SRT-1` on `SIG-6`. The canonical `S0–S10` path locks **`SIG-5 = ExecutionGraph Plan (S4)`**, **`SIG-6 = Execution Completed (S6)`**, and **`SIG-7 = Memory Commit / Active Memory (S8)`**, with `SRT-1` signing its own `SRTReport` / `MissionReflectionRecord` linked to `SIG-6`.

---

## 3. Forensic Visual Audit of All 31 Blueprint Charts (`06_blueprint_charts/`)

Every single one of the **31 `.webp` blueprints** was visually inspected box-by-box and arrow-by-arrow. Here is their authoritative classification so stale or conflicting charts never poison future code:

### A. Formally Superseded Charts (2 of 31 — DO NOT Build From These Images)
1. **`SRT1 ENFORCEMENT SYSTEM.webp`** — **Superseded by RATIFIED `CB-001` (`SRT-1.blueprint.md`).** The chart depicts SRT-1 as a supreme cross-layer *enforcer* with hard halt/block authority and stops at `S9`. **Canonical truth:** SRT-1 is the reflective continuity, drift-detection, reclamation, and false-completion organ; real-time cognitive oversight is **MCO**; live constitutional enforcement is **Governance (`H01`) + Sovereign Defense (`OSP / SPD / SPDI / SSIU / Guardian`)**.
2. **`ACES RM AND DATACRAFT.webp`** — **Superseded by RATIFIED `CB-002` (`ACES_RM_AND_DATACRAFT.blueprint.md`) & `REC-03`.** The chart calls ACES RM an expansion engine and depicts it ingesting raw external APIs. **Canonical truth:** ACES RM performs **canonical structuring only** (strictly downstream of SION→SeedFlow→SeedLink→Validation); **DataCraft** performs **regeneration and synthetic expansion** (alternative to fine-tuning).

### B. V1 → V2 Visual Pairs (4 Pairs = 8 of 31 — Exact Reconciliation)
| Pair | Visual Diff & Canonical Ruling |
|---|---|
| **`SCIA ORIGINAL SEED PROTOCOL - SOVEREIGN DEFENSE SYSTEM` V1 vs V2** | **CRITICAL:** V2 is **not** a pure superset of V1. V2 fixes the `SIGNI LAW` typo, adds the 8-step `Signature Defense Flow Chain`, 5 `Defense Principles`, and the `SSIU Final Vow`, **but deleted V1's Part B Organism Overlay** (4 global governance overlays across the 6-organ spine) and **5 Defense Response Tiers (Monitoring → Containment)**. **Canonical rule: Merge V1 Part B + Tiers 1–5 with V2's Law/Principles/Vow.** Also **fix the broken visual arrow** present in *both* V1 & V2 where `SAFE PATH → PASS TO RUNTIME` visually feeds into Guardian/SSIU (Safe Path must bypass countermeasures). |
| **`SCIA FULL ORGANISM MAP` V1 vs `v2.0`** | V1 is an early conceptual radial diagram (`Accord Intelligence`, `SeedMarket`, `Sentient Intelligence Oversight Node`). **`v2.0`** upgrades to the deterministic 6-section spine, `SIG-0..SIG-7`, `SOVEREIGN` vs `LLM ASSISTED` modes, `Griot Wisdom`, 8-stage Metacognitive Engine, 6-way Growth Path, and Architectural Evolution Branch. Use **`v2.0`** for orientation (Discovery Only). |
| **`SCIA ORGANISM MAP (FULL SYSTEM)` V1 vs V2** | V1 omitted the Memory System completely from Panel 1 and had broken lettering (`A–M`, missing `H`). **V2** repairs this cleanly (`1–13` organs including `8. Memory System`), keeps the 11-step traversal + Enforced Execution Authorization Gate + 4 Deployment Modes (`Native`, `Overlay`, `Standalone`, `Composed`). Use **V2** (Discovery Only). |
| **`SCIA - THE LIVING INTELLIGENCE ECOSYSTEM` V1 vs V2** | Micro-revision: V2 de-centers LLMs (`"any model, tool, or system"`, `"PROVIDERS (EXAMPLERS)"`) and fixes typos. Note both omit the S5 Authorization Gate on their bottom 11-step spine — defer to `SCIA STATE MACHINE.webp` where S5 is mandatory. |
| **`SCIA ECOSYSTEM ARCHITECTURE` V1 vs V2** | **Earlier generational branch (May 17, 2025):** Expands SCIA as *"Sovereign Cognitive Intelligence Architecture"*, declares **`NON-DISTRIBUTED`**, puts `ExecutionGraph` at Layer VIII as post-hoc observability only, and includes `EEP (Emotional Equilibrium Protocol)` (`23 → 34` modules). **Historical reference only** (note: ironically the only early chart that already placed `SRT-1` properly as a Reflection System in Memory & Continuity). |

### C. Core Operational & Organ Charts (19 of 31 — Verified High-Signal Findings)
- **Zero LLMs Inside SeedFlow (100% Visually Confirmed):** Across **all 31 charts**, **zero** charts place an LLM inside SeedFlow. `SEEDFLOW - COGNITIVE STRUCTURING ENGINE.webp` (`CB-004` Ratified) is purely 3 deterministic phases (`UCS` → `VRM` → `ERI`) with 3 closed threshold loops (`Ambiguity`, `Truth`, `Risk`). `LLM INTERFACE - AGNOSTIC INTELLIGENCE LAYER.webp` explicitly places **`SeedFlow (P1–P3)` BEFORE the LLM Interface Gate** and **`Return Filter (8 SRT-1 gates) + SeedFlow (P3)` AFTER the external LLM**, with the hard banner: **`LLM IS NOT THE BRAIN. NO MEMORY OF SCIA.`**
- **`SCIA STATE MACHINE.webp` & `SCIA EXECUTION AUTHORITY MODEL.webp`:** Confirm 11 strict linear states (`S0–S10`, zero forward skipping), `A0–A4` authority classes, 3 mandatory `S5` checks (`Risk`, `Policy`, `Signature`), 3 `S5` failure outcomes (`Hard Stop`, `Replan → S4`, `Escalation → Human`), and recovery loops for `S1–S4`, `S6–S8`. *(Note: `ExecutionLease` / `MergeLease` come from OSP v1.0 §15, not drawn on the earlier visual chart.)*
- **`SCIA HARNESS SECTION MAP (THE SIX SECTIONS).webp` & `SCIA RUNTIME ORGANISM.webp`:** Codify **The Law of Separation** (`System A Runtime` ≠ `System B Metacognitive Growth`) and **The Law of Connection** (every transfer signed, SRT-1 validated, logged, authorized).
- **`SCION - EXECUTION BLUEPRINT (FOCUS BUILD).webp`:** Early pre-Body focus build (misspelled `SCION`, visually put Authorization Gate before Plan and ExecutionGraph after Execution). Reconciled under **SION-as-Body (`REC-01`/`REC-02`)**: canonical spelling **`SION`**, strict order **`S4 Plan → S5 Authorization Gate → S6 Execution → S7/S8 Trace/Reflection/Memory`**, while preserving all 5 core invariants (`Intent First · Permission Always · Signed Always · Trace Everything · Return Always` + SION never self-authorizes).
- **`SEEDLINK`, `UIE`, `PERSONASWARM`, `APC`, `EXECUTIONGRAPH`, `EXECUTION SYSTEM`, `MEMORY + REGENERATION`, `METACOGNITIVE + AUTOPOIETIC`, `SSP`, `SYSTEM INTEGRITY LAYER`, `SCM`, `DOCTRINAL ARCHITECTURE MAP`:** All share the exact **4-Organ Intelligence DNA (`Ontology · Epistemology · Procedure · Reflexivity`)**, explicit **`SSP` 12-field JSON signature schema**, **4-layer Memory Pyramid (+ Griot Wisdom)**, **6 Metacognitive Data Stores**, **10-step APC 4-Dimension Validation Suite**, and **9-state Execution Lifecycle**. *(Visual bugs caught & logged so code never replicates them: duplicated `Integrity Gate` #9/#10 on System Integrity Layer; skipped step #7 on PersonaSwarm; duplicate #4 on Execution System; `Execution Authority (SS)` typo for `S5` on Memory chart; `SION` vs `SRT-1` key-issuance wording split on SSP chart.)*

---

## 4. Clean 5-Way Separation: SeedFlow vs. SeedLink vs. MI/MKH/MIKH vs. Expert Runtime vs. Execution

This is the core cognitive engine inside SION's body — zero overlap, zero collapse:

| Organ / Layer | Core Question Answered | Canonical Mechanics | Strictly Does NOT Do |
|---|---|---|---|
| **SeedFlow (`S1` / `H03`)** | *"What is this mission, what does it mean, and what does it require?"* | **43 deterministic zero-LLM processors** (`SF-01..13` Phase 1 Understand → `UCS`; `SF-14..30` Phase 2 Reason → `VRM`; `SF-31..43` Phase 3A Prepare/Validate → `ERI` + Mission Intelligence Profile + 43 content-addressed receipts). No raw input bypasses it. | Never calls an LLM inside its 3 phases; never selects/creates modules; never becomes the domain expert; never executes actions. |
| **MI / MKH / MIKH** (`08_construction_standards/`) | *"What reusable specialized competence do we possess?"* | **MI (26 sec):** Compiled cognitive capability (ontology, epistemology, inference, judgment, reflexivity). **MKH (29 sec):** Compiled operational know-how (4-organ method orchestration, procedures, recovery, stop conditions). **MIKH (26 sec nested inside 79-section canonical standard, `REC-05`):** Coupled reasoning–action–feedback system where MI judgments drive MKH actions and MKH outcomes update MI. Provenance states: `FRAMEWORK_REQUIRED`, `COMPETENCE_INFERRED`, `SOURCE_GROUNDED`, `MODEL_CONSTRUCTED`, `EXTERNALLY_VERIFIED`, `PERFORMANCE_TESTED`, `CERTIFIED`. | Competence only — **never execution authority**. Never claims professional licenses or bypasses S5. |
| **SeedLink (`S2` / `H06`)** + **Auto MIKH Constructor** + **CSS Registry (`H05`)** | *"What competence meets this mission's requirements — or what new MIKH must be constructed?"* | Operates in strict **`REUSE → COMPOSE → CONSTRUCT`** order: (1) Reuse persisted certified `MIKH`; (2) Compose existing `MI + MKH + MIKH`; (3) **Auto MIKH Constructor (replaces legacy APC):** Construct new dual-standard `MI/MKH/MIKH` directly from the construction framework (`v2` nested inside 79-section, `REC-05`) and the mission's needs/assumptions (using 1,580+ atomic CSS bank assets as optional grounding/enrichment reservoir) + 4-Organ DNA extraction + anti-correlation checks → `CSE` / `SeedLinkExecutionStack` (`SIG-3`). Constructed modules persist through governed admission (`GENERATED → … → ACTIVE`). | Never runs throwaway persona roleplay; never executes plans; never silently promotes unvalidated modules to `ACTIVE`. |
| **Expert Runtime (`S3` / `H07`)** | *"How do we realize that competence for this specific mission?"* | **SION as Expert Team + BIONETIKS (37 Agents: Pulse + BIO-01..BIO-36)** — BIONETIKS replaces legacy PersonaSwarm while keeping the **exact same `H07` boundary**. SION deliberates, synthesizes, and verifies using SeedLink's `MIKH` stack and employs read-only BIONETIKS agents as needed → `UnifiedIntelligencePackage (UIP)` (`SIG-4`). | Never skips SeedLink's validated `MIKH`/CSE stack; never modifies BIONETIKS genomes; never self-authorizes execution. |
| **ExecutionGraph (`S4`) → S5 Gate (`H01`) → Executor (`S6` / `H08`)** | *"What is the plan, is it lawful/authorized, and what actually happened?"* | `S4`: Risk-tagged DAG with mandatory rollback on High/Medium steps (`SIG-5`). `S5`: Constitutional + Sovereign Defense (`B01–B09`) + Risk/Policy/Sig + Human Approval (`A3`/`A4`/`High`/`Critical`) → scoped `ExecutionLease`. `S6`: SION Executor dispatches `ToolInvoker` / `ToolChain` (4-check boundary guard) → verified `ExecutionOutcomePackage` (`SIG-6`) → User Delivery. | `S6` is **unreachable** without a valid S5 `ExecutionLease` bound to the signed `S4` plan. |

---

## 5. Honest Codebase Reality Check (What Works vs. What Is Broken or Divergent)

Your ecosystem currently spans **three code surfaces** that must not be confused:

1. **`SION-GitHub/sion_core/` (BUILT & VERIFIED — Current Sovereign Foundation, HEAD `18f6aa9`)**
   - **Stages B01–B09 COMPLETE & RED-TEAM HARDENED:** Machine-readable OSP v1.0 doctrine, OSC-001..012, OSP-INV-001..008, closure-encapsulated Ed25519 organ-isolated signing (`SIG-0`..`SIG-N`), read-only `MappingProxyType` registries, semantic contract verification (`OSP §20.5/§20.6`), dual-mirror signed `AppendOnlyEvidenceLedger`, live **SPD (`SPD-F01..07`) + 11-field Moral Genome (`MG-001..006`) + CTP**, live **SPDI-A001 + SeedShield + 9 defensive protocols**, live **SSIU L0–L4 defense-only + SwarmLock + Intent Mirror/Origin Drift**, live **Guardian 7-state + Safe Non-Operation + R2P2 + single-use post-containment `HumanSovereignUnlockAuthority`**, `ExecutionLease` / `MergeLease`, and 4-check S6 boundary guard.
   - **Verified Evidence:** **76/76 tests PASS** (28 genome compliance + 25 `OSP-T001..T024` + 13 B06–B09 + 10 adversarial red-team) + **16/16 `00_genome` verifier gates PASS**.
   - **Honest Standing:** **`OSP-C1`** (`OSP-C2..C5` strictly withheld until B10–B12 harnesses, locked organs, and product boundaries are integrated).

2. **`scia-reconstruction-branch/scia/` (Frozen 2026-07-19..20, `A08` Surface — High Reference Value)**
   - **98 canonical files, 75/75 canonical tests passing:** Proved a clean zero-LLM deterministic loop (`Original Seed → SION confirm → SeedFlow 13/17/13 with 43 receipts → read-only CSS `.skill` adapter → SeedLink → deterministic PersonaSwarm → ExecutionGraph → Governance/S5 → BoundaryGate → disabled-by-default ToolChain → SQLite WAL S8 → PostRuntimeHandoff`) + 40 contracts + Amendment 1 dual-attribution Seed Signature.
   - **Gaps / Drift vs. SION 2026-12-13:** Uses the older pre-Body `M00` SION model (no S3 Expert Team, no BIONETIKS, no `MI/MKH/MIKH` creation), heuristic-only SPDI/SSIU adapter (superseded by our real `sion_core/` B01–B09!), structural-only SeedFlow truth, unwired `S9/S10`, and no adaptive S0 Q&A loop.

3. **`THE-SEED/scia_isolated/` (SAP-1 Audit = `12/100` — DO NOT Port Blindly)**
   - **Why it failed SAP-1:** 4 competing master spines, 2 incompatible handoff contract chains, 9+ forgeable SHA-256 signature engines, allow-by-default `constitution_contract.py`, `constitution.py` still encoding the obsolete 2026-03-28 LOW-authority subordinate SION (`SION_ENFORCEMENT_CONTRADICTION.md`), 6 routes to unauthorized execution, SPDI failures only logged + derivable lockdown code, write-only memory hardcoding `validated=True`, templated SeedFlow/SeedLink/PersonaSwarm stubs, and 149 SHA-256 duplicate file groups.
   - **Conforming Siblings Worth Integrating Directly (Not Legacy `scia_isolated/`):**
     - `SeedClassIntelligence/SRT1` (108 tests — conforms to ratified `CB-001`)
     - `aces_datacraft/` (185/186 tests — conforms to ratified `CB-002`)
     - `modular_intelligence/` (116/120 tests — `MI/MKH/MIKH` FORGE builder)
     - `CSSRegistry` (`css_registry.py` — closest to spec, needs minor fixes)
     - `SeedClassIntelligence/BIONETIKS` (external read-only 37-agent team via S3 adapter)

---

## 6. Master Conflict Ledger: Already Resolved vs. 6 Decisions Needing Your Gavel

### Already Resolved by Your Ratified Rulings (Locked In)
- **SION-as-Body vs. SCIA Independence** → Resolved by **`REC-01` & `REC-02`** (Containment ≠ Subordination; 4 organ firewalls `FW-01..FW-04`).
- **ACES RM vs. DataCraft** → Resolved by **`CB-002` & `REC-03`** (ACES RM = `S9` structuring; DataCraft = regeneration + synthetic expansion).
- **Live Delivery vs. Offline Evolution** → Resolved by **`REC-04`** (`S0→S6` live delivery + `finally S7–S8`; `S9–S10` offline).
- **26-Section Master MIKH v2 vs. 79-Section Standard** → Resolved by **`REC-05`** (`79 = ID-01 + 25 MI + 28 MKH + 25 MIKH Integration`; `ID-01 + C-02..C-26` = 26-section v2).
- **SSIU Martial Doctrine vs. Defense-Only OSP** → Resolved by **`REC-07`** (Defense-Only Warrior Lock — already enforced in `sion_core/ssiu.py`).
- **SRT-1 Enforcer vs. Reflective Analyst** → Resolved by **`CB-001`** (SRT-1 = Reflection/Continuity/Drift/Reclamation; live enforcement = Governance + Sovereign Defense; live oversight = MCO).
- **SeedFlow LLM Involvement** → Resolved by **Founder Directive + `CB-004` + all 31 charts** (SeedFlow = 100% deterministic, **0 LLM** across all 43 processors; LLM strictly external via `LLM Interface` tap).
- **Canonical 43 SeedFlow Methodologies** → Resolved by the **3 full SeedFlow genome volumes** (`SF-01 Deep Intent Mapping` .. `SF-43 Failure Mode Analysis` — resolving the legacy conflict between `seedflow_three_phase_filter.skillset` and `domain: seedflow_executive`).

### Founder-Ratified Architectural Decisions (`G1`–`G6` — 2026-12-14)

| # | Decision | Ratified Canonical Ruling |
|---|---|---|
| **G1** | **Canonical Build Home & Clean-Room Strategy** | **LOCKED:** Build Stages B10–B12 cleanly inside `SION-GitHub` around the hardened `sion_core/` (B01–B09, 76/76 passing tests), adopting proven contract designs from `target_architecture/` + `scia/` A08 and integrating clean sibling packages (`SRT1`, `aces_datacraft`, `modular_intelligence`, `BIONETIKS`) without porting `scia_isolated/` technical debt. |
| **G2** | **MCO vs. SRT-1 vs. S10 Split (Forensically Verified Against Ratified `CB-001 §10`)** | **VERIFIED — ZERO CLASH:** `SRT-1.blueprint.md` §10 explicitly defines the exact separation: **`MCO` watches cognition in real time** (always-on L5 observer receiving `RuntimeObservationEvent`, flagging live drift/skipped checkpoints and sending correction markers to SRT-1 & Governance; cannot mutate state or rewrite verdicts); **`SRT-1` (`CB-001`) reflects across cognition, execution, and history** (post-execution / cross-thread continuity, reclamation, drift analysis, false-completion detection over immutable artifacts); **`S10` Evolution Engine** runs strictly offline (System B autopoietic growth governor via `Maturation Gate`). *(Verified against CB-001 §10; ready for final sign-off.)* |
| **G3** | **UIE vs. SeedLink + Auto MIKH Constructor** | **LOCKED:** **SeedLink (`S2` / `H06`)** owns live mission **`REUSE → COMPOSE → CONSTRUCT`** and absorbs an **Auto MIKH Constructor** — replacing legacy **Auto Persona Constructor (APC)**. When no existing `MIKH` fits, SeedLink constructs a new `MI / MKH / MIKH` from the construction framework (`v2` nested inside 79-section, `REC-05`) and the mission's needs/assumptions, persisting it through governed admission. **UIE** remains the upstream/offline knowledge-inheritance & licensing ingestion pipeline feeding the library. |
| **G4** | **BIONETIKS (37 Agents) Replacing PersonaSwarm at `S3`** | **LOCKED:** The **37 BIONETIKS agents** (`Pulse` + `BIO-01..BIO-36`, read-only Genome · MI · MKH · 79-section MIKH) **replace PersonaSwarm** at `S3` while preserving the **exact same `H07 Expert Runtime` boundary** (`SeedLinkExecutionStack` in → `UnifiedIntelligencePackage (UIP)` `SIG-4` out). SION acts as Expert Team using SeedLink's `MIKH` stack and employing BIONETIKS agents as needed. |
| **G5** | **Dual-Purpose Seed Signature — Original Seed Creator Attribution First** | **LOCKED:** **External / Primary Purpose:** Seed Signature exists foremost to guarantee **Original Seed Creator Attribution** — binding the human creator's identity, authorship, and lineage permanently alongside platform attestation across every idea, conversation, mission, `MIKH`, memory commit, output, and export so creator attribution is **never stripped or lost** (while maintaining zero private-key custody per Amendment 1: optional user cryptographic co-signing never blocks operation, and durable creator attribution metadata is ALWAYS preserved). **Internal Purpose:** Organ-isolated Ed25519 signing (`SIG-0`..`SIG-7` via `sion_core/crypto.py`) tracks tamper-evident internal architectural actions. |
| **G6** | **Reference Ingestion into `SION-GitHub`** | **LOCKED:** Ingest the 8 frozen `target_architecture/` authority specs + the 3 SeedFlow 43-methodology genome volumes into `10_canonical_references/` inside `SION-GitHub`, leaving `00_genome/`–`09_source_documents/` 100% untouched (preserving 16/16 genome verifier gates). |
