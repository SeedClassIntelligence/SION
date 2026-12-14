# world_actions — actuation component of the Execution System

**This folder is not a separate organ.** It holds the **actuation** component of
the Execution System — `world_actions_executor.py::WorldActionsExecutor`, SION's
permission-bound execution surface (live: imported by
`harness/sion_orchestrator.py`, `harness/boundary_gate.py`,
`harness/scia_state_manager.py`).

**Canonical Execution System doctrine lives in `tool_ecosystem/CLAUDE.md`.** Do
not re-transcribe the Execution System blueprint here — this file previously
duplicated `tool_ecosystem/CLAUDE.md` in full, which is the "one organ documented
in two folders" defect that the Architecture Stabilization pass removed (D5,
2026-07-10). Read `tool_ecosystem/CLAUDE.md` for the ToolInvoker + ToolChain
doctrine and the Execution System blueprint transcription; this note governs only
the actuation code in this folder.

Authority order is unchanged: the Execution System blueprint image →
`SCIA_CONSTITUTION.md` → root `CLAUDE.md` → code (see
`constitution/AUTHORITY_PRECEDENCE_LAW.md`).
