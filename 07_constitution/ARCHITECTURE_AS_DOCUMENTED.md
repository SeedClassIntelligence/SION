# Architecture As Actually Documented — Source Map

**Purpose:** not new interpretation. This is every module, harness, seam
(contract), and loop definition that already exists in writing *somewhere*
in this repo's history, laid out side by side by source, so you can check
it against what you already know and tell me where it's right, wrong, or
missing — instead of re-explaining from memory.

**Sources used (all previously located and read in full this session):**
- **[ROOT]** — `/CLAUDE.md`, this repo's current live operative directive
- **[C-v1.1]** — `CLAUDE.md` "FINAL MERGED v1.1", frozen on branch `build-smis-module-dtfVO` (2026-06-30) — **not adopted**, contains the disputed "scia/ is canonical" claim
- **[B-v1.1]** — `BUILD.md` v1.1, from branch `scia-implementation-protocol-Wb1Eb` (2026-04-09) — the most detailed section-by-section spec found, **not adopted**
- **[CODE]** — what the Master Architecture Audit found actually running, from `_archive/SCIA_MASTER_ARCHITECTURE_AUDIT.md`
- **[THIS CONVO]** — established explicitly with you in this conversation, not found written anywhere else
- **[CONSTITUTION]** — already locked into `SCIA_CONSTITUTION.md`

Where sources agree, that's a strong signal. Where they conflict, it's
flagged — none of it is treated as settled just because it's written down.

---

## SION

- **[ROOT]**: "Entry organ. Stabilize input before cognition. Intent Lock, Input Structuring, Context Normalization, Constraint Injection, Authorization Check. Output: `CognitiveHandoffPackage`. Never pass raw input downstream, never bypass SION."
- **[C-v1.1 §7]**: "Clarifies, stabilizes, intent-locks, governs execution authority. Does NOT perform cognition, select methodologies, or replace SeedFlow."
- **[B-v1.1 §Section 4]**: "Entry organ and later execution authority organ. Owns: clarification, intent lock, structural stabilization, lawful handoff preparation, later execution authority issuance. Does not own: SeedFlow methodologies, methodology selection, persona activation, deep cognition."
- **[CODE]**: two implementations, neither matching the above cleanly. `core_architecture/sion/` — dead (unreachable, import-broken). `harness/sion_orchestrator.py` — live, self-describes as owning the "full lifecycle," broader authority than any doc above states.
- **[THIS CONVO / CONSTITUTION — LOCKED]**: Creates the Seed Packet. Establishes intent. Maintains authority over autonomous execution. **Owns the beginning and the end of the lifecycle.** Delegates cognition to SeedFlow.

**Agreement:** all four sources agree SION does not perform cognition and delegates to SeedFlow. **What's new in this conversation, found nowhere else:** the closing-lifecycle authority ("owns... the end of the lifecycle") — every prior document treats SION as opening-side only (intake→handoff), then execution-authority issuance almost as an afterthought/later capability, not a defining, symmetric bookend to the intent-lock at the start.

---

## SeedFlow

- **[ROOT]**: "Cognition organ. Execute REAL cognition using methodology bank. ALL 43 methodologies must run. Phase 1 Sensory Intake, Phase 2 Cognitive Transformation, Phase 3A Validation, Phase 3B Assignment. Output: `EpistemologicalPackage`."
- **[C-v1.1 §8-9]**: "Owns all 43 methodologies (13+17+13). No other system may execute or replace these phases." Plus a locked seam law (§9): "SeedFlow must emit a structured handoff package; SeedLink must consume that package directly; raw user input is provenance only."
- **[B-v1.1 §Section 5]**: (header only reached in earlier read; phases 1-3 confirmed present as subsections 5.1-5.3, each with its own 13/17/13 count, matching C-v1.1.)
- **[CODE]**: **real and live.** `scia_isolated/core_architecture/seedflow/seedflow_phase_executor.py` genuinely executes 43 methodologies via `CSSRegistry` against a 511-methodology `.skill`-file bank, confirmed by passing tests. This is the one module where documentation and running code agree most closely — with one caveat: a silent fallback path exists (`mission_runner.py:786-790`) that runs 0 methodologies and self-reports success if the registry is unavailable, which every source above would call a violation ("no false completion" / RULE 4).
- Separately: a **second, independently real implementation** exists at `_archive/alt_seedflow_seedlink_v2/seedflow/` (from `scia-implementation-protocol-Wb1Eb`), closed-vocabulary-table-based rather than `.skill`-bank-based. Archived, not live.

**Agreement:** strong across all sources on the 43-methodology mandate and phase structure. **Not yet decided:** which of the two real 43-methodology implementations (CSSRegistry/.skill-bank vs. closed-vocabulary-table) should be the one going forward, or whether both have a place.

---

## SeedLink

- **[ROOT]**: "Intelligence Selection Organ. Connect to 510 Methodology Bank + 1067 Persona Bank. Must resolve AND execute methodologies, not just reference IDs. Select real personas, not families."
- **[C-v1.1 §9-10]**: Seam law: raw input may never reach SeedLink directly. Owns: handoff ingestion, need decomposition, methodology organism retrieval, expert lens retrieval, **organ coupling via Persona–Methodology Neural Network**, stack assembly/validation/rebuild.
- **[B-v1.1 §Section 6, referenced]**: same neural-network coupling concept.
- **[CODE]**: live selection logic exists via `intelligence_banks/cognitive_skills/registry/css_registry.py` (`select_methodologies_by_intent`/`select_personas_by_intent`) — **but this lives outside `core_architecture/seedlink/` entirely.** 93% of `core_architecture/seedlink/` itself (4,600 of 4,945 lines) is dead code. The "Persona–Methodology Neural Network" that all three doc sources call out specifically **does exist as real code** — but only in the archived `_archive/alt_seedflow_seedlink_v2/seedlink/persona_methodology_neural_network.py`, not in the live path.

**Agreement:** all sources specifically name the Persona–Methodology Neural Network as a required, non-optional component. **Gap:** the live system doesn't have it; an archived, unwired implementation does.

---

## PACE

- **[ROOT]**: "Orchestration Organ. Build execution teams. NO FAMILY STUBS — must use real personas."
- **[C-v1.1 §11]**: "PACE retrieves personas, constructs missing personas, packages activation, scores suitability. **PACE prepares. PersonaSwarm thinks.**"
- **[B-v1.1 §Section 7]**: Owns: candidate persona retrieval, gap detection, persona construction, activation packaging, activation scoring. Does not own: consultation, output shaping, cognition, runtime pacing.
- **[CODE]**: live and real — `harness/pace_processor.py`, a genuine 5-component pipeline, tested (8/8 passing). One documented gap: `PaceHandoffPackage`'s "provenance chain" fields are non-optional per its own type but the only live producer passes empty strings for all three — the provenance chain the type promises is currently fictional in practice.

**Agreement:** strong, and this is the module where code most fully matches doctrine.

---

## PersonaSwarm

- **[ROOT]**: "Consultation Organ. Real multi-expert reasoning. Each persona must follow thinking_patterns/problem_solving_approach/communication_style. NOT summary-only outputs or placeholder contributions."
- **[C-v1.1 §11]**: "PersonaSwarm executes expert reasoning, applies methodologies, generates contributions."
- **[B-v1.1 §Section 8]**: Owns: coordinated consultation, expert contribution generation, methodology-through-lens reasoning, bounded synthesis, **dynamic consultation bridge**. Critical law: personas preserve 4-organ symmetry (Domain Knowledge Graph / Professional Frameworks / Communication Profile / Constraint Awareness+Reasoning). Required component: `dynamic_consultation.py`.
- **[CODE]**: live via `harness/swarm_processor.py` (real, hard-fails if PACE didn't populate candidates). The canonical `core_architecture/persona_swarm/persona_dynamic_consultation.py` (793 lines, matching the doc-mandated "dynamic consultation bridge") **exists as real code but is fully disconnected** — zero live callers.

**Agreement:** all sources treat "dynamic consultation" as mandatory, not optional. **Gap:** it exists as real code, unwired.

---

## Output

- **[ROOT]**: "Expression Organ. Synthesize REAL contributions. Maintain provenance. No generic summaries."
- **[C-v1.1 §12]**: "classify release mode, enforce confidentiality, normalize tone/structure, preserve lineage, **conceal methodologies**, attach signature, attach watermark/provenance markers."
- **[B-v1.1 §Section 9]**: matches C-v1.1 near-exactly, adds "Output may shape; Output may not reinterpret upstream meaning."
- **[CODE]**: live via `harness/output_processor.py` (real: filter→tone→shape→sign). The signature step (`SignatureStamper`) is a truncated SHA-256 digest of plaintext IDs — explicitly non-cryptographic, which falls short of what "attach signature" implies in both doctrine sources, and further short of the Integrity Domain's Seed Signature definition below ("bloodline identity, not simple cryptographic decoration").

**Agreement:** strong on responsibilities. **Gap:** the signature itself doesn't meet the bar any doctrine source implies.

---

## Reflection

- **[ROOT]**: "Self-Awareness Organ. Verify methodologies were executed, personas actually contributed, output reflects reasoning. NOT structural checks only."
- **[C-v1.1 §13]**: "contradiction detection, alignment verification, drift detection, fidelity confirmation. Does NOT own persistent storage, memory indexing, or lineage persistence."
- **[B-v1.1 §Section 10]**: matches exactly, adds: "Reflection is not SRT1. Reflection should verify cognition actually occurred, not only structure."
- **[CODE]**: live via `harness/reflection_processor.py`, which the audit found **independently reimplements** logic that also exists (dead) in `core_architecture/reflection/` — comments in the live file admit the duplication.

**Agreement:** strong. **Gap:** duplicated implementation, not a doctrine gap.

---

## Integrity Domain (Seed Signature + SRT1)

- **[B-v1.1 §Section 11]** (not present as a named top-level section in ROOT or C-v1.1, but ROOT does reference "Seed Signature" and "SRT-1" elsewhere in the system tree): Seed Signature owns identity, signing, watermarking, provenance attestation, execution receipt signing, contributor binding — "treat this as bloodline identity, not simple cryptographic decoration." SRT1 owns continuity, indexing, reinjection, recovery, cold-state reconstruction, across conversation/code/mission state. **"SRT1 ≠ Reflection"** stated explicitly in both C-v1.1 §14 and B-v1.1.
- **[CODE]**: per the audit, "SRT-1" as a name is applied to three unrelated things (`security/srt1.py` dev tooling, `memory/srt.py` real/used by MemoryProcessor, a dead `reflection_engine.py`) — a name collision, not the unified cross-system sovereign role documented above.

**Agreement:** both recovered docs agree SRT1 is a distinct, cross-cutting sovereign system, not a Reflection sub-component. **Gap:** the live code doesn't implement this as one coherent system at all.

---

## ACES / ACES RM / DataCraft

- **[ROOT]**: names ACES RM and DataCraft in the module list but gives no section defining their doctrine.
- **[C-v1.1 §19]**: "ACES is one system family with two expressions: **ACES Execution** (execution domain, performs actions) and **ACES RM** (regeneration domain, restructures intelligence)."
- **[B-v1.1 §Section 18 — Post-Runtime Regeneration]**: "ACES is one family with two distinct expressions: ACES Execution, ACES RM." Places both ACES RM and DataCraft under Post-Runtime Regeneration, alongside curation gate, recombination engine, knowledge graph ingest, SeedLink reintegration, and a named `post_mission_feedback_loop.py` as "the orchestration bridge for the regeneration chain."
- **[CODE]**: both fully orphaned — zero production callers. `post_runtime_regeneration` exists and is called by `mission_runner.py`, but its 4 "jobs" never call the engines they import.
- **[THIS CONVO]**: confirmed directly — ACES RM operates downstream of Reflection, on already-validated SCIA intelligence, not as an ingestion gate.

**Agreement: this is the strongest cross-source agreement found.** Two independent recovered documents plus your direct statement all place ACES RM in the same downstream/regeneration position. Treat as settled pending final Constitution lock-in — this one likely needs the least discussion.

---

## Evaluation Domain — SMIS / SMER

- **[ROOT]**: not present as a section at all.
- **[C-v1.1 §20]**: "SMIS + SMER constitute the intelligence gate of SCIA. No intelligence enters the system without passing them."
- **[B-v1.1 §Section 15]**: same law, adds: "structure gate and intelligence gate must remain distinct... no methodology may enter SeedLink without passing this gate."
- **[CODE]**: SMIS/SMER schema+rubric exist and are real (`scia_isolated/methodology_evolution/smis.py`, `smer.py`) but were never composed into a callable gate until this session recovered `evaluation_engine.py` from `build-smis-module-dtfVO` — and even now, nothing in the live `mission_runner.py` path actually calls that gate before methodologies are used.

**Agreement:** both recovered docs agree this is a mandatory gate, and agree on where it sits (between methodology definition and SeedLink admission). **Gap:** not present in ROOT CLAUDE.md at all, and not wired live even now that the gate object exists.

---

## Execution Domain

- **[ROOT §13]**: "Execution Boundary — real-world authorization. Must validate cognition occurred, alignment holds, no placeholder leakage."
- **[B-v1.1 §Section 12]**: Owns decision routing, outcome dispatch, finalization, regeneration/escalation dispatch, execution authorization boundary, motor stack (`action_permission.py`, `tool_invoker.py`, `tool_chain.py`, `world_actions_executor.py`). **"SION remains the only lawful issuer of execution authority; motor stack are the lawful consumers of that authority."**
- **[CODE]**: live via `harness/execution_decision_processor.py` + `boundary_gate.py`, real but zero CI coverage. `world_actions_executor.py` exists and matches the motor-stack naming — but the audit found a confirmed command-injection vulnerability in it (`shell=True` on weakly-validated input).

**Agreement:** the "SION is the only lawful issuer of execution authority" line directly corroborates this conversation's SION definition (execution authority is SION's, not Execution Domain's own). **Gap:** the highest-stakes code in the whole system has zero test coverage and a real vulnerability.

---

## Harnesses (runtime orchestration, not a "module" per se)

- **[ROOT]**: "Harnesses own runtime orchestration" (stated once, not detailed).
- **[B-v1.1 §Section 3]**: full breakdown — Orchestration, Session Engine, Artifact Layer, Intake Gate, Sovereignty Controls, plus "Activation" and "Circulation" subsections not found in any other source.
- **[CODE]**: `harness/mission_runner.py` + `harness/*_processor.py` files are the actual live harness spine (tested, 37/37). The five sub-packages named in B-v1.1 (`intake_gate/`, `orchestration/`, `session_engine/`, `sovereignty_controls/`, `artifact_layer/`) **do exist under that exact name** in `scia_isolated/harness/` — but are import-broken (hard-import the dead `scia.*` package) and disconnected from the live processors.

**Agreement:** B-v1.1's harness breakdown matches the actual directory names in the live tree closely — this is likely the single most load-bearing recovered document for reconciling doctrine with structure, since the names already match; only the wiring is broken.

---

## Seams / Contracts / Loops (what you asked "where is all of that stuff")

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

## Bottom line

The strongest existing base isn't scattered notes — it's **`BUILD.md` v1.1** (`scia-implementation-protocol-Wb1Eb`, `_archive/alt_seedflow_seedlink_v2/`'s sibling doc, full text at commit `02f8e36`). It's more detailed than this repo's current live CLAUDE.md, its module list and seam table line up with what you've described in this conversation far more closely than anything else recovered, and it was never merged in or even read by later sessions — including the one that froze the conflicting "`scia/` is canonical" CLAUDE.md v1.1 on a different branch entirely.

Do you want me to treat B-v1.1's module/seam definitions as the working draft for the rest of the Constitution — going section by section through what's above and you confirm/correct each one — rather than starting from blank per module?
