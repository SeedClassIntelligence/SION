# Harness — SCIA Harness Extraction Report (Anatomical Taxonomy)

**This is a different kind of document from the organ blueprints elsewhere in this repo.** It's not a cognitive-organ definition — it's an engineering extraction plan mapping a reference Rust codebase (file paths like `rust/crates/runtime/src/session.rs`, `rust/crates/rusty-claude-cli/src/input.rs`, `rust/crates/mock-anthropic-service/` — this strongly resembles Claude Code's own reference implementation) onto SCIA's technical runtime substrate: the boring-but-necessary session/tool-execution/telemetry/CLI/test-infrastructure layer *beneath* the cognitive organs, not the organs themselves.

**The SCIA Integration Rule (the law):** every extracted pattern must eventually sit beneath this control path — no repo file is allowed to bypass it:
```
Original Seed Security → SION → SeedFlow → SeedLink → PersonaSwarm →
ExecutionGraph → Execution Authority → ToolInvoker/ToolChain →
SRT1 + Seed Signature + Memory
```
This is a simplified, no-S-number restatement of the Canonical Runtime Sequence in `SCIA_CONSTITUTION.md` — consistent with it, not a competing sequence.

## The five-system anatomical taxonomy

1. **Skeletal System** (runtime/session/config structure) — session persistence, resume, config hierarchy, permission lifecycle, MCP lifecycle. **Target SCIA modules:** SCIA Harness Shell, Runtime Session Engine, Operator Continuity. Reference sources: `session.rs` (session persistence/state loading), `config.rs` (User/Project/Local config hierarchy), `permissions.rs` (permission mode lifecycle — "Keep/Study Deeply" for the Original Seed Security layer), `mcp*` (tool extension lifecycle), `bootstrap.rs` (fast-path startup).

2. **Muscular System** (tool execution mechanics) — Bash, read/write/edit, grep/glob, web search/fetch, tool schemas, dispatch pattern. **Target SCIA modules:** ToolInvoker, ToolChain Manager, Execution Domain Substrate. Reference sources: `tools/src/lib.rs` (core schemas/dispatch), `bash.rs`/`bash_validation.rs`/`sandbox.rs` ("the exact muscle fiber for SCIA's Execution Domain Substrate" — controlled shell execution, timeout logic, safety validation), `file_ops.rs` (read/write/grep/glob primitives).

3. **Cardiovascular System** (state/event circulation) — context movement, state persistence, logs, resumability, event flow. **Target SCIA modules:** Reflex Memory Support, Execution Registry, Lineage Feed, SRT1 Observation Feed. Reference sources: `usage.rs` (usage tracking/event records), `telemetry/src/lib.rs` (structured log emission — feeds the Lineage Feed), `compact.rs` (context movement/token sliding-window — Operator Continuity), `sse.rs` (streaming/event circulation).

4. **Nervous Wiring** (operator/control signaling) — slash commands, REPL, status, export, session control, permission prompts. **Target SCIA modules:** Operator Console, Control Surface, Execution Authority Interface. Reference sources: `commands/src/lib.rs` (slash command routing — "direct deterministic control surface"), `input.rs` (REPL loop/terminal interactions), `permission_enforcer.rs` ("maps directly to the Execution Authority Interface" — execution gating and permission prompts), `hooks.rs` (pre/post execution signaling).

5. **Validation Skeleton** (deterministic tests) — mock provider, scenario tests, permission approval/denial tests, multi-tool testing. **Target SCIA modules:** Validation Harness, Provider Test Harness, Failure Injection Suite. Reference sources: `mock-anthropic-service/` (deterministic mock provider — "the backbone for testing the SCIA execution loop without external AI"), `mock_parity_scenarios.json` (standardized scenario structures), `run_mock_parity_diff.py`/`run_mock_parity_harness.sh` (scenario-diff execution harness), `compat-harness/src/lib.rs` (structural tool validation).

## Secondary scan targets (reference only — explicitly NOT implementation source)
`USAGE.md`, `PARITY.md`, `ROADMAP.md`, `PHILOSOPHY.md`, `src/` (Python source), `tests/` (Python tests) — for documentation clues, parity status, and naming comparisons only.

**Explicit anti-contamination rules (from the source report, verbatim):**
- Do NOT use `src/` as the primary implementation substrate.
- Do NOT treat Python parity files as canonical if Rust has an equivalent implementation.
- Do NOT adopt `ConversationRuntime` or model-first agent loops as SCIA intelligence.
- Do NOT map skills to reasoning methodologies.

## Reconciliation notes (extraction report)

The live `scia_isolated/harness/` folder already has real, tested code (`mission_runner.py`, `*_processor.py` files) implementing much of the actual runtime spine — this extraction report's suggestions are about the *underlying mechanical substrate* (session I/O, sandboxed execution, telemetry, CLI) that the existing cognitive-stage processors would run on top of, not a replacement for them. No reference Rust codebase (`rust/crates/...`) exists anywhere in this repo — the source material this report was extracted from is external and not present here.

---

## SCIA Harness Section Map (The Six Sections) — deep blueprint, distinct from the 5-system extraction report above

**Resolved: 5 vs. 6 is not a discrepancy.** The extraction report's 5-system taxonomy (Skeletal/Muscular/Cardiovascular/Nervous/Validation) describes the *technical substrate*; this blueprint's 6 sections describe the *cognitive runtime spine* — a different, non-conflicting grouping of the same overall system.

### The six sections — "the runtime execution spine, high-level view"

1. **Mission Authority (SION)** — receives mission intent/context, establishes authority/constraints/ethics/execution class → **Authorized Mission (Signed SIG-1)**
2. **Cognitive Structuring (SeedFlow)** — structures the mission through three phases: decomposition, context mapping, structural modeling → **Structured Blueprint (Signed SIG-2)**
3. **Intelligence Extraction (SeedLink)** — extracts and reconstructs intelligence DNA from knowledge systems using 4 pillars of extraction → **DNA Package (DDPMR) (Signed SIG-3)**
4. **Intelligence Realization (PersonaSwarm + APC)** — deploys the adaptive persona collective, constructs auto personas to fill capability gaps → **Collective Intelligence (Signed SIG-4)**
5. **Planning & Execution Design (ExecutionGraph)** — deploys execution plan, maps dependencies, assesses risk, orchestrates the execution graph → **Execution Plan (Signed SIG-5)**
6. **Execution System (ToolInvoker + ToolChain)** — executes the plan through atomic and chained operations in the real world via tools/APIs/scripts/systems → **Execution Results (Signed SIG-6)**

### Signature chain — continuous integrity across runtime

`SIG-0 (Identity Root) → SIG-1 (Mission Authorized) → SIG-2 (Blueprint Created) → SIG-3 (DNA Extracted) → SIG-4 (Intelligence Realized) → SIG-5 (Plan Designed) → SIG-6 (Execution Completed)`

**This resolves an open question from the Universal Intelligence Engine (UIE) blueprint.** UIE described itself as "Signature: Sig-3 Intelligence Engine." This map confirms **SIG-3 = "DNA Extracted" = the Intelligence Extraction / SeedLink stage** — precisely confirming UIE's role as the engine underlying SeedLink's DNA-extraction step. UIE's own "Sig-0 to Sig-8" range extends beyond this 6-stage runtime chain — the additional Sig-7/Sig-8 stages likely correspond to the Metacognitive/growth-system stages below, not yet precisely mapped.

### Cross-cutting runtime systems (active throughout all six sections)
- **SRT1 — Reflection & Enforcement (real-time monitor):** Drift Detection, Anomaly Detection, Fixation Detection, Output Enforcement, Output Verification, Mission Closure Report.
- **Active Memory (recall & injection):** Pre-Run Recall (context/patterns), Mid-Run Injection (facts/methods), Working Memory (live state), Post-Run Storage (results).
- **Seed Signature Integrity (continuous verification):** Signature Chain Validation (SIG-0→SIG-N), Lineage Integrity Check, Tamper Detection, Access Control & Audit Logging.

## SCIA Closed Loop — Intelligence Reintegration Cycle

"From execution results back into the organism for growth." An 8-step cycle (consistent with, and a condensed restatement of, the Metacognitive/Autopoietic Engine's 10-stage lifecycle):

1. **Execution Results** (from Runtime) — results, outputs, logs, metrics, artifacts
2. **Reflection Matrix** (SRT1 Intake) — mission performance captured, analyzed, validated
3. **Memory & Lineage** (recall & context) — contextualize with history, past missions, methodologies, patterns
4. **ACES RM Refinement** (reflexive memory) — refine, correct, compress, distill intelligence essence
5. **Dataome Distillation** (SeedLink DNA Mode) — generate new insights, synthetic variations, reflexivity
6. *(Genetic Recombination / Seedling Creation — implicit, matches Metacognitive Engine's stage 2)*
7. **Reconstitution** (SeedLink Rebuild) — reconstruct methodology or persona logic framework
8. **Reintegration** (back to Runtime) — reintegrate into SeedLink, PersonaSwarm, ExecutionGraph, or ToolChain for future use

**Reintegration targets:** SeedLink (Intelligence DNA Pool), PersonaSwarm/APC (Persona Capabilities), ExecutionGraph (Planning Patterns), ToolChain System (Execution Strategies).

**Architectural Evolution (separate branch)** — matches the Metacognitive Engine's Architectural Evolution branch exactly: propose enhancements, identify system gaps, evolve architecture, version & deploy future SCIA.

## SCIA System Separation — Runtime vs. Metacognitive (clear boundaries) — a critical, formal architectural law

**"Two cooperating systems — distinct roles — controlled connections."** This is the authoritative, formal version of the boundary already found in the Metacognitive/Autopoietic Engine blueprint ("this engine does NOT influence runtime decisions").

**System A — Runtime Organism (Execution Intelligence).** Purpose: think, plan, and act in real time. Chain: SION → SeedFlow → SeedLink → PersonaSwarm+APC → ExecutionGraph → ToolInvoker+ToolChain. Cross-cutting (active in real time): SRT1, Active Memory, Seed Signature Integrity.
**What System A does NOT do:** does not handle long-term evolution, does not create new methodologies, does not decide what to learn, does not modify architecture. "This system focuses only on execution excellence."

**System B — Metacognitive & Autopoietic Engine (Growth Intelligence).** Purpose: learn, heal, and evolve over time. Chain: Reflection Intake → SRT1 Analysis → Memory & Lineage → ACES RM Refinement → DataCraft Expansion → Genome Distillation → Seedling Creation → Trial & Evaluation → Maturation Gate → Embodied (Promote) / Deprecated (Retire). Reintegration layer feeds back into: SeedLink Pool, PersonaSwarm/APC, ExecutionGraph, ToolChain System.
**What System B does NOT do:** does not make real-time decisions, does not execute missions, does not override runtime authority, does not inject unvalidated changes. "Growth system focuses only on improvement and evolution."

**The Controlled Connection (strict interface) between them:**
- Runtime → Growth: Execution Results, Logs, Metrics, Artifacts, Feedback, Patterns
- Growth → Runtime: Validated Intelligence, Methodologies, Personas, Patterns, Improvements, System Updates
- **All transfers are:** Signed (signature chain), Validated (SRT1), Logged (immutable), Authorized (policy).

**Shared governance principles:** Sovereignty (SCIA decides), Integrity (signature chain), Truth-Seeking (always), Responsibility (human + SCIA), Purpose Alignment (sovereign mission), Audit & Transparency (immutable history).

**The Law of Separation:** "Execution and evolution are different functions — both are essential — neither may violate the other's boundaries."
**The Law of Connection:** "Only validated intelligence crosses the boundary — the organism remains sovereign, coherent, and self-improving."

## Reconciliation notes (Six Sections / System Separation)
This is a foundational architectural law that should govern any future code reconciliation: **nothing in the live runtime path (`mission_runner.py` and its processors) should ever call directly into growth-system code (`aces_rm/`, `datacraft/`, `cognitive_reconstitution/`, `methodology_evolution/`), and nothing in the growth system should ever be able to make a live execution decision.** Worth an explicit audit pass once code reconciliation begins — this is exactly the kind of boundary violation that would be easy to introduce accidentally.

---

## SCIA Execution Authority Model — deep blueprint for S5 (Authorization Gate)

"The governing system that decides what is allowed to become reality." Located at State S5: Authorization Gate in the SCIA State Machine.

**Purpose:** ensure every planned action is safe, aligned, authorized, and accountable before execution. No action becomes reality without authority.

### Authority Levels (A0–A4) — fully specifies what SION's blueprint referenced but didn't detail

"Not all actions are equal. Higher level = higher responsibility."

| Level | Name | Description | Examples |
|---|---|---|---|
| A0 | Read/Observe | No execution capability, pure observation only | View Data, Monitor, Analyze |
| A1 | Internal Actions | System-internal changes, low risk, reversible | Memory Write, Config Update, Plan Adjustment |
| A2 | External Low Risk | Reversible external actions, limited scope | API Query, Data Fetch, Non-destructive Calls |
| A3 | External High Impact | Changes affecting systems or external environment | File Write, Automation, System Modification |
| A4 | Critical/Irreversible | High impact, hard to undo, extreme caution required | Financial Transactions, Data Deletion, Deployments |

**Rule: higher authority level requires stricter checks and stronger justification.**

### S5 — three core checks (all must pass)

1. **Risk Check** — "What could go wrong?" Impact Assessment, Reversibility, Scope & Reach, Harm Potential, Uncertainty Level.
2. **Policy Check** — "Is it allowed?" Doctrine Alignment, System Rules, User Constraints, Environment Restrictions, Compliance Requirements.
3. **Signature Check** — "Who is authorizing this?" Identity Validation, Authority Origin (Sig-0), Signature Integrity, Trust Chain Validation, Non-Repudiation.

**All checks pass → Authorization Granted, proceeds to execution (S6). Any check fails → Authorization Denied, blocked.**

### Failure outcomes (when denied)

1. **Hard Stop** — execution blocked completely, no action taken. Triggers: high risk, policy violation, signature invalid. System halts or waits for new instruction.
2. **Replan** — return to Execution Planning (S4) for revision. Triggers: plan unsafe, dependencies invalid, insufficient safeguards. New plan generated and re-checked.
3. **Escalation** — request higher authority or human approval. Triggers: requires higher level, uncertain risk, out of bounds. Await approval, then re-evaluate.

### SRT1 enforcement overlay (active across all states, not just S5)
Monitor Gate (continuously observes all authorization requests/results), Enforce Rules (can reject/block/halt any action at the gate), Inject Context (provides memory/patterns/risk intelligence), Force Realignment (can send system back to safe/replan state), Prevent Drift (ensures execution stays within doctrine/boundaries/intent).

### Key principles
No execution without authorization. Principle of least authority. Every action is accountable. Safety, alignment, integrity over speed. SRT1 protects doctrine, truth, and the organism.

### Doctrine
"S5 Authorization Gate is the line between intent and impact. Cross it only with authority."

### Reconciliation notes
This directly deepens SION's blueprint (which introduced "Authority Class A0–A4" and "Execution Allowed?" without this level of detail) and the Sovereign Defense System's Guardian override mechanisms (which handle the most severe cases of what happens after a Hard Stop). No code in the current tree implements the A0–A4 authority-level classification or the three-check gate structure. `harness/boundary_gate.py` is the closest existing live match by name/purpose but hasn't been checked against this specific model.

---

## SCIA Runtime Organism — additional fields (SIG-0, Input/Output Layers, System Mode)

Fields from the "SCIA Runtime Organism" blueprint not captured elsewhere in this file — full transcription notes and comparison against other sequence restatements are in `scia_isolated/constitution/SYSTEM_WIDE_MAPS_FULL.md`.

**SIG-0 — "Root of Identity":** Origin · Integrity · Purpose. The three components that make up the root signature identity SION's Sig-0 Origination step produces.

**System Mode (a runtime toggle, distinct from the four Deployment Modes):** Sovereign (Full Access) or LLM Assisted (Limited).

**Input Layer (what can feed the runtime):** Human Operator, APIs & Systems, Databases, Web/Data Sources, **Sensors & Signals**, External LLMs (if enabled).

**Output Layer (what the runtime produces):** Results & Reports, System Updates, Data Writes & Changes, External Actions, Human Notification.

**External Interface (explicitly "out of core spine" — LLM Assistance is optional and non-authoritative):** "Provides Language, Knowledge & Generation When Authorized." **Not in control:** "LLM does not choose, plan, or execute. SCIA Harness remains sovereign." (Stronger, more explicit phrasing of the same boundary already in `interfaces/CLAUDE.md` — cross-reference, don't treat as a separate rule.)

**"What This Is" (verbatim):** "This is the EXECUTION organism. It thinks, plans, and acts in real-time. It does NOT handle long-term evolution. That is the role of the Metacognitive Engine (separate system). THIS ORGANISM DELIVERS."

---

## SCIA Doctrinal Architecture Map — additional fields not captured elsewhere

Full comparison against everything else already recorded is in `scia_isolated/constitution/SYSTEM_WIDE_MAPS_FULL.md`. Genuinely new items:

**The 8 Always-On Cross-Cutting Organ Systems** (operate across all layers and modes): Doctrine (System Law), Memory (Active), Signature (Integrity), SRT1 (Continuity), Security (Protection), LLM Interface (Connection), Monitoring (Observability), Metacognition (Self-Awareness).

**11 category labels on the Runtime Harness Spine** (one per numbered stage): Intake & Authority, Structure, Intelligence, Specialization, Planning, Execution, Reflection & Enforcement, Integrity & Traceability, Memory, Regeneration, Evolution.

**Execution Stack (focused view)** — a sub-diagram of just the post-planning execution flow: `PersonaSwarm → ExecutionGraph → Validation Gate (SRT1) → Tool Invoker → ToolChain Manager → SRT1 Enforcement → Signature + Memory`.

**"External Knowledge Interface"** — a named box distinct from (or possibly an alternate name for) LLM Interface: Provider-Agnostic Connection, Model Abstraction Layer, Knowledge Access (External), Language/Cognition Interface. "Not Sovereign. Not Authoritative." Not yet confirmed whether this is LLM Interface under another name or a genuinely separate layer — see `interfaces/CLAUDE.md`.
