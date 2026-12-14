# SCIA Harness Extraction Report (Anatomical Taxonomy)

## SCIA Integration Rule (The Law)
Every extracted pattern identified in this report must eventually sit beneath this control path. **No repo file is allowed to bypass that path.**
```text
Original Seed Security
↓
SION
↓
SeedFlow
↓
SeedLink
↓
PersonaSwarm
↓
ExecutionGraph
↓
Execution Authority
↓
ToolInvoker / ToolChain
↓
SRT1 + Seed Signature + Memory
```

---

## 1. Skeletal System (Runtime/session/config structure)
*Use for: session persistence, resume, config hierarchy, permission lifecycle, MCP lifecycle.*

**Target SCIA Modules:** SCIA Harness Shell, Runtime Session Engine, Operator Continuity

- **`rust/crates/runtime/src/session.rs`**
  - **Function:** Manages session persistence and state loading.
  - **Extraction:** Rebuild the mechanical file I/O layer for SCIA's Session Engine.
- **`rust/crates/runtime/src/config.rs`**
  - **Function:** Defines configuration hierarchy (User/Project/Local).
  - **Extraction:** Rebuild for the SCIA Harness Shell config tree.
- **`rust/crates/runtime/src/permissions.rs`**
  - **Function:** Lifecycle and schemas for permission modes.
  - **Extraction:** Keep/Study Deeply for SCIA's Original Seed Security layer.
- **`rust/crates/runtime/src/mcp*`**
  - **Function:** MCP lifecycle management.
  - **Extraction:** Reserve/Rebuild for future tool extensions within the Harness Shell.
- **`rust/crates/runtime/src/bootstrap.rs`**
  - **Function:** Fast-path mechanical system startup.
  - **Extraction:** Rebuild for SCIA Harness Shell boot sequence.

---

## 2. Muscular System (Tool execution mechanics)
*Use for: Bash, read/write/edit, grep/glob, web search/fetch, tool schemas, dispatch pattern.*

**Target SCIA Modules:** ToolInvoker, ToolChain Manager, Execution Domain Substrate

- **`rust/crates/tools/src/lib.rs`**
  - **Function:** Core schemas and tool dispatch pattern mapping.
  - **Extraction:** Rebuild mechanically into SCIA's `ToolChain Manager` and `ToolInvoker`.
- **`rust/crates/runtime/src/bash.rs`**, **`bash_validation.rs`**, **`sandbox.rs`**
  - **Function:** Controlled shell execution, timeout logic, and safety validation.
  - **Extraction:** Keep/Study Deeply. This is the exact muscle fiber for SCIA's Execution Domain Substrate.
- **`rust/crates/runtime/src/file_ops.rs`**
  - **Function:** Core read/write, grep/glob primitives.
  - **Extraction:** Keep/Study Deeply for native execution domain actions.

---

## 3. Cardiovascular System (State/event circulation)
*Use for: context movement, state persistence, logs, resumability, event flow.*

**Target SCIA Modules:** Reflex Memory Support, Execution Registry, Lineage Feed, SRT1 Observation Feed

- **`rust/crates/runtime/src/usage.rs`**
  - **Function:** Usage tracking and event records.
  - **Extraction:** Rebuild for SCIA's Reflex Memory Support and Observation Feed.
- **`rust/crates/telemetry/src/lib.rs`**
  - **Function:** Structured log emission and event flows.
  - **Extraction:** Keep/Study Deeply for the Lineage Feed.
- **`rust/crates/runtime/src/compact.rs`**
  - **Function:** Context movement and token sliding-window mechanics.
  - **Extraction:** Rebuild for Operator Continuity context movement.
- **`rust/crates/api/src/sse.rs`** & **`rust/crates/runtime/src/sse.rs`**
  - **Function:** Streaming and event circulation parsing.
  - **Extraction:** Rebuild to handle streaming input/outputs mechanically.

---

## 4. Nervous Wiring (Operator/control signaling)
*Use for: slash commands, REPL, status, export, session control, permission prompts.*

**Target SCIA Modules:** Operator Console, Control Surface, Execution Authority Interface

- **`rust/crates/commands/src/lib.rs`**
  - **Function:** Slash command routing, status checks, and memory control.
  - **Extraction:** Keep/Study Deeply. Direct deterministic control surface.
- **`rust/crates/rusty-claude-cli/src/input.rs`**
  - **Function:** REPL loop and terminal interactions.
  - **Extraction:** Keep/Study Deeply for the Operator Console.
- **`rust/crates/runtime/src/permission_enforcer.rs`**
  - **Function:** Execution gating and permission prompts.
  - **Extraction:** Keep/Study Deeply. This maps directly to the Execution Authority Interface.
- **`rust/crates/plugins/src/hooks.rs`**
  - **Function:** Pre/post execution signaling.
  - **Extraction:** Reserve/Rebuild for advanced operator signaling.

---

## 5. Validation Skeleton (Deterministic tests)
*Use for: mock provider, scenario tests, permission approval/denial tests, multi-tool testing.*

**Target SCIA Modules:** Validation Harness, Provider Test Harness, Failure Injection Suite

- **`rust/crates/mock-anthropic-service/src/lib.rs`** & **`main.rs`**
  - **Function:** Deterministic mock provider.
  - **Extraction:** Rebuild. The backbone for testing the SCIA execution loop without external AI.
- **`rust/mock_parity_scenarios.json`**
  - **Function:** Standardized scenario JSON structures.
  - **Extraction:** Keep/Study Deeply.
- **`rust/scripts/run_mock_parity_diff.py`** & **`run_mock_parity_harness.sh`**
  - **Function:** Execution harness for scenario diffs.
  - **Extraction:** Rebuild for SCIA Provider Test Harness.
- **`rust/crates/compat-harness/src/lib.rs`**
  - **Function:** Structural tool validation.
  - **Extraction:** Rebuild for the Validation Harness.

---

## Secondary Scan Targets (Reference Only)
*To be used **ONLY** for documentation clues, parity status, and naming comparisons. **Not as implementation source.***

- `USAGE.md`, `PARITY.md`, `ROADMAP.md`, `PHILOSOPHY.md`
- `src/` (Python source)
- `tests/` (Python tests)

**Explicit Anti-Contamination Rules:**
- Do NOT use `src/` as the primary implementation substrate.
- Do NOT treat Python parity files as canonical if Rust has equivalent implementation.
- Do NOT adopt `ConversationRuntime` or model-first agent loops as SCIA intelligence.
- Do NOT map skills to reasoning methodologies.
