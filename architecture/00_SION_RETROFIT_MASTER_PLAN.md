# SION Retrofit Master Plan

**What this is:** the plan for retrofitting the existing SCIA work into SION. SION is the body, and SCIA is the indwelling intelligence, governed by the Original Seed Protocol. For every part, the plan records:
- where it sits in SION;
- which harness bounds it;
- which contracts cross its boundary;
- which authority document defines it;
- where its code lives today;
- what condition that code is in;
- what the retrofit does with it.

**Status:** PLANNING DRAFT, pending the creator's ratification. Nothing here has been built or changed in code.
**Creator:** William Darnell Jernigan IV — Patent USPTO #63/827,977. The architecture, the doctrine and every decision recorded here are the creator's.
**Date:** 2026-12-13. Code locations were verified on branch `claude/friendly-pascal-t86q52` the same day.

---

## Contents

0. How to read this plan
1. What the retrofit is, and what it is not
2. The layers of SION
3. The Placement Register: every component, its place, its code, its retrofit action
4. The Harness Register
5. The Contract Register
6. The Path Register (S0–S10), with harness, contract, signature and failure loop per stage
7. Proposed target file layout
8. Retrofit sequence (phases P0–P8)
9. Document and file index: where everything is
10. Open decisions

---

## 0. How to read this plan

**Order of authority** (highest first):

| Rank | Authority | Where |
|---|---|---|
| 1 | **Original Seed Protocol v1.0** ("foundational and mandatory") and **SION — The Righteous One** | `scia_isolated/constitution/source_documents/The_Original_Seed_Protocol_v1.0.pdf`, `…/SION_The_Righteous_One.pdf` |
| 2 | Ratified cognitive blueprints (CB-001 SRT-1, CB-002 ACES RM + DataCraft, CB-004 SeedFlow) and the blueprint charts | `scia_isolated/constitution/cognitive_blueprints/`, `scia_isolated/constitution/blueprints/` |
| 3 | Master Harness Spec 00 and the Governance Harness Authority Specification (H01) | `scia_isolated/constitution/harness_authority_specifications/` |
| 4 | The seven harness 00–30 serializations, HARNESS_01–10 (both marked candidate) | same folder; `scia_isolated/constitution/architecture_stabilization/harness_specifications/` |
| 5 | `SCIA_CONSTITUTION.md`, `SCIA_MASTER_ARCHITECTURE.md` | `scia_isolated/constitution/` |
| 6 | The creator's 2026-12-13 decisions and these planning documents | `SION/` |
| — | Code | **Evidence only, never authority.** |

**Retrofit action vocabulary** (used in every register):

| Action | Meaning |
|---|---|
| **KEEP** | Code exists and broadly matches its authority; small fixes only |
| **REBUILD** | Code exists but does not meet its authority; it gets rebuilt to the spec in place |
| **CONSOLIDATE** | Several implementations of the same thing are reduced to one canonical home |
| **UNIFY** | Two incompatible definitions of the same contract are reduced to one |
| **NEW** | The authority defines it and no code exists |
| **INTEGRATE** | A conforming implementation exists elsewhere (another folder or repository) and gets wired into SION |
| **RETIRE** | Legacy or superseded code leaves the live tree. Nothing is ever deleted from history, and every retirement needs the creator's approval. |
| **EXTERNAL** | It lives outside SION; SION reaches it only through a tap or a contract |
| **RECONCILE** | Two authority sources disagree, or an original source must be compared first; the creator decides |

**Code condition** comes from the SAP-1 audit (`SAP1_AUDIT/`) and the harness conformance report (`SAP1_AUDIT/slices/ALL_HARNESS_CONFORMANCE.md`). The existing code scores **12/100** on architectural fidelity.

---

## 1. What the retrofit is, and what it is not

**It is:**
1. **Placing every existing organ, harness and contract inside SION**, the body, as decided on 2026-12-13. Nothing changes except the containment.
2. **Bringing the code up to the authority documents:**
   - the Original Seed Protocol first;
   - then the blueprints;
   - then the harness specifications.
3. **Consolidating duplicate implementations into one home per component.**
4. **Building what the authorities define but the code lacks:**
   - the Original Seed constitutional core;
   - the Master and Governance harness objects;
   - their contracts;
   - ExecutionLease and MergeLease;
   - MCO;
   - Runtime Law.
5. **Wiring in the conforming implementations that already exist elsewhere:**
   - the SRT1 repository;
   - `aces_datacraft/`;
   - `modular_intelligence/`;
   - BIONETIKS, as the external team.

**It is not:**
- **No new architecture.** It invents no new organs, stages or laws. OSP §22.6: implementation "shall not independently redefine the existing 43-processor SeedFlow architecture, the Master and sub-harness system, established ACES RM responsibilities, the SeedLink architecture, or previously established contract semantics."
- **No change to authority documents.** It does not rewrite them; any conflict goes to the creator as a RECONCILE item.
- **No deletion of history.** RETIRE means leaving the live tree, with approval.

**The creator's decisions this plan implements (2026-12-13):**
1. SION is the body. SCIA is the indwelling intelligence. Containment is not subordination (REC-01).
2. Every organ inside SION keeps its own abilities and authority. Harnesses are locked boundaries; contracts are the only crossings.
3. SION carries the conversation: greeter (S0), expert team (S3), executor (S6).
4. SION creates MI · MKH · MIKH through SeedLink instead of searching. Order: REUSE → COMPOSE → CREATE. Built to both standards (v2 26-section nested inside the 79-section, REC-05). Created modules persist.
5. BIONETIKS is the external team SION employs as needed.
6. Human Co-Creation (SCM · CIM · Teams Mode) is an independent platform process outside SION.
7. LLMs and all external sources are outside SION. SION taps them. The LLM Interface gate stays inside SION as the tap.
8. ACES RM is S9 structuring only, per CB-002 (REC-03).
9. There are two loops (REC-04):
   - **Live loop:** S0→S6 delivers to the user, then S7–S8 commit in a `finally` block.
   - **Offline loop:** S9–S10 run separately.
10. Four firewalls separate formulating, approving, executing and auditing (REC-02, OSP §7.5).
11. SION's own Genome is SSGS-1.0, a separate repository with standing `OSP-C0` / `NOT_CERTIFIED`.

---

## 2. The layers of SION

```
 OUTSIDE SION ─ Human Co-Creation (platform) · BIONETIKS (employed team) · LLMs · tools · data
──────────────────────────────────────────────────────────────────────────────────────────────
 S I O N
 L0  ORIGINAL SEED PROTOCOL — doctrine · covenant · constitution · invariants · Moral Genome ·
     Original Seed Security · Execution Authority (ExecutionLease · MergeLease)
 L1  SOVEREIGN DEFENSE — SPD · SPDI (SPDI-A001) · SSIU · Guardian · SEEDSHIELD + defensive protocols
 L2  SYSTEM INTEGRITY LAYER — SRT1 Enforcement · Seed Signature · Policy & Constraint · Validation Gate
 L3  MASTER HARNESS — 9 runtime components · 7 canonical contracts · State Machine
 L4  THE PATH (S0–S10) — 8 sub-harnesses bounding the organs (§6)
 L5  ALWAYS-ON ORGANS — Governance · Security · Seed Signature · SRT-1 · Memory · MCO · Runtime Law
 L6  TAPS — Input Orchestration · LLM Interface gate · ToolInvoker / ToolChain + Tool Registry
 L7  OFFLINE METABOLISM — ACES RM · DataCraft · Evolution System
     SION GENOME (SSGS-1.0) — identity record for the whole body
```

---

## 3. The Placement Register

Paths are relative to the repository root `THE-SEED/` unless a repository is named. `file:line` points to the class definition.

### L0 — Original Seed Protocol

| # | Component | Authority | Code today | Condition today | Retrofit |
|---|---|---|---|---|---|
| R-01 | Original Seed Doctrine, Universal Covenant, Constitution (OSC-001–012), Invariants (OSP-INV-001–008) | OSP §01, §02, §07 | No machine-readable form. `scia_isolated/constitution/constitution.py:538` and `constitution_contract.py` predate OSP (2026-03-28) | The audit found `constitution_contract.py` allows by default: anything not on a 5-item list passes | **NEW** — OSP B01–B02 |
| R-02 | Moral Genome (MG-001–006) | OSP §03.3, §12 | None | — | **NEW** — OSP B06 |
| R-03 | Original Seed Security (constitutional decision: COMPLIANT · NON-COMPLIANT · INDETERMINATE · COMPROMISED · EMERGENCY) | OSP §02.4, §13 | None | — | **NEW** — OSP B05 |
| R-04 | Execution Authority, ExecutionLease, MergeLease | OSP §15, §20.2 | None found in THE-SEED, SRT1 or BIONETIKS | OSP calls them "existing" mechanisms, but their originals were not located | **RECONCILE** (find the original definitions), then **NEW** |

### L1 — Sovereign Defense

| # | Component | Authority | Code today | Condition today | Retrofit |
|---|---|---|---|---|---|
| R-05 | SPD — Spiritual Defense Layer | OSP §08 | None by name | — | **NEW** — OSP B06 |
| R-06 | SPDI — Seed Protocol Defense Initiative (SPDI-A001) | OSP §09; originals `scia_isolated/constitution/source_documents/SPDI_Protocol_A001.pdf`, `SCIA_PBR_v4.0.0_SPDI-A001_Protocol_Integration.pdf` | `scia_isolated/security/spdi_protocol.py:387` (SPDIProtocol) | Failed clearances are only logged (`harness/mission_runner.py:488-493`). The lockdown-release code is derived from a public constant (`spdi_protocol.py:576-579`). | **RECONCILE** with the originals, then **REBUILD** — OSP B07 |
| R-07 | SSIU — Seed Strategic Intelligence Unit | OSP §10; original `…/source_documents/SSIU_Warrior_Doctrine.pdf` | `scia_isolated/security/ssiu_defense_personas.py` (SSIUDefensePersona:58, SSIUDefenseSwarm:274) | Not audited in depth | **RECONCILE**, then **REBUILD** — OSP B08 |
| R-08 | Sovereign Defense 7-stage pipeline (Origin Authority → Law Engine → Intent Filter → Drift Detection → Guardian → Defense Engine → Signature & Lineage) | `blueprints/SCIA ORIGINAL SEED PROTOCOL - SOVEREIGN DEFENSE SYSTEM*.webp`; `scia_isolated/security/CLAUDE.md` | `scia_isolated/security/sovereign_defense_engine.py` (OriginAuthority:177, LawEngine:198, IntentFilter:327, DriftDetector:421, GuardianSystem:517, DefenseResponseEscalation:621, SignatureLineageEnforcement:725, SovereignDefensePipeline:778) | Exported from `security/__init__.py`, but no runtime caller found | **REBUILD** to OSP §08–11, §16, then wire in |
| R-09 | Guardian + Guardian Unlock (Observe → Validate → Restrict → Contain → Preserve → Review → Restore) | OSP §11 | GuardianSystem in `sovereign_defense_engine.py:517` | Not on any live path | **REBUILD** — OSP B09 |
| R-10 | SEEDSHIELD and defensive protocols: Intent Mirror · Origin Drift Sensor · R2P2 · Multi-Perspective Refraction · Conscience Tribunal · SwarmLock · Guardian Unlock · Spiritual Defense Replay | OSP §16 | Partly inside `sovereign_defense_engine.py` (IntentFilter, DriftDetector) | Not verified against OSP §16.3's per-protocol specification | **REBUILD** / **NEW**, one specification per protocol |

### L2 — System Integrity Layer

| # | Component | Authority | Code today | Condition today | Retrofit |
|---|---|---|---|---|---|
| R-11 | Integrity Layer and its 4 sub-engines (SRT1 Enforcement · Seed Signature · Policy & Constraint · Validation Gate); 10 integrity gates | `blueprints/SYSTEM INTEGRITY LAYER.webp`; `scia_isolated/integrity_domain/CLAUDE.md` | `scia_isolated/integrity_domain/integrity_layer.py:50` (IntegrityLayer); `integrity_engines.py` (IntegrityGates:44, PolicyConstraintEngine:133, ValidationGateEngine:173); `constitution_enforcement_bridge.py` | No runtime caller of IntegrityLayer found | **REBUILD** and wire in |
| R-12 | Seed Signature Protocol (one chain SIG-0 → SIG-N; asymmetric signatures; 8 enforcement rules) | `blueprints/SEED SIGNATURE PROTOCOL (SSP).webp`; `scia_isolated/security/CLAUDE.md`; OSP §14 | `scia_isolated/security/signature_chain_engine.py:72`, `signature_chain.py`, `seed_signature_engine.py:128`, plus 6 more implementations | Unkeyed SHA-256; signatures forged in tests; one mission makes 3–4 separate roots; 3 of 15 `.seed-signatures` hashes are stale | **CONSOLIDATE** to one engine, **REBUILD** with protected keys (OSP §14.5) — OSP B04 |
| R-13 | Lineage Index | Memory blueprint (Constitution §8); OSP §14.4 | `scia_isolated/security/lineage_index.py:87`; `memory/` `lineage_index.json` store; at least 5 separate notions | Write-only; not connected | **CONSOLIDATE** — OSP B04 |

### L3 — Master Harness and State Machine

| # | Component | Authority | Code today | Condition today | Retrofit |
|---|---|---|---|---|---|
| R-14 | Master Harness (9 components, 7 contracts, runtime stages) | `harness_authority_specifications/SCIA Master Harness Authority Specification.md` (Spec 00); `HARNESS_01_MASTER.md`; `SYSTEM_RECONCILIATION.md` | Four competing spines:<br>• `scia_isolated/core_architecture/state_machine/state_machine_driver.py:150`<br>• `scia_isolated/harness/mission_traverse.py:115`<br>• `scia_isolated/harness/mission_runner.py:113` + `sion_orchestrator.py:270`<br>• `scia_isolated/harness/orchestration/orchestration_engine.py:150` + `session_engine/session_engine.py:106` + `artifact_layer/artifact_layer.py:74` | None implements Spec 00. `sion_orchestrator.py` fails to import (`IntentLock` missing). No entry point calls any spine. | **CONSOLIDATE** into one Master Harness (decision D2) + **NEW** Spec 00 contracts |
| R-15 | State Machine S0–S10 (signs and tracks every transition) | `blueprints/SCIA STATE MACHINE.webp`; Constitution "Canonical Runtime Sequence" | `state_machine_driver.py` | Records S0–S3 as passed before checking them; accepted an S6→S1 move with no loop contract | **REBUILD** inside the Master Harness |

### L4 — The path: organs and their sub-harnesses

| # | Stage / organ | Authority | Code today | Condition today | Retrofit |
|---|---|---|---|---|---|
| R-16 | **Governance Harness** (entry · registry · execution · memory checkpoints) | `GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md` (H01); `GOVERNANCE_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_02_GOVERNANCE.md` | Fragments:<br>• `scia_isolated/harness/boundary_gate.py:139`<br>• `scia_isolated/constitution/constitution_contract.py`<br>• `scia_isolated/harness/sovereignty_controls/sovereignty_controls.py:73` (never called)<br>• `scia_isolated/security/s5_gate_engine.py:239` | About 10–15% of H01. Allows by default; fails open; `BoundaryGate` passed `rm -rf /` | **NEW** harness object, rebuilt from the fragments |
| R-17 | **S0 Greeter · Q&A · Intent Lock** (SION) | `cognitive_blueprints/SION.blueprint.md`; `INTAKE_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_03_INTAKE.md`; OSP §05.3 | `scia_isolated/core_architecture/sion/sion_engine.py:92`; `core_architecture/sion/intent_lock.py` (OrchestratedInput:42, CognitiveHandoffPackage:199); `scia_isolated/harness/intake_gate/intake_gate.py:171` (unreachable) | Builds the six-part packet in the right order. No Q&A or clarify loop. Destructive input is allowed to execute at intake. | **REBUILD** — add the greeter Q&A loop and OSP origin preservation (§14.2) |
| R-18 | **S1 SeedFlow** (43 methodologies, P1–P3) | `cognitive_blueprints/SEEDFLOW.blueprint.md` (ratified CB-004); `SEEDFLOW_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_04_SEEDFLOW.md` | `scia_isolated/core_architecture/seedflow/seedflow_organ.py:132`; `seedflow_phase_executor.py:88`; 6 implementations in total | Refuses raw input (good). Templated reasoning; fixed truth scores; hard-codes "ethical_clearance: approved" | **CONSOLIDATE** to SeedFlowOrgan; **REBUILD** placeholders as real methodology execution |
| R-19 | **Handoff / Package** (validate and freeze every package) | `HANDOFF_PACKAGE_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_05_HANDOFF_PACKAGE.md` | Package types in `core_architecture/*/types.py`; `scia_isolated/harness/contract_validator.py:445` | Two incompatible package chains; the live runner passes plain dicts; four of the eight types are unsigned | **UNIFY** (see §5) + **NEW** harness object |
| R-20 | **S2 SeedLink**: REUSE → COMPOSE → CREATE MI · MKH · MIKH | `cognitive_blueprints/SEEDLINK.blueprint.md` (pending); `SEEDLINK_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_07_SEEDLINK.md`; Modular Intelligence Construction Framework §XXI–XXII; Master MIKH v2 + Revision v1; 79-section standard | Selection: `scia_isolated/core_architecture/seedlink/dna_engine.py:119`, `dna.py:459` (CoupledStackEntry), `execution_stack.py:80`; UIE `core_architecture/uie/engine.py:156`. Module construction: `modular_intelligence/` (`mic/`, `master_mikh/root_cause_analysis/`, `tools/build_master_mikh.py`) | Selection is word overlap; anti-correlation is never called; fit is clamped to 1.0. `modular_intelligence` is built under FORGE (116/120 tests) with the RCA pilot awaiting creator review. | **REBUILD** SeedLink around REUSE → COMPOSE → CREATE; **INTEGRATE** `modular_intelligence` as the module construction and registry engine |
| R-21 | **CSS Registry** (511 methodologies, 1,069 personas) | `CSS_REGISTRY_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_06_CSS_REGISTRY.md` | `scia_isolated/intelligence_banks/cognitive_skills/registry/css_registry.py:473`; SkillRecord `:48`; `semantic_index.py:127` | Closest to spec. Semantic layer needs numpy; the registry JSONs are never read; one broken persona file loads as a persona | **KEEP** + fixes |
| R-22 | **S3 SION as the expert team** (+ BIONETIKS as needed) | `cognitive_blueprints/PERSONASWARM.blueprint.md` (pending); `EXPERT_RUNTIME_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_08_EXPERT_RUNTIME.md`; creator decision 2026-12-13 | `scia_isolated/core_architecture/persona_swarm/swarm_engine.py:449`; `swarm.py:536` (UIP); `apc_lifecycle.py:332`; PACE `core_architecture/pace/pace_engine.py:95` | Reasoning is one template sentence per stage; UIP unsigned (no SIG-4); APC gates unwired | **REBUILD** + **NEW** Bionetiks employment adapter |
| R-23 | **S4 ExecutionGraph** (plan · risk · rollback; SIG-5) | `blueprints/EXECUTIONGRAPH.webp`; Constitution §5; `HARNESS_09_EXECUTIONGRAPH.md` | `scia_isolated/core_architecture/execution_graph/graph_engine.py:147`; `graph.py:435` (ExecutionPlanPackage); legacy recorder `scia_isolated/security/execution_graph.py` | Validation can never fail; the signature covers node IDs only; the plan is not bound to execution | **REBUILD**; **RETIRE** the legacy recorder (approval) |
| R-24 | **S5 Authorization Gate** (risk · policy · signature + human approval + ExecutionLease) | `blueprints/SCIA STATE MACHINE.webp`; `blueprints/SCIA EXECUTION AUTHORITY MODEL.webp`; OSP §15, §18.3 | `scia_isolated/security/s5_gate_engine.py:239`; `s5_authorization_gate.py:148` (GateDecision) | Sees plan risk only; "uncertainty" and scope are hard-coded; a destructive request passed | **REBUILD** to the OSP §18.3 decision matrix + ExecutionLease |
| R-25 | **S6 SION as executor** → ToolInvoker / ToolChain / Tool Registry | `cognitive_blueprints/SION.blueprint.md`; Constitution §6; `EXECUTION_CONTINUITY_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_10_EXECUTION.md`; OSP §15.5, §22.4 | `scia_isolated/core_architecture/sion/sion_execution_engine.py:96`; `sion_execution_data.py` (ApprovedExecutionContract:80, ScionExecutionPlan:140, ExecutionOutcomePackage:195, ScionResponse:222); `scia_isolated/tool_ecosystem/execution_engine.py` (ToolRegistry:129, ToolInvoker:190, ToolChain:381, ExecutionSystem:615); duplicate `scia_isolated/world_actions/world_actions_executor.py` (ToolInvoker:168, ToolChain:468, WorldActionsExecutor:510) | Signs its own contract; a forged contract runs; no human approval; WorldActions is not a sandbox; timeouts ignored | **CONSOLIDATE** to `tool_ecosystem`; **REBUILD** so S6 is reachable only with a valid lease bound to the signed plan |
| R-26 | Delivery (part of S6) | OSP §05.3 "Delivery" | `scia_isolated/core_architecture/output/output_engine.py:92` | Fails to import (`scia.*`); the output bridge fills in made-up provenance | **CONSOLIDATE** into S6 delivery |
| R-27 | **S7 SRT-1** (continuity · drift · reflection · reclamation) | `cognitive_blueprints/SRT-1.blueprint.md` (ratified CB-001); **SRT1 repository** (Master Build Specification V1.0); OSP §03.6 | In THE-SEED: `scia_isolated/security/srt1_engine.py:163` (the superseded enforcer design); `scia_isolated/core_architecture/srt1_reflection/engine.py:87`; `scia_isolated/memory/srt.py`; `scia_isolated/core_architecture/reflection/reflection_engine.py:95`. Product line: root `srt1.py`, `scia_isolated/security/srt1.py`, `srt1_code_indexer_v2-2.0.0-py3-none-any.whl`. **Conforming implementation: `SeedClassIntelligence/SRT1`** (`srt1/` package; 108 tests run, 1 skipped) | The in-tree "SRT-1" follows the retired enforcer model | **INTEGRATE** the SRT1 repository as SION's SRT-1 (decision D4); **RETIRE** the superseded in-tree engines (approval) |
| R-28 | **S8 Memory** (Reflex · Regenerative · Lineage · Signature Anchor) | Memory blueprint (Constitution §8; `blueprints/SCIA MEMORY AND REGENERATION SYSTEM.webp`); `scia_isolated/memory/CLAUDE.md` | `scia_isolated/memory/memory_engine.py:109`; `memory_data.py:294` (JsonRecordStore); `scia_isolated/harness/memory_processor.py:56`; `memory/reflex_memory.py:23`; `memory/regenerative_memory.py:26`; duplicates in `memory/seed_memory_system.py.py` | Write-only (never read back); `validated=True` hard-coded; no locking; a corrupt file gets overwritten | **REBUILD**: real validation, read-back (pre-run and mid-run injection), commit in `finally`, locking |
| R-29 | **S9 ACES RM → DataCraft** (offline) | `cognitive_blueprints/ACES_RM_AND_DATACRAFT.blueprint.md` (ratified CB-002) | **Conforming:** `aces_datacraft/` (`aces_rm/structuring/engine.py:70`, `datacraft/regeneration/engine.py:35`, `contracts/models.py`; 185 of 186 tests pass). **Legacy byte-copies:** `scia_isolated/aces_rm/`, `scia_isolated/datacraft/` | Nothing in SCIA calls `aces_datacraft`; the legacy copies follow the superseded design | **INTEGRATE** `aces_datacraft`; **RETIRE** the legacy copies (approval) |
| R-30 | Post-runtime regeneration trigger | CB-002 §5, §9 | `scia_isolated/post_runtime_regeneration/post_runtime_regeneration_orchestrator.py:99` | Stub: marks 4 jobs "completed" with no work | **REBUILD** as the offline loop's trigger |
| R-31 | **S10 Evolution System** (offline growth governor) | `blueprints/SCIA METACOGNITIVE AND AUTOPOIETIC ENGINE.webp`; `scia_isolated/cognitive_reconstitution/CLAUDE.md` | `scia_isolated/cognitive_reconstitution/reconstitution_engine.py:130`; `scia_isolated/genesis/metacognitive_autopoietic_engine.py:73`; `scia_isolated/recursive_learning/` | Never reached; Genesis returns a fixed gap | **REBUILD** offline |

### L5 — Always-on organs not already listed

| # | Component | Authority | Code today | Retrofit |
|---|---|---|---|---|
| R-32 | MCO (Metacognitive Oversight) | Spec 00 §00.11; CB-001 §10 | None | **NEW** |
| R-33 | Runtime Law | H01 §C.4; Spec 00 §00.11 | None dedicated | **NEW**, from OSP §07 operational rules |
| R-34 | Security System (inside Governance) | H01 §C.6; Spec 00 §00.11 | None dedicated | **NEW** |

### L6 — Taps

| # | Tap | Authority | Code today | Condition | Retrofit |
|---|---|---|---|---|---|
| R-35 | Input Orchestration (User · System · SCM · External) | SION blueprint; Constitution §1 | `core_architecture/sion/intent_lock.py:42` (OrchestratedInput); `scia_isolated/interfaces/universal_natural_interface.py` (UniversalNaturalConversationInterface:579) | The interface simulates SeedFlow and SeedLink | **REBUILD** into the S0 greeter |
| R-36 | LLM Interface gate (Gate → Prompt → Routing → [model] → Return Filter with 8 gates) | `blueprints/LLM INTERFACE - AGNOSTIC INTELLIGENCE LAYER.webp`; Constitution §13; OSP §06.4 | `scia_isolated/interfaces/llm_interface_engine.py:336` (+ PolicyGate:259, IntegrityGate:272); `llm_interface_data.py`; `llm_interface.py` | `llm_interface.py` fails to import; the engine has only a mock connector | **REBUILD** |
| R-37 | Tool taps | = R-25 | | | |

### Outside SION

| # | Component | Where | Contract into SION | Retrofit |
|---|---|---|---|---|
| R-38 | BIONETIKS (Pulse + BIO-01..BIO-36, each with Genome · MI · MKH · MIKH) | `SeedClassIntelligence/BIONETIKS` | Employment contract at S3 (to be defined) | **EXTERNAL** + **NEW** adapter |
| R-39 | Human Co-Creation (SCM · CIM · Teams Mode) | Code today inside the SION tree: `scia_isolated/scm/` (ScmEngine `scm_engine.py:123`, SeedCoCreationMode `seed_co_creation_mode.py:67`, ConversationIdeationMode `conversation_ideation_mode.py:167`). Teams Mode has no code. | SCM Input → Input Orchestration | **EXTERNAL**: move out of the SION boundary to the platform (decision D5) |
| R-40 | LLM providers, tools and services, data | External | Through taps R-35, R-36 and R-25 | **EXTERNAL** |
| R-41 | SION Genome (SSGS-1.0) | Repository `SION-Sovereign-Genome` (not yet shared with this session) | Identity record; verifier and tests | **EXTERNAL** repository; THE-SEED references it |
| R-42 | SeedReflections (consumer archive and workspace platform) | Named in the Genome README; not in this session | — | **EXTERNAL** |

### Legacy and duplicate trees

| # | What | Where | Condition | Retrofit |
|---|---|---|---|---|
| R-43 | Legacy `scia/` tree | `scia/` (107 .py) | `scia_isolated` still imports it (57 files, 214 import lines); 71 byte-identical copies | **CONSOLIDATE** into the canonical tree (decision D1) |
| R-44 | Root-level legacy scripts and zips | 46 root `.py`; `*.zip`; `.whl` | Mostly dead; some imported by live code | **RETIRE** (approval) after D1 |
| R-45 | Archives | `_archive_phase0/`, `scia_isolated/_archive/` | Some live imports point here | Remove the live dependencies; archives stay |
| R-46 | Import-time writers | `scia_isolated/intelligence_banks/methodology_bank/_generators/assemble_510_bank.py:102-104`; `scia_isolated/constitution/architecture_stabilization/computational_foundation/evidence/back_half_probes/gen.py` | Write files when imported | **REBUILD** behind `__main__` guards |

---

## 4. The Harness Register

| Harness | Bounds | Authority files | Status of spec | Code today | Retrofit |
|---|---|---|---|---|---|
| **Master** | The whole body's order and hand-offs | `harness_authority_specifications/SCIA Master Harness Authority Specification.md` (+ identical-words variant `00_master_harness_authority_specification.md`); `architecture_stabilization/harness_specifications/HARNESS_01_MASTER.md`; `SYSTEM_RECONCILIATION.md` | Authority spec | 4 spines (R-14) | **CONSOLIDATE** + **NEW** |
| **Governance** | Permission at every checkpoint | `GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md` (H01, primary); `GOVERNANCE_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_02_GOVERNANCE.md` | Authority spec | Fragments (R-16) | **NEW** |
| **Intake** | S0 | `INTAKE_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_03_INTAKE.md` | Candidate | `sion_engine.py`, `intake_gate/` (R-17) | **REBUILD** |
| **SeedFlow Cognitive** | S1 | `SEEDFLOW_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_04_SEEDFLOW.md`; CB-004 | Candidate; organ ratified | `seedflow_organ.py` (R-18) | **REBUILD** |
| **Handoff / Package** | Every seam | `HANDOFF_PACKAGE_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_05_HANDOFF_PACKAGE.md` | Candidate | types + `contract_validator.py` (R-19) | **UNIFY** + **NEW** |
| **CSS Registry** | Registry access | `CSS_REGISTRY_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_06_CSS_REGISTRY.md` | Candidate | `css_registry.py` (R-21) | **KEEP** + fixes |
| **SeedLink Assembly** | S2 | `SEEDLINK_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_07_SEEDLINK.md` | Candidate | `dna_engine.py` + `modular_intelligence/` (R-20) | **REBUILD** + **INTEGRATE** |
| **Expert Runtime** | S3 | `EXPERT_RUNTIME_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_08_EXPERT_RUNTIME.md` | Candidate | `swarm_engine.py` (R-22) | **REBUILD** + **NEW** adapter |
| **Execution / Continuity** | S4–S6 + continuity hand-off | `EXECUTION_CONTINUITY_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_09_EXECUTIONGRAPH.md`; `HARNESS_10_EXECUTION.md` | Candidate | R-23 to R-26 | **REBUILD** + **CONSOLIDATE** |

All harness authority files are under `scia_isolated/constitution/harness_authority_specifications/` or `scia_isolated/constitution/architecture_stabilization/harness_specifications/`. Cross-harness open items are listed in `scia_isolated/constitution/architecture_stabilization/CROSS_HARNESS_OPEN_ITEMS_LEDGER.md`. The spec-by-spec conformance findings are in `SAP1_AUDIT/slices/ALL_HARNESS_CONFORMANCE.md`.

---

## 5. The Contract Register

"Code" is the class definition. "NONE" means no definition exists anywhere in the live tree.

### 5.1 Master Harness contracts (Spec 00 §00.12–00.18 and caller table)

| Contract | Purpose | Code | Retrofit |
|---|---|---|---|
| RuntimeRequestContract | Entry | NONE | **NEW** |
| HarnessActivationContract | Master → each harness | NONE | **NEW** |
| HarnessCompletionContract | Each harness → Master | NONE | **NEW** |
| RuntimeTransitionContract | Every stage change | NONE | **NEW** |
| RuntimeFailureContract | Failure routing | NONE | **NEW** |
| LoopReentryContract | Approved backward moves | NONE | **NEW** |
| RuntimeFinalizationContract | Close of runtime | NONE | **NEW** |
| RegistryAccessAuthorization | Master → CSS Registry | NONE | **NEW** |
| ArtifactPersistenceRequest | Persist governed artifacts | NONE | **NEW** |
| RuntimeLawEvaluationRequest | Consult Runtime Law | NONE | **NEW** |
| SecurityEvaluationContract | Verify operational boundary | NONE | **NEW** |
| RuntimeObservationEvent | Events to MCO | NONE | **NEW** |
| IntegrityViolationNotice | Integrity breach | NONE | **NEW** |

### 5.2 Governance contracts (H01 §E, §F, §B.5)

| Contract | Direction | Code | Retrofit |
|---|---|---|---|
| GovernanceEvaluationRequestContract | In | NONE | **NEW** |
| ProposedTransitionGovernanceContract | In | NONE | **NEW** |
| ExecutionGovernanceRequestContract | In | NONE | **NEW** |
| RegistryAdmissionGovernanceRequestContract | In | NONE | **NEW** |
| MemoryAdmissionGovernanceRequestContract | In | NONE | **NEW** |
| ConstitutionDecisionContract | Out | NONE | **NEW** |
| SovereigntyDecisionContract | Out | NONE (`sovereignty_controls/decision.py` holds a partial SovereigntyDecision) | **NEW** / **REBUILD** |
| HumanApprovalContract | Out | NONE | **NEW** |
| BoundaryDecisionContract | Out | NONE | **NEW** |
| GovernanceEscalationContract | Out | NONE | **NEW** |
| GovernanceViolationContract | Out | NONE | **NEW** |
| ApprovalStatusContract | Out | NONE | **NEW** |

### 5.3 Path and hand-off contracts (harness serializations)

| Contract | Producer → consumer | Code | Condition | Retrofit |
|---|---|---|---|---|
| CognitiveHandoffPackage (= Intent Seed Packet) | S0 → S1 | `scia_isolated/core_architecture/sion/intent_lock.py:199`; a second, incompatible version in `scia/core_architecture/sion/intent_lock.py:149` | Two schemas; chain 1 needs a field only the old one has | **UNIFY** |
| IntakeGateResult / IntakeClassificationResult | S0 | `scia_isolated/harness/intake_gate/` | Unreachable | **REBUILD** |
| ExecutionReadyIntent (with UCS, VRM) | S1 → S2 | `scia_isolated/core_architecture/seedflow/cognitive_structures.py:216`; a second, incompatible version in `scia_isolated/tool_ecosystem/execution_structures.py:241` | No converter; the execution-side one has no producer | **UNIFY** |
| EpistemologicalPackage | S1 | `scia_isolated/core_architecture/seedflow/frames.py:336` | Chain 1 | **UNIFY** |
| CoupledStackEntry (CSE) | S2 | `scia_isolated/core_architecture/seedlink/dna.py:459` | SIG-3 is a bare hash | **REBUILD** |
| SeedLinkExecutionStack (Active Intelligence Stack) | S2 → S3 | `scia_isolated/core_architecture/seedlink/execution_stack.py:80` | — | **REBUILD** |
| SeedLinkHandoffPackage | S2 | `scia_isolated/core_architecture/seedlink/stack.py:302` | Built only in `_archive/` | **UNIFY** |
| SkillRecord | CSS Registry | `…/registry/css_registry.py:48` | Works | **KEEP** |
| PaceHandoffPackage | S3 | `scia_isolated/core_architecture/pace/types.py:336` | Chain 1 | **UNIFY** |
| PersonaSwarmHandoffPackage | S3 | `scia_isolated/core_architecture/persona_swarm/types.py:311` (+ a `scia/` copy) | Two class objects | **UNIFY** |
| UnifiedIntelligencePackage (UIP) | S3 → S4 | `scia_isolated/core_architecture/persona_swarm/swarm.py:536` | No signature (SIG-4 missing) | **REBUILD** |
| ExecutionPlanPackage | S4 → S5 | `scia_isolated/core_architecture/execution_graph/graph.py:435` | Not bound to execution | **REBUILD** |
| GateDecision | S5 | `scia_isolated/security/s5_authorization_gate.py:148` | — | **REBUILD** |
| ApprovedExecutionContract | S5 → S6 | `scia_isolated/core_architecture/sion/sion_execution_data.py:80` | `is_valid` checks only that a key exists | **REBUILD** → replaced by ExecutionLease (§5.6) |
| ScionExecutionPlan | S6 | `sion_execution_data.py:140` | — | **REBUILD** |
| ChainStep / ChainExecutionResult | S6 | `scia_isolated/tool_ecosystem/execution_structures.py:328, 358` (+ a WorldActions duplicate) | — | **CONSOLIDATE** |
| ExecutionOutcomePackage | S6 → S7/S8 | `sion_execution_data.py:195` | SIG-6 on a separate chain | **REBUILD** |
| ScionResponse | S6 → user | `sion_execution_data.py:222` | — | **REBUILD** |
| OutputHandoffPackage | S6 delivery | `scia_isolated/core_architecture/output/types.py:297` | Fails to import | **UNIFY** |
| ReflectionHandoffPackage | S6 → S7 | `scia_isolated/core_architecture/reflection/types.py:273` | Fails to import | **UNIFY** |

### 5.4 SRT-1 contracts (CB-001 §12; SRT1 repository)

| Contract | Code | Retrofit |
|---|---|---|
| SRTRequest · SeedFinding · DriftFinding · SRTReport | NONE in THE-SEED | **INTEGRATE**: map onto the SRT1 repository's interface (`observe`, `get_state`, `get_context`, `reclaim`, `checkpoint`, `verify`, `close_session`) |
| SourceEvent · StateDelta · ContinuityEvent · ContinuityItem · Snapshot | SRT1 repository `srt1/models.py`, `state.py`, `store.py` | **INTEGRATE** |
| ChangeProposal · FileCell · Repo Sandbox (declared) | `scia_isolated/intelligence_banks/cognitive_skills/contracts/srt_1/*.contract.md` | No code reads them; **RECONCILE** against the SRT1 repository |

### 5.5 ACES RM + DataCraft contracts (CB-002 §8)

| Contract | Code | Retrofit |
|---|---|---|
| ValidatedIntelligencePackage | `aces_datacraft/contracts/models.py:50` (produced only by tests) | **INTEGRATE**: S8/S7 must become its producer |
| CanonicalIntelligenceObject | `aces_datacraft/contracts/models.py:70` | **INTEGRATE** |
| ACESRMJob · DataCraftSpecification · GeneratedIntelligenceAsset · RegenerationBatch | `aces_datacraft/contracts/` | **INTEGRATE** |

### 5.6 Original Seed Protocol contracts (OSP §20.2; common envelope §20.3)

All of these are **NONE** in code and **NEW** (OSP B03). Each carries the common envelope: `contract_id`, `contract_type`, `schema_version`, `origin_seed_id`, `correlation_id`, `parent_contract_id`, `issuer_component_id`, `constitution_version`, `policy_digest`, `issued_at`, `payload`, and `integrity{content_digest, signature_reference, signing_key_id}`.

| Contract | Responsibility |
|---|---|
| OriginalSeedEnvelope | Preserve originating input, identity and lineage |
| ConstitutionReference | Governing constitutional version |
| CovenantEvaluationRequest | Submit an operation for evaluation |
| CovenantDecision | Authenticated compliance finding (schema in OSP §20.4) |
| SpiritualAlignmentFinding | SPD results |
| MoralGenomeFinding | Applicable moral principles and findings |
| DefensiveAssessment | SSIU threat assessment |
| ProtectiveInterventionOrder | Guardian intervention |
| IntegrityAttestation | Integrity verification results |
| ExecutionLease | Execution authorization ("existing"; reconcile the original) |
| MergeLease | Integration authorization ("existing"; reconcile the original) |
| ExecutionReceipt | Actual execution and evidence |
| ViolationRecord | Evidence of a covenant violation |
| RecoveryAuthorization | Verified restoration |
| ProductComplianceManifest | Product-level controls and evidence |

**Contract rule (OSP §20.5):** a contract is not authoritative just because it has a valid-looking structure. The receiver verifies:
- schema;
- issuer;
- signature;
- authorization;
- version;
- lineage;
- its relationship to the actual operation.

### 5.7 Seed Signature record (SSP data model)

| Fields | Code | Retrofit |
|---|---|---|
| sig_id · entity_type · content_digest · parent_sig · author_id · timestamp_utc · srt1_ref · context · signature_value (asymmetric) · public_key_id · integrity_status · location; OSP §14.4 lineage fields | Partial in `scia_isolated/security/signature_chain.py` | **REBUILD** to the full model with protected keys |

---

## 6. The Path Register (S0–S10)

| State | Organ (inside SION) | Harness | Contract in | Contract out | Signature | Governance / OSP checkpoint | Failure loop |
|---|---|---|---|---|---|---|---|
| Entry | Governance | Governance | RuntimeRequestContract, OriginalSeedEnvelope | ConstitutionDecisionContract | — | Intake-entry; covenant evaluation | Deny, block or escalate |
| S0 | SION greeter · Q&A · intent lock | Intake | OriginalSeedEnvelope (origin preserved, OSP §14.2) | CognitiveHandoffPackage (Intent Seed Packet) | SIG-0, SIG-1 | — | Clarification loop |
| S1 | SeedFlow | SeedFlow Cognitive | CognitiveHandoffPackage | ExecutionReadyIntent | SIG-2 | — | Reprocess S1 |
| seam | Handoff / Package | Handoff / Package | each package | frozen package | — | — | Return to producer |
| S2 | SeedLink: REUSE → COMPOSE → CREATE | SeedLink Assembly + CSS Registry | ExecutionReadyIntent; RegistryAccessAuthorization | SeedLinkExecutionStack / CSE (the mission's MI · MKH · MIKH) | SIG-3 | Registry admission | S1, or escalate to S3 |
| S3 | SION as the expert team (+ BIONETIKS) | Expert Runtime | SeedLinkExecutionStack | UnifiedIntelligencePackage | SIG-4 | — | More expertise |
| S4 | ExecutionGraph | Execution / Continuity | UIP | ExecutionPlanPackage | SIG-5 | — | S2 or S4 |
| S5 | Authorization Gate | Governance decision applied | ExecutionPlanPackage; CovenantDecision | GateDecision → **ExecutionLease** | — | Execution checkpoint + human approval + OSP §18.3 matrix | Halt; review |
| S6 | SION executor → tools; delivery | Execution / Continuity | ExecutionLease (bound to the signed plan) | ExecutionOutcomePackage; ExecutionReceipt; ScionResponse → user | SIG-6 | **"S6 UNREACHABLE unless S5 authorizes"** | Retry, replan, roll back to S4 |
| S7 | SRT-1 (in a `finally` block) | SRT-1's own authority | ReflectionHandoffPackage | Mission Reflection Record · Drift Report | signed | — | S4 or S6 |
| S8 | Memory (in a `finally` block) | Memory's own authority | outcome + reflection | memory record; **MergeLease** for protected state | SIG-7 | Memory admission | Re-commit |
| S9 | ACES RM → DataCraft (offline) | own authority | ValidatedIntelligencePackage | CanonicalIntelligenceObject → GeneratedIntelligenceAsset | signed | Governance review before ACTIVE | Reject or archive |
| S10 | Evolution (offline) | own authority | reflection matrix, outcomes | evolution proposals; embodied or deprecated | signed | Human review for doctrine-level change | — |

**Two loops (REC-04):**
- **Live loop:** S0→S6 delivers to the user; S7–S8 always run (`finally`).
- **Offline loop:** S9→S10 runs separately and never sits between the user and the result.

---

## 7. Proposed target file layout

**Proposal only; nothing has been moved.** It follows two rules:
1. Keep each organ in the folder it already occupies in `scia_isolated/`, so a retrofit is not a rewrite.
2. Add homes only for what the authorities define and the code lacks, using OSP §22.2's package layout.

It assumes decision D1 = `scia_isolated/` is the canonical tree.

```
THE-SEED/
├── SION/                                   ← planning (this folder; start at README.md)
├── SAP1_AUDIT/                             ← audit evidence
├── scia_isolated/                          ← CANONICAL SION CODE TREE (D1)
│   ├── constitution/                       ← authority documents (unchanged)
│   │   ├── source_documents/               ← OSP v1.0 · Righteous One · SPDI-A001 · SSIU · PBR
│   │   ├── cognitive_blueprints/ · blueprints/ · harness_authority_specifications/
│   │   └── architecture_stabilization/
│   ├── original_seed_protocol/             ← NEW (OSP §22.2) — L0
│   │   ├── foundation/      doctrine · universal_covenant · spiritual_moral_ethical · moral_genome
│   │   ├── constitution/    constitutional_laws (OSC-001–012) · invariants (OSP-INV-001–008) ·
│   │   │                    policy_registry · version_manifest
│   │   ├── defense/         spd/ · spdi/ · ssiu/ · guardian/ · seedshield/ · defensive_protocols/
│   │   │                    (rebuilt from security/spdi_protocol.py, ssiu_defense_personas.py,
│   │   │                     sovereign_defense_engine.py)
│   │   ├── integrity/       seed_signature · lineage · identity  (consolidated from security/)
│   │   ├── execution_authority/  execution_lease · merge_lease · enforcement guard (OSP §22.3)
│   │   └── contracts/       OSP §20 contracts + common envelope + validators
│   ├── harness/
│   │   ├── master/                         ← NEW — the one Master Harness (consolidates the 4 spines)
│   │   ├── governance/                     ← NEW — Governance Harness (from boundary_gate,
│   │   │                                      sovereignty_controls, constitution_contract, s5 gate)
│   │   ├── intake/ · seedflow/ · handoff/ · css_registry/ · seedlink/ · expert_runtime/ ·
│   │   │   execution_continuity/           ← NEW — one boundary module per sub-harness
│   │   └── contracts/                      ← NEW — Spec 00 + H01 + unified hand-off contracts
│   ├── core_architecture/                  ← organs stay where they are
│   │   ├── sion/            S0 greeter + S6 executor + delivery (output/ folds in)
│   │   ├── seedflow/        S1 (SeedFlowOrgan canonical)
│   │   ├── seedlink/ + uie/ S2 (REUSE → COMPOSE → CREATE; calls modular_intelligence)
│   │   ├── persona_swarm/ + pace/  S3 expert team (+ bionetiks_adapter — NEW)
│   │   ├── execution_graph/ S4
│   │   └── state_machine/   → moves under harness/master/
│   ├── security/            S5 gate stays; SRT-1 enforcer engines retired (D4)
│   ├── integrity_domain/    L2 Integrity Layer
│   ├── tool_ecosystem/      ToolInvoker · ToolChain · Tool Registry (world_actions folds in)
│   ├── interfaces/          taps: input orchestration · LLM Interface gate
│   ├── memory/              S8
│   ├── post_runtime_regeneration/ · cognitive_reconstitution/ · genesis/   S9 trigger · S10
│   └── intelligence_banks/  CSS Registry and banks
├── modular_intelligence/                   ← INTEGRATED — module construction for S2
├── aces_datacraft/                         ← INTEGRATED — S9 (ratified CB-002)
├── scia/ · root *.py · *.zip               ← RETIRE after D1 (approval)
└── (external) SeedClassIntelligence/SRT1 · SeedClassIntelligence/BIONETIKS · SION-Sovereign-Genome
```

---

## 8. Retrofit sequence

The phases follow OSP §22.5 (B01–B12) and close the SAP-1 findings in order of risk. Each phase:
- names its authority;
- names the code it touches;
- names the audit findings it closes;
- ends with an exit gate: the tests that must pass.

| Phase | What | Authority | Code touched | SAP-1 findings closed | Exit gate |
|---|---|---|---|---|---|
| **P0 — Decisions** | Creator decides D1–D7 (§10) | — | none | — | Decisions recorded in this file |
| **P1 — Constitutional Core** (OSP B01–B03) | Machine-readable doctrine, covenant, OSC laws, invariants, policy manifest; OSP contract schemas + common envelope + validators | OSP §01–02, §07, §20 | NEW `original_seed_protocol/foundation`, `constitution`, `contracts` | Allow-by-default constitution (§22 #1) | Schema-validation tests; OSP-T006, OSP-T008, OSP-T022 |
| **P2 — Integrity** (OSP B04–B05) | One Seed Signature engine with protected keys; one lineage chain per mission; constitutional decision + enforcement interfaces; execution guard (OSP §22.3) | OSP §13–14, §18.3, §22.3–22.4; SSP | `security/signature_chain*`, `seed_signature_engine.py`, `lineage_index.py` → `original_seed_protocol/integrity/`, `execution_authority/` | Forgeable signatures; 3–4 roots; stale `.seed-signatures` | OSP-T006, OSP-T007, OSP-T018 |
| **P3 — Master Harness and contracts** | One Master Harness; State Machine inside it; Spec 00 contracts; unify the hand-off contracts | Spec 00; HARNESS_01; harness serializations | 4 spines → `harness/master/`; types → `harness/contracts/` | Four spines; two contract chains; no entry point; failures recorded as passed | Spec 00 contract tests; S6→S1 move without LoopReentryContract refused |
| **P4 — Governance and Execution Authority** | Governance Harness (H01); S5 gate on the OSP §18.3 matrix; ExecutionLease / MergeLease; S6 reachable only with a lease bound to the signed plan; one tool layer; WorldActions as a real sandbox | H01; OSP §15, §18; Constitution §5–6; SION blueprint | `boundary_gate.py`, `sovereignty_controls/`, `s5_gate_engine.py`, `sion_execution_engine.py`, `tool_ecosystem/`, `world_actions/` | Six routes to unauthorized execution; forged contract; self-signed approval; sandbox escapes; no human approval | OSP-T001–T005, OSP-T011 |
| **P5 — The live path** | S0 greeter Q&A + origin preservation; SeedFlow placeholders replaced; SeedLink REUSE → COMPOSE → CREATE wired to `modular_intelligence`; S3 expert team + BIONETIKS adapter; delivery; S7 = SRT1 repository; S8 memory rebuilt; `finally` commit | SION, SeedFlow, SeedLink, PersonaSwarm blueprints; CB-001; Memory blueprint; Modular Intelligence framework; v2 + 79-section | `core_architecture/*`, `memory/`, `interfaces/`, `modular_intelligence/` | Templated cognition; clamped scores; write-only memory; `validated=True`; ungated LLM rewrite | End-to-end live-loop tests; OSP-T010, OSP-T012 |
| **P6 — Defense** (OSP B06–B09) | SPD + Moral Genome; SPDI reconciled to SPDI-A001; SSIU reconciled to the Warrior Doctrine; Guardian + Unlock; SEEDSHIELD and protocols | OSP §03, §08–12, §16; source documents | `security/spdi_protocol.py`, `ssiu_defense_personas.py`, `sovereign_defense_engine.py` → `original_seed_protocol/defense/` | SPDI results discarded; derivable lockdown code; defense not wired | OSP-T009, OSP-T013–T016, OSP-T019–T021 |
| **P7 — Offline metabolism** | S9 = `aces_datacraft` wired with real producers; post-runtime trigger rebuilt; S10 Evolution offline | CB-002; Evolution blueprint | `aces_datacraft/`, `post_runtime_regeneration/`, `cognitive_reconstitution/`, `genesis/` | Regeneration never runs; stub reports completion; learning without memory write | Governed asset lifecycle tests |
| **P8 — Integration, consolidation, verification** (OSP B10–B12) | SION and SCIA adapters; product enforcement boundaries; consolidate or retire duplicates (approval); requirements and CI; full OSP-T001–T024 + SAP-1 regression | OSP §17–19, §21–24 | repository-wide | Duplicates; dead code; CI failing; no dependency manifest | All 24 OSP tests pass on one consolidated spine; then reassess the compliance level (OSP-C1 → C2 …) |

**Standing rules for every phase:**
- **Test first.** Code is built to the authority documents, never to memory or assumption.
- **Approval:** nothing is retired or moved without the creator's approval.
- **Honest standing:** the compliance level stays at OSP-C0 until the evidence says otherwise (OSP §21.5, §23.2).

---

## 9. Document and file index: where everything is

### Planning (this folder, `SION/`)

| File | What |
|---|---|
| `SION/README.md` | Start here: index and reading order |
| `SION/00_SION_RETROFIT_MASTER_PLAN.md` | This document: placement, harnesses, contracts, path, layout, sequence |
| `SION/01_SION_ARCHITECTURE_CURRENT_STATE.md` | The complete architecture as decided, written for authoring the Genome |
| `SION/02_SION_PROCESS_MAP.md` | All maps (sections 0–14): one view, harness and contract placement, Memory and SRT-1, Security and Governance, Seed Signature, Execution, ACES RM / DataCraft, Evolution, Co-Creation, external sources |
| `SION/03_SION_SECURITY_SYSTEM.md` | The complete security system in five layers |
| `SION/04_SION_DIRECTION.md` | The direction of SION — The Righteous One |

### Authority documents (`scia_isolated/constitution/`)

| File | What |
|---|---|
| `source_documents/The_Original_Seed_Protocol_v1.0.pdf` | **OSP v1.0**: supreme governing authority |
| `source_documents/SION_The_Righteous_One.pdf` | SION's embodiment; SES-01–SES-20 |
| `source_documents/SPDI_Protocol_A001.pdf` (+ `.extracted.txt`) | Original SPDI-A001 |
| `source_documents/SSIU_Warrior_Doctrine.pdf` (+ `.extracted.txt`) | Original SSIU doctrine |
| `source_documents/SCIA_PBR_v4.0.0_SPDI-A001_Protocol_Integration.pdf` (+ `.extracted.txt`) | SPDI-A001 integration |
| `source_documents/` (other files) | MI / MKH / MIKH anatomies, construction frameworks, Vol III draft |
| `SCIA_CONSTITUTION.md` · `SCIA_MASTER_ARCHITECTURE.md` · `CANONICAL_RUNTIME_FLOW.md` · `AUTHORITY_PRECEDENCE_LAW.md` · `EVIDENCE_PROPORTIONALITY_LAW.md` · `SOURCE_AUTHORITY_POLICY.md` | System-wide transcriptions and laws |
| `cognitive_blueprints/` | SION, SeedFlow (ratified), SeedLink, PersonaSwarm, SRT-1 (ratified), ACES RM + DataCraft (ratified), registry |
| `blueprints/` | The creator's 33 blueprint charts (`.webp`) |
| `harness_authority_specifications/` | Master Spec 00 (two files) · Governance H01 · seven 00–30 serializations |
| `architecture_stabilization/harness_specifications/` | HARNESS_01–10 · SYSTEM_RECONCILIATION |
| `architecture_stabilization/CROSS_HARNESS_OPEN_ITEMS_LEDGER.md` | Open cross-harness items |

### Construction law for modules (`modular_intelligence/LAW/`)

| File | What |
|---|---|
| `SCIA_MASTER_MIKH_COMPLETE_CONSTRUCTION_FRAMEWORK_v2.md` | Master MIKH v2: the controlling construction standard |
| `SCIA_MI_MKH_MIKH_Framework_Revision_v1.md` | Revision v1 |
| `SCIA_Modular_Intelligence_Construction_Framework.md` | REUSE → COMPOSE → CONSTRUCT (§XXI–XXII) |
| `SCIA_Module_Synthesis_Ruling.md` · MKH and MIKH full-field anatomies | Rulings and anatomies |

### Source banks (`SEEDLINK_INTELLIGENCE/`)

| Path | What |
|---|---|
| `02_intelligence_banks/complete_methodology_bank_510_FINAL.py` | 510 methodologies |
| `02_intelligence_banks/SCIA_Expert_Persona_Bank_1067.json` / `.csv` | 1,067 SCIA expert personas |
| `01_conceptual_sources/` · `03_construction_frameworks/` | Conceptual papers and frameworks |

### Audit evidence (`SAP1_AUDIT/`)

| File | What |
|---|---|
| `SAP1_AUDIT/SAP1_MASTER_ARCHITECTURE_AUDIT.md` | 28 deliverables; 12/100 baseline |
| `SAP1_AUDIT/slices/*.md` | Seven slice reports |
| `SAP1_AUDIT/slices/ALL_HARNESS_CONFORMANCE.md` | Spec-by-spec harness conformance |
| `SAP1_AUDIT/slices/import_table.tsv` · `contracts_inventory.tsv` · `runtime_trace_calls.txt` | Raw evidence |

### External repositories

| Repository | Role in SION |
|---|---|
| `SeedClassIntelligence/SRT1` | SRT-1 implementation (Master Build Specification V1.0, `srt1/` package) |
| `SeedClassIntelligence/BIONETIKS` | The employed team: 37 agents, BEGS volumes, the 79-section standard |
| `SION-Sovereign-Genome` | SION's Genome SSGS-1.0 (not yet shared with this session) |
| `SeedClassIntelligence/THE-SEED` | This repository; branch `claude/friendly-pascal-t86q52` |

---

## 10. Open decisions (the creator's to make)

| # | Decision | Why it matters | Where it comes from |
|---|---|---|---|
| D1 | `scia_isolated/` is the canonical code tree, and `scia/` plus the root scripts retire | Today `scia_isolated` still runs `scia/` code; every other phase depends on this | SAP-1 §27 |
| D2 | Which existing spine is the starting point for the one Master Harness. Candidates: `state_machine_driver.py`, `mission_traverse.py`, `mission_runner.py`, `orchestration/` | Your Genome requires "a consolidated runtime spine" | SAP-1; Genome README |
| D3 | Where the original ExecutionLease and MergeLease definitions are | OSP calls them existing; they are not in THE-SEED, SRT1 or BIONETIKS | OSP §15.3–15.4, §20.2 |
| D4 | The SRT1 repository becomes SION's SRT-1, and the in-tree enforcer engines retire | CB-001 and the SRT1 specification supersede the enforcer model | CB-001; SRT1 repository |
| D5 | Human Co-Creation code (`scia_isolated/scm/`) moves out of the SION tree to the platform | Your decision places it outside SION | Decision 2026-12-13 |
| D6 | Approve the target layout in §7, or amend it | File designations for the build | This plan |
| D7 | Reconcile SPD, SPDI and SSIU against the original source documents already in `source_documents/` | OSP says this must happen before the engineering standard is frozen | OSP completion record |
| — | SION's Genome repository link | So the Genome can be verified and referenced exactly | Genome README |
