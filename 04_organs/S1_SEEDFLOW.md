# SeedFlow — Cognitive Structuring Engine

"The thinking engine of SCIA." Transforms raw, ambiguous, unstructured input into structured understanding, validated reasoning, and execution-ready intent. Enforces SRT1 truth at every stage, prepares intelligence for SeedLink coupling, and ensures nothing unprocessed enters deeper layers of the system.

**Role in the organism:**
- Receives only authorized input from SION
- Structures cognition in three progressive phases
- Enforces SRT1 truth at every stage
- Outputs structured need, context, and execution intent to SeedLink
- Feeds understanding to memory for future evolution

**Core principles:** nothing bypasses cognition; all understanding is structured; truth before speed; context is everything; reasoning is evidence-driven; outputs are explicit and traceable; SRT1 governs all cognitive movement.

**Inputs (all arrive via SION):** User Input, System-Triggered Input, SCM Input, External Systems, Environment Signals, Memory Context.

**Rule: no raw input passes SeedFlow.**

**What SeedFlow does:** transforms confusion into clarity; finds meaning in complexity; connects the right dots; validates against truth and reality; prepares the system to act wisely; ensures nothing is assumed; creates traceable understanding.

**What SeedFlow is NOT:** not a knowledge lookup, not a solver, not a guesser, not a yes/no router, not an executor, not a bypass around truth.

**Key capabilities:** deep contextual understanding, multi-layer reasoning, ambiguity resolution, truth & evidence validation (SRT1), scenario & outcome modeling, constraint & risk mapping, objective & strategy formation, execution preparation, traceable cognitive mapping, memory integration.

## The 3-phase cognitive pipeline

### Phase 1 — UNDERSTAND ("what is this really?") → output: UCS (Understood Context Structure)
1. Context Acquisition — capture all available input, metadata, environment signals
2. Decomposition Engine — break into atomic elements: entities, facts, values, signals
3. Intent Inference — linguistic/semantic/pattern analysis to infer intent(s)
4. Ambiguity Detector — identify unknowns, conflicts, gaps, unclear references
5. Structure Builder — build a structured cognitive graph (entities, relations, attributes)
6. Understanding Validator — cross-check against memory, known knowledge, logic

**Loop:** if ambiguity > threshold → return to Decomposition with clarification goals.

UCS package: structured entities & relationships, context map, detected intents, ambiguity & gap report, source references, initial confidence scores.

### Phase 2 — REASON ("what does it mean?") → output: VRM (Validated Reasoning Map)
1. Relationship Mapper — map how everything connects (logical, causal, temporal)
2. Causal & Logical Analyzer — determine why things are happening and what follows
3. Constraint Engine — apply all known constraints, rules, policies, boundaries
4. Scenario Explorer — build alternative scenarios and potential outcomes
5. Evidence Evaluator — score quality, confidence, source trust
6. SRT1 Truth Validator — validate all conclusions/assumptions/inferences against SRT1

**Loop:** if truth score < threshold → re-evaluate or request more information.

VRM package: causal relationships, constraints & boundaries, scenario outcomes, evidence scores, truth validation results (SRT1), risk & opportunity map.

### Phase 3 — PREPARE ("how should we execute?") → output: ERI (Execution-Ready Intent)
1. Objective Clarifier — define exact outcomes and success criteria
2. Priority Engine — score and rank what matters most
3. Action Frame Generator — create candidate strategies and action sequences
4. Resource Analyzer — identify required experts, tools, data, capabilities
5. Risk Analyzer — map risks and define mitigation approaches
6. Intent Packager (ERI Builder) — package everything into a clean, structured execution intent

**Loop:** if risk > threshold → refine strategy or adjust objectives.

ERI package: clear objective(s), prioritized action frames, resource & expertise needs, risk mitigation plan, success criteria, handoff package for SeedLink.

## Quality metrics (SRT1-monitored)
Understanding Depth Score, Reasoning Coherence Score, Truth Validation Score (SRT1), Ambiguity Resolution Score, Execution Readiness Score.

## Enforcement rules
1. No output is produced without a full understanding attempt.
2. No reasoning is accepted without SRT1 validation.
3. No intent is finalized with unresolved critical ambiguity.
4. All assumptions must be explicit and validated.
5. Confidence must be scored for every conclusion.
6. Truth score below threshold blocks progression.
7. All cognitive steps are logged and traceable.
8. Everything is monitored by SRT1.

## Integrations
| System | Relationship to SeedFlow |
|---|---|
| SION | Provides authorized, locked input only |
| Memory System | Provides history, patterns, and lessons |
| SRT1 Enforcement | Validates truth at every reasoning step |
| SeedLink | Receives structured need and ERI |
| State Machine | Uses context for transition decisions (⚠ not yet defined elsewhere — clarify) |
| Execution System | Receives ERI for planning and execution |
| ACES RM / DataCraft | Uses outputs for refinement and expansion |

## Doctrine
"We do not act on confusion. We do not act on guesswork. We do not act on assumptions. We understand. We reason. We validate. Then — and only then — we prepare to act." Understand First, Reason With Truth, Validate Always (SRT1), Prepare Wisely, Act Intelligently.

## Closing banner
"SEEDFLOW TURNS INPUT INTO UNDERSTANDING. UNDERSTANDING INTO REASONING. REASONING INTO EXECUTION-READY INTENT. THIS IS HOW SCIA THINKS."

Badges: Truth Anchored, Intelligence Structured, Reasoning Validated, Intent Prepared, Evolution Enabled.

## VERBATIM AUDIT (2026-07-03)

Re-checked directly against the source image. ~72 elements checked, 66 present, 6 missing: the entire closing banner — distinct from the mid-page doctrine quote that IS captured — was absent. **RESOLVED:** the banner sentence *"SEEDFLOW TURNS INPUT INTO UNDERSTANDING. UNDERSTANDING INTO REASONING. REASONING INTO EXECUTION-READY INTENT. THIS IS HOW SCIA THINKS."* and its 5 badges (Truth Anchored, Intelligence Structured, Reasoning Validated, Intent Prepared, Evolution Enabled) have been added above under "Closing banner." Full detail: `constitution/BLUEPRINT_VERBATIM_AUDIT.md`.

## Reconciliation note

**RESOLVED (2026-07-06):** the 43-methodology `SeedFlowPhaseExecutor` mechanism (SF1/SF2/SF3, 13/17/13, real per-processor execution against `intelligence_banks/`) is now confirmed to be *how* this blueprint's 3-phase/6-sub-component structure gets its actual cognitive content — not a separate or superseded design. A cognitive-completeness audit found `seedflow_organ.py`'s original sub-component implementations (Intent Inference, Causal & Logical Analyzer, Scenario Explorer, Action Frame Generator, etc.) were hollow keyword/template placeholders, not real analysis. `seedflow_organ.py` now accepts an optional `CSSRegistry` and, when supplied, wraps `SeedFlowPhaseExecutor` — the blueprint's six-named-sub-component structure per phase is the correct target shape; its content now comes from the real, already-live 43-processor methodology bank instead of invented heuristics. Without a registry, the organ still runs (heuristic fallback), but every fallback path now logs explicitly that it is degraded, not equivalent. Verified end-to-end: different requests now produce genuinely different methodology names/content (e.g. "Assumption Mapping," "Ethical Impact Assessment," "Feasibility Validation") rather than the same fixed keyword-scan output regardless of input substance.

**Open discrepancy, not yet resolved:** the compiled `seedflow_three_phase_filter.skillset` aggregate (13/17/13 processors: Five Whys, Devil's Advocacy, Cognitive Mapping, etc., sourced from `phase1_sensory_intake.py` et al.) names a *different* set of 43 methodologies than what's actually loaded from the live `.skill` files under `domain: seedflow_executive` (Assumption Mapping, Complexity Assessment Framework, Ethical Impact Assessment, Feasibility Validation, etc. — confirmed by running the real pipeline). Both are tagged SF1/SF2/SF3 with the correct 13/17/13 counts, but they are not the same 43 methodologies. The live `.skill` files are what actually drives `CSSRegistry`/`SeedFlowPhaseExecutor` today, so that's the functionally-real set — but which one is canonical per the founder's intent hasn't been confirmed.

**Alternate phase naming found in "SCIA Runtime Organism" blueprint:** P1 Decomposition, P2 Context Mapping, P3 Structural Modeling — vs. this file's Understand/Reason/Prepare. Likely the same three phases under a shorter naming convention used in the summary-level runtime diagrams, not a conflicting design — but not confirmed identical, since the Runtime Organism blueprint doesn't include the six named sub-components each phase has in this deep blueprint.
