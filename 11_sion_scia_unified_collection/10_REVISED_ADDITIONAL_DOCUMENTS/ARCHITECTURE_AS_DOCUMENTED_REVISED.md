# SCIA Architecture Source Map — Reconciled Entity and Role Interpretation

**Revised from:** `ARCHITECTURE_AS_DOCUMENTED.md`. **Edition:** 2026-12-14 r1.

## Governing identity and scope of this revised edition

**SCIA is the architecture. Every module, organ, component, processor, contract, harness, runtime, defensive system, memory system and execution mechanism derives its architectural place and bounded responsibility from SCIA. Everything is governed by SCIA.**

SCIA retains its independent identity as Seed-Class Intelligence Architecture and protocol. It also dwells within SION as creative and governing intelligence. SION is the complete embodied intelligent entity—the body containing its operational anatomy. The feminine creates and governs; the masculine embodies, executes and manifests. These complementary principles do not divide architectural authority or make SION a competing governor.

Greeter and Executor are internal SION roles. The entity has cognition, planning, governance, memory and action through its respective SCIA-derived organs; a restriction on Greeter or Executor does not deny those capabilities to the whole body. Master coordinates one-plus-eight harness participation; Governance evaluates permission; neither creates another governing architecture. Harness, organ, runtime and provider remain distinct classifications.

The Original Seed supplies the originating vision and spiritual, moral and ethical foundation. SRT1 preserves living continuity and supports reflection/alignment; it is not the source of that foundation or the governor of SCIA. External tools and models participate through authorized boundaries, not as the source of SCIA or SION identity.

This is a user-directed documentation revision dated 2026-12-14, revision 1. Original source files, historical editions and code remain unchanged. It does not amend a separate frozen authority file, select a canonical runtime, activate defensive functions or certify deployed behavior. Historical paths, counts, test results and readiness claims retained below are source evidence, not newly verified facts. Exact unresolved component interfaces remain explicit rather than being invented.

## Harness and responsibility map within SION

| Harness | Bounded responsibility |
|---|---|
| Master | Runtime coordination, activation, lawful transitions, contract routing, custody, failure and finalization |
| Governance | SCIA-derived law, permission, boundaries and approval evaluation |
| Intake | Admission, clarification, confirmed intent and Greeter interaction |
| SeedFlow Cognitive | Mandatory three-phase cognition and all 43 methodologies, with 13/17/13 evidence |
| Handoff / Package | Completed-cognition readiness, provenance and validated transfer |
| CSS Registry | Governed asset discovery and eligible exposure |
| SeedLink Assembly | Post-cognition intelligence extraction/selection/coupling and stack assembly within its documented boundaries |
| Expert Runtime | Selected MI/MKH/MIKH, methodologies and experts; bounded consultation and synthesis |
| Execution / Continuity | Approved action through Executor and tool mechanisms, verification, delivery, durable outcome and continuity handoffs |

CSS exposes; SeedLink selects; Expert Runtime applies and synthesizes; ExecutionGraph prepares the immutable plan and retains append-only trace; Governance approves the exact plan scope; Executor dispatches through ToolInvoker/ToolChain. Actual runtime classes may implement shared infrastructure, but class reuse does not erase the nine architectural jurisdictions. No extra harness is created by the names SION, ExecutionGraph, provider, memory, reflection or regeneration.

## Living continuity, evidence and growth

Regular SRT1 maintains a Living Continuity State: originating/active intent with lineage, decisions, corrections, constraints, established content, unresolved work, seeds, branches and continuation points. Proposed changes are validated before state commit. Consumers pull relevant context and may receive bounded corrective notices during active work. Post-run reflection is an additional use, not SRT1’s entire role. This follows the inspected regular [SRT1 repository](https://github.com/SeedClassIntelligence/SRT1/tree/b3722b319ea5319bb33c553db4db69134cb8231f); it is not SRT1 Core.

A continuity notice can inform developing cognition without authorizing a tool, altering a sealed plan or becoming a Governance verdict. Each receiving owner remains responsible for its own work. SRT1’s validated persistent continuity state is distinct from admission of reusable intelligence. Failure evidence must be preserved even though failed or unverified claims are not promoted as validated knowledge.

Execution planning precedes exact-plan approval; material plan changes require a new version and approval. Active mission completion requires its actual verification/disposition, required handoffs and durable terminal record. Separately governed refinement and candidate admission may continue visibly after live completion unless the mission itself requires them as deliverables. ACES, ACES RN and ACES RM retain distinct identities pending their dedicated specifications; this revision does not redefine or merge them. Reusable candidates require substantive validation and applicable Governance permission before registry/memory admission.

# Architecture Source Map — Historical Evidence and Current Interpretation

**Purpose:** not new interpretation. This is every module, harness, seam
(contract), and loop definition that already exists in writing *somewhere*
in this repo's history, laid out side by side by source, so you can check
it against what you already know and tell me where it's right, wrong, or
missing — instead of re-explaining from memory.

**Historical source references recorded by the original author; not all underlying branches/files re-audited for this revision:**
- **[ROOT]** — `/CLAUDE.md`, this repo's current live operative directive
- **[C-v1.1]** — `CLAUDE.md` "FINAL MERGED v1.1", frozen on branch `build-smis-module-dtfVO` (2026-06-30) — **not adopted**, contains the disputed "scia/ is canonical" claim
- **[B-v1.1]** — `BUILD.md` v1.1, from branch `scia-implementation-protocol-Wb1Eb` (2026-04-09) — the most detailed section-by-section spec found, **not adopted**
- **[CODE]** — what the Master Architecture Audit found actually running, from `_archive/SCIA_MASTER_ARCHITECTURE_AUDIT.md`
- **[THIS CONVO]** — established explicitly with you in this conversation, not found written anywhere else
- **[CONSTITUTION]** — already locked into `SCIA_CONSTITUTION.md`

Where sources agree, that's a strong signal. Where they conflict, it's
flagged — none of it is treated as settled just because it's written down.

Quoted ROOT, C-v1.1, B-v1.1 and THIS CONVO passages below are historical evidence, not current role definitions. Local current-interpretation paragraphs and this edition’s SCIA/SION framing identify how they are used. Historical deployment/vulnerability claims are not fresh findings about the current computer.

---

## SION — Complete Entity and Historical Internal Roles

- **[ROOT]**: "Entry organ. Stabilize input before cognition. Intent Lock, Input Structuring, Context Normalization, Constraint Injection, Authorization Check. Output: `CognitiveHandoffPackage`. Never pass raw input downstream, never bypass SION."
- **[C-v1.1 §7]**: "Clarifies, stabilizes, intent-locks, governs execution authority. Does NOT perform cognition, select methodologies, or replace SeedFlow."
- **[B-v1.1 §Section 4]**: "Entry organ and later execution authority organ. Owns: clarification, intent lock, structural stabilization, lawful handoff preparation, later execution authority issuance. Does not own: SeedFlow methodologies, methodology selection, persona activation, deep cognition."
- **[HISTORICAL CODE AUDIT — not revalidated here]**: two implementations, neither matching the above cleanly. `core_architecture/sion/` — dead (unreachable, import-broken). `harness/sion_orchestrator.py` — live, self-describes as owning the "full lifecycle," broader authority than any doc above states.
- **[THIS CONVO / CONSTITUTION — LOCKED]**: Creates the Seed Packet. Establishes intent. Maintains authority over autonomous execution. **Owns the beginning and the end of the lifecycle.** Delegates cognition to SeedFlow.

**Historical agreement about the older role:** the cited sources restrict a SION entry/execution function. **Current interpretation:** SION is the entire body and possesses cognition through SeedFlow and Expert Runtime, governance through Governance, coordination through Master and action through Executor. The quoted role restrictions do not define the whole entity. **What's new in this conversation, found nowhere else:** the closing-lifecycle authority ("owns... the end of the lifecycle") — every prior document treats SION as opening-side only (intake→handoff), then execution-authority issuance almost as an afterthought/later capability, not a defining, symmetric bookend to the intent-lock at the start.

---

## SeedFlow

- **[ROOT]**: "Cognition organ. Execute REAL cognition using methodology bank. ALL 43 methodologies must run. Phase 1 Sensory Intake, Phase 2 Cognitive Transformation, Phase 3A Validation, Phase 3B Assignment. Output: `EpistemologicalPackage`."
- **[C-v1.1 §8-9]**: "Owns all 43 methodologies (13+17+13). No other system may execute or replace these phases." Plus a locked seam law (§9): "SeedFlow must emit a structured handoff package; SeedLink must consume that package directly; raw user input is provenance only."
- **[B-v1.1 §Section 5]**: (header only reached in earlier read; phases 1-3 confirmed present as subsections 5.1-5.3, each with its own 13/17/13 count, matching C-v1.1.)
- **[HISTORICAL CODE AUDIT — not revalidated here]**: **real and live.** `scia_isolated/core_architecture/seedflow/seedflow_phase_executor.py` genuinely executes 43 methodologies via `CSSRegistry` against a 511-methodology `.skill`-file bank, confirmed by passing tests. This is the one module where documentation and running code agree most closely — with one caveat: a silent fallback path exists (`mission_runner.py:786-790`) that runs 0 methodologies and self-reports success if the registry is unavailable, which every source above would call a violation ("no false completion" / RULE 4).
- Separately: a **second, independently real implementation** exists at `_archive/alt_seedflow_seedlink_v2/seedflow/` (from `scia-implementation-protocol-Wb1Eb`), closed-vocabulary-table-based rather than `.skill`-bank-based. Archived, not live.

**Agreement:** strong across all sources on the 43-methodology mandate and phase structure. **Not yet decided:** which of the two real 43-methodology implementations (CSSRegistry/.skill-bank vs. closed-vocabulary-table) should be the one going forward, or whether both have a place.

---

## SeedLink

Current boundary: CSS exposes, SeedLink performs validated post-SeedFlow selection/coupling, and Expert Runtime applies selected methodologies. Historical code placing selection in a registry does not transfer ownership.

- **[ROOT]**: "Intelligence Selection Organ. Connect to 510 Methodology Bank + 1067 Persona Bank. Must resolve AND execute methodologies, not just reference IDs. Select real personas, not families."
- **[C-v1.1 §9-10]**: Seam law: raw input may never reach SeedLink directly. Owns: handoff ingestion, need decomposition, methodology organism retrieval, expert lens retrieval, **organ coupling via Persona–Methodology Neural Network**, stack assembly/validation/rebuild.
- **[B-v1.1 §Section 6, referenced]**: same neural-network coupling concept.
- **[HISTORICAL CODE AUDIT — not revalidated here]**: live selection logic exists via `intelligence_banks/cognitive_skills/registry/css_registry.py` (`select_methodologies_by_intent`/`select_personas_by_intent`) — **but this lives outside `core_architecture/seedlink/` entirely.** 93% of `core_architecture/seedlink/` itself (4,600 of 4,945 lines) is dead code. The "Persona–Methodology Neural Network" that all three doc sources call out specifically **does exist as real code** — but only in the archived `_archive/alt_seedflow_seedlink_v2/seedlink/persona_methodology_neural_network.py`, not in the live path.

**Agreement:** all sources specifically name the Persona–Methodology Neural Network as a required, non-optional component. **Gap:** the live system doesn't have it; an archived, unwired implementation does.

---

## PACE

PACE is retained as a historical implementation/source label. Do not add a peer organ or merge it into APC without a source-backed mapping of construction, selection and activation.

- **[ROOT]**: "Orchestration Organ. Build execution teams. NO FAMILY STUBS — must use real personas."
- **[C-v1.1 §11]**: "PACE retrieves personas, constructs missing personas, packages activation, scores suitability. **PACE prepares. PersonaSwarm thinks.**"
- **[B-v1.1 §Section 7]**: Owns: candidate persona retrieval, gap detection, persona construction, activation packaging, activation scoring. Does not own: consultation, output shaping, cognition, runtime pacing.
- **[HISTORICAL CODE AUDIT — not revalidated here]**: live and real — `harness/pace_processor.py`, a genuine 5-component pipeline, tested (8/8 passing). One documented gap: `PaceHandoffPackage`'s "provenance chain" fields are non-optional per its own type but the only live producer passes empty strings for all three — the provenance chain the type promises is currently fictional in practice.

**Agreement:** strong, and this is the module where code most fully matches doctrine.

---

## PersonaSwarm

- **[ROOT]**: "Consultation Organ. Real multi-expert reasoning. Each persona must follow thinking_patterns/problem_solving_approach/communication_style. NOT summary-only outputs or placeholder contributions."
- **[C-v1.1 §11]**: "PersonaSwarm executes expert reasoning, applies methodologies, generates contributions."
- **[B-v1.1 §Section 8]**: Owns: coordinated consultation, expert contribution generation, methodology-through-lens reasoning, bounded synthesis, **dynamic consultation bridge**. Critical law: personas preserve 4-organ symmetry (Domain Knowledge Graph / Professional Frameworks / Communication Profile / Constraint Awareness+Reasoning). Required component: `dynamic_consultation.py`.
- **[HISTORICAL CODE AUDIT — not revalidated here]**: live via `harness/swarm_processor.py` (real, hard-fails if PACE didn't populate candidates). The canonical `core_architecture/persona_swarm/persona_dynamic_consultation.py` (793 lines, matching the doc-mandated "dynamic consultation bridge") **exists as real code but is fully disconnected** — zero live callers.

**Agreement:** all sources treat "dynamic consultation" as mandatory, not optional. **Gap:** it exists as real code, unwired.

---

## Output

- **[ROOT]**: "Expression Organ. Synthesize REAL contributions. Maintain provenance. No generic summaries."
- **[C-v1.1 §12]**: "classify release mode, enforce confidentiality, normalize tone/structure, preserve lineage, **conceal methodologies**, attach signature, attach watermark/provenance markers."
- **[B-v1.1 §Section 9]**: matches C-v1.1 near-exactly, adds "Output may shape; Output may not reinterpret upstream meaning."
- **[HISTORICAL CODE AUDIT — not revalidated here]**: live via `harness/output_processor.py` (real: filter→tone→shape→sign). The signature step (`SignatureStamper`) is a truncated SHA-256 digest of plaintext IDs — explicitly non-cryptographic, which falls short of what "attach signature" implies in both doctrine sources, and further short of the Integrity Domain's Seed Signature definition below ("bloodline identity, not simple cryptographic decoration").

**Agreement:** strong on responsibilities. **Gap:** the signature itself doesn't meet the bar any doctrine source implies.

---

## Reflection

Cognitive quality verification, SRT1 active continuity and post-run reflection are distinct purposes. Shared names or duplicate source implementations do not settle their final interface ownership.

- **[ROOT]**: "Self-Awareness Organ. Verify methodologies were executed, personas actually contributed, output reflects reasoning. NOT structural checks only."
- **[C-v1.1 §13]**: "contradiction detection, alignment verification, drift detection, fidelity confirmation. Does NOT own persistent storage, memory indexing, or lineage persistence."
- **[B-v1.1 §Section 10]**: matches exactly, adds: "Reflection is not SRT1. Reflection should verify cognition actually occurred, not only structure."
- **[HISTORICAL CODE AUDIT — not revalidated here]**: live via `harness/reflection_processor.py`, which the audit found **independently reimplements** logic that also exists (dead) in `core_architecture/reflection/` — comments in the live file admit the duplication.

**Agreement:** strong. **Gap:** duplicated implementation, not a doctrine gap.

---

## Integrity Domain (Seed Signature + SRT1)

- **[B-v1.1 §Section 11]** (not present as a named top-level section in ROOT or C-v1.1, but ROOT does reference "Seed Signature" and "SRT-1" elsewhere in the system tree): Seed Signature owns identity, signing, watermarking, provenance attestation, execution receipt signing, contributor binding — "treat this as bloodline identity, not simple cryptographic decoration." SRT1 owns continuity, indexing, reinjection, recovery, cold-state reconstruction, across conversation/code/mission state. **"SRT1 ≠ Reflection"** stated explicitly in both C-v1.1 §14 and B-v1.1.
- **[HISTORICAL CODE AUDIT — not revalidated here]**: per the audit, "SRT-1" as a name is applied to three unrelated things (`security/srt1.py` dev tooling, `memory/srt.py` real/used by MemoryProcessor, a dead `reflection_engine.py`) — a name collision, not the unified cross-system sovereign role documented above.

**Current interpretation:** SRT1 is a distinct living-continuity organ governed by SCIA, not a governor over it. Its scope exceeds a single post-run reflection call, and it may validate its own continuity-state updates and supply bounded corrective context. “Sovereign” in historical sources does not grant independent execution, security or constitutional authority. **Gap:** the live code doesn't implement this as one coherent system at all.

---

## ACES / ACES RM / DataCraft

- **[ROOT]**: names ACES RM and DataCraft in the module list but gives no section defining their doctrine.
- **[C-v1.1 §19]**: "ACES is one system family with two expressions: **ACES Execution** (execution domain, performs actions) and **ACES RM** (regeneration domain, restructures intelligence)."
- **[B-v1.1 §Section 18 — Post-Runtime Regeneration]**: "ACES is one family with two distinct expressions: ACES Execution, ACES RM." Places both ACES RM and DataCraft under Post-Runtime Regeneration, alongside curation gate, recombination engine, knowledge graph ingest, SeedLink reintegration, and a named `post_mission_feedback_loop.py` as "the orchestration bridge for the regeneration chain."
- **[HISTORICAL CODE AUDIT — not revalidated here]**: both fully orphaned — zero production callers. `post_runtime_regeneration` exists and is called by `mission_runner.py`, but its 4 "jobs" never call the engines they import.
- **[THIS CONVO]**: confirmed directly — ACES RM operates downstream of Reflection, on already-validated SCIA intelligence, not as an ingestion gate.

**Source relationship:** the cited material places ACES RM in a downstream refinement/growth context. This revised map preserves that evidence without merging ACES, ACES RN and ACES RM or expanding any dedicated specification. Exact component responsibilities are established from those specifications, not an assertion that a past conversation settled every interface.

---

## Evaluation Domain — SMIS / SMER

- **[ROOT]**: not present as a section at all.
- **[C-v1.1 §20]**: "SMIS + SMER constitute the intelligence gate of SCIA. No intelligence enters the system without passing them."
- **[B-v1.1 §Section 15]**: same law, adds: "structure gate and intelligence gate must remain distinct... no methodology may enter SeedLink without passing this gate."
- **[HISTORICAL CODE AUDIT — not revalidated here]**: SMIS/SMER schema+rubric exist and are real (`scia_isolated/methodology_evolution/smis.py`, `smer.py`) but were never composed into a callable gate until this session recovered `evaluation_engine.py` from `build-smis-module-dtfVO` — and even now, nothing in the live `mission_runner.py` path actually calls that gate before methodologies are used.

**Agreement:** both recovered docs agree this is a mandatory gate, and agree on where it sits (between methodology definition and SeedLink admission). **Gap:** not present in ROOT CLAUDE.md at all, and not wired live even now that the gate object exists.

---

## Execution Domain

- **[ROOT §13]**: "Execution Boundary — real-world authorization. Must validate cognition occurred, alignment holds, no placeholder leakage."
- **[B-v1.1 §Section 12]**: Owns decision routing, outcome dispatch, finalization, regeneration/escalation dispatch, execution authorization boundary, motor stack (`action_permission.py`, `tool_invoker.py`, `tool_chain.py`, `world_actions_executor.py`). **"SION remains the only lawful issuer of execution authority; motor stack are the lawful consumers of that authority."**
- **[HISTORICAL CODE AUDIT — not revalidated here]**: live via `harness/execution_decision_processor.py` + `boundary_gate.py`, real but zero CI coverage. `world_actions_executor.py` exists and matches the motor-stack naming — but the audit found a confirmed command-injection vulnerability in it (`shell=True` on weakly-validated input).

**Current interpretation:** SCIA governs all authority. Within SION, Governance and the applicable authorization mechanisms evaluate permission; Executor carries the approved plan through tool mechanisms. A historical claim about SION issuing authority must identify the particular internal function and cannot make Executor self-authorizing. **Gap:** the highest-stakes code in the whole system has zero test coverage and a real vulnerability.

---

## Harnesses (runtime orchestration, not a "module" per se)

The architecture has one Master plus eight subordinate harnesses within SION. Folder names and runtime-class counts are implementation evidence, not alternate architecture authority.

- **[ROOT]**: "Harnesses own runtime orchestration" (stated once, not detailed).
- **[B-v1.1 §Section 3]**: full breakdown — Orchestration, Session Engine, Artifact Layer, Intake Gate, Sovereignty Controls, plus "Activation" and "Circulation" subsections not found in any other source.
- **[HISTORICAL CODE AUDIT — not revalidated here]**: `harness/mission_runner.py` + `harness/*_processor.py` files are the actual live harness spine (tested, 37/37). The five sub-packages named in B-v1.1 (`intake_gate/`, `orchestration/`, `session_engine/`, `sovereignty_controls/`, `artifact_layer/`) **do exist under that exact name** in `scia_isolated/harness/` — but are import-broken (hard-import the dead `scia.*` package) and disconnected from the live processors.

**Agreement:** B-v1.1's harness breakdown matches the actual directory names in the live tree closely — this is likely the single most load-bearing recovered document for reconciling doctrine with structure, since the names already match; only the wiring is broken.

---

## Seams / Contracts / Loops (what you asked "where is all of that stuff")

The historical eight-seam list is not a replacement for recovered C01–C33, Handoff readiness, planning, exact-plan approval, action-boundary checks, verified delivery or durable completion. Preserve aliases and determine exact producer/consumer mappings.

**[B-v1.1 §6 — Seam Enforcement Rules]** is the fullest answer found anywhere to "contracts and loops": it defines eight explicit seams, each a one-directional contract —

1. Intake Gate → SION (no raw input bypass)
2. SION → SeedFlow (structured stabilization only, raw input is provenance-only)
3. SeedFlow → SeedLink (structured handoff package; no raw-input selection)
4. SeedLink → PACE (explicit intelligence stack; PACE must not reconstruct selection logic)
5. PACE → PersonaSwarm (explicit activation package; PersonaSwarm must not construct personas)
6. PersonaSwarm → Output (explicit consultation result; Output must not reverse-engineer internals)
7. Output → Reflection (explicit deliverable; Reflection must not treat rendering as sole truth source)
8. Reflection → Execution Domain (explicit routing; no output may self-authorize execution)

**[CODE]**: the audit's Contract Inventory found the *opposite* of this — no dataclass-typed contract is actually validated at runtime; `ContractValidator.validate_stage` validates ad hoc dicts assembled inline in `mission_runner.py`, and several typed contract classes exist in 2-3 incompatible versions each (`SeedPacket` ×3, `EpistemologicalPackage` ×2), none matching the seam list above precisely.

**This is very likely close to what you mean by "we've established this multiple times and it keeps getting lost"** — a full seam/contract table already exists in writing (B-v1.1 §6), matches the module order you described earlier in this conversation almost exactly, and has simply never been checked against the live code or copied into this session's CLAUDE.md/Constitution before now.

---

## Current reconciliation approach

The strongest existing base isn't scattered notes — it's **`BUILD.md` v1.1** (`scia-implementation-protocol-Wb1Eb`, `_archive/alt_seedflow_seedlink_v2/`'s sibling doc, full text at commit `02f8e36`). It's more detailed than this repo's current live CLAUDE.md, its module list and seam table line up with what you've described in this conversation far more closely than anything else recovered, and it was never merged in or even read by later sessions — including the one that froze the conflicting "`scia/` is canonical" CLAUDE.md v1.1 on a different branch entirely.

The cited BUILD.md is retained as a recovery lead, not automatically adopted authority. Use the founder’s current SCIA-governed SION direction and the preserved specific source definitions to reconcile each boundary. No historical question inside this file authorizes branch adoption, runtime replacement or code edits.
