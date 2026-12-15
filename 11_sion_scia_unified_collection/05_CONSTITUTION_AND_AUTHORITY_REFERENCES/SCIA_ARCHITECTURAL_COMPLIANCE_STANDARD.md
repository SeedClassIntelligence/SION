# SCIA Architectural Compliance Standard

**Authority level:** Level 2 control standard subordinate to the SCIA Constitution  
**Version:** 1.0  
**Status:** `AUTHORITATIVE · PHASE-1 FROZEN`  
**Purpose:** Make module, harness, contract, blueprint, specification, implementation, and audit conformance objective and repeatable.

## 1. Mandatory component profile

Every recognized module and harness must answer the following fields using explicit, testable language:

| Field | Required content |
|---|---|
| Canonical Name | One stable name and identifier; aliases listed separately |
| Component Type | Module, harness, registry, cross-cutting control, memory, provider, or post-runtime organ |
| Purpose | Why it exists in SCIA |
| Constitutional Responsibility | The single responsibility it alone owns |
| Responsibilities | Bounded operations necessary to discharge that responsibility |
| Explicit Non-Responsibilities | Responsibilities owned elsewhere that it must never absorb |
| Inputs | Named authoritative artifacts and allowed initiating events |
| Outputs | Named authoritative artifacts and allowed terminal signals |
| Internal State | Ephemeral state it may create or modify |
| External State Access | State, stores, registries, files, platforms, or services it may read/write |
| Dependencies | Required components and contracts |
| Allowed Callers | Components authorized to invoke it |
| Allowed Downstream Calls | Components it may invoke directly |
| Required Contracts | Input, output, security, signature, and lifecycle contracts |
| Produced Artifacts | Signed, versioned, immutable, append-only, or ephemeral artifacts |
| Failure Modes | Refusal, rework, halt, rollback, escalation, quarantine, or degraded-state behavior |
| Security Requirements | Boundary checks, policy, provenance, integrity, isolation, and secrets rules |
| Human Approval Requirements | Conditions requiring explicit human authorization |
| Harness Placement | Governing harness and lifecycle position |
| Regeneration Participation | None, source-only, candidate producer, validator, admission authority, or durable store |
| Verification Requirements | Evidence proving correct operation and non-responsibility enforcement |
| Testable Acceptance Criteria | Black-box and contract-level pass/fail conditions |

No profile is complete if a field is omitted, marked “obvious,” or delegated to current code behavior.

## 2. Mandatory transfer-contract profile

Every authoritative transfer must define:

- canonical artifact name and version;
- producer and consumer;
- required and optional fields;
- mission, session, parent, lineage, and provenance identifiers;
- readiness condition;
- validation and rejection rules;
- immutability/versioning rule;
- signature requirement;
- confidentiality and retention classification;
- failure, retry, rework, rollback, and escalation behavior;
- testable producer and consumer acceptance criteria.

## 3. Blueprint compliance

A Level 3 Cognitive Blueprint must:

1. identify its governing Level 1 and Level 2 clauses;
2. use the complete component profile;
3. preserve its constitutional responsibility and non-responsibilities;
4. define internal cognition or lifecycle without changing external ownership;
5. name every input, output, caller, and downstream transfer;
6. distinguish normative requirements from examples;
7. carry founder approval, version, and supersession metadata.

A blueprint cannot redefine a module boundary established above it.

## 4. Engineering-specification compliance

A Level 4 specification may define APIs, schemas, events, packages, persistence, adapters, file organization, operational limits, and deployment mechanics. It may not:

- create a new architectural owner;
- merge distinct constitutional components;
- omit a required transfer or approval boundary;
- convert a non-responsibility into implementation scope;
- weaken immutability, provenance, signature, or failure requirements.

## 5. Implementation disposition classes

Every audited implementation file receives exactly one primary disposition:

| Disposition | Meaning |
|---|---|
| Conformant | Implements the authority correctly and completely |
| Partially conformant | Correct owner/purpose but incomplete behavior |
| Misplaced | Useful behavior located under the wrong component or harness |
| Responsibility drift | Performs work constitutionally owned elsewhere |
| Duplicate | Repeats an already-authoritative implementation |
| Legacy-compatible | Older implementation that can be adapted without violating authority |
| Superseded | Replaced by the authoritative architecture or implementation generation |
| Orphaned | Not connected to the canonical runtime and not assigned a valid offline role |
| Stub | Named surface without substantial required behavior |
| Contradictory | Directly violates a higher-level authority |
| Archive | Preserved for lineage but excluded from active runtime |
| Remove | No valid architectural, historical, legal, or engineering purpose remains; removal requires explicit approval |

Secondary findings may be attached, but they may not blur the primary disposition.

## 6. Objective audit evidence matrix

Every compliance finding must state:

| Evidence source | Required statement |
|---|---|
| Constitution | Governing clause |
| Architecture Authority | Governing component, harness, call, state, or artifact rule |
| Blueprint | Applicable founder-approved component requirement |
| Engineering specification | Applicable schema/API/event rule |
| Code | Observed implementation behavior |
| Tests | What was directly exercised and what was not |
| Runtime observation | Exact controlled trace, inputs, outputs, and environment |
| Status | Conformant, partial, conflict, unknown, or decision required |

Architecture cannot be inferred solely from code, and implementation cannot be declared compliant solely from documentation.

## 7. Acceptance gates

A component is architecture-ready only when:

- its full profile is approved;
- all authoritative transfers are specified;
- allowed and prohibited calls are machine-checkable;
- failure and approval behavior are testable;
- produced artifacts carry required lineage and signatures;
- acceptance tests prove both responsibilities and explicit non-responsibilities.

A runtime is conformant only when every required lifecycle transfer is observed, every authorization boundary is enforced, every terminal outcome is committed, and no component performs work outside its authority.

## 8. Drift control

Any proposed change that alters an owner, caller, downstream call, artifact, state right, approval rule, or lifecycle position is an architecture change—not a routine code change. It must begin at the highest affected authority level and propagate downward with versioned conformance updates.

`CONSISTENT PROFILES · OBJECTIVE AUDITS · NO RESPONSIBILITY DRIFT`
