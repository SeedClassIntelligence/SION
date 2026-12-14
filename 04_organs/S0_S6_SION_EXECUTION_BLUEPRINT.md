# SCION — Execution Blueprint (Focus Build)

**Source of truth for this folder:** `constitution/blueprints/SCION - EXECUTION BLUEPRINT (FOCUS BUILD).webp` (uploaded by the founder 2026-07-07 as `SION COGNIGTIVE BLUEPRINT.png`, converted per the standing PNG→WebP protocol). This blueprint **replaces** the two retired SION blueprints ("SION — Mission Authority & Entry Organ" and "SION — The Sovereign Execution Authority (Process Overview)"), both deleted at the founder's instruction on 2026-07-07. Everything below is transcribed from the new image directly.

**Founder's authority note (2026-07-07):** each organ's individual cognitive blueprint is MORE authoritative than the ecosystem-level maps, because the founder discovered many processes were missing when the ecosystem maps were drawn. Where an individual blueprint and an ecosystem map disagree, the individual blueprint wins for that organ.

**Naming:** the blueprint titles this organ **SCION — Sovereign Intent Operator & Executor**. The codebase and all prior docs use **SION**. Same organ; the folder/module names are not being churned mid-build. Recorded here as the blueprint's official expansion of the name — flag for the founder if a codebase-wide rename is ever wanted.

---

## Header law (verbatim)

**"SCION IS THE GREETER AND THE EXECUTOR."**
**"SCION DOES NOT THINK OR PLAN. SCION EXECUTES APPROVED PLANS AND DELIVERS VERIFIED RESULTS."**

**SCION PURPOSE:** Execute approved plans with precision, safety, and traceability. SCION invokes tools, operates systems, and delivers results.

## Core Doctrine (5)
1. **Intent First** — Understand before anything else.
2. **Permission Always** — Execute only when allowed.
3. **Signed Always** — Seed Signature protects intent and results.
4. **Trace Everything** — ExecutionGraph records every action.
5. **Return Always** — SCION receives results, verifies, and responds.

## Key Principles (5)
- SCION is not self-authorized.
- SCION does not bypass SeedFlow, Security, or Human Approval.
- Every action is planned, signed, and traceable.
- Results must be verified and recorded.
- Memory and learning happen after execution through SRT-1.

## The nine-stage pipeline

### 1. INTAKE (SCION as Greeter)
`User/Human → SCION Greets & Listens → Intent Capture (raw input) → Clarify & Ask (if needed) → Intent Lock (locked intent)`
**Output: Locked Intent Package.**

### 2. SEEDFLOW (Meaning & Readiness)
Meaning Interpretation · Requirement Extraction · Context & Constraint Analysis · Risk & Impact Analysis · Readiness & Feasibility Check.
**Output: SeedFlow Package.**

### 3. AUTHORIZATION GATE
- **Security / Runtime Law** — Check Authority · Check Boundaries · Check Permissions · Check Policy
- **Seed Signature** — Sign Intent Lock · Sign SeedFlow · Sign Execution Plan · Sign Contracts
- **Human Approval (If Required)** — Review Plan · Approve/Modify · Deny/Request More Info
**Output: Approved Execution Contract.**

### 4. PLAN (Prepared BEFORE SCION)
Action Decomposition · Step-by-Step Plan · Tool Selection · Dependency Mapping · Success Criteria · Rollback/Recovery Plan.
**Output: Execution Plan.**
*(The plan is prepared before SCION — SCION does not plan; the planning organs do.)*

### 5. EXECUTION (SCION as Executor)
- **5A. TOOLINVOKER (Atomic Action Engine)** — executes a single, atomic tool call with full safety, validation, and verification. Input: Tool Call (from Plan). Steps: Validate Parameters · Check Permissions · Call Tool/API/Service · Capture Raw Result. **Output: Tool Result.**
- **5B. TOOLCHAIN MANAGER (Multi-Step Orchestration)** — executes ordered steps, handles dependencies, loops, conditions, and parallel paths. Manage Sequence · Handle Conditions/Branching · Manage Loops & Retries · Manage Parallel Execution. (Flow figure: Start → Step 1 → Step 2 → Condition? → Yes: Step 3A / No: Step 3B → Step N.)
- **5C. TOOLS (Real-World Interface)** — "Tools are the hands of SCION. Execute actions in the real world." File System · Code/Script · Web/Browser · APIs/Services · Databases · Email/Messaging · Calendar · GitHub · AI Models · Other Tools.
- **TOOL REGISTRY** — catalog of all available tools. Each entry includes: Name · Description · Owner · Input Schema · Output Schema · Permissions · Capabilities · Connector Info · Status.

### 6. EXECUTION RESULT RETURN (Feedback Path — CRITICAL)
`Tool Result Return (raw result from ToolInvoker/ToolChain Manager) → Result Receiver (SION) (receives, normalizes, prepares for verification) → Verification (Validate Output · Check Success Criteria · Check Integrity · Check Errors/Warnings) → Action Outcome (Success/Partial Success · Failure/Needs Retry · Rolled Back)`
**Output: Execution Outcome Package.**

### 7. EXECUTIONGRAPH (Trace & Provenance)
Record Intent · Record Plan · Record Approvals · Record All Tool Calls · Record All Results · Record Decisions · Record Errors/Retries · Record Final Outcome — "Complete end-to-end trace of everything that happened."

### 8. HANDOFF (Post Execution)
- **Memory** — Store session facts · working memory · context · results
- **SRT-1** — Reflect · Detect Drift · Extract Lessons · Update Patterns
**"Learning happens after execution is complete."**

### 9. RESPONSE TO USER
SCION prepares the final response. User receives clear, verified results.

## What SCION Does (9)
Greets the user · Captures intent · Understands meaning · Gets permission · Executes through tools · Receives results · Verifies outcomes · Records everything · Delivers results to user.

## Data Flow Summary (9)
1. User → Intent Lock
2. SeedFlow → Meaning & Requirements
3. Security + Signature + Human Approval
4. Plan → Execution Plan
5. Execution → Tools (Atomic/Chained)
6. Results Return → Verification
7. Trace Everything → ExecutionGraph
8. Memory + SRT-1 → Learning
9. Response → User

## Guardrails (built into every stage, 5)
No Execution Without Permission · No Bypass SeedFlow or Security · Every Action Is Signed · Every Action Is Recorded · Every Result Is Verified.

## What SCION NEVER Does (5)
Execute without authorization · Change intent without approval · Bypass security or boundaries · Hide results or failures · Forget to record actions.

## System Property
Deterministic. Traceable. Verifiable. Adaptive (after execution). Sovereign.

## Legend (data flows)
Intent Flow · Authorization Flow · Execution Flow · Result Flow · Record/Trace Flow · Tool Access. Components (solid) vs External System (dashed).

## Footer (verbatim)
**"SCION EXECUTES. SCION DELIVERS. INTELLIGENT ACTION. REAL-WORLD IMPACT."**
**"BUILT FOR REAL-WORLD ACTION. GOVERNED BY LAW, SIGNED BY INTEGRITY. TRACEABLE BY DESIGN."**

---

## Retained founder resolutions (2026-07-06 — still binding, now natively confirmed by this blueprint)

- **Seed Packet** is the canonical name for the accumulated handoff artifact (synonym: Cognitive Handoff Package, the name still used in `intent_lock.py` — migrate when code is next touched).
- **ToolRegistry / ToolChain** are the canonical component names — and this new blueprint itself uses "Tool Registry" and "ToolChain Manager" natively. The retired blueprint's "Tooling Broker"/"Tool Chain Engine" vocabulary is gone from the new chart, exactly as the founder resolved.
- **"Execution Result Return"** — the founder's chosen plain name is now literally the blueprint's own Stage 6 title ("EXECUTION RESULT RETURN (FEEDBACK PATH — CRITICAL)").
- No separate "Degrade/Gate" component — the new blueprint has no such stage; its Authorization Gate (Stage 3) is Security/Runtime Law + Seed Signature + Human Approval, confirming the resolution that gating lives in Security/Verification, not in a new named component.

## Reconciliation status (2026-07-07)

**Doctrine Lock: complete** (this file, transcribed from the new image directly). **Code Alignment: executor half BUILT and verified (same day)**, per the founder's instruction to "continue the wire of SION, making totally autonomous... everything stays as a separate and independent organism that works cohesively together."

New pair: `sion_execution_data.py` + `sion_execution_engine.py` (`SionExecutionAuthority`) — SCION as Executor, stages 5–9:

- **Stage 3 support** — `build_contract()` assembles the Approved Execution Contract with a REAL security check (spdi hostile-pattern scan of intent and plan-step text + verification that every requested tool exists in the real `ToolRegistry`) and REAL signing (intent lock/plan/contract appended to the existing `SignatureChainEngine`; SIG-1/SIG-5 stages). `execute()` structurally refuses (raises `NotAuthorized`) any contract that is unsigned, security-failed, or missing required human approval — SCION is not self-authorized.
- **Stage 5** — dispatches through the EXISTING `tool_ecosystem` engines: `ToolInvoker` (5A) for single-step plans, `ToolChain` (5B) for multi-step (dependencies, conditions, parallel, compensation). No tool-calling reimplemented. Out-of-contract tools raise `ContractViolation` before anything runs.
- **Stage 6** — Execution Result Return: Result Receiver normalizes `InvocationResult`s; Verification runs the blueprint's four named checks as real, separately-recorded results (Validate Output; Check Success Criteria — callables run genuinely, string criteria checked mechanically against actual results and honestly reported unverifiable when unmet; Check Integrity — the outcome record is signed SIG-6 and `verify_record()`-verified for real; Check Errors/Warnings); Action Outcome maps to the blueprint's four states (Success / Partial Success / Failure–Needs Retry / Rolled Back, with ROLLED_BACK driven by `ChainExecutionResult.rolled_back`).
- **Stage 7** — every intent/plan/approval/tool-call/result/decision/error/final-outcome/handoff/response is recorded in the engine's always-on `trace`; an optional `trace_recorder` hook accepts the ExecutionGraph organ later without a hard dependency.
- **Stage 8** — `handoff()`: real `SRT1Engine.post_execution()` reflection when supplied; memory write via supplied writer; what wasn't handed off is reported honestly ("not handed off — no SRT1Engine supplied"), never implied.
- **Stage 9** — `respond()`: verified results only in `verified_results`; ALL failures disclosed structurally (`failures_disclosed`) — "never hide results or failures."

**Verified end-to-end** with real-world action: greeter half (`SionEngine.run`) → Seed Packet → signed contract (3 signatures) → 2-step ToolChain dispatch that actually wrote and read back a real file → SUCCESS with all criteria met and SIG-6-verified outcome → SRT-1 ALLOW reflection + memory write → response carrying the signed outcome. All guardrails verified refusing: hostile intent (score 0.48 → security fail → `NotAuthorized`), human-approval-required-but-not-granted (`NotAuthorized`), out-of-contract tool (`ContractViolation`), and a failing tool correctly produced FAILURE_NEEDS_RETRY with the failure disclosed. 37/37 tests pass.

**Organs stay independent:** only the tool ecosystem (SCION's hands, per the blueprint) is a required collaborator; chain engine, SRT-1, memory, and trace recorder are optional constructor parameters. Live-harness wiring (SeedFlow→SeedLink→PersonaSwarm consultation loop feeding this executor) remains Phase 4, on the founder's call.
