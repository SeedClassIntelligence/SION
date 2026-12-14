# ExecutionGraph — Planning Skeleton & Traceability Engine

"A plan without a graph is a guess. A graph without trace is a risk. ExecutionGraph turns intent into a reliable path to results." ExecutionGraph transforms execution-ready intent (ERI) into a verified, risk-aware, traceable plan skeleton that drives the Execution System.

**What ExecutionGraph is:** "the planning skeleton and traceability engine of SCIA. It converts execution-ready intent into a dependency graph of actions, decisions, and verifications. It defines the 'what, when, how, and why' before any action is executed."

**Core principles:** Intent Driven (plan from verified intent, not assumptions); Dependency Aware (respect prerequisites and relationships); Risk Conscious (identify, score, mitigate risks early); Verifiable by Design (every step has a validation strategy); Traceable End-to-End (every action is linked, logged, traced); Adaptable (re-plan when context or risks change).

**Inputs:** Execution-Ready Intent (ERI) from SeedFlow/PersonaSwarm, Context & Constraints from Memory System, Available Tools & Capabilities from Tool Registry, Data & Information from Memory/External Systems, Policies & Guardrails from SRT1 Enforcement, Preferences & Objectives from User/System.

**Purpose:** structure work into an optimal execution plan; model dependencies, order, risks, choices; enable traceability, verifiability, rollback; provide a reliable blueprint for execution; ensure alignment with truth, safety, goals.

**What ExecutionGraph is NOT:** not a static checklist, not a to-do list, not a replacement for execution, not a best-guess plan, not untraceable or opaque, not immune to change.

**Key capabilities:**
1. **Dependency Graph Creation** — Builds accurate relationships.
2. **Action Sequencing** — Orders actions optimally.
3. **Branching & Decisions** — Models choices and conditions.
4. **Risk Tagging** — Scores and tags every node.
5. **Rollback & Compensation** — Defines recovery for failures.
6. **Verification Integration** — Adds checkpoints and tests.
7. **Resource & Tool Mapping** — Maps tools, data and owners.
8. **Traceability & Lineage** — End-to-end plan trace.
9. **Plan Adaptation** — Replan on change or risk.
10. **Signature & Integrity** — Signed, immutable plan artifact.

## Creation pipeline — 7 steps

1. **Ingest & Understand** — ingest ERI, context, goals, constraints
2. **Decompose & Model** — break into atomic actions, decisions, verifications
3. **Build Graph Skeleton** — create nodes and dependency relationships
4. **Analyze & Order** — topological sort; identify critical path and bottlenecks
5. **Risk & Rollback Engine** — risk-tag steps; attach rollback and compensation
6. **Verify Plan** — add verification checkpoints and fit-for-purpose tests
7. **Sign & Finalize** — sign with Seed Signature (Sig-N) and lock plan

## Graph anatomy

**Node types:** Action (do something), Decision (choose a path), Verification (check/validate), Data (input or output artifact), Start/End (boundaries).
**Edge types:** Dependency (must happen), Critical Path (drives duration), Optional (may happen), Rollback (recovery path), Data Flow (carries data).
**Risk tagging:** High (needs mitigation), Medium (monitor closely), Low (acceptable).
**Rollback points:** defined for every high/medium risk step; includes recovery action & scope.
**Verification nodes:** ensure correctness, fitness, safety; gate progression to next steps.
**Seed Signature checkpoints:** major milestones are signed; protects plan integrity.
**SRT1 checkpoints:** SRT1 monitors plan validity, risk, policy alignment; logs every change.

### Example skeleton flow
```
START → A1(Collect Requirements, Low) → A2(Analyze & Decompose, Low) → D2(Approach Decision, Medium)
  Path 1: → A3(Approach 1 Plan, Medium) → V1(Validate Approach, Low)
  Path 2: → A4(Approach 2 Plan, Medium) → V2(Validate Approach, Low)
→ A5(Design Solution, Medium) → A6(Implement/Execute, High) → V3(Verify Output, Medium)
→ D3(Success?) → Yes → END
              → No  → R1(Rollback/Compensate, High) → A7(Deploy/Deliver, Medium)
                       → V4(Final Validation, Low) → D3a(Output Artifacts)
```
Data nodes feed in alongside (e.g. D1 Requirements Doc, D2a Reference Data).

### Example plan metadata
```
Plan ID (Graph-ID): G-2025-05-18-000123
Seed ID (Sig-Ref): SIG-25A7F9-12
Created (UTC): 2025-05-18T10:42:31Z
Owner: SCIA-System
Version: 1.0.0
Status: Planned
Risk Profile: Medium
Estimated Duration: 2h 45m
Critical Path Length: 14 steps
Nodes (Total): 27
Signature: Sig-25A7F9-13
Integrity Status: Valid
```

## Plan traceability view (Example)

| Step | Node | Type | Depends On | Risk | Sig | Status | Owner |
|---|---|---|---|---|---|---|---|
| 1 | A1 | Action | – | Low | ✓ | Planned | System |
| 2 | A2 | Action | A1 | Low | ✓ | Planned | System |
| 3 | D2 | Decision | A2 | Medium | ✓ | Planned | System |
| 4 | A3 | Action | D2(Path1) | Medium | ✓ | Planned | System |
| 5 | V1 | Verification | A3 | Low | ✓ | Planned | System |
| 6 | A5 | Action | A2 | Medium | ✓ | Planned | System |
| ... | ... | ... | ... | ... | ... | ... | ... |
| 27 | V4 | Verification | A7 | Low | ✓ | Planned | System |

## Plan → Execution handoff, 6 steps
1. **Signed Plan** — plan is signed (Seed Signature) and locked
2. **Validation Pass** — all verifications pass; plan is fit for execution
3. **Resource Lock** — required tools, data, resources are reserved
4. **Context Snapshot** — context, constraints, assumptions snapshotted
5. **Dispatch** — plan dispatched to Execution System (ToolInvoker/ToolChain)
6. **Execution Start** — first node activated; monitoring begins

## Risk, rollback, adaptation

- **Risk management:** identify risks early; score probability × impact; define mitigation strategies; attach rollback/compensation; re-evaluate continuously.
- **Rollback & compensation strategy:** identify failure point → trigger rollback path → execute compensation actions → restore consistent state → resume or replan.
- **Critical path analysis:** longest path determines duration; reduce bottlenecks; parallelize independent work; protect critical path from risks.
- **Plan adaptation (re-planning):** detect change (context/risk) → impact analysis on graph → replan affected subgraph → re-validate and re-sign → resume execution.

## Quality metrics (SRT1-monitored)
Completeness Score, Dependency Accuracy, Risk Coverage Score, Verification Coverage, Plan Fitness Score, Overall Quality Score (0–100).

## Enforcement rules
1. No execution without a valid ExecutionGraph.
2. No unvalidated plan can be executed.
3. All changes require re-validation and re-signature.
4. All high-risk steps must have rollback defined.
5. All nodes must be traceable and logged.
6. SRT1 violations block plan activation.

## Outputs
Execution Plan (Graph), Signed & Verified Plan Artifact, Node List with Dependencies, Risk & Rollback Map, Estimated Timeline & Resources, Verification & Checkpoint Map, Traceability & Lineage Log.

## Integrations
| System | Relationship |
|---|---|
| SeedLink | Provides structured intelligence |
| Memory System | Context, patterns, lineage |
| Tool Registry | Tools, schemas, capabilities |
| Execution System | Plan execution |
| SRT1 Enforcement | Policy, validation, monitoring |
| Seed Signature Protocol | Signing & integrity |
| **State Machine** | Tracks plan state transitions |

**Note:** State Machine appears again here, same as in SeedFlow's blueprint — this repeated reference across two organs confirms it's a real, recurring system-level component, not a one-off mention. A dedicated `SCIA STATE MACHINE.webp` blueprint exists in `blueprints/` and hasn't been read yet — read that before finalizing State Machine's role.

## Doctrine
"We plan with truth. We model with clarity. We execute with confidence. We trace every step. We adapt to reality. That is how SCIA delivers results."

## Footer taglines
Plan Smart · Trace Everything · Manage Risk · Verify Always · Adapt Continuously · Deliver Real Value

## VERBATIM AUDIT (2026-07-03)

Re-checked directly against the source image (two independent passes, consistent). Original pass found ~92 elements checked, ~88 present, gaps: (1) all 10 **Key Capabilities** descriptor sub-lines dropped (names kept — e.g. "Dependency Graph Creation" lost its "Builds accurate relationships." caption); (2) 2 **Plan Metadata** example fields dropped (`Created (UTC): 2025-05-18T10:42:31Z`, `Version: 1.0.0`); (3) the entire **"Plan Traceability View (Example)"** table missing — an 8-column, ~27-row worked example (Step/Node/Type/Depends On/Risk/Sig/Status/Owner); (4) bottom banner's 6 taglines missing (Plan Smart, Trace Everything, Manage Risk, Verify Always, Adapt Continuously, Deliver Real Value). All four gaps are now fixed in this file: the 10 capability descriptors are restored, the 2 metadata fields are added, the Plan Traceability View table is transcribed exactly as it appears in the image (rows 1–6, an ellipsis row, and row 27 — that is the full extent of the worked example shown in the source image itself), and the 6 footer taglines are added. Full detail: `constitution/BLUEPRINT_VERBATIM_AUDIT.md`.

## Reconciliation notes
No code in the current tree implements this node/edge/risk-tagging graph model. The audit's original assessment ("no dedicated folder exists for Execution Graph as its own organ") stands — this is a substantial, fully-specified gap, not a naming/location issue only.

**Folder-name collision, now resolved:** this `execution_domain/` folder's own `.py` files (`execution_domain_engine.py`, `decision_router.py`, `boundary_enforcer.py`, `types.py`, etc.) do **not** implement this ExecutionGraph blueprint at all — they implement an unrelated "Section 11" post-Reflection decision/routing layer (FINALIZE / REGENERATE / BLOCK_ESCALATE routing off of `ReflectionHandoffPackage`), which is a different concern from planning. Likewise `security/execution_graph.py` is a small, unrelated ad hoc execution-trace visualizer (start/end timers on a call tree), not this blueprint either. The real ExecutionGraph — Planning Skeleton & Traceability Engine implementation now lives in `core_architecture/execution_graph/` (`graph.py` for data types, `graph_engine.py` for the 7-step pipeline engine), following the same data/engine-file split used by `core_architecture/seedlink/dna.py`+`dna_engine.py` and `core_architecture/persona_swarm/swarm.py`+`swarm_engine.py`. It is standalone-constructible and takes a PersonaSwarm `UnifiedIntelligencePackage` as its Execution-Ready Intent (ERI) input, matching the blueprint's own "Inputs" list ("Execution-Ready Intent (ERI) from SeedFlow/PersonaSwarm"). Not yet wired into the live harness pipeline.
