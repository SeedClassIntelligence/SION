# Shared July requirements — apply to all C01–C33

Status: proposed documentary reconciliation for founder review. These requirements restate July controls and propose bounded engineering detail; they do not amend authority, ratify candidate harness specifications, define a wire protocol, or activate a runtime.

## Authority and topology

July Constitution v1.1 > July Architecture Authority v1.1 > founder-approved blueprints > approved specifications > implementation/code > historical conversation. Source status labels are evidence of the files' declared status; this review does not independently certify original founder approval history. The owner's current instruction explicitly selects July as controlling.

Use one Master meta-harness and eight subordinate harnesses: Governance, Intake, SeedFlow Cognitive, Handoff / Package, CSS Registry, SeedLink Assembly, Expert Runtime, Execution / Continuity. Contract catalog numbers are identifiers, not execution order. No ExecutionGraph, provider, memory, SION or regenerative tenth harness is created. Master coordinates; it cannot absorb semantic ownership or Governance policy.

## Common contract envelope

All entries retain the original August 28 envelope dimensions: contract_id, contract_type, version, status, producer, consumer, run_id, session_id, parent_contract_id, blueprint_version, authority_basis, inputs, payload, preconditions, postconditions, invariants, permissions, prohibitions, mutability, validation, evidence, failure_behavior, next_transitions, prohibited_transitions, created_at, sealed_at, signature.

Reconciled minimum semantics: stable type plus distinct instance ID; explicit governed version; governing Constitution/Architecture/spec refs and hashes; mission/run correlation; session and parent/lineage refs wherever applicable; identified producer, semantic owner, validators and allowed consumers; typed source-artifact refs and integrity bindings; readiness/acceptance evidence; lawful lifecycle position; authority scope and permitted/prohibited operations; explicit mutability/version rules; failure and named escalation owner; confidentiality/access and retention class; custody/persistence evidence where required. A field that does not apply must have an explicit justified disposition rather than fabricated data. Sealed_at is conditional on sealing. Values, exact wire types, algorithms, expiry policy and authoritative schema versions are not invented by this package.

Keep system attestation separate from optional user signature. Every admitted source occurrence is system-attested; personal signature requires authenticated explicit consent and external private-key custody. Declining it does not block native cognition. A valid signature proves attributed integrity, not truth, eligibility, permission or successful execution. Never include private keys or secrets in a contract package.

## Validation and failure

Apply all six original validation levels: schema, semantics, producer authority, lawful transition, Governance and evidence. Schema validity alone is insufficient. Validate receiving ownership, source integrity, current authority and required readiness; consumer may reject producer claims. Missing required fields, provenance, receipt, permission or evidence causes explicit rejection/halt/rework/quarantine/escalation. Record reason, affected instance, partial effects and named receiving owner. Retry only within authorized policy; changed scope/plan requires new version and approval. Compensation status requires actual verified compensation evidence.

Cross-stage re-entry uses the Master LoopReentryContract and applicable Governance decision, not arbitrary direct callbacks. Revisions preserve original sealed artifacts and lineage. No event, model response, status flag, hash or signature substitutes for acceptance evidence.

## Storage and security

Only the semantic owner changes its working state. Emitted authoritative artifacts are immutable/versioned; trace, events and audit history append-only. Confidentiality/retention classes and store endpoints must be explicitly assigned before deployment; only minimum authorized context goes to providers. All terminal outcomes, including refusal and failure, require immutable memory/lineage persistence. Candidate reusable knowledge is separately validated and admitted; working recall, evidence custody and knowledge admission are different operations.

## Acceptance convention

Each contract entry has documentary positive and negative acceptance scenarios. They are proposed checks, NOT executed runtime tests. Before implementation acceptance, execute appropriate real producer/consumer tests, signatures/authority rejection checks, stage trace and durability checks with actual evidence. This review executes only package-integrity checks.
