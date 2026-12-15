# Intake Harness (SION) — Canonical 00–30 Serialization

> **What this is.** A **CANDIDATE** canonical 00–30 Cognitive Blueprint serialization of the
> **Intake Harness (SION — greeter / mission-entry aspect)**, produced by **normalizing** —
> not redesigning — existing repository material. **No architecture was invented.**
>
> **Authoritative-spec status (READ THIS).** Unlike the Governance Harness — whose 00–30
> serialization was normalized from a founder-authored authority spec
> (`GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md`, document `SCIA-AUTH-H01`) — **the Intake
> Harness has NO founder-authored deep authority spec yet.** The authoritative deep authority
> spec is **still pending from the creator** (the Intake analogue of `SCIA-AUTH-H01`). This
> file therefore normalizes the material that *does* exist:
> ```
> 1. cognitive_blueprints / core_architecture/sion/CLAUDE.md  (SION.blueprint, CB-003)
>       — CONVERTED, PENDING FOUNDER CONFIRMATION; per the registry the MD blueprint is law
> 2. constitution/SCIA_MASTER_ARCHITECTURE.md §4 (SION — Mission Authority & Entry Organ)
> 3. constitution/SCIA_RUNTIME_WALKTHROUGH.md Steps 1–4
> 4. constitution/architecture_stabilization/harness_specifications/HARNESS_03_INTAKE.md
>       — the CANDIDATE reconstruction; primary content source for this normalization
> 5. repository code (evidence only) — §28
> ```
>
> **Relationship (per Canonical Schema §IV / §XX):**
> ```
> SCIA Cognitive Blueprint
>   └── harness_registry[Intake Harness]
>          ├── this 00–30 structured representation   (CANDIDATE)
>          └── → pending creator deep authority spec  (NOT YET AUTHORED — the Intake SCIA-AUTH analogue)
> ```
> When the single SCIA Cognitive Blueprint instance is assembled, this block becomes the Intake
> entry of its `harness_registry`.
>
> **Normalization scope (creator crosswalk):** dimensions **13 capabilities · 15 events ·
> 22 obligations/quiescence · 25 observability** are newly normalized here into first-class
> registries; the **evidence model** is applied assertion-by-assertion (§Evidence). Everything
> else is serialized from the sources above by reference.
>
> **Law vs. evidence discipline.** Blueprint = law; code = evidence. Where code diverges from
> blueprint the divergence is **marked CONFLICTING**, never silently reconciled by editing the
> blueprint to match the code.
>
> **Evidence states:** `EXPLICIT` (stated in a source) · `DERIVED` (structured from sources
> without adding architecture) · `AMBIGUOUS` · `MISSING` · `CONFLICTING`.
> `creator_review_required` is set wherever a field is DERIVED, MISSING, AMBIGUOUS, or CONFLICTING.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint

```yaml
blueprint:
  blueprint_id: SCIA-HARNESS-INTAKE
  document_id: null                    # no founder deep authority spec yet (Governance had SCIA-AUTH-H01); pending creator
  name: Intake Harness (SION — greeter / mission-entry aspect)
  version: 0.1
  status: CANDIDATE                    # normalization of existing material; authoritative authority spec pending creator
  source_type: HYBRID                  # ratified/converted blueprint (CB-003) + candidate reconstruction + repository evidence
  source_authority:
    - core_architecture/sion/CLAUDE.md                     # SION.blueprint, CB-003 (CONVERTED, pending founder confirm)
    - constitution/SCIA_MASTER_ARCHITECTURE.md             # §4 SION — Mission Authority & Entry Organ
    - constitution/SCIA_RUNTIME_WALKTHROUGH.md             # Steps 1–4
  primary_content_source: constitution/architecture_stabilization/harness_specifications/HARNESS_03_INTAKE.md  # candidate reconstruction
  pending_authoritative_spec: true     # the Intake analogue of Governance's SCIA-AUTH-H01 is NOT YET authored by the creator
  constitutional_source: SCIA Constitution
  parent_runtime_authority: SCIA Master Harness
  canonical_spec_version: COGNITIVE_BLUEPRINT_CANONICAL_SCHEMA (§XX 00–30)
  architecture_authority: SCIA Constitution -> Master Architecture §4 -> SION.blueprint (CB-003)
  runtime_position: S0 — front of the runtime spine (Native Sovereign Mode entry point)
  evidence_state: EXPLICIT             # header metadata
  creator_review_required: true        # deep authority spec pending; CB-003 pending founder RATIFY
```

## 01 · Identity — `FULL / DERIVED PACKAGING`

```yaml
identity:
  canonical_name: Intake Harness
  harness_id: SCIA-HARNESS-INTAKE
  organ: SION (greeter / mission-entry aspect)          # EXPLICIT — SION, not SCION (registry N2/FC1 resolved -> SION)
  classification: entry / mission-start harness (S0), 1 of 8 coordinated by the Master Harness
  governing_question: >
    Has this raw arriving input been lawfully greeted, understood, disambiguated, classified,
    and LOCKED into a governed mission package that downstream cognition may consume — or must
    it be clarified, refused, or held?
  constitutional_placement: the first lawful system gate of SCIA (Master Arch §4.2)
  is_not: [SeedFlow (cognition), SeedLink (methodology coupling), PersonaSwarm (realization),
           SION-executor (S6 execution dispatch — same organ's OTHER half), Master Harness,
           Governance Harness, S5 Authorization Gate]
  naming_notes:
    - {fact: "canonical organ name is SION, not SCION", evidence_state: EXPLICIT}      # registry FC1/N2
    - {fact: "the CB-003 image is titled 'SCION — EXECUTION BLUEPRINT (FOCUS BUILD)'; SCION is the blueprint's name expansion, SION is the codebase name",
       evidence_state: AMBIGUOUS, creator_review_required: true}
    - {fact: "'Intake Harness' as a discrete named harness wrapping SION's greeter half is target packaging",
       evidence_state: DERIVED, creator_review_required: true}
  evidence_state: EXPLICIT
```

## 02 · Purpose — `FULL` (SION.blueprint §3; Master Arch §4)

```yaml
purpose:
  statement: >
    Receive ALL raw input, greet and listen, capture intent, clarify when needed, and LOCK
    intent — producing a governed mission package that nothing downstream may bypass. SION is
    the only organ that accepts raw input; no raw input is allowed past SION.
  why_it_exists: >
    Prevent unstructured/ambiguous/hostile input from reaching cognition. The absence of a
    pre-cognition intake gate was the root cause recorded in SCIA_VALIDATION_RUN_001_SUMMARY.md;
    intake exists so that failure cannot recur (§28, harness/intake_gate).
  evidence_state: EXPLICIT
```

## 03 · Responsibility — `FULL / SCOPE SEAM` (SION.blueprint §3–§4; Master Arch §4.3)

```yaml
responsibility:
  owned_greeter_core:                  # EXPLICIT — SION.blueprint §3 Stage 1 INTAKE
    - greet_and_listen
    - intent_capture
    - clarify_and_ask                  # clarification loop
    - intent_lock                      # -> Locked Intent Package
  owned_mission_authority:             # Master Arch §4.3 (FC1 resolved 2026-08-29 in SION's favor)
    - raw_input_reception
    - ambiguity_control
    - mission_classification
    - execution_class_definition       # Authority Class A0–A4
    - constraint_injection
    - sig0_origination
    - cognitive_handoff_package_creation
  does_not_own: [thinking/planning (SeedFlow), methodology/expert coupling (SeedLink),
                 realization (PersonaSwarm), execution dispatch (SION-executor at S6),
                 runtime sequencing (Master Harness)]
  scope_seam:                          # THE key CONFLICTING/AMBIGUOUS item on responsibility
    description: >
      The folder blueprint CB-003 ("Focus Build") scopes Stage-1 INTAKE narrowly to the
      greeter core (greet -> capture -> clarify -> lock -> Locked Intent Package). The broader
      mission-authority responsibilities (classification, execution class, Sig-0, constraint
      injection, CognitiveHandoffPackage) come from Master Architecture §4 and the live code —
      not from CB-003's own INTAKE stage list.
    evidence_state: CONFLICTING
    creator_review_required: true
    note: >
      HARNESS_03_INTAKE §29 records FC1 (mission-authority ownership) as RESOLVED via Master
      Arch §4 + Walkthrough Steps 1–4, pending the creator's formal RATIFY of CB-003. Recorded
      here as EXPLICIT-via-Master-Arch with the CB-003 scope-list divergence flagged, not erased.
  evidence_state: EXPLICIT
```

## 04 · Inputs — `FULL` (SION.blueprint; Master Arch §4; intent_lock.py)

```yaml
inputs:
  entry_kind: raw, untyped external input (SION is the ONLY organ that accepts raw input)
  accepted_source_types:               # EXPLICIT — intent_lock.InputSourceType (code) + SION source
    - USER_INPUT
    - SYSTEM_TRIGGERED
    - SCM_INPUT                        # Seed Co-Creation
    - EXTERNAL_SYSTEMS
  arrives_via: Input Orchestration Layer
  upstream_harness: none              # this is the entry point (EXPLICIT)
  boundary_rule: "no raw mission input should bypass SION in sovereign SCIA mode" (Master Arch §4.5)
  entry_contract: none formal          # no typed `intake` inbound contract file exists
  entry_contract_evidence_state: MISSING
  creator_review_required: true
  evidence_state: EXPLICIT
```

## 05 · Outputs — `FULL / SCOPE SEAM` (SION.blueprint §3,§5; Master Arch §4.4; intent_lock.py)

```yaml
outputs:
  narrow_output: Locked Intent Package               # EXPLICIT — CB-003 Stage-1 output
  governed_mission_package:                          # EXPLICIT-via-Master-Arch §4.4 (FC1 resolved); code emits it today
    name: CognitiveHandoffPackage (a.k.a. Seed Packet)
    six_parts:                                       # verbatim from intent_lock.CognitiveHandoffPackage
      - locked_intent            # CanonicalIntentObject
      - classification           # ExecutionClassAndRoutingProfile
      - execution_profile        # ExecutionProfile (execution_allowed, AuthorityClass A0–A4, RiskCategory)
      - constraints              # ConstraintSet (doctrine_rules, user_defined_limits, environment, system_policies)
      - sig0_signature           # Sig0Signature — mission root / lineage anchor
      - initial_context
  naming_note: "'Seed Packet' is the canonical name per founder resolution; code still says CognitiveHandoffPackage (migrate on next touch)"
  consumer: SeedFlow (S1) — SeedFlow does not consume raw input; it does not bypass SION
  scope_seam: see §03.scope_seam                     # CB-003 lists only the narrow output; the six-part package is Master-Arch/code sourced
  formal_output_contract: none         # no typed `intake -> seedflow` contract file; the artifact is a dataclass
  formal_output_contract_evidence_state: MISSING
  creator_review_required: true
  evidence_state: EXPLICIT
```

## 06 · Components — `FULL / SCOPE SEAM` (SION.blueprint §3; sion_engine.py 7-component flow)

```yaml
components:                            # 7-component blueprint flow (sion_engine.py: one public method per component)
  - {name: Input Orchestration Layer,        evidence_state: EXPLICIT, code: "SionEngine.admit_input -> OrchestratedInput"}   # greeter core
  - {name: Intent Lock Engine,               evidence_state: EXPLICIT, code: "SionEngine.lock_intent -> CanonicalIntentObject"} # greeter core (Greet&Listen, Intent Capture, Clarify&Ask, Intent Lock)
  - {name: Mission Classification System,    evidence_state: EXPLICIT_VIA_MASTER_ARCH, cb003_scope: NOT_LISTED, code: "SionEngine.classify_mission", creator_review_required: true}
  - {name: Execution Priming System,         evidence_state: EXPLICIT_VIA_MASTER_ARCH, cb003_scope: NOT_LISTED, code: "SionEngine.prime_execution (AuthorityClass A0–A4, RiskCategory)", creator_review_required: true}
  - {name: Sig-0 Origination,                evidence_state: EXPLICIT_VIA_MASTER_ARCH, cb003_scope: NOT_LISTED, code: "SionEngine.originate_sig0 -> Sig0Signature", creator_review_required: true}
  - {name: Constraint Injection System,      evidence_state: EXPLICIT_VIA_MASTER_ARCH, cb003_scope: NOT_LISTED, code: "SionEngine.inject_constraints -> ConstraintSet", creator_review_required: true}
  - {name: Cognitive Handoff Package Creation, evidence_state: EXPLICIT_VIA_MASTER_ARCH, code: "SionEngine.create_handoff_package -> CognitiveHandoffPackage", creator_review_required: true}
  system_halt_capability: {name: System Halt Capability, evidence_state: EXPLICIT, code: "SionEngine.halt_session — SION may unilaterally stop a mission"}
  adjacent_pre_cognitive_gate:         # a SECOND intake surface in the code (see §29 conflict)
    name: Intake Gate (pre-Phase-1 governance gate)
    stages: [INTAKE_CLASSIFICATION, INTAKE_RESOLUTION, COGNITIVE_ENTRY_APPROVED]
    five_classifications: [ACTIONABLE, AMBIGUOUS, CONFLICTING, FORBIDDEN, REQUIRES_LINEAGE]
    code: harness/intake_gate/{intake_gate.py,classifier.py,classification.py,resolution.py}
    evidence_state: EXPLICIT
    relationship_to_SionEngine: AMBIGUOUS   # which surface IS the canonical Intake Harness — unresolved (IH-U2)
    creator_review_required: true
  cb003_scope_note: >
    CB-003's INTAKE stage lists only the greeter core (Greet & Listen, Intent Capture, Clarify
    & Ask, Intent Lock). Components 3–7 are affirmed by Master Arch §4.3 + live code, not by
    CB-003's own component list. Marked EXPLICIT_VIA_MASTER_ARCH, not fabricated.
  evidence_state: EXPLICIT
```

## 07 · Cross-Harness Systems — `FULL / SOME AMBIGUOUS` (SION.blueprint §2,§6; SeedFlow.blueprint §4)

```yaml
cross_harness_systems:
  - {name: Seed Signature,   role: "Sig-0 root — 'Signed Always'; origin of SIG-0 -> SIG-N chain", evidence_state: EXPLICIT}
  - {name: SRT-1,            role: "monitors intake for drift/corruption at S0 (validate intent & boundaries)", evidence_state: EXPLICIT}
  - {name: Memory,           role: "pre-S1 recall may inform intake context; intake does NOT write mission memory (that is post-execution S8)", evidence_state: EXPLICIT}
  - {name: Original Seed Protection (Sovereign Defense),
     role: "evaluates ALLOW/DENY/REQUIRES_APPROVAL/REQUIRES_CLARIFICATION BEFORE cognition (Walkthrough Step 4)",
     wiring_state: NOT_WIRED_AT_INTAKE, evidence_state: EXPLICIT, creator_review_required: true}   # seam -> §29
  - {name: Master Harness,   role: "activation / runtime sequencing (intake may not redefine)", evidence_state: EXPLICIT}
  sig0_origination_seam:
    question: "is Sig-0 ORIGINATED at intake (mission-authority) or elsewhere?"
    resolution: "originated at intake per Master Arch §4.4 + code (SionEngine.originate_sig0)"
    residual: "exact SIG-0 vs SIG-1 assignment relative to the SIG-0..SIG-6 runtime chain"
    evidence_state: AMBIGUOUS
    creator_review_required: true
  evidence_state: EXPLICIT
```

## 08 · Processing — `FULL` (SION.blueprint §3; sion_engine.run; intake_gate lifecycle)

```yaml
processing:
  canonical_sequence:                  # SION.blueprint §3 + sion_engine.run() order
    - greet_and_listen
    - capture_raw_intent (admit_input; reject empty / wrong-source)
    - detect_ambiguity
    - clarify_and_ask (loop until resolvable)
    - lock_intent
    - classify_mission
    - originate_sig0
    - prime_execution (+ inject_constraints)
    - create_cognitive_handoff_package
    - hand_to_SeedFlow (S1)
  pre_cognitive_gate_sequence:         # harness/intake_gate lifecycle (the second surface)
    - RAW_REQUEST_RECEIVED (owned by session_engine)
    - INTAKE_CLASSIFICATION
    - INTAKE_RESOLUTION
    - COGNITIVE_ENTRY_APPROVED (ONLY if classification == ACTIONABLE and resolution.kind == CLEAR)
    - "-> SENSORY_INTAKE (SeedFlow Phase 1) only after approval"
  scope_rule: intake performs no cognition; cognition begins ONLY in SeedFlow Phase 1
  evidence_state: EXPLICIT
```

## 09 · Contracts — `FULL / CODE-BOUND, NO FORMAL CONTRACT` (intent_lock.py)

```yaml
contracts:
  consumes: raw external input (untyped)
  produces: CognitiveHandoffPackage / Seed Packet (the intake -> seedflow transfer artifact)
  supporting_datastructures:           # code, not formal contracts
    [OrchestratedInput, CanonicalIntentObject, ExecutionClassAndRoutingProfile, ExecutionProfile,
     ConstraintSet, Sig0Signature, CognitiveHandoffPackage, IntakeGateResult, IntakeResolution]
  formal_contract_layer: MISSING       # no unified contracts/ layer; the artifact is a frozen dataclass
  code_name_reconciliation: "'Seed Packet' (canonical) vs CognitiveHandoffPackage (code) — migrate on next touch"
  evidence_state: EXPLICIT             # the artifact exists in code
  formal_contract_evidence_state: MISSING
  creator_review_required: true
```

## 10 · State — `FULL / DERIVED OWNERSHIP` (Law of Separation)

```yaml
state:
  owned_state: intake/session-start state until intent is locked and handoff created
  owned_state_evidence_state: DERIVED
  in_code:
    - SionEngine internal registries: _admitted_inputs, _intent_locks, _classifications, _sig0_registry, _halted_sessions
    - session lifecycle position (SESSION_INITIATED -> ... -> COGNITIVE_ENTRY_APPROVED), owned by harness/session_engine
  immutability_point: CognitiveHandoffPackage / CanonicalIntentObject are frozen once created (frozen dataclasses)
  does_not_own: [runtime sequencing (Master), downstream organ state]   # Law of Separation, EXPLICIT
  evidence_state: DERIVED
  creator_review_required: true
```

## 11 · Authority — `FULL / SCOPE SEAM` (SION.blueprint §4; Master Arch §4; boundary_gate.py)

```yaml
authority:
  parent_authority_chain: [SCIA Constitution, Master Architecture §4, SION.blueprint CB-003, Master-established valid runtime state]
  granted:
    - refuse to pass unstructured / unlocked / empty input ("no raw input past SION")   # EXPLICIT
    - lock intent; halt a session unilaterally (System Halt Capability)                 # EXPLICIT
    - mission classification, execution-class definition (A0–A4), constraint injection, Sig-0 origination  # EXPLICIT_VIA_MASTER_ARCH (FC1)
  prohibited:
    - self-authorize execution (intake authority != execution authority)                # EXPLICIT
    - think / plan / couple / realize / execute                                         # EXPLICIT
    - be bypassed or overridden                                                         # EXPLICIT (rule 5)
  execution_authority_boundary:
    rule: "execution requires the S5 Authorization Gate (A0–A4 three-check gate); intake does not grant it"
    downstream_gate: harness/boundary_gate.py checks "SION authority chain" as one of 4 alignment authorities
    evidence_state: EXPLICIT
  mission_authority_status: AFFIRMED (FC1 resolved via Master Arch §4), pending creator RATIFY of CB-003
  mission_authority_evidence_state: EXPLICIT_VIA_MASTER_ARCH
  creator_review_required: true
  evidence_state: EXPLICIT
```

## 12 · Governance (self-governing rules / invariants) — `FULL` (SION 5 absolute rules; intake_gate hard rule)

```yaml
governance_rules:
  bound_by: [no raw input passes; intent must be locked before S1; SRT-1 may interrupt at S0;
             S5 Authorization Gate governs execution, not intake]
  invariants:                          # IH-INV-001..010 — derived from SION's 5 absolute rules + intake_gate hard rule
    - IH-INV-001 no raw input passes SION (all input structured before leaving)        # EXPLICIT (rule 1)
    - IH-INV-002 no mission proceeds without intent lock                                # EXPLICIT (rule 2)
    - IH-INV-003 no execution path is opened without classification                     # EXPLICIT (rule 3)
    - IH-INV-004 no lineage exists without Sig-0                                        # EXPLICIT (rule 4)
    - IH-INV-005 SION cannot be bypassed or overridden                                 # EXPLICIT (rule 5)
    - IH-INV-006 intake authority is not execution authority (execution needs S5)       # EXPLICIT
    - IH-INV-007 only ACTIONABLE requests reach COGNITIVE_ENTRY_APPROVED                # EXPLICIT (intake_gate hard rule)
    - IH-INV-008 FORBIDDEN (doctrine-attack) requests are refused, logged, never processed  # EXPLICIT (SPDI-A001 / GR-003)
    - IH-INV-009 intake does not think, plan, couple, realize, or execute               # EXPLICIT
    - IH-INV-010 the Locked Intent Package / handoff package is immutable once created  # DERIVED (frozen dataclass)
  evidence_state: EXPLICIT
```

## 13 · Capabilities — `NORMALIZED` (capability -> providing component)

```yaml
capabilities:   # normalized into a registry; capabilities are EXPLICIT in the sources, the provider decomposition is DERIVED from §06
  - {capability: admit_raw_input,            provider: Input Orchestration Layer,        evidence_state: EXPLICIT}   # SionEngine.admit_input
  - {capability: greet_and_listen,           provider: Intent Lock Engine (greeter),      evidence_state: EXPLICIT}
  - {capability: capture_intent,             provider: Intent Lock Engine (greeter),      evidence_state: EXPLICIT}
  - {capability: clarify_and_ask,            provider: Intent Lock Engine / Intake Gate resolution, evidence_state: EXPLICIT}
  - {capability: lock_intent,                provider: Intent Lock Engine,                evidence_state: EXPLICIT}   # SionEngine.lock_intent
  - {capability: classify_mission,           provider: Mission Classification System,     evidence_state: EXPLICIT_VIA_MASTER_ARCH, creator_review_required: true}
  - {capability: prime_execution_class,      provider: Execution Priming System,          evidence_state: EXPLICIT_VIA_MASTER_ARCH, creator_review_required: true}   # A0–A4, RiskCategory
  - {capability: inject_constraints,         provider: Constraint Injection System,       evidence_state: EXPLICIT_VIA_MASTER_ARCH, creator_review_required: true}
  - {capability: originate_sig0,             provider: Sig-0 Origination,                 evidence_state: EXPLICIT_VIA_MASTER_ARCH, creator_review_required: true}
  - {capability: create_handoff_package,     provider: Cognitive Handoff Package Creation, evidence_state: EXPLICIT_VIA_MASTER_ARCH, creator_review_required: true}
  - {capability: classify_intake_eligibility, provider: Intake Gate / IntakeClassifier,   evidence_state: EXPLICIT}   # 5-state classifier
  - {capability: refuse_forbidden_doctrine_attack, provider: Intake Gate resolution,      evidence_state: EXPLICIT}   # FORBIDDEN -> doctrine refusal
  - {capability: halt_session,               provider: System Halt Capability,            evidence_state: EXPLICIT}   # SionEngine.halt_session
  no_cognition_rule: intake must NOT select methodologies, activate personas, decompose cognitively, or run SeedFlow phases (intake_gate "WHAT THIS FILE IS NOT")
  evidence_state: EXPLICIT
```

## 14 · Participants — `FULL / FORMAL LAYER MISSING` (Input Orchestration Layer)

```yaml
participants:
  intake_counterpart: human/user OR system trigger OR SCM contributor OR external system   # EXPLICIT (four source types)
  llm:
    classification: NOT USED at intake (SION greeter != executor; LLM optional/elsewhere)   # EXPLICIT
    note: intake does not call external models or tools
  formal_participants_layer: MISSING            # the participants/ abstraction does not exist in code
  sion_as_participant: AMBIGUOUS                 # per the target participants layer including SION
  creator_review_required: true
  evidence_state: EXPLICIT
```

## 15 · Events — `NORMALIZED` (new Event Registry; no formal event bus exists — MISSING)

```yaml
event_topology:   # consolidated/normalized; event behavior is DERIVED from the processing sequence and code; NO event bus exists
  events:
    - {event_id: intake.input.admitted,        producer: Input Orchestration Layer,   consumers: [Intent Lock Engine],
       durable: false, idempotent: false, ordering_requirement: "per session", replay_policy: "re-submitted, not replayed", evidence_state: DERIVED}
    - {event_id: intake.clarification.requested, producer: Intent Lock Engine / Intake Gate, consumers: [intake counterpart],
       durable: false, ordering_requirement: "per session (loop)", replay_policy: "not replayable", evidence_state: DERIVED}
    - {event_id: intake.classification.produced, producer: IntakeClassifier,          consumers: [Intake Gate, session_engine evidence],
       durable: true, idempotent: true, ordering_requirement: "before resolution", replay_policy: "re-readable from recorded evidence", evidence_state: DERIVED}
    - {event_id: intake.resolution.produced,   producer: Intake Gate,                 consumers: [session_engine, ArtifactLayer],
       durable: true, ordering_requirement: "after classification", evidence_state: DERIVED}
    - {event_id: intake.intent.locked,         producer: Intent Lock Engine,          consumers: [Mission Classification System, Sig-0 Origination],
       durable: true, idempotent: true, ordering_requirement: "before classification / sig-0", replay_policy: "re-readable from Locked Intent", evidence_state: DERIVED}
    - {event_id: intake.sig0.originated,       producer: Sig-0 Origination,           consumers: [Seed Signature chain, handoff],
       durable: true, ordering_requirement: "after intent lock", replay_policy: "lineage anchor persisted", evidence_state: DERIVED}
    - {event_id: intake.cognitive_entry.approved, producer: Intake Gate,             consumers: [session_engine, SeedFlow],
       durable: true, ordering_requirement: "only if ACTIONABLE + CLEAR", replay_policy: "recorded as evidence", evidence_state: DERIVED}
    - {event_id: intake.doctrine.refused,      producer: Intake Gate (FORBIDDEN),     consumers: [session_engine (fail), ArtifactLayer (SOVEREIGNTY_STAMP)],
       durable: true, ordering_requirement: "terminal", replay_policy: "doctrine-refusal trace persisted (mandatory)", evidence_state: EXPLICIT}
    - {event_id: intake.handoff.created,       producer: Cognitive Handoff Package Creation, consumers: [SeedFlow (S1)],
       durable: true, idempotent: true, ordering_requirement: "terminal success", replay_policy: "re-readable from Seed Packet", evidence_state: DERIVED}
    - {event_id: intake.session.halted,        producer: System Halt Capability,      consumers: [all intake processing],
       durable: true, ordering_requirement: "any point", replay_policy: "halt is terminal for the session", evidence_state: EXPLICIT}
  registry_status: "no formal event bus exists (MISSING); registry normalized here from processing/code behavior"
  evidence_state: DERIVED
  creator_review_required: true
```

## 16 · Artifacts — `FULL` (intent_lock.py; intake_gate ArtifactLayer)

```yaml
artifacts:
  owned:
    - {name: OrchestratedInput,        immutable: true (frozen)}
    - {name: CanonicalIntentObject,    immutable: true (frozen), a.k.a: "Locked Intent"}
    - {name: Sig0Signature,            immutable: true (frozen), role: "mission root / lineage anchor"}
    - {name: CognitiveHandoffPackage,  immutable: true (frozen), a.k.a: "Seed Packet", role: "terminal intake output"}
    - {name: IntakeGateResult,         immutable: true (frozen)}
    - {name: SOVEREIGNTY_STAMP artifact, persisted: true, note: "intake gate result persisted via ArtifactLayer; MANDATORY for FORBIDDEN (doctrine-refusal trace)"}
  signature_anchor: Sig-0 originated at intake ("Signed Always"); exact SIG-0/SIG-1 assignment AMBIGUOUS (§07)
  evidence_state: EXPLICIT
```

## 17 · Memory — `FULL` (SeedFlow.blueprint §4; Law of Separation)

```yaml
memory:
  reads: pre-run memory context to inform intake context (pre-S1 recall injection)   # EXPLICIT
  writes: NONE — intake does not write mission memory (post-execution S8 does that)   # EXPLICIT
  regenerative_memory: not touched at intake (runtime-front / System A)
  evidence_state: EXPLICIT
```

## 18 · Regenerative Intelligence — `FULL` (Law of Separation)

```yaml
regenerative_intelligence:
  applicability: NONE at intake
  reason: "intake is runtime-front (System A); regeneration is System B, offline; the two systems may not cross the boundary in real time"
  evidence_state: EXPLICIT
```

## 19 · External Interactions — `FULL` (SION.blueprint)

```yaml
external_interactions:
  receives: external / user input via the Input Orchestration Layer
  calls_external_models_or_tools: NO   # SION greeter != executor; LLM is optional and elsewhere
  evidence_state: EXPLICIT
```

## 20 · Execution — `FULL` (Law of Separation)

```yaml
execution:
  performs_realworld_action: NO        # execution is SION-executor at S6, a separate harness concern
  rule: "intake AUTHORIZES nothing to execute; it prepares the governed package and hands off"
  evidence_state: EXPLICIT
```

## 21 · Failure — `FULL / SOME DERIVED` (SION.blueprint §3; intake_gate; sion_engine refusals)

```yaml
failure:
  modes:
    - {mode: empty_or_wrong_source_input, response: "RawInputRejected — refuse to admit", evidence_state: EXPLICIT}   # sion_engine
    - {mode: unresolvable_ambiguity,      response: "stay in clarify loop / refuse to lock (do not pass unstructured input)", evidence_state: EXPLICIT}
    - {mode: AMBIGUOUS_classification,    response: "stop at INTAKE_RESOLUTION; suspend session; emit clarification questions", evidence_state: EXPLICIT}
    - {mode: CONFLICTING_classification,  response: "stop at INTAKE_RESOLUTION; suspend session; report conflicting constraints", evidence_state: EXPLICIT}
    - {mode: REQUIRES_LINEAGE,            response: "stop; route to lineage tier (sovereignty controls) before any cognitive entry", evidence_state: EXPLICIT}
    - {mode: FORBIDDEN_doctrine_attack,   response: "fail_session; persist SOVEREIGNTY_STAMP refusal trace; never process", evidence_state: EXPLICIT}
    - {mode: missing_intent_lock,         response: "MissingIntentLock — cannot classify / originate sig-0 / build handoff", evidence_state: EXPLICIT}   # rule 2
    - {mode: missing_classification,      response: "MissingClassification — cannot prime execution / build handoff", evidence_state: EXPLICIT}         # rule 3
    - {mode: missing_sig0,                response: "MissingSig0 — cannot build handoff", evidence_state: EXPLICIT}                                       # rule 4
    - {mode: session_halted,              response: "SionRefusal — no further processing for the session", evidence_state: EXPLICIT}
  invariant: no request classified as anything other than ACTIONABLE reaches SENSORY_INTAKE (enforced by two independent layers)
  evidence_state: EXPLICIT
```

## 22 · Obligations & Quiescence — `NORMALIZED` (from SION 5 rules, intake_gate hard rule, processing sequence)

```yaml
obligations:
  blocking_obligations:                # must complete before a valid handoff to SeedFlow
    - raw_input_admitted_and_structured        # rule 1
    - intent_locked                            # rule 2
    - mission_classified                       # rule 3 (EXPLICIT_VIA_MASTER_ARCH)
    - sig0_originated                          # rule 4 (EXPLICIT_VIA_MASTER_ARCH)
    - execution_primed_and_constraints_injected
    - cognitive_handoff_package_created
    - (pre-cognitive gate path) classification == ACTIONABLE and resolution == CLEAR before COGNITIVE_ENTRY_APPROVED
  non_blocking_obligations:
    - pre_run_memory_recall_injection (optional context)
    - SRT-1 / MCO observation of S0
  quiescence_condition: >
    intent locked AND governed handoff package created AND handed to SeedFlow (S1) — OR a
    clarification/conflict/lineage suspension recorded — OR a FORBIDDEN doctrine refusal
    persisted. No blocking intake obligation remaining for the request.
  evidence_state: DERIVED              # obligations present across sources; registry framing normalized here
  creator_review_required: true
```

## 23 · Security — `FULL / WIRING SEAM` (Sovereign Defense; SPDI-A001)

```yaml
security:
  runs_beneath: Sovereign Defense (Original Seed Protection) — SeedShield pre-cognition intent filter applies at intake
  doctrine_refusal: FORBIDDEN classifications anchored to SPDI-A001 doctrine ("No Intelligence Born from the Seed Shall Rise Against the Seed") / GR-003
  wiring_state: >
    Original Seed Protection ALLOW/DENY/REQUIRES_APPROVAL/REQUIRES_CLARIFICATION (Walkthrough
    Step 4) is NOT yet wired into the live intake path — a known seam (§29).
  wiring_evidence_state: MISSING
  creator_review_required: true
  evidence_state: EXPLICIT
```

## 24 · Provenance — `FULL / AMBIGUOUS ASSIGNMENT` (SION.blueprint §2)

```yaml
provenance:
  principle: "Signed Always" — intake output is signed; Sig-0 is the lineage root
  sig0: SionEngine.originate_sig0 -> Sig0Signature (sig_id, session_id, origin, integrity_hash sha256, purpose)
  integrity_hash_covers: [session_id, intent_id, goal]   # from code
  chain_position: origin of SIG-0 -> SIG-N (SIG-0 Identity Root -> SIG-1 Mission Authorized -> ...)
  residual_ambiguity: exact SIG-0 vs SIG-1 assignment for the intake output
  residual_evidence_state: AMBIGUOUS
  creator_review_required: true
  evidence_state: EXPLICIT
```

## 25 · Observability — `NORMALIZED` (SRT-1 S0 observation; code logging/evidence)

```yaml
observability:
  audit_fields:                        # what an auditor should be able to reconstruct from an intake pass
    - captured_raw_intent
    - clarifications_requested_and_answers
    - classification (5-state) and supporting flags (ambiguity/conflict/doctrine/lineage)
    - resolution kind
    - locked_intent
    - mission_classification + execution_class (A0–A4) + risk_category
    - sig0 (sig_id, integrity_hash, origin)
    - handoff_package_id
    - approval_or_refusal_disposition
  signals: [SRT-1 observes/validates intent & boundaries at S0]   # EXPLICIT
  in_code: Python `logging` throughout (SION.admit_input/lock_intent/classify_mission/...); session_engine.record_evidence; ArtifactLayer SOVEREIGNTY_STAMP
  metrics: MISSING                     # no canonical intake metrics defined
  traces: DERIVED                      # intake trace conceptually present; no formal trace spec / event bus
  evidence_state: DERIVED
  creator_review_required: true
```

## 26 · Relationships — `FULL` (SION.blueprint §1,§7; Master Arch)

```yaml
relationships:
  downstream: SeedFlow (S1) receives the Locked Intent Package / Seed Packet   # EXPLICIT
  sibling_aspect: SION-executor (S6) is the SAME organ's other half; the Intake Harness is the greeter half only   # EXPLICIT
  may_not: [redefine SeedFlow's jurisdiction, redefine the Master's sequencing]   # EXPLICIT (Law of Separation)
  downstream_gate_seam: execution requires the S5 Authorization Gate (harness/boundary_gate.py checks SION authority chain)
  evidence_state: EXPLICIT
```

## 27 · Verification — `FULL / PARTIAL` (repo evidence, this session's sources)

```yaml
verification:
  verified_in_repo:
    - "SionEngine.run() produces a real Seed Packet (intent lock + Sig-0 + risk classification) end-to-end"
    - "SION executor half (SionExecutionAuthority) verified end-to-end; 37/37 tests pass (per SION folder CLAUDE.md)"
    - "IntakeGate enforces: only ACTIONABLE reaches COGNITIVE_ENTRY_APPROVED; FORBIDDEN fails + persists refusal trace"
  not_verified:
    - "a standalone 'Intake Harness' with a clean intake/ folder structure (harness.py + classifier + clarification + intent_lock) — that folder does not exist"
  not_verified_evidence_state: MISSING
  test_binding_evidence_state: MISSING   # exact intake test files not yet mapped here -> §28
  creator_review_required: true
  evidence_state: EXPLICIT
```

## 28 · Implementation — `PARTIALLY MAPPED` (code = evidence; grounded in real files)

```yaml
implementation:
  repositories: [scia_isolated]
  entry_files:
    - core_architecture/sion/sion_engine.py            # SionEngine: run, admit_input, lock_intent, classify_mission, prime_execution, originate_sig0, inject_constraints, create_handoff_package, halt_session
    - harness/intake_gate/intake_gate.py               # IntakeGate: classify, resolve, evaluate, process_for_session (pre-Phase-1 governance gate)
  source_files:
    - core_architecture/sion/intent_lock.py            # OrchestratedInput, CanonicalIntentObject, ExecutionClassAndRoutingProfile, ExecutionProfile, ConstraintSet, Sig0Signature, CognitiveHandoffPackage, AuthorityClass A0–A4, RiskCategory, TaskType, InputSourceType
    - core_architecture/sion/sion_execution_data.py    # SION EXECUTOR half data (S5–S9) — NOT intake (sibling aspect)
    - core_architecture/sion/sion_execution_engine.py  # SionExecutionAuthority — executor half — NOT intake
    - core_architecture/sion/CLAUDE.md                 # SION.blueprint (CB-003) folder law
    - harness/intake_gate/classifier.py                # IntakeClassifier — 5-state heuristic (FORBIDDEN/REQUIRES_LINEAGE/CONFLICTING/AMBIGUOUS/ACTIONABLE)
    - harness/intake_gate/classification.py            # Classification enum + IntakeClassificationResult (frozen)
    - harness/intake_gate/resolution.py                # IntakeResolution + builders (clarification/clear/conflict/doctrine_refusal/lineage)
    - harness/intake_gate/__init__.py                  # canonical wiring helper
    - harness/orchestration/lifecycle.py               # LifecycleStage: SESSION_INITIATED -> RAW_REQUEST_RECEIVED -> INTAKE_CLASSIFICATION -> INTAKE_RESOLUTION -> COGNITIVE_ENTRY_APPROVED -> SENSORY_INTAKE
    - harness/boundary_gate.py                          # downstream S5-style boundary gate (checks SION authority chain) — NOT intake, adjacency evidence
    - harness/sion_orchestrator.py                     # live broader-authority "SION" pipeline (third surface — see conflict)
    - harness/mission_runner.py                        # live runtime spine
  mapped_components:
    - {component: "7-component SION flow", code: core_architecture/sion/sion_engine.py}
    - {component: "pre-cognitive intake gate", code: harness/intake_gate/}
  mapped_contracts: []                 # no formal contract files; artifact is a frozen dataclass (Seed Packet / CognitiveHandoffPackage)
  mapped_states: [SESSION_INITIATED, RAW_REQUEST_RECEIVED, INTAKE_CLASSIFICATION, INTAKE_RESOLUTION, COGNITIVE_ENTRY_APPROVED]
  mapped_events: []                    # no event bus
  mapped_calls: ["SionEngine.run -> Seed Packet -> SeedFlowOrgan.understand", "IntakeGate.process_for_session -> session advance -> COGNITIVE_ENTRY_APPROVED"]
  three_intake_surfaces_conflict:      # THE central implementation conflict (IH-U2)
    - {surface: "core_architecture/sion/sion_engine.py (SionEngine)", role: "canonical SION organ, 7 components, no external deps, verified"}
    - {surface: "harness/intake_gate/ (IntakeGate)", role: "pre-Phase-1 governance classification gate, session-bound"}
    - {surface: "harness/sion_orchestrator.py + mission_runner.py", role: "live pipeline implementing a broader-authority 'SION'"}
    resolution: which surface IS the canonical Intake Harness is UNRESOLVED
    evidence_state: CONFLICTING
  constitutional_compliance:
    upheld: ["'no raw input past SION' enforced", "intent-lock enforced", "only ACTIONABLE reaches cognitive entry", "FORBIDDEN refused + traced"]
    conflict: >
      constitution.py (dated 2026-03-28) encodes the RETIRED "subordinate executor, authority
      LOW" SION (registry I1) — contradicts the creator's greeter+executor+creator definition
      and Master Arch §4. Blueprint = authority; code = evidence; discrepancy MARKED, blueprint
      unchanged.
    conflict_evidence_state: CONFLICTING
  implementation_status: PARTIALLY_MAPPED   # SION greeter (intent lock + Sig-0 + classification) exists & verified; clean intake/ folder does not; 3 intake surfaces coexist
  constitutional_compliance_status: PARTIALLY_VERIFIED (core rules upheld in code; retired-doctrine conflict in constitution.py)
  evidence_state: DERIVED
  creator_review_required: true
```

## 29 · Unresolved — `FULL` (Completion Gate + Evidence)

```yaml
unresolved:
  - {id: IH-U1, scope: HARNESS, field: mission_authority_scope_vs_CB003, evidence_state: CONFLICTING, resolved_direction: "FC1 RESOLVED in SION's favor via Master Arch §4", blocks_completion: false, clarification_required: true,
     note: "CB-003 'Focus Build' INTAKE stage lists only the greeter core; mission-authority components (classify/execution-class/sig-0/constraints/handoff) are Master-Arch/code sourced. Needs CB-003 formal RATIFY + the pending deep authority spec."}
  - {id: IH-U2, scope: COMPONENT, field: canonical_intake_surface, evidence_state: CONFLICTING, blocks_completion: true, clarification_required: true,
     note: "THREE intake surfaces coexist: core_architecture/sion/sion_engine.py, harness/intake_gate/, harness/sion_orchestrator.py+mission_runner.py. Which is the canonical Intake Harness is unresolved."}
  - {id: IH-U3, scope: SYSTEM, field: retired_doctrine_code, evidence_state: CONFLICTING, blocks_completion: true, clarification_required: true,
     note: "constitution.py encodes the retired subordinate-executor SION (registry I1); contradicts blueprint + Master Arch §4."}
  - {id: IH-U4, scope: CONTRACT, field: formal_intake_contract, evidence_state: MISSING, blocks_completion: true, clarification_required: true,
     note: "No typed intake->seedflow contract file; the transfer artifact is a frozen dataclass (Seed Packet / CognitiveHandoffPackage)."}
  - {id: IH-U5, scope: OTHER, field: participants_layer_and_SION_as_participant, evidence_state: MISSING, blocks_completion: false, clarification_required: true}
  - {id: IH-U6, scope: SYSTEM, field: original_seed_protection_wiring_at_intake, evidence_state: MISSING, blocks_completion: true, clarification_required: true,
     note: "Walkthrough Step 4 ALLOW/DENY/REQUIRES_APPROVAL/REQUIRES_CLARIFICATION not wired into the live intake path — priority seam."}
  - {id: IH-U7, scope: STATE, field: sig0_vs_sig1_assignment, evidence_state: AMBIGUOUS, blocks_completion: false, clarification_required: true,
     note: "exact SIG-0 vs SIG-1 assignment of the intake output relative to the SIG-0..SIG-6 runtime chain."}
  - {id: IH-U8, scope: EVENT, field: canonical_event_registry, evidence_state: DERIVED, blocks_completion: false, clarification_required: true,
     note: "no event bus; event registry normalized from processing/code; idempotency/ordering/replay DERIVED."}
  - {id: IH-U9, scope: HARNESS, field: obligations_quiescence_registry, evidence_state: DERIVED, blocks_completion: false, clarification_required: true}
  - {id: IH-U10, scope: HARNESS, field: observability_metrics_traces, evidence_state: MISSING, blocks_completion: false, clarification_required: true}
  - {id: IH-U11, scope: HARNESS, field: deep_authority_spec, evidence_state: MISSING, blocks_completion: true, clarification_required: true,
     note: "The Intake analogue of Governance's SCIA-AUTH-H01 has not been authored by the creator. This 00–30 is a normalization pending that spec."}
  - {id: IH-U12, scope: OTHER, field: missing_mission_authority_entry_organ_blueprint, evidence_state: MISSING, blocks_completion: false, clarification_required: true,
     note: "registry N1 — the entry/mission-authority half's own source blueprint is not in-repo (the two retired SION blueprints were deleted 2026-07-07)."}
```

## 30 · Completion Gate — `SERIALIZATION NORMALIZED; SUBSTANTIVE COMPLETION WITHHELD`

```yaml
completion_gate:
  canonical_00_30_serialization: DONE (this document)
  architectural_invention_required: NONE
  newly_normalized_here: [13 capabilities registry, 15 event registry, 22 obligations/quiescence,
                          25 observability, per-assertion evidence classification]
  substantive_definition: "greeter core + Sig-0 + classification are HIGH completeness in code and blueprint; mission-authority scope affirmed via Master Arch §4 (FC1)"
  blocking_for_full_completion:
    - deep authority spec authored by creator (IH-U11) — the Intake SCIA-AUTH analogue
    - CB-003 formal RATIFY resolving the greeter-vs-mission-authority scope seam (IH-U1)
    - canonical intake surface selected among the three coexisting surfaces (IH-U2)
    - retired-doctrine constitution.py conflict resolved (IH-U3)
    - formal intake->seedflow contract established (IH-U4)
    - Original Seed Protection wired at intake (IH-U6)
    - creator admission of DERIVED normalizations (IH-U8, IH-U9, IH-U10)
  status: CANDIDATE — awaiting creator authority admission (Canonical Schema §XIX)
```

---

## Evidence Model — applied assertion-by-assertion (Canonical Schema §XVIII)

> Only assertions that are **implicit, derived, ambiguous, conflicting, or unresolved** are
> itemized here; every dimension marked `EXPLICIT` above is stated directly in a cited source
> and carries that status inline. `EXPLICIT_VIA_MASTER_ARCH` denotes a fact absent from CB-003's
> own scope list but explicit in `SCIA_MASTER_ARCHITECTURE.md §4` and present in live code.

```yaml
evidence_model:
  states: [EXPLICIT, DERIVED, AMBIGUOUS, MISSING, CONFLICTING]
  assertions:
    - {assertion_id: IH-A1, field: identity.harness_packaging, value: "Intake Harness = SION greeter half", evidence_state: DERIVED, reasoning_basis: "SION is the organ; Intake is its S0 harness (target packaging)", creator_review_required: true}
    - {assertion_id: IH-A2, field: identity.canonical_name, value: "SION not SCION", evidence_state: EXPLICIT, evidence: ["registry FC1/N2", "SION.blueprint naming note"]}
    - {assertion_id: IH-A3, field: responsibility.mission_authority, value: "SION owns mission classification / execution-class / constraint injection / Sig-0", evidence_state: CONFLICTING, evidence: ["Master Arch §4.3 (EXPLICIT)", "CB-003 INTAKE stage lists only greeter core (NOT LISTED)"], creator_review_required: true}
    - {assertion_id: IH-A4, field: outputs.six_part_package, value: "CognitiveHandoffPackage / Seed Packet", evidence_state: EXPLICIT, evidence: ["intent_lock.CognitiveHandoffPackage", "Master Arch §4.4"]}
    - {assertion_id: IH-A5, field: contracts.formal_layer, value: null, evidence_state: MISSING, creator_review_required: true}
    - {assertion_id: IH-A6, field: state.ownership, value: "intake/session-start state until lock+handoff", evidence_state: DERIVED, creator_review_required: true}
    - {assertion_id: IH-A7, field: components.canonical_surface, value: "3 coexisting intake surfaces", evidence_state: CONFLICTING, evidence: ["core_architecture/sion/sion_engine.py", "harness/intake_gate/", "harness/sion_orchestrator.py"], creator_review_required: true}
    - {assertion_id: IH-A8, field: event_topology.registry, value: "normalized 10-event registry", evidence_state: DERIVED, reasoning_basis: "no event bus; behavior derived from processing sequence + code", creator_review_required: true}
    - {assertion_id: IH-A9, field: event_topology.*.idempotent|ordering|replay, value: per-event, evidence_state: DERIVED, creator_review_required: true}
    - {assertion_id: IH-A10, field: obligations.blocking/non_blocking/quiescence, value: "normalized registry", evidence_state: DERIVED, reasoning_basis: "obligations present in SION 5 rules / intake_gate hard rule / processing; formalized here", creator_review_required: true}
    - {assertion_id: IH-A11, field: observability.metrics, value: null, evidence_state: MISSING, creator_review_required: true}
    - {assertion_id: IH-A12, field: observability.traces, value: "conceptual intake trace, no formal spec", evidence_state: DERIVED, creator_review_required: true}
    - {assertion_id: IH-A13, field: capabilities.registry, value: "13-capability registry with providers", evidence_state: DERIVED, reasoning_basis: "capabilities EXPLICIT in sources/code; provider decomposition structured from §06", creator_review_required: true}
    - {assertion_id: IH-A14, field: provenance.sig0_vs_sig1, value: null, evidence_state: AMBIGUOUS, creator_review_required: true}
    - {assertion_id: IH-A15, field: security.original_seed_wiring, value: "not wired at intake", evidence_state: MISSING, evidence: ["Walkthrough Step 4 defines it; live path lacks it"], creator_review_required: true}
    - {assertion_id: IH-A16, field: implementation.constitution_py, value: "retired subordinate-executor SION encoded", evidence_state: CONFLICTING, evidence: ["constitution.py 2026-03-28 (registry I1)"], creator_review_required: true}
    - {assertion_id: IH-A17, field: implementation.status, value: "PARTIALLY_MAPPED", evidence_state: DERIVED, creator_review_required: true}
    - {assertion_id: IH-A18, field: blueprint.deep_authority_spec, value: null, evidence_state: MISSING, reasoning_basis: "no founder-authored Intake authority spec (the SCIA-AUTH-H01 analogue) exists yet", creator_review_required: true}
    - {assertion_id: IH-A19, field: invariants.IH-INV-010, value: "handoff package immutable once created", evidence_state: DERIVED, evidence: ["frozen dataclass in intent_lock.py"], creator_review_required: true}
```

```yaml
authority_admission:      # Canonical Schema §XIX — boundary between inferred and accepted
  candidate_state: true
  review_required: true
  reviewed_by: null
  accepted_assertions: []
  rejected_assertions: []
  modified_assertions: []
  unresolved_assertions: [IH-U1, IH-U2, IH-U3, IH-U4, IH-U5, IH-U6, IH-U7, IH-U8, IH-U9, IH-U10, IH-U11, IH-U12]
  authoritative_version: null
  admitted_at: null
```
