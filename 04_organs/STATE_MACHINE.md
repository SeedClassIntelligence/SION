# State Machine — Behavioral Law & Execution Governance (driver)

**Source of truth:** `constitution/blueprints/SCIA STATE MACHINE.webp` (the
image is authority; this file is a supporting note). Canonical transcription:
`constitution/SCIA_CONSTITUTION.md` → "Canonical Runtime Sequence."

## What this folder is

The **governing driver** for the S0→S10 lifecycle. The inventory
(`constitution/architecture_stabilization/MASTER_COMPONENT_INVENTORY.md`,
component #9) found the state *enum* and SRT-1's per-state *checks* already
existed, but **nothing sequenced a mission through the governed transitions or
enforced the machine's laws.** `state_machine_driver.py` is that missing piece.

It is **additive** — added alongside `harness/mission_traverse.py`, not a
replacement. It composes the already-built, independently-verified organs into
one governed traverse and wires in the faithful-but-previously-unwired ones.

## The four laws — enforced structurally (guarded, not documented)

1. **Linear with Governance** — `_advance()` raises `TransitionError` on any
   forward skip. (Verified: `S3→S6` raises.)
2. **Execution is Gated** — S6 is unreachable unless S5 returns `authorized`.
   A denied gate routes to Hard-Stop/Replan/Escalation; S6 never runs.
   (Verified: a denied gate blocks S6.)
3. **Memory is Mandatory** — every cycle ends in S8, including blocked/denied
   cycles. (Verified: a gate block still commits S8.)
4. **SRT-1 can interrupt** — SRT-1 runs at S7; a HALT/ROLLBACK stops the cycle
   before it is declared successful.

## Organ wiring (state → owner)

| State | Owner organ | Source |
|---|---|---|
| S0–S3 | SION → SeedFlow → SeedLink → PersonaSwarm | delegated to `harness/mission_traverse.py` (or an injected UIP) |
| S4 | ExecutionGraph | `core_architecture/execution_graph/graph_engine.py` |
| S5 | S5 Authorization Gate | `security/s5_gate_engine.py` (real A0–A4 + Risk/Policy/Signature) |
| S6 | ToolInvoker/ToolChain via SION executor | `core_architecture/sion/sion_execution_engine.py` |
| S7 | SRT-1 | reflection: `core_architecture/srt1_reflection/` (Mode C mission reflection → signed SRTReport); enforcement: `security/srt1_engine.py` (post-execution intervention). A failure/drift halts the cycle from being declared success. |
| S8 | Memory | `harness/memory_processor.py` (signs + persists) |

The signature chain (`security/signature_chain_engine.py`) is threaded from a
SIG-0 through the SIG-5 plan signature so the S5 SignatureCheck verifies against
a real chain — a properly-signed plan clears S5; an unsigned one is denied
HARD_STOP.

## Verified

`run_governed()` smoke-tested three ways (authorized traverse → S8 with all four
laws upheld; gate denial → S6 blocked, S8 still committed; `_advance` refuses a
forward skip). **Full suite 78/78 after adding this module** — additive, no
regression.

## Staged (honest boundaries — built next, not pretended here)

- **S6 executes only with approved concrete ChainSteps** — SION does not
  fabricate tool calls (doctrine). Plan-only traverses stop at "authorized,
  awaiting steps."
- **S7 wires the ratified SRT-1 reflection organ + the enforcer** (done). The
  **full per-state SRT-1 sweep** (S1/S2/S3/S5 real-time interventions) is the
  next increment — those injection points exist in `srt1_engine.py`.
- **S9/S10 (Regeneration/Evolution)** are System B — offline, never in this
  runtime path (Law of Separation). The driver ends at S8 by design.
- **Front-half (S0–S3) live delegation** uses `MissionTraverse`; injecting a UIP
  exercises the governed back half directly (used by the smoke tests).

## Live entry — PROMOTED (2026-07-11, creator direction "PROMOTE STATE MACHINE")

`run_governed_mission(raw_input, *, css_registry=...)` in
`state_machine_driver.py` is now **THE sovereign live entry** for a SCIA mission.
Every mission should enter here; it threads the real skill registry so S0–S3 run
**genuine cognition** (not the heuristic fallback) and applies the governed back
half uniformly.

**The two spines now sit behind it:** `harness/mission_traverse.py` runs as the
driver's S0–S3 organ composition; `harness/mission_runner.py` (the older
processor spine) is superseded for governed runs. Neither was deleted — callers
that invoked them directly should route through `run_governed_mission` for a
lawful traverse.

**Proven on real missions (genuine registry, not injected UIPs):**
- *"Develop a financial analysis framework…"* (SeedLink fit 0.755 ≥ 0.75) →
  full **S0→S4→S5(authorized)→S6→S8**, all four laws upheld, real ExecutionGraph
  plan signed and gated.
- *"Design a cybersecurity training program…"* (fit 0.69 < 0.75) → **blocked at
  the SeedLink fit gate** and still committed S8 — the organism's honest refusal
  to activate a low-confidence team, surfaced (not crashed), fully lawful. **The
  0.75 fit threshold is doctrine and was NOT weakened to force a pass.**

**Remaining hookup (infra, not doctrine):** wiring `run_governed_mission` into an
actual application/server loop. `bootstrap/scia_app.py` is a boot/health shell
with no run loop and wires the older `scia/` tree; pointing a real request loop
at this entry is the next infrastructure step. The governed entry itself now
exists and is proven.

**CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977
