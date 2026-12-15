# SION — Cognitive Blueprint

**Working source:** `../blueprints/SCION - EXECUTION BLUEPRINT (FOCUS BUILD).webp`
(read first-hand; ~90–95% correct per founder). Canonical organ name **SION**
(S‑I‑O‑N); the image title "SCION" is an inaccurate label (founder, FC1/N2).
**Status:** CONVERTED (from `.webp`) — **PENDING FOUNDER CONFIRMATION** (CB-003).
Design-only; no code.

**CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 1. Identity & role (with founder correction FC1)

SION is the **creator and executor** of SCIA — the knowledgeable executor who
**writes code and acts in the world (does things for people) when the user requests
it or the system asks upfront**, once **greenlit/authorized.** SION **greets** the
user at the start and **executes** at the end. Per the source: **"SION is the greeter
and the executor. SION does not think or plan. SION executes approved plans and
delivers verified results."**

**OPEN (FC1):** whether SION owns **intake / mission authority** as a governing power
is **not affirmed** — the founder is unsure that framing was intended and will supply
a usable SION reference. This blueprint therefore records SION's greeter+executor
role as authoritative and leaves *mission-authority ownership* pending.

### The CREATOR aspect (my understanding — PENDING FOUNDER CONFIRMATION)

The `.webp` says "greeter and executor" but not "creator"; **creator** is the
founder's own framing. My reading: **SION is where the real deliverable is actually
produced — SION "creates."** The upstream organs produce *intelligence* (SeedFlow
structures understanding, SeedLink couples the methodology + expert DNA, PersonaSwarm
consults) and ExecutionGraph produces the *plan* — but none of them create the
finished work the user asked for. **SION creates it and enacts it**: it takes the
approved intent + plan and, through its tools (write code, generate files/documents,
call services), **produces the actual artifact/result and delivers it** — "the one
who actually knows what he's doing, writes code, goes out in the world, and does
things for people." So *creator + executor* = SION both **makes the deliverable**
(creator) and **carries out the real-world actions** (executor), always within the
approved plan and signed authorization. **Founder: confirm or correct this reading of
"creator."**

## 2. Core doctrine (from source)

Intent First · Permission Always (execute only when allowed) · Signed Always (Seed
Signature protects intent and results) · Trace Everything (ExecutionGraph records
every action) · Return Always (SION receives results, verifies, and responds).

## 3. Responsibilities

- **Intake (SION as greeter):** greet & listen → capture intent (raw input) → clarify
  & ask if needed → **intent lock** → output a Locked Intent Package.
- **Execution (SION as executor):** dispatch approved plans through **ToolInvoker**
  (atomic action) and **ToolChain Manager** (multi-step orchestration) against real-
  world **Tools** (file system, code, web, APIs, databases, email, calendar, etc.).
- **Result return:** receive tool results, verify (validate output, success criteria,
  integrity, errors), determine action outcome.
- **Response to user:** prepare the final response; the user receives clear, verified
  results.

## 4. Explicit non-responsibilities (WHAT SION NEVER DOES)

Does **not** think or plan (SeedFlow reasons; plans are prepared before SION). Is
**not self-authorized.** Does **not** bypass SeedFlow, Security, or Human Approval.
Never: execute without authorization · change intent without approval · bypass
security/boundaries · hide results or failures · forget to record actions. SION
**commands** execution; ToolInvoker/ToolChain **perform** it.

## 5. Inputs / outputs

- **Inputs:** user/human input at intake; the **Approved Execution Contract**
  (from Authorization Gate: Security/Runtime Law + Seed Signature + Human Approval)
  and the **Execution Plan** (prepared before SION) at execution time.
- **Outputs:** Locked Intent Package (intake) · Execution Outcome Package + verified
  results + final response to the user (execution).

## 6. Connections (upstream/downstream)

Upstream of SION-execution: SeedFlow (meaning/readiness) → Authorization Gate
(Security/Runtime Law, Seed Signature, Human Approval) → Plan. SION dispatches to:
ToolInvoker / ToolChain Manager → Tools / Tool Registry. Post-execution handoff:
ExecutionGraph (trace/provenance) → Memory + SRT-1 ("learning happens after execution
is complete"). SION delivers to the user.

## 7. State-machine placement

**S0 Intake / Mission Start** (owner: SION Node) per the State Machine; and SION
re-enters at execution dispatch (S6 performed by ToolInvoker/ToolChain). SION is the
front and the actuation of the flow; the SION-free middle (SeedFlow → SeedLink →
consultation) is deliberate.

## 8. Invariants (from source)

Deterministic · Traceable · Verifiable · Adaptive (after execution) · Sovereign. No
execution without permission · no bypass of SeedFlow/Security · every action planned,
signed, traceable · results verified and recorded · learning after execution via
SRT-1.

## 9. Current repository reality (unresolved, not this phase)

The enforcement code (`constitution.py`, 2026-03-28) encodes an older "subordinate
executor only, authority LOW" SION that predates this greeter+executor definition
(I1). The intake/mission-authority question (FC1) is open pending a founder source.
No code changes in the reclamation phase.
