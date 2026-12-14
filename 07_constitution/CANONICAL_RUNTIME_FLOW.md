# SCIA Canonical Runtime Flow (locked, 2026-07-06)

This is the founder-confirmed, corrected end-to-end flow for a live mission,
using only terms already built this session. It supersedes any earlier,
looser restatement of the runtime sequence in this repo where the two
disagree — this document is the one to update if the flow changes again.

```
User
 ↓
SION (greeter) — intake, intent lock, Sig-0 origination
 ↓
SeedFlow — cognitive structuring (Understand → Reason → Prepare)
 ↓
SeedLink — selects methodology/intelligence AND the expert persona team
           (4-organ DNA extraction + Expert-Type Coupling → PersonaSwarmHandoff)
 ↓
PersonaSwarm — expert team CONTINUES CONVERSATION with the user
              (live, multi-turn consultation — not one-shot)
 ↓
User gives an explicit build/create/send command
 ↓
Security / Runtime Law — checks authority
 ↓
Seed Signature — signs the artifacts
 ↓
Human Approval — if required
 ↓
SION (executor) re-enters — dispatches real-world autonomous action
 ↓
ToolInvoker / ToolChain Manager — SION's atomic-action and multi-step
                                   orchestration engines
 ↓
ExecutionGraph — records every action, result, and decision (plan +
                 traceability record)
 ↓
Verification
 ↓
SRT-1 + Memory — receive the result after execution
 ↓
SION returns result (Execution Result Return / Tool Result Return)
```

## Key doctrinal points, stated explicitly

1. **SION is both greeter and executor** — two distinct appearances in one
   mission, not two organs. It intakes at the start, then re-enters at the
   end to dispatch execution once the user gives an explicit command. It
   does not execute in between; the middle of the flow (SeedFlow → SeedLink
   → PersonaSwarm consultation) is deliberately SION-free.
2. **SeedLink's job includes selecting the expert persona team**, not just
   methodology/intelligence DNA — its `PersonaSwarmHandoff` output is the
   mechanism.
3. **PersonaSwarm consultation is live and multi-turn**, not a one-shot
   internal reasoning pass. This is already real, built code —
   `core_architecture/persona_swarm/consultation_orchestrator.py` and
   `persona_dynamic_consultation.py` (`ConsultationSession`,
   `continue_consultation()`, `request_department_discussion()`,
   `request_full_team_synthesis()`) — kept from the pre-existing PACE-based
   v1 build specifically because it already does this job.
4. **No invented components.** Per the founder's direct resolution: no
   "Tooling Broker," no "Tool Chain Engine" as new components — `ToolRegistry`
   and `ToolChain` (already built in `tool_ecosystem/`) fill those roles.
   "Degrade/Gate" is not a fifth pipeline stage; it's error-handling logic
   inside Security/Runtime Law, Verification, and SRT-1.
5. **SION never performs the tool-calling work itself** — it dispatches
   through `ToolInvoker`/`ToolChain Manager`, which are the actual acting
   components. See `core_architecture/sion/CLAUDE.md`'s "SION is NOT" list:
   "Not the executor (ToolInvoker executes)" — SION *commands* execution,
   `ToolInvoker` *performs* it.

## Build status against this flow (as of 2026-07-06)

Every organ in this chain has been built standalone (data file + engine
file pair, verified end-to-end in isolation) per the SCIA Build Protocol's
Phases 1-3. **None of them are wired together yet.** This document exists
to lock the target shape of that wiring (Phase 4) before it starts:

| Stage | Organ | Built? | Wired into this flow? |
|---|---|---|---|
| Intake | SION | Yes (`core_architecture/sion/`) | No |
| Cognitive structuring | SeedFlow | Yes (`core_architecture/seedflow/`) | No |
| Methodology + persona selection | SeedLink | Yes (`core_architecture/seedlink/`) | No |
| Consultation | PersonaSwarm | Yes, two implementations — see note below | No |
| Security/Runtime Law | Security domain | Yes (`security/`) | No |
| Seed Signature | Signature chain | Yes (`security/signature_chain*.py`) | No |
| Execution dispatch | SION (executor) | Partial — needs `run()` extension, see `sion/CLAUDE.md` Reconciliation status | No |
| Atomic/chained execution | ToolInvoker / ToolChain | Yes (`tool_ecosystem/`) | No |
| Plan + traceability | ExecutionGraph | Yes (`core_architecture/execution_graph/`) | No |
| Reflection + memory | SRT-1 + Memory | Yes (`security/srt1_*.py`, `memory/`) | No |

**Note on PersonaSwarm's two implementations:** the blueprint-aligned rebuild
this session (`swarm.py`/`swarm_engine.py`) implements CSE ingestion through
`UnifiedIntelligencePackage` packaging — it does not itself implement the
live, multi-turn user consultation described above. That's the pre-existing
`consultation_orchestrator.py`/`persona_dynamic_consultation.py`. Wiring this
flow means connecting **both** — the new engine's activation/gap-filling
pipeline feeding into the existing consultation session mechanism, not
choosing one over the other.

CREATOR
    William Darnell Jernigan IV — Patent USPTO #63/827,977
