# Execution System — ToolInvoker + ToolChain Engine

"We plan intelligently. We execute precisely. We deliver real-world results." The Execution System is the action layer of SCIA. It transforms execution-ready intent and plans into real-world actions through atomic tool invocations and intelligent chaining.

**What it is:** composed of **ToolInvoker** (atomic execution) and **ToolChain** (orchestration engine). Together they execute plans produced by ExecutionGraph and decisions from PersonaSwarm — safely, reliably, and adaptively in the real world.

**Core principles:** Precision Over Speed (correct execution matters more than fast execution); Atomicity (every action is atomic, testable, verifiable); Determinism with Flexibility (predictable by design, adaptive by need); Safety & Containment (failures are contained, side-effects controlled); Observability (every action is logged, measured, traceable); Trust Through Verification (nothing is assumed, everything is verified).

**Inputs:** Execution-Ready Intent (ERI) from SeedFlow/PersonaSwarm, ExecutionGraph Plan (ordered steps with dependencies), Context & Constraints from Memory System, Tools & Connectors from Tool Registry, Policies & Guardrails from SRT1 Enforcement.

**Purpose:** execute actions with precision and reliability; orchestrate atomic and complex operations; handle dependencies, conditions, branching; ensure safety, integrity, recoverability; provide verifiable results and execution logs.

**What it is NOT:** not a planning engine, not a reasoning engine, not a data warehouse, not a knowledge base, not a UI/visualization layer, not an LLM, not a human replacement.

**Key capabilities:** Atomic Execution (execute any registered tool as a single action); Chained Orchestration (compose tools into intelligent execution flows); Conditional Logic (branch, loop, and adapt during execution); Parallel Execution (run independent actions concurrently); Error Handling (retries, backoff, fallback, and compensation); State Management (maintain execution state and checkpoints); Output Verification (validate outputs and ensure expected outcomes); Observability (real-time logs, traces, metrics and alerts); Safety Enforcement (policy, permission, and guardrail enforcement).

## Overview pipeline (9 steps)
Receive (execution intent and plan) → Validate (intent, permissions, preconditions) → Resolve (tools, dependencies, variables) → Dispatch (to ToolInvoker or ToolChain) → Execute (atomic or chained actions) → Monitor (progress, heartbeats, events) → Handle (errors, retries, exceptions) → Verify (results, outputs, side-effects) → Return (results and execution logs).

## ToolInvoker — Atomic Action Engine
"Executes a single, atomic tool with full safety, validation, and verification."

Flow: **Input** (parameters & context) → **Validate** (schema, types, limits) → **Execute** (call tool/connector) → **Verify** (validate result & side-effects) → **Output** (result, metadata, logs).

Capabilities: schema validation and parameter mapping, timeouts/retries/circuit breakers, idempotency keys to prevent duplicate effects, sandboxing and permission enforcement, result normalization and enrichment, detailed logs and metrics emission.

## ToolChain — Orchestration Engine
"Executes multiple tools in sequence, parallel, or conditional flows with state management."

Flow: `START → Step 1 → Step 2 → Condition? → (Yes) Step 3A / (No) Step 3B → END`

Capabilities: sequential/parallel/conditional execution, loops/branching/dynamic pathing, dependency resolution and topological ordering, state persistence across long-running chains, compensation/rollback/recovery, mid-chain validation and gating.

## Execution modes (four)

1. **Single Action Mode** — one intent → one tool. Best for simple, atomic tasks (create a file, send an email, query a database, call an API).
2. **Chain Mode** — multiple steps → one outcome; sequence of dependent actions (data ETL pipelines, multi-step API workflows, document generation, system configuration).
3. **Parallel Mode** — multiple actions in parallel; faster execution of independent tasks (data enrichment, bulk processing, multi-service calls, parallel validations).
4. **Adaptive Mode** — dynamically adapts during run, responds to events/results (decision trees, self-healing flows, complex automations, event-driven reactions).

## Execution lifecycle & state machine

`PENDING (queued/waiting) → VALIDATING (checking inputs/permissions/preconditions) → READY (all checks passed) → RUNNING (action(s) in progress) → WAITING (on external event/dependency) → COMPLETED / PARTIAL (warnings) / FAILED (after retries or unrecoverable error) / CANCELLED (by user/policy/timeout)`

Transition types: Automatic, Conditional, Manual, and Recovery Paths (each distinct).

**Note:** this is the Execution System's own local state machine. There is a separate, dedicated `SCIA STATE MACHINE.webp` blueprint (system-wide) not yet read — check whether that's a superset of this, or a distinct system-level state machine that this one reports into.

## Tool Registry
"Central catalog of all executable tools." Tool Metadata (name/version/description/owner), Input Schema (parameters, types, defaults), Output Schema (return types and structure), Capabilities (what the tool can do), Connector Info (endpoint/auth/protocol), Policies (rate limits/costs/permissions), Status (health/availability/last test).

**Example tool categories:** Communication (Email/SMS/Slack/Teams), Data (Database/File/API/Web), AI/ML (LLM/Embeddings/Models), DevOps (Docker/K8s/Terraform/CI-CD), Productivity (Calendar/Docs/Sheets), Search (Web/Vector), Custom (domain-specific).

## Error handling & recovery
Automatic Retries (configurable, exponential backoff), Fallback Actions (alternate tools/paths on failure), Compensation Actions (rollback side-effects, restore consistency), Dead Letter Queue (capture failed executions for manual review), Alerting & Notifications (notify on failures or anomalies).

## Safeguards
Permission Enforcement (only authorized tools and data), Rate Limiting (prevent abuse and overload), Resource Limits (CPU/memory/time/cost caps), Data Sensitivity Controls (masking/encryption/handling), Audit Logging (immutable, every action).

## Outputs
Execution Result (structured output of the action(s)), Artifacts (files, data, or generated content), Execution Logs (detailed step-by-step logs), Metrics & Telemetry (performance, latency, cost, usage), State Updates (updated context and memory), Events (triggers for downstream systems).

## Integrations
| System | Relationship |
|---|---|
| Tool Registry | Discover and invoke tools |
| Memory System | Read/write context and state |
| ExecutionGraph | Receive plans and dependencies |
| SRT1 Enforcement | Policy and guardrail validation |
| Monitoring System | Observability and alerting |
| External Systems | APIs, DBs, services, devices |

## Observability & insights
Live Dashboard (real-time execution status and metrics), Trace Viewer (step-by-step trace of executions), Performance Metrics (latency, throughput, success rates), Cost Tracking (track token, API, and resource costs), Anomaly Detection (detect failures and unusual patterns), SLA Monitoring (track SLAs and alerts), Reports (historical reports and analytics).

## Execution success formula
"Correct Intent + Reliable Tools + Safe Execution + Observability + Verification = Trusted Outcomes"

## Doctrine
"We plan intelligently. We execute precisely. We deliver real-world results."

**Bottom banner tags:** Atomic / Precise, Chained / Powerful, Safe / Secure, Observable / Transparent, Adaptive / Intelligent, Verifiable / Trusted.

## Section 6 of the SCIA Runtime Organism (system-wide summary diagram)

Per `SCIA RUNTIME ORGANISM - EXECUTION AND DELIVERY SYSTEM.webp`, this organ is Section 6, "EXECUTION SYSTEM — ToolInvoker + ToolChain" ("Atomic & Chained Execution With Real-World Action"), and its output is signed **SIG-6 "Execution Completed"** in the signature chain (SIG-0 through SIG-6). That diagram also names a distinct downstream **Output Layer** (separate from this file's own "Outputs" section above) consisting of: Results & Reports, System Updates, Data Writes & Changes, External Actions, Human Notification.

## VERBATIM AUDIT (2026-07-03)

**RESOLVED.** Original audit found 130 elements checked, 98 present, 32 missing (systematic description-dropping across 5 panels, bottom banner tags, and SIG-6/Output Layer terminology from the system-wide Runtime Organism diagram) — see `constitution/BLUEPRINT_VERBATIM_AUDIT.md` for the original itemized findings. All items have been added back to this file and re-verified against the source images directly.

## Reconciliation notes
`world_actions/world_actions_executor.py` (this organ's other current folder) has real logic but per the Master Architecture Audit contained a confirmed command-injection vulnerability (`shell=True` on weakly-validated input) — **FIXED**: `ToolInvoker.invoke_shell_execution` now runs the pre-split argv list with `shell=False`, so shell metacharacters (`;`, `&&`, `|`, backticks, `$()`) trailing an allow-listed binary are passed as literal arguments instead of being reinterpreted by a shell (verified: `echo hi; echo INJECTED > file` no longer creates `file`). The ToolInvoker/ToolChain split, the 4 execution modes, and the tool-registry schema are now implemented as new, standalone code in `tool_ecosystem/execution_structures.py` (dataclasses/enums/exceptions) and `tool_ecosystem/execution_engine.py` (`ToolRegistry`, `ToolInvoker`, `ToolChain`, `ExecutionSystem`), matching the blueprint's 9-step pipeline, ToolInvoker's 5-step flow, ToolChain's capabilities, the four Execution Modes, and the six named Outputs field-for-field. Not yet wired into `harness/`; `world_actions_executor.py` and `advanced_tool_ecosystem.py` are untouched aside from the shell=True fix.
