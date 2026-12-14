# SCIA Harness Blueprint — 09 · EXECUTIONGRAPH (PLANNING) HARNESS (CANDIDATE)

> **Status: CANDIDATE (provisional organ).** **Law (authority):** CB-008 ExecutionGraph
> — **provisional**, working source `blueprints/EXECUTIONGRAPH.webp` (~90–95%); no
> ratified MD yet. Consolidated by `../SCIA_MASTER_ARCHITECTURE.md` §9;
> operationalized by `../SCIA_RUNTIME_WALKTHROUGH.md` Step 11. MD = law where it
> exists; `.webp` = reference; full-organism maps = discovery-only.
>
> **Numbering note:** the creator's earlier 9-harness tree folded ExecutionGraph
> into "Execution." The law (Master Doc Law 7 "planning is separate from execution";
> ExecutionGraph = §5 planning; State Machine S4 vs S6; distinct `.webp` + distinct
> code folder) makes ExecutionGraph a **distinct harness (S4)** → the set is **10**,
> with Execution at position 10. This is CANDIDATE pending the creator's admission
> of the 10-count.
>
> **Assertion classes:** `EXPLICIT` · `DERIVED` · `AMBIGUOUS` · `MISSING` · `CONFLICTING`.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint
- ExecutionGraph = **Planning Skeleton & Traceability Engine** at **S4** — converts execution-ready intelligence into a traceable, ordered action plan. `EXPLICIT` (EXECUTIONGRAPH.webp; Master Doc §9; State Machine S4).
- Distinct from Execution (S6): "ExecutionGraph plans. It does not execute." `EXPLICIT` (Master Doc §9.4; Law 7).

## 01 · Identity
- **Name:** ExecutionGraph (Planning) Harness. `DERIVED` (target names it "Planning & Execution Design"; §5). **Organ:** ExecutionGraph. `EXPLICIT`. **Contract:** `execution` planning-half (target has one `execution` contract; planning vs actuation split is `AMBIGUOUS` → §29). **State:** S4. `EXPLICIT`.

## 02 · Purpose
- Turn the validated/realized intelligence (UIP / ERI) into a signed, risk-aware, traceable execution plan (graph of actions, decisions, verifications) — the reliable blueprint that drives, but does not perform, execution. `EXPLICIT` (EXECUTIONGRAPH.webp; Master Doc §9.2).

## 03 · Responsibility
- **Owns (7-step creation pipeline):** Ingest & Understand → Decompose & Model → Build Graph Skeleton → Analyze & Order (topological sort, critical path) → Risk & Rollback Engine → Verify Plan → Sign & Finalize (Sig-N). `EXPLICIT` (EXECUTIONGRAPH.webp; verified code).
- **Owns:** dependency graph, action sequencing, branching/decisions, risk tagging, rollback/compensation, verification integration, resource/tool mapping, traceability/lineage, plan adaptation (re-planning), signature. `EXPLICIT`.
- **Does NOT own:** execution (ToolInvoker/ToolChain), cognition, coupling, realization. `EXPLICIT` (Master Doc §9.4; Law 7).

## 04 · Inputs
- **Execution-Ready Intent (ERI) from SeedFlow / the validated UIP from PersonaSwarm** (the Walkthrough routes it *after* the Consultation Council), plus context/constraints (Memory), available tools (Tool Registry), policies/guardrails (SRT-1). `EXPLICIT` (EXECUTIONGRAPH.webp inputs; Walkthrough Step 11).

## 05 · Outputs
- **ExecutionPlan (graph)** — signed & verified plan artifact · node list with dependencies · risk & rollback map · estimated timeline & resources · verification & checkpoint map · traceability & lineage log · quality metrics. `EXPLICIT` (EXECUTIONGRAPH.webp; verified code `ExecutionPlanPackage`). Signed **SIG-5** ("Plan Designed"). Handed to the Execution System via the 6-step dispatch (Signed Plan → Validation Pass → Resource Lock → Context Snapshot → Dispatch → Execution Start). `EXPLICIT`.

## 06 · Components
- Node types (Action/Decision/Verification/Data/Start-End) · Edge types (Dependency/Critical-Path/Optional/Rollback/Data-Flow) · Risk tagging (H/M/L) · Rollback points (every H/M step) · Verification nodes (gate progression) · Seed Signature checkpoints · SRT-1 checkpoints · Quality metrics (Completeness/Dependency-Accuracy/Risk-Coverage/Verification-Coverage/Plan-Fitness/Overall). `EXPLICIT` (EXECUTIONGRAPH.webp; verified in code).

## 07 · Cross-Harness Systems
- **SRT-1** (plan-validity/risk/policy checkpoints; "SRT1 violations block plan activation") · **Seed Signature** (SIG-5) · **Memory** (context/patterns/lineage) · **Tool Registry** (tools/schemas/capabilities) · **State Machine** (tracks plan state transitions). `EXPLICIT` (EXECUTIONGRAPH.webp integrations).

## 08 · Processing
- Ingest ERI/UIP → decompose to nodes → build skeleton (dependency edges) → topological sort + critical path → risk-tag + attach rollback (every H/M) → add verification checkpoints + SIG/SRT-1 checkpoints → sign & finalize (SIG-5) → dispatch-ready package. Re-planning on change: detect → impact → replan subgraph → re-validate + re-sign → resume. `EXPLICIT` (EXECUTIONGRAPH.webp; verified code `run` + `replan_subgraph`).

## 09 · Contracts
- Consumes the `expert_runtime` contract (UIP) [or `seedflow` ERI]. Produces the plan contract → Execution. `EXPLICIT` (artifacts exist) / `DERIVED` (formal `contracts/` layer MISSING; whether planning + execution share one `execution` contract or split is `AMBIGUOUS`).

## 10 · State
- **Owns:** the plan/graph state (nodes, edges, critical path, risk, rollback, verification, signatures, quality) until finalized; frozen plan packages. `EXPLICIT` (verified code — packages frozen; replan produces a new signed package). Does NOT own sequencing or execution state. `EXPLICIT`.

## 11 · Authority
- Authority to **block execution** without a valid, signed, re-validated plan; to require rollback on every H/M-risk step; to refuse a non-DAG (cyclic) plan. `EXPLICIT` (EXECUTIONGRAPH.webp enforcement; verified code raises `CyclicDependency`, `MissingRollbackForHighRisk`, `UnvalidatedPlanExecution`). No execution authority itself.

## 12 · Governance
- Enforcement rules (all `EXPLICIT`, verified in code): no execution without a valid ExecutionGraph · no unvalidated plan executed · all changes require re-validation + re-signature · all H-risk steps have rollback · all nodes traceable/logged · SRT-1 violations block plan activation.

## 13 · Capabilities
- Decompose, model, sequence (topological), critical-path, risk-tag, rollback-plan, verify, sign, re-plan. `EXPLICIT`. NOT: execute, reason, couple. `EXPLICIT`.

## 14 · Participants
- Sovereign structural planning — no participant/LLM required. **Honest gap:** current decomposition/risk-tagging is keyword/structural heuristic (not deep), and Decision-node branching is modeled but not generated (linear chain + verification). Deeper planning is sovereign work; optional LLM only as bounded assist. `EXPLICIT` (verified code + its own docstring).

## 15 · Events
- Emits: plan-built, critical-path-identified, risk-tagged, plan-signed, dispatch-ready, replan events. `DERIVED`. No event bus. `MISSING`.

## 16 · Artifacts
- Signed ExecutionPlan package (SIG-5) + traceability/lineage log. `EXPLICIT` (verified code).

## 17 · Memory
- Reads context/patterns/lineage; the plan + trace feed the ExecutionGraph archive (Walkthrough Step 17). `EXPLICIT`.

## 18 · Regenerative Intelligence
- Planning patterns are a reintegration target for the Metacognitive engine (System B). ExecutionGraph itself does not regenerate. `EXPLICIT` (Full Organism Map reintegration targets; Law of Separation).

## 19 · External Interactions
- None. Maps tools by reference (Tool Registry); actuation is the Execution System's. `EXPLICIT`.

## 20 · Execution
- None — planning only. Dispatch hands a signed plan to Execution; ExecutionGraph does not act. `EXPLICIT` (Master Doc §9.4; verified `dispatch_to_execution` only hands off).

## 21 · Failure
- Cyclic graph → refuse (non-DAG); H/M step without rollback → refuse; unvalidated/unsigned plan → refuse dispatch. State Machine: S4 fail → return to S2 or S4. `EXPLICIT` (verified code; State Machine).

## 22 · Obligations
- Must produce a signed, validated, rollback-covered, traceable plan; must re-validate + re-sign on any change; must never dispatch an unvalidated plan. `EXPLICIT`.

## 23 · Security
- Beneath Sovereign Defense + SRT-1; plan activation blocked on SRT-1 violation. `EXPLICIT`.

## 24 · Provenance
- SIG-5 on the plan; per-node traceability/lineage log; SIG checkpoints at milestones. `EXPLICIT`.

## 25 · Observability
- Plan quality metrics (Completeness/Dependency-Accuracy/Risk-Coverage/Verification-Coverage/Plan-Fitness/Overall 0–100), SRT-1-monitored. `EXPLICIT` (EXECUTIONGRAPH.webp; verified code).

## 26 · Relationships
- Upstream: **Expert Runtime (S3)** UIP (post-Consultation-Council). Downstream: **Execution System (S6)** via 6-step dispatch. Uses: SRT-1, Seed Signature, Memory, Tool Registry, State Machine. `EXPLICIT`.
- **Distinct from Execution** (Law 7) — this is the seam the creator's 9-tree collapsed. `EXPLICIT`.

## 27 · Verification
- Verified (repo, this session): `ExecutionGraphEngine.run()` end-to-end — 8 nodes/7 edges, topological sort + critical path, HIGH-risk node auto-rollback, SIG-signed plan, quality metrics, 6-step dispatch handoff. Refusals verified (cyclic, missing-rollback, unvalidated-dispatch). `EXPLICIT`.
- Wired at S4 in the State Machine driver (this session). `EXPLICIT`.
- NOT verified: Decision-node branching generation; deep (non-heuristic) decomposition/risk. `MISSING`/gap.

## 28 · Implementation (evidence)
- **Repository:** `scia_isolated/`.
- **Mapped organ code:** `core_architecture/execution_graph/graph_engine.py` (`ExecutionGraphEngine`, 7-step `run` + `dispatch_to_execution` + `replan_subgraph`) + `graph.py` (node/edge/risk/plan/quality dataclasses). Own folder, distinct from `tool_ecosystem/`.
- **Mapped contracts:** `ExecutionPlanPackage` + 7 named outputs (no formal `execution`-planning contract file). **States:** S4. **Events:** none. **Calls:** UIP → `ExecutionGraphEngine.run` → signed plan → `dispatch_to_execution` → Execution.
- **Implementation status:** COMPLETE (~95% blueprint-faithful) + wired at S4 (this session) — but cognition depth heuristic; Decision-branching not generated; no clean `executiongraph/` (or `planning/`) harness folder; CB-008 provisional (no ratified MD).
- **Constitutional-compliance status:** 7-step pipeline + enforcement refusals verified; SIG-5 signing; SRT-1 checkpoints present (block-on-violation is structural). Planning/execution separation (Law 7) honored.

## 29 · Unresolved
1. **Harness count / packaging** — ExecutionGraph as its own harness (S4) vs folded into "Execution" (creator's 9-tree). Law supports distinct; creator admission of the **10-count** pending. `AMBIGUOUS`.
2. **CB-008 has no ratified MD** — provisional `.webp` only; needs conversion + ratification. `MISSING`.
3. **Contract split** — one `execution` contract for plan+act, or separate planning vs actuation contracts? `AMBIGUOUS`.
4. **Decision-node branching + deep planning** — modeled not generated; heuristic depth. `DERIVED` (gap).
5. **Clean harness folder** + formal contract — `MISSING`.

## 30 · Completion Gate
- **NOT COMPLETE (but strongest back-half organ by code).** The 7-step planning pipeline is implemented, ~95% blueprint-faithful, verified, and wired at S4. Withheld on: CB-008 not converted/ratified (no MD law); the 10-harness admission; the contract split; Decision-branching/deep-planning gap; missing clean folder + formal contract. Completion withheld on those, not on the planning doctrine.
