# SCIA Harnesses, Organs and Runtime Realization Within SION

**Revised documentation edition:** 2026-12-14, revision 1.  
**Source lineage:** D06; original retained unchanged.  
**Scope:** User-directed architecture/identity revision; no runtime or code change, no new component powers.

## Governing architecture and embodiment

**SCIA is the Seed-Class Intelligence Architecture. Every module, organ, component, processor, contract, harness, runtime, memory system, defensive system and execution mechanism derives its architectural place and bounded responsibility from SCIA. Everything is governed by SCIA.**

SCIA retains its independent identity as an intelligence architecture and protocol. Within SION, that same architecture is realized as indwelling creative and governing intelligence. SION is the complete embodied intelligent entity—the body in which the operational anatomy exists and through which authorized outcomes are manifested. SCIA is not merely a replaceable internal component, and SION is not merely one execution organ.

The feminine/masculine relationship expresses complementary creation and manifestation; it does not divide architectural authority. SCIA governs SION as a whole. The Original Seed supplies the originating vision, purpose and spiritual, moral and ethical foundation. SRT1 supports continuity, reflection and alignment with that foundation; it does not originate it.

“SION Greeter” and “SION Executor” identify internal functional roles. Restrictions on a role do not deny the entity’s cognitive capabilities through its organs. SeedFlow performs its mandatory cognition; CSS exposes assets; SeedLink selects and assembles; Expert Runtime applies the selected intelligence; ExecutionGraph prepares plans and preserves trace; Governance evaluates permission; Executor carries authorized action. The body’s unity does not merge these responsibilities.

All nine harnesses operate within SION under SCIA: one Master plus Governance, Intake, SeedFlow Cognitive, Handoff / Package, CSS Registry, SeedLink Assembly, Expert Runtime, and Execution / Continuity. Master coordinates their lawful lifecycle; it is not a competing source of intelligence or governing authority. External providers participate only through permitted interfaces.

### Living continuity and post-run reflection

SRT1 preserves the continuity of developing cognition throughout active work. Its Living Continuity State maintains originating and active intent with lineage, established content, decisions, corrections, constraints, unresolved questions, seeds, branches, trajectory and a continuation point. Consumers obtain task-specific context rather than reconstructing the mission from an unqualified transcript.

New observations propose state changes; SRT1 validates them before committing continuity events. Context retrieval and bounded corrective notices support the consuming intelligence when corrected information resurfaces, constraints are at risk or work departs from active intent. These notices preserve continuity; they are not tool permissions or independent constitutional decisions. Post-run reflection remains a distinct use of completed evidence, not the entirety of SRT1.

This description is based on the regular [SeedClassIntelligence/SRT1 repository](https://github.com/SeedClassIntelligence/SRT1/tree/b3722b319ea5319bb33c553db4db69134cb8231f), including its README, integration, push and validation modules. It does not claim that SRT1 is already integrated with every SION organ. Exact consumer interfaces remain to be specified against its dedicated build specification.

This revised map describes SCIA’s architecture as embodied within SION. Harness, organ/module, runtime and provider remain distinct categories, all derived from and governed by SCIA.

The runtime-family observations below originate in the September 2 reference. They remain historical evidence, including unresolved proposals and source identifiers. “Current” inside those preserved implementation observations refers to that source period, not a fresh inspection or canonical-runtime selection in this edition.

# I. SCIA HARNESS ARCHITECTURE

## A. Master Harness

Within SION, the **Master Harness** is the enclosing runtime coordination structure derived from SCIA. SION is the complete body; Master is not the whole entity and does not originate the intelligence or architecture governing it.

It is not simply another processing stage. It is the system-level container responsible for maintaining the integrity of a mission as it passes between specialized runtime harnesses.

Its responsibilities include:

-  mission lifecycle coordination; 
-  harness sequencing; 
-  inter-harness contracts; 
-  shared constitutional context; 
-  state ownership; 
-  artifact custody; 
-  event circulation; 
-  authority propagation; 
-  failure routing; 
-  mission continuity; 
-  traceability; 
-  enforcement that one harness cannot silently assume another harness's authority. 

Conceptually:

```
```

```
SCIA MASTER HARNESS
│
├── Governance Harness
├── Intake Harness
├── SeedFlow Cognitive Harness
├── Handoff / Package Harness
├── CSS Registry Harness
├── SeedLink Assembly Harness
├── Expert Runtime Harness
└── Execution / Continuity Harness
```

The Master Harness therefore answers:

> **How does the entire governed organism operate as one system?**

The individual sub-harnesses answer:

> **What controlled portion of that lifecycle do I own?**

---

# II. THE EIGHT RUNTIME SUB-HARNESSES

## 1. Governance Harness

### Primary purpose

The Governance Harness establishes and enforces the constitutional boundary around runtime activity.

It does **not** exist to solve the mission itself.

Its role is to determine whether something is:

-  permitted; 
-  prohibited; 
-  constrained; 
-  approval-dependent; 
-  outside authority; 
-  improperly sequenced; 
-  improperly signed; 
-  attempting to bypass a required boundary. 

### Major responsibilities

It governs:

-  constitutional law; 
-  Original Seed Security; 
-  sovereignty rules; 
-  authority matrix; 
-  execution eligibility; 
-  signatures; 
-  integrity checks; 
-  policy gates; 
-  state-transition legality; 
-  approval requirements; 
-  anti-bypass controls; 
-  runtime invariants. 

### Cross-cutting behavior

Unlike most harnesses, Governance is not merely a sequential stop in the pipeline.

It can observe or constrain activity throughout the mission.

Conceptually:

```
```

```
                 GOVERNANCE
        ┌────────────┼────────────┐
        ↓            ↓            ↓
      Intake      Cognition    Execution
```

The Governance Harness must remain distinct from the whole SION entity, from SRT1 continuity and from specific authorization mechanisms such as S5. Internal SION roles and bounded mechanisms participate through their assigned contracts; they do not replace SCIA’s governing order.

The **Governance Harness** is the governing runtime boundary around them.

---

# 2. Intake Harness

### Primary purpose

The Intake Harness governs admission of a mission into SCIA.

This is broader than parsing a prompt.

It establishes the controlled entry boundary between:

```
```

```
Outside world
      ↓
SCIA governed mission
```

### Responsibilities

The Intake Harness can encompass:

-  payload admission; 
-  source identification; 
-  transport validation; 
-  session association; 
-  basic input normalization; 
-  mission initiation; 
-  SION Greeter engagement; 
-  clarification routing; 
-  intent-lock requirements; 
-  initial identity/signature creation; 
-  admission refusal. 

### Important current distinction

There is still an architectural decision concerning exactly where the thin mechanical **Admission Gate** ends and where **SION’s Greeter/intake function** begins. This is an internal boundary within the embodied entity, not a boundary between SCIA and an external SION.

The evidence currently shows two implementations:

**MissionRunner family**

```
```

```
_stage_intake()
↓
SionOrchestrator.birth()
↓
begin_cognition()
```

**State-machine family**

```
```

```
MissionTraverse
↓
SionEngine.run()
↓
intent lock
↓
mission classification
↓
SIG-0
↓
CognitiveHandoffPackage
```

Those are materially different contracts. 

So the Intake Harness is architecturally valid, while its exact internal implementation is still under reconciliation.

---

# 3. SeedFlow Cognitive Harness

### Primary purpose

This harness owns SCIA's structured cognitive transformation.

This is where the raw or intent-locked mission becomes a cognitively structured problem representation.

### Core organ

**SeedFlow**

Current mature conception:

```
```

```
Phase 1
↓
Phase 2
↓
Phase 3A
```

with the known processor count:

```
```

```
13
+
17
+
13
=
43 SeedFlow processors
```

### Harness responsibilities

The SeedFlow Cognitive Harness governs:

-  receipt of the authorized cognitive handoff; 
-  phase sequencing; 
-  processor execution; 
-  methodology requirements internal to SeedFlow; 
-  cognitive decomposition; 
-  contextual modeling; 
-  strategic interpretation; 
-  readiness analysis; 
-  phase completion; 
-  refusal; 
-  clarification; 
-  cognitive artifacts; 
-  signed output for the next harness. 

### Important distinction

The architecture currently contains both:

**SeedFlowOrgan**

and

**SeedFlowPhaseExecutor**

These should not automatically be treated as competing modules.

The strongest reconstruction hypothesis is:

```
```

```
SeedFlow Organ
    ↓ governs
SeedFlow Phase Executor
```

The organ owns the boundary.

The executor owns deterministic phase mechanics.

That relationship is still pending ratification.

---

# 4. Handoff / Package Harness

This harness is extremely important because SCIA was never intended to function as loose Python function calls passing arbitrary dictionaries around.

### Primary purpose

It controls **epistemically safe transfer between organs/harnesses**.

The question it answers is:

> What exactly is allowed to leave one cognitive responsibility and enter another?

### Responsibilities

It governs:

-  artifact packaging; 
-  schema validation; 
-  provenance; 
-  completeness; 
-  readiness score; 
-  required receipts; 
-  signatures; 
-  immutable package creation; 
-  rejection of incomplete handoffs; 
-  downstream eligibility; 
-  zero epistemic loss. 

### Example

Instead of:

```
```

```
SeedFlow → random dictionary → SeedLink
```

SCIA should behave conceptually as:

```
```

```
SeedFlow
↓
verified signed package
↓
Handoff boundary
↓
SeedLink admission
```

This harness is also where your **package freeze** principle belongs.

Once approved:

> the handoff artifact becomes immutable.

Any revision creates a new version rather than silently changing the approved package.

---

# 5. CSS Registry Harness

CSS here refers to the governed cognitive-skill registry environment, not web styling.

### Primary purpose

It provides structured access to SCIA's registered cognitive capabilities.

The current intelligence banks include the large methodology and persona inventories, including the known **510 methodologies** and the persona/cognitive identity bank.

### Responsibilities

It governs:

-  skill registration; 
-  methodology registry; 
-  persona capability registry; 
-  semantic indexing; 
-  eligibility; 
-  retrieval; 
-  versioning; 
-  provenance; 
-  capability metadata; 
-  invocation permissions; 
-  availability; 
-  matching information. 

### Critical rule

The registry is **not the reasoning brain**.

It should answer:

> What governed capabilities exist and which are eligible?

It should not independently decide:

> What should the entire mission do?

That distinction is fundamental.

---

# 6. SeedLink Assembly Harness

This is one of the most important harnesses currently undergoing reconstruction.

### Primary purpose

SeedLink turns structured cognitive need into an **assembled intelligence configuration**.

The evidence currently reveals two different SeedLink implementation concepts.

### Runtime family A — Registry selection

MissionRunner's SeedLink performs things like:

```
```

```
SeedFlow hints
↓
methodology selection
↓
persona selection
↓
module/stack shaping
↓
handoff
```

### Runtime family B — Intelligence DNA extraction

StateMachineDriver/MissionTraverse uses SeedLink for:

```
```

```
Need
↓
source ranking
↓
DNA extraction
↓
expert coupling
↓
fit validation
↓
Coupled Stack Entry
↓
PersonaSwarm handoff
```

The visual Runtime Organism gives SeedLink an extraction function involving:

-  ontology; 
-  epistemology; 
-  methodology/procedure; 
-  reasoning/reflexivity; 

and describes an OPMR/DNA-style output. 

### Likely full harness scope

The current founder-decision proposal treats SeedLink as potentially containing two ordered internal contracts:

```
```

```
SeedLink
│
├── Intelligence Extraction
│     ↓
│    OPMR / DNA
│
└── Selection / Routing / Assembly
      ↓
Coupled Intelligence Stack
```

This is proposed rather than ratified.

### Critical timing rule

SeedLink's downstream stack selection must not retroactively replace or bypass the mandatory cognition required inside SeedFlow.

That means:

```
```

```
SeedFlow completion
BEFORE
downstream SeedLink mission-stack selection
```

---

# 7. Expert Runtime Harness

### Primary purpose

This harness realizes the specialist intelligence needed to work on the mission.

This is where the architecture begins using actual specialized cognitive identities rather than merely identifying that they exist.

### Components associated with this harness

Depending on final reconciliation:

-  PersonaSwarm; 
-  APC — Auto Persona Constructor; 
-  PACE; 
-  consultation orchestration; 
-  synthesis; 
-  cognitive identity registry access; 
-  methodology application; 
-  expert verification. 

### PersonaSwarm

The fundamental role is:

```
```

```
Eligible expertise
↓
Activation
↓
Consultation
↓
Collaborative reasoning
↓
Synthesis
↓
Unified Intelligence Package
```

### APC

APC addresses a capability gap when an appropriate persona does not already exist.

It should not have unrestricted authority to invent arbitrary identities.

It operates under governed capability requirements.

### PACE

PACE exists in the repository and is tested, but its final architectural placement remains unresolved.

It may relate to:

-  capability gap detection; 
-  persona activation; 
-  readiness; 
-  construction; 
-  activation packaging. 

But it should **not yet be permanently collapsed into PersonaSwarm** until its own module reconstruction is completed.

That decision was appropriately deferred in the Founder Runtime Decision Record. 

---

# 8. Execution / Continuity Harness

This is the downstream runtime harness responsible for transforming approved intelligence into controlled action and preserving the mission through completion.

It is not simply “ToolInvoker.”

It contains or coordinates several major runtime responsibilities.

Conceptually:

```
```

```
Unified Intelligence Package
↓
ExecutionGraph
↓
Authorization
↓
SION Execution Authority
↓
Boundary enforcement
↓
Tool execution
↓
Verification
↓
Reflection
↓
Memory
↓
Mission closure
```

### Responsibilities

It governs:

-  execution planning; 
-  dependencies; 
-  rollback points; 
-  plan versioning; 
-  authorization; 
-  action dispatch; 
-  tool invocation; 
-  real-world effects; 
-  runtime monitoring; 
-  execution trace; 
-  failure recovery; 
-  verification; 
-  reflection; 
-  state continuity; 
-  memory commit; 
-  mission closure. 

This harness contains some of the largest differences between the two current runtime families.

---

# III. THE SCIA RUNTIME ARCHITECTURE

Now we move away from **harnesses** and into **runtime implementations**.

These are not the same thing.

The runtime is:

> the actual machinery that makes the governed lifecycle execute.

The current reconstruction has established multiple runtime paths.

---

# IV. RUNTIME 0 — BOOTSTRAP / SYSTEM IGNITION

There is a verified bootstrap runtime:

```
```

```
python -m scia.bootstrap
↓
bootstrap_scia()
↓
startup checks
↓
dependency container
↓
system initialization
```

Controlled execution showed:

-  exit 0; 
-  five startup checks passed; 
-  container creation succeeded. 

But this does **not** process a mission. 

Therefore:

```
```

```
Bootstrap Runtime
≠
Mission Runtime
```

Its job is system ignition.

---

# V. RUNTIME FAMILY 1 — MISSIONRUNNER

Current executable root:

```
```

```
harness/mission_runner.py

MissionRunner.run(MissionInput)
```

This is presently the **most heavily tested mission path**.

The current 78-test suite exercises this family. 

## Runtime sequence

```
```

```
MissionInput
↓
Intake
↓
SION birth / cognition
↓
SeedFlow
↓
SeedLink
↓
PACE
↓
Methodology Execution
↓
Persona Consultation
↓
Output Shaping
↓
Reflection
↓
Execution Decision
↓
SION complete cognition
↓
SION reclaim
↓
conditional execution
↓
MissionResult
```

### Its main subsystem implementations

**SION**

```
```

```
harness/sion_orchestrator.py
```

**Authorization**

```
```

```
harness/boundary_gate.py
```

**ExecutionGraph**

```
```

```
security/execution_graph.py
```

**Execution**

```
```

```
world_actions/world_actions_executor.py
```

**Persona path**

```
```

```
pace_processor
↓
swarm_processor
```

**Reflection**

```
```

```
reflection_processor
```

**Memory**

```
```

```
memory_processor
```

### Key characteristic

MissionRunner behaves like a **staged harness pipeline**.

Its architecture is organized around named processing stages rather than an explicit S0–S10 state machine.

---

# VI. RUNTIME FAMILY 2 — STATEMACHINEDRIVER / MISSIONTRAVERSE

Root:

```
```

```
core_architecture/state_machine/state_machine_driver.py
```

Primary entry:

```
```

```
run_governed_mission()
```

Its front half uses:

```
```

```
harness/mission_traverse.py
```

This runtime was directly executed during reconstruction.

## Runtime sequence

```
```

```
Mission
↓
S0 — SION
↓
S1 — SeedFlow
↓
S2 — SeedLink
↓
S3 — PersonaSwarm
↓
S4 — ExecutionGraph
↓
S5 — Authorization
↓
S6 — Execution
↓
S7 — SRT-1 Reflection
↓
S8 — Memory Commit
```

A controlled run produced:

```
```

```
S0
→ S1
→ S2
→ S3
→ S4
→ S5
→ S6 skipped
→ S8
```

because S5 authorized the plan but no approved execution steps were supplied. 

## Its subsystem implementations

**SION intake**

```
```

```
core_architecture/sion/sion_engine.py
```

**SeedFlow**

```
```

```
seedflow_organ.py
```

**SeedLink**

```
```

```
dna_engine.py
```

**Persona**

```
```

```
persona_swarm/swarm_engine.py
```

**ExecutionGraph**

```
```

```
execution_graph/graph_engine.py
```

**S5**

```
```

```
security/s5_gate_engine.py
security/s5_authorization_gate.py
```

**Execution authority**

```
```

```
sion_execution_engine.py
```

**Tool runtime**

```
```

```
tool_ecosystem/execution_engine.py
```

**SRT-1**

```
```

```
security/srt1_engine.py
core_architecture/srt1_reflection/engine.py
```

**Memory**

```
```

```
harness/memory_processor.py
```

### Key characteristic

This runtime is a **state-governed lifecycle implementation**, rather than merely a named staged pipeline.

---

# VII. HOW DIFFERENT ARE THE TWO RUNTIMES?

Very different.

Only **eight modules** were found in the AST import closure of both runtime roots. 

Shared components include principally:

-  SeedFlow phase executor; 
-  MemoryProcessor; 
-  MemoryEngine; 
-  MemorySystem; 
-  memory data; 
-  memory SRT helper; 
-  Seed Signature engine; 
-  SPDI protocol. 

That means:

```
```

```
MissionRunner
and
StateMachineDriver
```

are not simply two names for the same runtime.

They use different implementations for:

-  SION; 
-  SeedLink; 
-  PersonaSwarm; 
-  ExecutionGraph; 
-  authorization; 
-  execution; 
-  reflection. 

Their relationship is currently:

```
```

```
MULTIPLE IMPLEMENTATION FAMILIES
RELATION NOT YET FOUNDER-RATIFIED
```

They could eventually prove to be:

-  layers; 
-  generations; 
-  alternate experimental builds; 
-  partially complementary systems; 
-  or implementations that need contract-level reconciliation. 

We should not decide that merely from code.

---

# VIII. RUNTIME FAMILY 3 — ROOT / HISTORICAL ORCHESTRATORS

Several other orchestrators exist.

Examples identified in the audit include:

```
```

```
scia_conversational_orchestrator.py
scia_integrated_orchestrator.py
scia_prod_orchestrator.py
scia_wired_pipeline.py
```

Their evidence status is substantially weaker.

Some:

-  have self-entry blocks; 
-  reference missing dependencies; 
-  use fallback stubs; 
-  refer to older methodology counts; 
-  appear in historical validation; 
-  have no current caller. 

They are therefore currently classified along lines such as:

```
```

```
SELF_ENTRY_ONLY
HISTORICAL_CALLER_ONLY
RELATION_UNRESOLVED
```

They are **not automatically obsolete**, and they are **not canonical runtime candidates merely because they use “orchestrator” in the filename**. 

---

# IX. POST-RUNTIME SYSTEM

The visual state machine introduces:

```
```

```
S9 — Regeneration
S10 — Evolution / Reconstitution
```

but neither major observed mission runtime currently continues normally through them.

The repository contains components such as:

-  ACES RM; 
-  DataCraft; 
-  Cognitive Reconstitution; 
-  methodology evolution; 
-  persona maturation; 
-  post-runtime regeneration; 
-  recursive learning. 

The current strongest proposed architecture is therefore:

```
```

```
MISSION RUNTIME
S0 → S8
```

followed separately by:

```
```

```
POST-RUNTIME
S9 → S10
```

under separate triggers and authority.

This is still a founder decision, but it is important because it prevents normal mission execution from automatically altering the intelligence architecture.

---

# X. EXTERNAL EXECUTION RUNTIME

There is another concept we should distinguish from the two repository mission-runtime families.

SCIA can govern an **external execution/runtime provider**.

Conceptually:

```
```

```
SCIA decides and authorizes
↓
Runtime provider executes
↓
Tools perform actions
↓
SCIA verifies and records
```

Potential provider classes explored in your harness research include:

-  Native SCIA runtime; 
-  Codex; 
-  Claude Code; 
-  DeepSeek Harness; 
-  ACP-compatible runtime; 
-  local runtime; 
-  custom runtime. 

These are **execution providers beneath SCIA authority**, not replacements for SeedFlow, SeedLink, PersonaSwarm, governance, or the Cognitive Blueprint.

That distinction is central to the harness standardization work.

---

# XI. DEEPSEEK HARNESS IS NOT AN SCIA HARNESS

Your DeepSeek Harness research should be treated separately.

You identified it as a **skeleton** whose structural patterns can be useful for building your own harness infrastructure.

Useful patterns included:

-  Service Definition → Provider → Consumer; 
-  append-only session/event log; 
-  tool registry; 
-  skill registry; 
-  pluggable providers; 
-  subagent interface; 
-  permissions; 
-  sandbox seams; 
-  workflow/journaling; 
-  headless runtime; 
-  JSON-RPC; 
-  MCP; 
-  configurable execution providers. 

But you explicitly corrected the framing:

> You are not wrapping SCIA around DeepSeek to govern DeepSeek's plugins.

The idea is:

```
```

```
DeepSeek Harness
= structural/mechanical reference

SCIA
= your actual architecture
```

The wrong harness extraction file you just rejected should therefore remain excluded.

---

# XII. SCM AND CIM

These are important because they are easily misclassified.

## SCM

**SCM is a core module/mode/system**, not one of the eight harnesses.

It relates to Seed Co-Creation.

It supports collaborative creation and contribution within SCIA.

## CIM

**CIM is also a distinct core module/mode/system.**

It relates to conversational ideation.

It is not SCM under another name.

Therefore:

```
```

```
SCM ≠ CIM
```

and neither should be casually inserted into the eight-harness topology merely because they affect interaction.

Their exact runtime placement needs its own module reconstruction.

---

# XIII. CROSS-CUTTING RUNTIME SYSTEMS

These are not individual harnesses, but they operate across several harnesses.

## Seed Signature

Provides identity, lineage, integrity, and signed transitions.

Conceptually:

```
```

```
SIG-0
→ SIG-1
→ SIG-2
→ ...
```

The Runtime Organism blueprint depicts signature integrity across the entire lifecycle. 

## SRT-1

SRT-1 is broader than a single post-execution reflection call.

In the embodied design, SRT1 maintains living continuity during developing cognition as well as reflecting on completed evidence. It preserves intent, decisions, corrections, constraints, unresolved work and continuation points, supplies bounded context, and issues corrective notices through defined consumer interfaces. Its continuity operation remains governed by SCIA.

The historical map describes several reflection/continuity concerns. The broad enforcement label below does not grant SRT1 independent Governance or execution authority:

```
```

```
Cognitive reflection
Runtime enforcement
Outcome reflection
Continuity monitoring
```

Their final contract separation is still pending founder ratification.

## Memory

Memory is also cross-cutting.

It encompasses more than S8 storage:

```
```

```
Pre-run recall
Mid-run injection
Working memory
Post-run commit
Long-term continuity
```

## Contracts

Every major handoff should have a contract.

## Events

Events provide the circulation layer between runtime boundaries.

## ExecutionGraph

Potentially owns both:

```
```

```
ExecutionPlanGraph
ExecutionTraceGraph
```

but that two-artifact distinction is still proposed.

## State

The state machine provides lifecycle legality and mission-state transition control.

---

# XIV. THE COMPLETE CURRENT PICTURE

SCIA is the independent governing architecture and, within SION, the indwelling creative and governing intelligence. SION is the embodied entity containing the operational realization of all the following structures. The four levels below describe internal composition and implementation, not an external SCIA system handing work to SION as one small organ.

```
```

```
LEVEL 1 — SCIA GOVERNING ARCHITECTURE
Cognitive Blueprint
Constitution
Original Seed Security
Authority
Contracts
Runtime Law
```

```
```

```
LEVEL 2 — 1 + 8 HARNESS SYSTEM

Master Harness

Governance
Intake
SeedFlow Cognitive
Handoff / Package
CSS Registry
SeedLink Assembly
Expert Runtime
Execution / Continuity
```

```
```

```
LEVEL 3 — CORE ORGANS / MODULES WITHIN SION

SION Greeter / intake function
SION Executor / authorized execution function
SeedFlow
SeedLink
PersonaSwarm
APC
PACE
ExecutionGraph
ToolInvoker
ToolChain
SRT-1
Seed Signature
Memory
ACES RM
DataCraft
Cognitive Reconstitution
SCM
CIM
etc.
```

```
```

```
LEVEL 4 — EXECUTABLE RUNTIMES

Bootstrap Runtime

Mission Runtime Family A
  MissionRunner

Mission Runtime Family B
  StateMachineDriver / MissionTraverse

Historical / Experimental Orchestrators

Post-Runtime Regeneration / Evolution

External Runtime Providers
  Codex
  Claude Code
  DeepSeek Harness
  ACP
  Local
  Custom
```

## The most important conceptual distinction

A **harness** defines a governed operational responsibility.

A **module/organ** performs a specialized system function.

A **runtime** is the machinery that actually executes those responsibilities.

A **provider** supplies execution capability beneath an approved SCIA contract.

So:

```
```

```
Harness ≠ Module
Module ≠ Runtime
Runtime ≠ Provider
```

And the long-term goal should not be eight separate disconnected programs.

It should be:

```
```

```
SCIA — GOVERNING INTELLIGENCE ARCHITECTURE
        ↓ embodied within
SION — COMPLETE INTELLIGENT BODY
        ↓ internally coordinated through
ONE MASTER HARNESS
        ↓
EIGHT SPECIALIZED GOVERNED HARNESSES
        ↓
CORE ORGANS
        ↓
A CONTRACT-DIRECTED RUNTIME
        ↓
AUTHORIZED EXECUTION PROVIDERS
```

The central reconstruction question is now **which existing runtime implementation pieces correctly instantiate each of those eight harness responsibilities**. That is the bridge between the 1+8 architectural design and the two competing runtime families we have now uncovered. 