# SCIA Harness Specification Standard — Within SION

**Revised documentation edition:** 2026-12-14, revision 1.  
**Source lineage:** D01; original retained unchanged.  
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

Each harness needs a complete, uniform and testable specification that makes its SCIA-derived responsibility, ownership and implementation boundary explicit. Missing details remain visible rather than being invented.

The SCIA-governed harness structure within SION remains:

SCIA Master Harness
│
├── 1. Governance Harness
├── 2. Intake Harness
├── 3. SeedFlow Cognitive Harness
├── 4. Handoff / Package Harness
├── 5. CSS Registry Harness
├── 6. SeedLink Assembly Harness
├── 7. Expert Runtime Harness
└── 8. Execution / Continuity Harness

Everything else must be classified as a module, service, participant, contract, adapter, observer, state object, artifact, or cross-harness system—not casually promoted into another harness.

The SCIA Harness Specification Standard

Every harness must be documented through the exact same specification structure.

## A. Identity and constitutional authority

Each harness specification must declare:

Canonical name
Harness identifier
Governing question
Purpose
Why it exists
Single authoritative responsibility
Constitutional authority granted
Authorities explicitly prohibited
Parent authority
Relationship to the Master Harness
Governing architecture: SCIA
Embodied entity: SION
Internal role and organ relationships

Example:

Canonical Name:
SeedLink Assembly Harness

Governing Question:
What registered intelligence should activate for this request?

Single Authoritative Responsibility:
Select and assemble the authorized intelligence stack required by the validated execution package.

Prohibited Authorities:
Governance, raw-intent interpretation, expert cognition, real-world execution, memory admission.
## B. Jurisdiction and ownership

Every harness must state exactly what it owns.

That includes:

processes;
decisions;
state;
artifacts;
contracts;
loops;
internal modules;
failures;
escalation signals.

It must also state what it does not own.

This section prevents responsibility drift.

Example:

SeedFlow owns:
- deterministic phase processing;
- cognitive frames;
- execution requirements;
- readiness findings.

SeedFlow does not own:
- skill selection;
- expert activation;
- tool selection;
- execution;
- memory admission.
## C. Contained modules and systems

Every internal component must be listed with its own role.

For each contained module:

Canonical module name
Purpose
Single responsibility
Input
Output
Allowed calls
Prohibited calls
State rights
Artifact rights
Failure behavior

For example, the Execution / Continuity Harness must explicitly contain and distinguish:

SION Executor — internal execution function of the complete SION entity
ToolInvoker
ToolChain Manager
ExecutionGraph
Verification
Delivery
Reflex Memory
SRT-1
ACES RM
DataCraft
Regenerative Memory

But their responsibilities cannot be blended.

## D. Cross-harness systems used

Each harness specification must identify which shared systems it uses and why.

The established shared systems include:

MCO;
Seed Signature;
Runtime Law;
Security;
Session Engine;
State Manager;
Artifact Persistence;
LLM Interface;
provider adapters;
tool adapters.

For every use, state:

System used
Purpose of use
Permission required
Data supplied
Data returned
Whether the system may mutate harness state
## E. Entry contract

Every harness needs one or more authoritative input contracts.

Each input contract must specify:

Canonical contract name
Producer
Consumer
Purpose
Required fields
Optional fields
Immutable fields
Parent contract references
Runtime ID
Session ID
Seed Signature
Provenance requirements
Readiness condition
Validation rules
Rejection reasons

A harness may not begin processing without a valid entry contract.

## F. Exit contract

Every harness must define what it is required to produce.

The exit contract must specify:

Canonical name
What decision or transformation it represents
Required payload
Readiness flag
Downstream consumer
Immutable fields
Signature requirements
Artifact persistence requirements
Failure alternatives

The output contract must not contain responsibilities that belong to the next harness.

## G. Internal runtime sequence

Each harness needs a precise internal sequence.

Not simply:

“Process the request.”

But:

Entry validation
    ↓
Authority verification
    ↓
State initialization
    ↓
Owned module activation
    ↓
Internal processing
    ↓
Output construction
    ↓
Output validation
    ↓
Artifact signing
    ↓
Artifact persistence
    ↓
Return control to Master Harness

The specification must identify which internal component performs each step.

## H. State machine

Each harness requires its own controlled state model.

For example:

NOT_ACTIVATED
    ↓
INPUT_VALIDATION
    ↓
ACTIVE
    ↓
OUTPUT_VALIDATION
    ↓
COMPLETED

Possible alternatives:

WAITING_FOR_CLARIFICATION
WAITING_FOR_APPROVAL
RETURN_REQUESTED
SUSPENDED
FAILED
ESCALATED

For every state:

who creates it;
who owns it;
allowed transitions;
prohibited transitions;
entry event;
exit event;
artifacts created;
persistence requirement.
## I. State ownership

Every state object must identify:

Creator
Constitutional owner
Readers
Permitted mutators
Immutability point
Persistence location
Lifetime
Session binding
Runtime binding
Seed Signature requirement
Supersession rule
Memory eligibility

The State Manager coordinates access. It does not assume semantic ownership.

## J. Call-authority rules

Each harness must have a precise call map.

For every allowed call:

Caller
Target
Purpose
Required contract
Expected response
Authority required
State prerequisite
Failure behavior

For every prohibited call:

Prohibited caller
Prohibited target
Reason
Required lawful route
Violation response

Example:

SeedFlow may return a SeedFlow Completion Contract to the Master Harness.

SeedFlow may not directly activate SeedLink.

SeedLink may query CSS Registry.

SeedLink may not mutate CSS Registry records.

Expert Runtime may submit an execution candidate.

Expert Runtime may not call ToolInvoker.

SION Executor may call ToolInvoker only after Execution Authorization.
## K. Loop and re-entry rules

Each harness must identify every loop it owns or participates in.

For each loop:

Canonical loop name
Owner
Trigger
Return destination
Returning contract
Immutable state
Revisable state
Maximum iterations or termination rule
Escalation condition
Human intervention
MCO observation
ExecutionGraph recording

The canonical runtime loops presently include:

Intake clarification
SeedFlow refinement
Handoff readiness
SeedLink selection-fit
Expert deliberation
Expert verification and revision
Execution approval and revision
Tool retry or compensation
SRT-1 reflection
ACES RM refinement
DataCraft candidate validation
Registry and Regenerative Memory admission

No backward transition exists without a named loop and valid return contract.

## L. Governance and security requirements

Each harness must define:

required constitutional checks;
Runtime Law rules;
security rules;
human approval rules;
provider restrictions;
tool restrictions;
confidentiality requirements;
boundary conditions;
denial behavior;
escalation behavior.

Governance is cross-runtime, but each harness must identify its governance checkpoints.

## M. Seed Signature and provenance

Every harness must state:

which incoming artifacts must be signature-verified;
which outputs must be signed;
what fields enter the canonical hash;
how parent signatures are referenced;
what happens when verification fails;
whether a new artifact version is required;
whether mutation is ever permitted.

The signature proves provenance and integrity—not factual truth.

## N. Artifact production and persistence

Every harness must list every artifact it creates.

For each artifact:

Artifact type
Producer
Owner
Purpose
Immutability
Retention
Signature
Parent artifacts
Who may read it
Who may supersede it
Whether it may enter memory
## O. LLM participation

Every harness must explicitly state whether an LLM is permitted to participate.

Current placement:

Intake Harness

A permitted LLM may render natural language for SION’s Greeter under the Intake contract and applicable Governance controls. This rendering does not make the model the intent owner or approval authority.

It does not decide intake state or clarification requirements.

SeedFlow Harness

No general LLM ownership. Any future bounded participation must remain processor-controlled and declared.

SeedLink Harness

The LLM may provide semantic alignment, compatibility observations, gap findings, and recommendations.

SeedLink remains the selection authority.

Expert Runtime Harness

The LLM may perform bounded cognition inside the Active Intelligence Stack.

ACES and Expert Runtime retain orchestration authority.

Execution / Continuity Harness

The LLM may interpret or format information only where contractually permitted.

It does not execute, authorize, or write memory.

## P. Memory boundaries

Each harness must define:

Reflex Memory read rights;
Reflex Memory write rights;
Regenerative Memory read rights;
Regenerative Memory admission rights;
prohibited memory operations;
sensitive-data rules;
memory expiration;
memory provenance.

No harness may directly write unvalidated information into Regenerative Memory.

## Q. Regenerative intelligence participation

Regenerative participation describes the post-run flow. Active SRT1 continuity is also documented under cross-harness services, memory, state and participation interfaces; it is not confined to this regenerative section.

Each harness must state whether and how its artifacts enter:

ExecutionGraph
    ↓
SRT-1
    ↓
ACES RM
    ↓
DataCraft
    ↓
Validation
    ↓
CSS Registry and/or Regenerative Memory admission

The specification must show:

which source artifacts are provided;
whether originals or derived copies are used;
which module owns each transformation;
who validates candidate intelligence;
who approves admission;
how future SeedLink selection accesses it.
## R. Failure model

Each harness must define:

Invalid input contract
Missing authority
Signature failure
Illegal state transition
Missing dependency
Incomplete output
Timeout
Participant failure
Loop exhaustion
Human denial
Boundary violation
Persistence failure
Unrecoverable failure

For every failure:

state entered;
artifact produced;
whether processing stops;
whether retry is allowed;
whether return is permitted;
whether escalation is required;
whether human intervention is required.
## S. Engineering interface

Each harness requires a stable public interface.

Conceptually:

validate_input()
authorize_entry()
initialize_state()
process()
validate_output()
sign_output()
persist_output()
return_result()

The exact code shape may vary, but the architectural lifecycle cannot.

## T. Acceptance and compliance tests

Each harness must have tests proving:

valid input succeeds;
invalid input is rejected;
forbidden calls fail;
illegal transitions fail;
authority violations fail;
immutable artifacts cannot be changed;
signatures are checked;
output contracts are complete;
loops follow authorized paths;
state ownership is enforced;
failures are recorded;
the harness does not perform another harness’s responsibility.
The nine specifications to complete

We need one complete specification for each:

00 — Master Harness Authority Specification
01 — Governance Harness Authority Specification
02 — Intake Harness Authority Specification
03 — SeedFlow Cognitive Harness Authority Specification
04 — Handoff / Package Harness Authority Specification
05 — CSS Registry Harness Authority Specification
06 — SeedLink Assembly Harness Authority Specification
07 — Expert Runtime Harness Authority Specification
08 — Execution / Continuity Harness Authority Specification
Systemwide specifications that accompany them

The harness specifications cannot stand alone. They must be accompanied by:

SCIA Contract Registry
SCIA Call-Authority Matrix
SCIA State Ownership Register
SCIA Runtime Transition Matrix
SCIA Loop Governance Register
SCIA Artifact Registry
SCIA Seed Signature Specification
SCIA Memory Boundary Specification
SCIA LLM Participation Authority
SCIA Regenerative Intelligence Specification
SCIA Failure and Escalation Register
SCIA Folder and Package Authority
SCIA Architectural Compliance Test Standard
Completion gate

A harness is not “to spec” until all of the following are complete:

Authority defined
Ownership defined
Non-ownership defined
Contained modules classified
Cross-harness services classified
Input contracts defined
Output contracts defined
State machine defined
State ownership defined
Allowed calls defined
Prohibited calls defined
Loops defined
Governance rules defined
Security rules defined
Signature rules defined
Artifacts defined
Memory rules defined
LLM participation defined
Regenerative participation defined
Failures defined
Tests defined
Folder placement defined
Current code mapped

That is our standard. Once each harness satisfies that gate, the engineer is no longer being handed a concept. They are being handed a constitutional, runtime, contract, state, and engineering specification that can be implemented and audited without redesigning SCIA.