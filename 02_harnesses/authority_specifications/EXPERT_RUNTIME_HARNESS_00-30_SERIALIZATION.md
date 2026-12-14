# Expert Runtime Harness — Canonical 00–30 Serialization

> **What this is.** The **CANDIDATE** canonical 00–30 Cognitive Blueprint serialization of the
> **Expert Runtime Harness** (S3 — PersonaSwarm + Auto Persona Constructor; specialist
> realization & collaboration), produced by **normalizing** — not redesigning — the existing
> material: the candidate reconstruction
> `../architecture_stabilization/harness_specifications/HARNESS_08_EXPERT_RUNTIME.md`,
> the governing blueprint `../cognitive_blueprints/PERSONASWARM.blueprint.md`
> (CB-006), and the real repository code. **No architecture was invented.**
>
> **Authority chain for this harness (blueprint = law; code = evidence):**
> ```
> SCIA Cognitive Blueprint
>   └── harness_registry[Expert Runtime Harness]
>          ├── this 00–30 structured representation                       (CANDIDATE)
>          ├── → cognitive_blueprints/PERSONASWARM.blueprint.md (CB-006)  (LAW — CONVERTED-pending)
>          └── → core_architecture/persona_swarm/*.py                     (EVIDENCE)
> ```
> When the single SCIA Cognitive Blueprint instance is assembled, this block becomes the
> **Expert Runtime** entry of its `harness_registry` (Canonical Schema §IV/§XX/§XXVIII).
>
> **Status notes (creator-facing):**
> - This is a **CANDIDATE 00–30 serialization**.
> - The governing blueprint **PERSONASWARM.blueprint.md (CB-006) is CONVERTED — PENDING
>   FOUNDER CONFIRMATION**; it is not yet RATIFIED law.
> - A **deep AUTHORITY specification** for this harness (the S3 analogue of
>   `GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md` with lettered A–T sections) does **not
>   yet exist** and is **pending from the creator**. This serialization therefore normalizes
>   the *reconstruction + blueprint + code* that exist today; it does not stand in for that
>   authority document.
> - **This document invents nothing.** Unknowns are marked `MISSING`/`AMBIGUOUS` +
>   `creator_review_required`, never filled.
>
> **Normalization scope:** dimensions **13 capabilities · 15 events · 22 obligations/quiescence
> · 25 observability** are newly normalized here into registries; the **evidence model** is
> applied assertion-by-assertion (§Evidence) with `creator_review_required` set wherever a
> field is `DERIVED` or `MISSING`; the **SeedLink boundary** is recorded as **RESOLVED**
> (SeedLink determines/couples; PersonaSwarm realizes/orchestrates). Everything else is
> serialized from the existing HARNESS_08 + PERSONASWARM.blueprint material by reference.
>
> **Evidence states:** `EXPLICIT` (stated in blueprint/reconstruction/code) · `DERIVED`
> (structured from existing material without adding architecture) · `AMBIGUOUS` · `MISSING` ·
> `CONFLICTING`. `creator_review_required` is set wherever a field is DERIVED or MISSING.
>
> **LLM placement (per Canonical Schema §XIV):** in this harness the LLM is a
> **GOVERNED COGNITIVE PARTICIPANT** — advisory only; no execution, state, memory, or
> selection authority. See §14.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint

```yaml
blueprint:
  blueprint_id: SCIA-HARNESS-EXPERT-RUNTIME
  document_id: SCIA-CAND-H08                 # candidate serialization id; no authority-spec doc id exists yet
  name: Expert Runtime Harness
  state_machine_stage: S3 (Persona Realization)
  organs: [PersonaSwarm (primary), Auto Persona Constructor (APC)]
  version: 0.1
  status: CANDIDATE            # serialization AND governing blueprint both pending creator confirmation
  source_type: HYBRID          # CONVERTED blueprint (design) + repository code (evidence) + candidate reconstruction
  governing_law: constitution/cognitive_blueprints/PERSONASWARM.blueprint.md   # CB-006 CONVERTED-pending
  reconstruction_source: constitution/architecture_stabilization/harness_specifications/HARNESS_08_EXPERT_RUNTIME.md
  code_evidence_root: core_architecture/persona_swarm/
  constitutional_source: SCIA Constitution + SCIA_MASTER_ARCHITECTURE.md §7–§8
  parent_runtime_authority: SCIA Master Harness
  canonical_spec_version: COGNITIVE_BLUEPRINT_CANONICAL_SCHEMA (§XX 00–30)
  architecture_authority: SCIA Constitution -> Runtime Law -> PERSONASWARM.blueprint (CB-006)
  deep_authority_spec: MISSING (pending creator — S3 analogue of the Governance Authority Spec)
  evidence_linkage: see §Evidence and §28/§29
  admission_linkage: authority_admission pending (Canonical Schema §XIX)
  evidence_state: DERIVED      # packaging of S3 as "Expert Runtime Harness" is DERIVED; organs are EXPLICIT
  creator_review_required: true
```

## 01 · Identity — `FULL` (PERSONASWARM.blueprint §1, §7; HARNESS_08 §01)

```yaml
identity:
  canonical_name: Expert Runtime Harness
  harness_id: SCIA-HARNESS-EXPERT-RUNTIME
  classification: Runtime Sub-Harness — S3 Persona Realization (1 of 8 coordinated by the Master Harness)
  organs:
    - {name: PersonaSwarm, role: specialist realization & collaboration engine, evidence_state: EXPLICIT}
    - {name: Auto Persona Constructor (APC), role: capability-gap constructor within S3 ("No Persona, No Use"), evidence_state: EXPLICIT}
  governing_question: >
    Given the coupled intelligence SeedLink has determined, which real specialist personas
    should be REALIZED, what genuine capability gaps must be CONSTRUCTED, and how should
    their collaboration be ORCHESTRATED into a single validated Unified Intelligence Package?
  constitutional_placement: specialist-realization & collaboration boundary of SCIA (S3)
  is_not: [roleplay, personality simulation, task router, single-model answer generator,
           majority-vote/popularity system, static system, methodology determiner (SeedLink's),
           planner (ExecutionGraph), executor (S6)]
  name_note: >
    "Expert Runtime Harness" is the TARGET PACKAGING NAME of S3; the blueprint names the organ
    "PersonaSwarm". Harness name = DERIVED; organ identity = EXPLICIT.
  evidence_state: EXPLICIT   # organ identity/is-not EXPLICIT; harness-name packaging DERIVED (see name_note)
```

## 02 · Purpose — `FULL` (PERSONASWARM.blueprint §1; Master Doc §7; HARNESS_08 §02)

```yaml
purpose:
  statement: >
    Realize the coupled intelligence (the CoupledStackEntry from SeedLink) as an adaptive
    swarm of real specialist personas, construct any missing mandatory expert-types via APC,
    and orchestrate their collaborative reasoning into a validated, execution-ready
    Unified Intelligence Package (UIP).
  why_it_exists: >
    "We don't just activate personas, we orchestrate specialist intelligence." Turn determined
    intelligence coupling into actual, extracted, collaborating expertise — not roleplay, not a
    single model's answer, not a vote — so that downstream planning/execution receives real,
    validated, traceable specialist intelligence.
  evidence_state: EXPLICIT
```

## 03 · Responsibility — `FULL` (PERSONASWARM.blueprint §2, §4, §7a; HARNESS_08 §03)

```yaml
responsibility:
  single_authoritative_responsibility: >
    REALIZE and ORCHESTRATE specialist intelligence for a validated CSE — activate coupled
    seed experts, construct genuine gaps via APC, run governed collaborative reasoning, and
    emit a validated UIP — without re-determining methodology/expert coupling, planning, or executing.
  owns_personaswarm_pipeline:            # PERSONASWARM.blueprint §2
    - CSE Ingestion & Validation
    - Expert-Type Determination (RESOLVED as: confirm/validate the CSE's coupling + detect gaps)
    - Persona Activation
    - Gap Analysis & APC Interface
    - Swarm Formation & Role Assignment
    - Collaborative Reasoning
    - Unified Intelligence Package (UIP)
  owns_apc: "construct a new specialist ONLY on a verified capability gap — 'No Persona, No Use'"  # APC; blueprint §6
  does_not_own:
    - methodology / expert-type DETERMINATION (SeedLink's — PersonaSwarm realizes the coupling)  # §7a RESOLVED
    - planning (ExecutionGraph, S4)
    - execution (Execution/Continuity, S5/S6)
  evidence_state: EXPLICIT
```

## 04 · Inputs — `FULL` (PERSONASWARM.blueprint §5; HARNESS_08 §04)

```yaml
inputs:
  entry_contracts:
    - {name: CoupledStackEntry (CSE), producer: SeedLink Assembly Harness (S2), required: true, evidence_state: EXPLICIT}
    - {name: Mission Context Package, producer: SeedFlow + SeedLink, evidence_state: EXPLICIT}
    - {name: System State & Memory, producer: Memory System, evidence_state: EXPLICIT}
  readiness_rule: >
    A persona may not be activated without a VALID CSE and context; PersonaSwarm must not
    invent expert-types the CSE did not couple (it confirms/validates, then detects gaps).
  code_evidence: "PersonaSwarmRealizationEngine.ingest_and_validate_cse(handoff, session_id) — swarm_engine.py:512"
  evidence_state: EXPLICIT
```

## 05 · Outputs — `FULL` (PERSONASWARM.blueprint §5; HARNESS_08 §05)

```yaml
outputs:
  exit_contracts:
    - name: Unified Intelligence Package (UIP)
      contents: [integrated solution, key reasoning paths, evidence & sources,
                 confidence & risk, action plan, open questions, execution handoff]
      consumer: ExecutionGraph (S4) / Execution Authority (S5)
      gated_by: "Consultation Council validated recommendation (Walkthrough Step 10) — UNBUILT (§29)"
      evidence_state: EXPLICIT
    - name: ConstructedPersona (+ lifecycle: registry integration, deployment, monitoring)
      producer: APC (only on a verified gap), signed
      evidence_state: EXPLICIT
  handoff_note: >
    PersonaSwarm CONSULTS and RECOMMENDS; the UIP is a recommendation, not an action.
    "Still, nobody has executed anything" (Walkthrough Step 9). Execution is S5/S6.
  code_evidence:
    - "UnifiedIntelligencePackage dataclass — swarm.py:536"
    - "package_unified_intelligence(...) — swarm_engine.py:1131"
    - "ConstructedPersona dataclass — swarm.py:270; construct(...) — swarm_engine.py:405"
  evidence_state: EXPLICIT
```

## 06 · Components — `FULL / SOME UNBUILT` (PERSONASWARM.blueprint §3; HARNESS_08 §06)

```yaml
components:
  persona_ecosystem:        # blueprint §3 — the 7 named components
    - {name: Persona Activation Engine,       evidence_state: EXPLICIT}
    - {name: Role & Responsibility Manager,   evidence_state: EXPLICIT}
    - {name: Collaboration Orchestrator,      evidence_state: EXPLICIT}
    - {name: Conflict Resolution Engine,      evidence_state: EXPLICIT}
    - {name: Reasoning & Synthesis Engine,    evidence_state: EXPLICIT}
    - {name: Adaptation & Learning Engine,    evidence_state: EXPLICIT}
    - {name: APC Integration Layer,           evidence_state: EXPLICIT}
  swarm_dynamics: [Share, Challenge, Refine, Synthesize, Validate, Decide]   # loop; blueprint §3
  apc_10_step:              # APC blueprint; grounded in code (§28)
    - receive requirement           # AutoPersonaConstructor.receive_requirement — swarm_engine.py:262
    - registry scan                 # check_existing_registry — swarm_engine.py:277
    - gap analysis                  # identify_capability_gap — swarm_engine.py:294
    - blueprint design              # design_blueprint — swarm_engine.py:309
    - provisional build             # (construct) — swarm_engine.py:405
    - 4-dimension validation        # validate_and_test — swarm_engine.py:326; APCValidationSuite — apc_lifecycle.py:144
    - sign & authorize              # sign_and_authorize — swarm_engine.py:359
    - registry & memory integration # PersonaLifecycleRegistry.integrate — apc_lifecycle.py:243
    - PersonaSwarm deployment       # PersonaSwarmDeployment.deploy — apc_lifecycle.py:285
    - monitoring & evolution        # PersonaMonitoringEvolution — apc_lifecycle.py:298
    evidence_state: EXPLICIT
  consultation_council:    # Walkthrough Step 10
    role: "SION = executive moderator; SeedFlow = structure/constraints; SeedLink+PersonaSwarm = panel; reaches a VALIDATED RECOMMENDATION before ExecutionGraph"
    build_status: NOT_BUILT
    code_evidence: "harness/mission_traverse.py:343 consultation_council(...) is a STUB (founder call 2026-07-08; SION re-enters at execution)"
    evidence_state: EXPLICIT
    creator_review_required: true
  discipline: >
    Two parallel code realizations of the swarm exist (see §28 code_discrepancy) — this is
    recorded, not resolved here; blueprint is law, code is evidence.
```

## 07 · Cross-Harness Systems — `FULL` (PERSONASWARM.blueprint §6; HARNESS_08 §07)

```yaml
cross_harness_systems:
  - {name: SeedLink (S2),        role: supplies the CSE (coupling determination), mutation_over_expert_state: none}
  - {name: Auto Persona Constructor, role: gap construction within S3, mutation_over_expert_state: constructs personas on verified gap}
  - {name: SRT-1,               role: "monitors output for drift/corruption; assess persona fit, trigger APC if insufficient", mutation_over_expert_state: none}
  - {name: Seed Signature,      role: "SIG-4 'Intelligence Realized' on the UIP; APC personas signed", mutation_over_expert_state: none}
  - {name: Memory System,       role: history in / persona performance out, mutation_over_expert_state: none}
  - {name: SION,                role: executive moderator of the Consultation Council (UNBUILT), mutation_over_expert_state: none}
  - {name: ExecutionGraph (S4)/Execution Authority (S5), role: downstream consumer of the validated UIP, mutation_over_expert_state: none}
  - {name: ACES RM / DataCraft, role: offline regeneration of persona performance, mutation_over_expert_state: none}
  sig4_note: "SIG-4 numbering is DERIVED; the signature phase name 'Intelligence Realized' is EXPLICIT (persona_swarm/CLAUDE.md:120)."
  evidence_state: EXPLICIT
```

## 08 · Processing — `FULL` (PERSONASWARM.blueprint §2, §3; HARNESS_08 §08; Walkthrough Step 10)

```yaml
processing:
  canonical_sequence:
    - ingest & validate CSE
    - confirm/validate expert-types + detect gaps        # NOT a second determination (§7a RESOLVED)
    - activate personas from the real persona bank
    - analyze gaps & invoke APC to build uncovered mandatory experts
    - form swarm + assign roles (scope + decision rights)
    - Executive Consultation: Share -> Challenge -> Refine -> Synthesize -> Validate -> Decide (methodology-governed)
    - (validated recommendation via the Consultation Council — UNBUILT)
    - package UIP on consensus / explicit rationale
  scope_rule: >
    PersonaSwarm realizes and orchestrates within the coupling it was handed; it performs no
    upstream determination and no downstream planning/execution.
  code_evidence: "PersonaSwarmRealizationEngine.run(handoff, session_id) — swarm_engine.py:1219 (drives ingest -> ... -> package)"
  evidence_state: EXPLICIT
```

## 09 · Contracts — `FULL / FORMAL LAYER MISSING` (Canonical Schema §VII; HARNESS_08 §09)

```yaml
contracts:
  entry:  [CoupledStackEntry (CSE) — consumes the `seedlink` contract]
  exit:   [Unified Intelligence Package (UIP) — the target `expert_runtime` contract (#9)]
  internal: [AutoPersonaRequest (gap contract raised by APC on a verified gap)]
  code_binding:
    - "ValidatedCSEEntry / UnifiedIntelligencePackage dataclasses — swarm.py"
    - "AutoPersonaRequest / SeedLinkExecutionStack — seedlink_selection.py (derived path)"
  formal_contract_file: MISSING     # no formal contracts/ layer; no `expert_runtime` contract file
  contract_name_reconciliation: required   # exact `expert_runtime` contract shape TBD -> §28/§29
  evidence_state: EXPLICIT          # artifacts EXPLICIT
  formal_contract_evidence_state: MISSING
  creator_review_required: true
```

## 10 · State — `FULL` (HARNESS_08 §10; code)

```yaml
state:
  owned_state:
    - {name: ValidatedCSEEntry state,        immutability_point: on validation, evidence_state: EXPLICIT}
    - {name: ActivatedPersona set,           evidence_state: EXPLICIT}
    - {name: GapAnalysis / ConstructedPersona lifecycle state, evidence_state: EXPLICIT}
    - {name: SwarmFormation + RoleAssignment, evidence_state: EXPLICIT}
    - {name: CollaborativeReasoning cycle state (conflicts, cycles), evidence_state: EXPLICIT}
    - {name: UnifiedIntelligencePackage,     immutability_point: on packaging+sign, evidence_state: EXPLICIT}
  does_not_own: [sequencing/orchestration order across harnesses, upstream determination (SeedLink)]
  code_evidence: "dataclasses in swarm.py:81–569; APCLifecycleRecord — apc_lifecycle.py:128"
  state_machine_stage: S3; on S3 failure -> Auto Persona Constructor engages (State Machine)
  evidence_state: EXPLICIT
```

## 11 · Authority — `FULL` (PERSONASWARM.blueprint §8; HARNESS_08 §11)

```yaml
authority:
  parent_authority_chain: [SCIA Constitution, Runtime Law, PERSONASWARM.blueprint (CB-006),
                           Master-established valid runtime state, SeedLink-supplied CSE]
  granted_authority:
    - refuse to form/close a swarm without a valid CSE
    - refuse without covered mandatory expert-types (activated or APC-constructed)
    - refuse to emit a UIP without consensus or explicit rationale
    - trigger APC on a verified capability gap
    - escalate unresolved conflicts to higher authority (the user, via the Council)
  prohibited_authority:
    - determine methodology / expert-type coupling (SeedLink's)   # §7a RESOLVED
    - plan (ExecutionGraph)
    - execute / invoke tools (S5/S6)
    - construct a persona without a verified gap, validation pass, or SRT-1 approval
  master_relationship:
    master_may: [activate S3 at the stage, route the CSE in, receive the UIP, preserve artifacts]
    master_may_not: [override a refusal-for-cause, treat a shallow/unvalidated output as a validated UIP,
                     bypass the mandatory-expert-coverage rule]
  evidence_state: EXPLICIT
```

## 12 · Governance (self-governing rules) — `FULL` (PERSONASWARM.blueprint §8; APC safeguards)

```yaml
governance_rules:
  personaswarm_invariants:     # ER-INV-001..008 — all EXPLICIT (blueprint §8)
    - ER-INV-001 no persona activated without a valid CSE + context
    - ER-INV-002 no expert-type assumed — it is verified or constructed
    - ER-INV-003 all roles carry clear scope and decision rights
    - ER-INV-004 conflicts are surfaced, not suppressed
    - ER-INV-005 synthesis requires evidence-weighted validation
    - ER-INV-006 no unified output without consensus or explicit rationale
    - ER-INV-007 all activities traceable and stored
    - ER-INV-008 SRT-1 monitors output for drift/corruption
  apc_safeguards:              # ER-INV-009..012 — all EXPLICIT (APC)
    - ER-INV-009 no persona created without a verified capability gap ("No Persona, No Use")
    - ER-INV-010 no persona activated without passing 4-dimension validation
    - ER-INV-011 no persona activated without SRT-1 approval + Seed Signature
    - ER-INV-012 construction only within allowed domains
  llm_invariant:               # per Canonical Schema §XIV
    - ER-INV-013 an LLM may voice/assist persona reasoning, but never decides, selects, mutates state, or executes
  code_evidence:
    - "Refusal types: InvalidCSE, UnverifiedExpertType, RoleScopeViolation, NoConsensusOrRationale — swarm_engine.py:105–124"
    - "APC refusals: NoVerifiedGap, ValidationSuiteFailed, DomainNotAllowed — swarm_engine.py:136–147"
  evidence_state: EXPLICIT
```

## 13 · Capabilities — `NORMALIZED` (from PERSONASWARM.blueprint §3/§13, grounded in code)

```yaml
capabilities:   # capability -> providing component; normalized into a registry
  - {capability: ingest_and_validate_cse,     provider: PersonaSwarmRealizationEngine,   evidence_state: EXPLICIT}   # swarm_engine.py:512
  - {capability: confirm_expert_types_and_detect_gaps, provider: PersonaSwarmRealizationEngine, evidence_state: EXPLICIT}  # determine_expert_types swarm_engine.py:553 (RESOLVED: confirm, not re-determine)
  - {capability: activate_personas,           provider: Persona Activation Engine,       evidence_state: EXPLICIT}   # activate_personas swarm_engine.py:605
  - {capability: analyze_gaps_and_invoke_apc, provider: APC Integration Layer,           evidence_state: EXPLICIT}   # swarm_engine.py:687
  - {capability: construct_persona_on_gap,    provider: Auto Persona Constructor,        evidence_state: EXPLICIT}   # AutoPersonaConstructor swarm_engine.py:229
  - {capability: validate_constructed_persona,provider: APCValidationSuite (4-dimension),evidence_state: EXPLICIT}   # apc_lifecycle.py:144
  - {capability: sign_and_authorize_persona,  provider: Seed Signature (consumed),       evidence_state: EXPLICIT}   # sign_and_authorize swarm_engine.py:359
  - {capability: integrate_and_deploy_persona,provider: PersonaLifecycleRegistry / PersonaSwarmDeployment, evidence_state: EXPLICIT}  # apc_lifecycle.py:243/285
  - {capability: form_swarm_and_assign_roles, provider: Role & Responsibility Manager,   evidence_state: EXPLICIT}   # form_swarm swarm_engine.py:708
  - {capability: orchestrate_collaboration,   provider: Collaboration Orchestrator,      evidence_state: EXPLICIT}   # run_collaborative_reasoning swarm_engine.py:943
  - {capability: resolve_conflicts,           provider: Conflict Resolution Engine,      evidence_state: EXPLICIT}
  - {capability: synthesize_intelligence,     provider: Reasoning & Synthesis Engine,    evidence_state: EXPLICIT}   # _compose_sovereign_deliverable swarm_engine.py:1075
  - {capability: adapt_and_learn,             provider: Adaptation & Learning Engine,    evidence_state: EXPLICIT}
  - {capability: package_uip,                 provider: PersonaSwarmRealizationEngine,   evidence_state: EXPLICIT}   # swarm_engine.py:1131
  - {capability: escalate_no_consensus,       provider: PersonaSwarm -> user/higher authority, evidence_state: EXPLICIT}
  not_capabilities: [determine_methodologies (SeedLink), plan (ExecutionGraph), execute (S5/S6)]   # blueprint §4/§13
  public_interface_rule: "single CSE in / single validated UIP out; internal engines are not bypass routes"  # DERIVED
  no_silent_synthesis: "no UIP emitted without consensus or explicit rationale (ER-INV-006)"
  evidence_state: EXPLICIT   # capabilities EXPLICIT; registry framing + provider decomposition DERIVED (see §Evidence ER-A6)
```

## 14 · Participants — `FULL` (PERSONASWARM.blueprint §4; Canonical Schema §XIV; HARNESS_08 §14)

```yaml
participants:
  personas:
    classification: REALIZED specialist intelligence (extracted), NOT roleplay/personality simulation
    sovereignty: "sovereign — no LLM required to activate a persona or to orchestrate the swarm"
    evidence_state: EXPLICIT
  llm:
    classification: GOVERNED COGNITIVE PARTICIPANT (Canonical Schema §XIV — Expert Runtime placement)
    permitted: [add voice/depth to persona reasoning content, semantic association,
                rapid analysis, NL synthesis — bounded and filtered]
    prohibited: [decide the recommendation, select experts/methodology, mutate harness state,
                 write memory, execute, be treated as the panel's authority]
    advisory_only: true
    state_mutation_allowed: false
    execution_authority: false
    memory_rights: none
    model_agnostic: true
    evidence_state: EXPLICIT   # sovereignty + bounded-LLM EXPLICIT; §XIV mapping applied here
  apc_as_participant_constructor: "APC is the capability-gap constructor WITHIN S3 — it builds the missing specialist, it is not an external participant"  # EXPLICIT
  formal_participants_layer: MISSING   # no formal participants/ artifact
  creator_review_required: true
```

## 15 · Events — `NORMALIZED` (new Event Registry; no event bus exists — HARNESS_08 §15)

```yaml
event_topology:   # consolidated from pipeline behavior; properties DERIVED (no event bus in source)
  events:
    - {event_id: expert_runtime.cse.validated,        producer: PersonaSwarmRealizationEngine, consumers: [self], durable: false, evidence_state: DERIVED}
    - {event_id: expert_runtime.personas.activated,   producer: Persona Activation Engine,     consumers: [self], durable: false, evidence_state: DERIVED}
    - {event_id: expert_runtime.gap.detected,         producer: APC Integration Layer,         consumers: [APC], durable: false, evidence_state: DERIVED}
    - {event_id: expert_runtime.apc.invoked,          producer: APC Integration Layer,         consumers: [Auto Persona Constructor], durable: false, evidence_state: DERIVED}
    - {event_id: expert_runtime.persona.constructed,  producer: Auto Persona Constructor,       consumers: [registry, Memory, SRT-1], durable: true, signed: true, evidence_state: EXPLICIT}   # signed persona is durable
    - {event_id: expert_runtime.swarm.formed,         producer: Role & Responsibility Manager, consumers: [self], durable: false, evidence_state: DERIVED}
    - {event_id: expert_runtime.reasoning.cycle,      producer: Collaboration Orchestrator,    consumers: [self], stages: [share, challenge, refine, synthesize, validate, decide], durable: partial, evidence_state: DERIVED}
    - {event_id: expert_runtime.conflict.recorded,    producer: Conflict Resolution Engine,    consumers: [self, SRT-1], durable: partial, evidence_state: DERIVED}
    - {event_id: expert_runtime.consensus.reached,    producer: Reasoning & Synthesis Engine,  consumers: [self], durable: false, evidence_state: DERIVED}
    - {event_id: expert_runtime.escalation.raised,    producer: PersonaSwarm,                  consumers: [user/higher authority via Council], durable: true, evidence_state: DERIVED}
    - {event_id: expert_runtime.uip.packaged,         producer: PersonaSwarmRealizationEngine, consumers: [ExecutionGraph/Execution Authority], durable: true, signed: SIG-4, evidence_state: EXPLICIT}   # signing EXPLICIT; event framing DERIVED
  registry_status: MISSING as a first-class artifact (no event bus); normalized here
  creator_review_required: true
```

## 16 · Artifacts — `FULL` (PERSONASWARM.blueprint §5; HARNESS_08 §16)

```yaml
artifacts:
  owned:
    - {name: Unified Intelligence Package (UIP), signature: SIG-4 "Intelligence Realized", immutable_after_sign: true}
    - {name: ConstructedPersona, signature_required: true, lineage_required: true}
    - {name: APCLifecycleRecord, evidence_state: EXPLICIT}   # apc_lifecycle.py:128
  rules: {immutable_after_signature: true, parent_lineage_required: true (ConstructedPersona)}
  code_evidence: ["UnifiedIntelligencePackage — swarm.py:536", "ConstructedPersona — swarm.py:270", "APCLifecycleRecord — apc_lifecycle.py:128"]
  evidence_state: EXPLICIT
```

## 17 · Memory — `FULL` (PERSONASWARM.blueprint §5; APC step 8; HARNESS_08 §17)

```yaml
memory:
  reads: [system state, mission history]
  writes: [persona performance / outcomes]
  apc_memory: "APC links newly constructed personas to Memory (integration step 8)"  # apc_lifecycle.py:243 (PersonaLifecycleRegistry, memory_writer)
  boundary: "not in-line regeneration; persona performance feeds offline Cognitive Reconstitution (System B)"
  memory_admission_authority: none (PersonaSwarm supplies performance data; it does not independently admit durable memory)
  evidence_state: EXPLICIT
```

## 18 · Regenerative Intelligence — `FULL` (PERSONASWARM.blueprint §6; HARNESS_08 §18)

```yaml
regenerative_intelligence:
  pathway: [persona performance, "Cognitive Reconstitution / Metacognitive (System B, offline)",
            "APC monitoring emits governance-pending evolution candidates"]
  expert_runtime_may: [emit persona-performance signals, emit APC evolution candidates for governance review]
  expert_runtime_may_not: [perform SRT-1 reflection itself, admit to durable memory/registry directly,
                           regenerate in-line during the mission]
  code_evidence: "PersonaMonitoringEvolution.record_outcome(...) — apc_lifecycle.py:307 (step 10 monitoring & evolution)"
  evidence_state: EXPLICIT
```

## 19 · External Interactions — `FULL` (PERSONASWARM.blueprint §4; HARNESS_08 §19)

```yaml
external_interactions:
  required: none   # sovereign realization
  optional: "LLM only via the LLM Interface, bounded/filtered, non-authoritative (see §14)"
  knowledge_acquisition: "optional in-domain knowledge via KAL during consultation — only when a KAL is present AND the persona is real; any KAL refusal is honored (swarm_engine.py:797 _request_knowledge_via_kal)"
  evidence_state: EXPLICIT
```

## 20 · Execution — `FULL` (PERSONASWARM.blueprint §7; Walkthrough Step 9; HARNESS_08 §20)

```yaml
execution:
  rule: >
    The Expert Runtime Harness CONSULTS and RECOMMENDS; it does NOT act. It has NO execution
    authority and does NOT invoke tools. "Still, nobody has executed anything" (Walkthrough Step 9).
  prohibited_call: "Expert Runtime -> ToolInvoker (PROHIBITED — Canonical Schema §VIII); Execution is S5/S6 under Execution Authorization"
  evidence_state: EXPLICIT
```

## 21 · Failure — `FULL` (PERSONASWARM.blueprint §8; State Machine; HARNESS_08 §21)

```yaml
failure:
  modes:
    - {condition: no valid CSE, response: refuse to form swarm (InvalidCSE)}
    - {condition: expert-type unverified/assumed, response: refuse (UnverifiedExpertType) -> verify or construct}
    - {condition: mandatory expert not activatable nor APC-constructable, response: honest block (no fabrication)}
    - {condition: role scope violated, response: refuse (RoleScopeViolation)}
    - {condition: no consensus or rationale, response: escalate to user / higher authority (NoConsensusOrRationale)}
    - {condition: APC gap unverified / validation fails / domain not allowed, response: refuse (NoVerifiedGap / ValidationSuiteFailed / DomainNotAllowed)}
  state_machine: "S3 failure -> Auto Persona Constructor engages"
  no_fabrication_rule: "honest block over invented expertise; no shallow output presented as a validated UIP"
  code_evidence: "swarm_engine.py:98–147 (refusal hierarchy)"
  evidence_state: EXPLICIT
```

## 22 · Obligations & Quiescence — `NORMALIZED` (from PERSONASWARM.blueprint §2/§8; HARNESS_08 §22)

```yaml
obligations:
  blocking_obligations:      # must complete before a valid UIP
    - cse_validated
    - coupling_realized_not_redetermined            # §7a RESOLVED boundary honored
    - mandatory_expert_types_covered_or_apc_constructed
    - roles_scoped_with_decision_rights
    - conflicts_surfaced
    - evidence_weighted_synthesis_validated
    - consensus_reached_or_explicit_rationale_recorded
    - uip_signed_sig4
    - constructed_personas_validated_signed_srt1_approved   # when APC fired
    - council_validated_recommendation                       # REQUIRED by Walkthrough Step 10 but UNBUILT (§29) — see note
  non_blocking_obligations:
    - persona_performance_written_to_memory
    - apc_evolution_candidates_emitted_for_governance
  quiescence_condition: >
    UIP packaged and SIG-4 signed on a validated recommendation, with every mandatory
    expert-type covered and no unresolved conflict left unsurfaced.
  council_obligation_note: >
    The Consultation Council validated-recommendation gate is a REQUIRED blocking obligation
    per the Walkthrough but is presently UNBUILT (stub at harness/mission_traverse.py:343);
    until built, quiescence is reached via consensus/rationale + SIG-4 without the Council gate.
    This is a real completion gap, not a satisfied obligation.
  evidence_state: DERIVED    # obligations present across §2/§8; registry framing normalized here
  creator_review_required: true
```

## 23 · Security — `FULL` (PERSONASWARM.blueprint §8; APC; HARNESS_08 §23)

```yaml
security:
  requirements:
    - APC personas signed & SRT-1-approved before activation
    - construction only within allowed domains
    - operates beneath the Sovereign Defense System + SRT-1
    - all persona activity traceable and stored
  rule: "no expert-type assumed; capability does not confer authority; no shallow output as validated intelligence"
  evidence_state: EXPLICIT
```

## 24 · Provenance — `FULL` (PERSONASWARM.blueprint §5/§6; HARNESS_08 §24)

```yaml
provenance:
  uip_signature: SIG-4 "Intelligence Realized" (phase name EXPLICIT; SIG-4 numbering DERIVED)
  constructed_persona: carries Seed Signature + lineage
  traceability: all swarm activities traceable and stored (ER-INV-007)
  code_evidence: "generate_seed_signature(seed) — swarm.py:641; sign_and_authorize — swarm_engine.py:359"
  evidence_state: EXPLICIT
  sig4_numbering_evidence_state: DERIVED
  creator_review_required: true
```

## 25 · Observability — `NORMALIZED` (from PERSONASWARM.blueprint quality metrics; APC gates; HARNESS_08 §25)

```yaml
observability:
  swarm_quality_metrics:     # SRT-1-monitored — EXPLICIT
    - Swarm Coherence
    - Reasoning Depth
    - Conflict Resolution
    - Synthesis Quality
    - Adaptation
    - Execution Readiness
  apc_quality_gates:         # 7 gates — EXPLICIT (apc_lifecycle.py QualityScores)
    - Coverage
    - Accuracy
    - Reliability
    - Safety
    - Utility
    - Adaptability
    - Overall
  apc_validation_dimensions: 4-dimension validation (ValidationDimension enum — apc_lifecycle.py:49)   # EXPLICIT
  audit_fields:              # DERIVED — an auditor should be able to determine:
    - which CSE was realized
    - which personas were activated (and from where)
    - which gaps were detected and what APC constructed
    - how conflicts were surfaced and resolved
    - what consensus/rationale produced the UIP
    - whether the UIP was SIG-4 signed
  traces: MISSING            # no canonical trace spec
  event_bus: MISSING         # no event bus (see §15)
  evidence_state: EXPLICIT   # metrics/gates EXPLICIT; audit_fields DERIVED; traces/event_bus MISSING
  creator_review_required: true
```

## 26 · Relationships — `FULL` (Canonical Schema §VII/§VIII; Master Doc §7.4; HARNESS_08 §26)

```yaml
relationships:
  upstream: {from: SeedLink Assembly Harness (S2), via: CoupledStackEntry (CSE)}
  downstream: {to: ExecutionGraph (S4) / Execution Authority (S5), via: validated UIP}
  uses: [Auto Persona Constructor, Memory, SRT-1, ACES RM/DataCraft, Seed Signature, KAL (optional)]
  moderated_by: {system: SION, mechanism: Consultation Council (UNBUILT)}
  prohibited_calls:
    - {call: "Expert Runtime -> ToolInvoker", reason: no execution authority (§20), lawful_route: Execution/Continuity under Execution Authorization}
    - {call: "Expert Runtime -> re-determine methodology/expert coupling", reason: SeedLink owns determination (§7a RESOLVED)}
  seedlink_boundary:
    status: RESOLVED
    rule: "SeedLink DETERMINES/COUPLES (owns the persona<->methodology alignment in the CSE); PersonaSwarm REALIZES/ORCHESTRATES (consumes the coupling, activates, fills gaps via APC, orchestrates)."
    source: "Master Doc §7.4; PERSONASWARM.blueprint §7a"
    evidence_state: EXPLICIT
  evidence_state: EXPLICIT
```

## 27 · Verification — `FULL / GAPS EXPLICIT` (HARNESS_08 §27; repo)

```yaml
verification:
  verified_this_session:      # EXPLICIT (repo evidence, per HARNESS_08 §27)
    - full S3 pipeline runs on real missions (CSE ingest/validate -> activation -> APC gap-fill -> swarm -> reasoning -> UIP)
    - activation from the real ~1,067-persona bank
    - APC gap-fill (fit-insufficient -> APC, routing fix)
    - APC lifecycle (steps 8–10 + 4-dimension validation + 7 quality gates)
    - "No Persona No Use" enforced; consensus/escalation enforced; SIG-4 signing present; SeedLink boundary honored
  honest_gaps:                # EXPLICIT
    - UIP content is composed-but-shallow (sovereign synthesis increment; still templated depth)
    - Consultation Council (SION-moderated validated-recommendation gate) is STUBBED / NOT BUILT
    - the live-wired APC in genesis/ is the WEAKER simulated one (faithful APC = swarm_engine + apc_lifecycle, not yet swapped in)
  not_verified_as: "a clean expert_runtime/ harness folder (harness.py + activation + consultation + methodology_runtime + synthesis + verification)"
  test_code_binding: MISSING (tests not yet mapped in this serialization)
  evidence_state: EXPLICIT
  test_binding_evidence_state: MISSING
  creator_review_required: true
```

## 28 · Implementation — `SUBSTANTIVE + WIRED; DISCREPANCIES RECORDED` (Canonical Schema §XXIV)

```yaml
implementation:
  repositories: [scia_isolated]
  code_evidence_root: core_architecture/persona_swarm/
  faithful_realization_path:     # the blueprint-faithful S3 pipeline (blueprint = law, this = evidence)
    - core_architecture/persona_swarm/swarm_engine.py        # PersonaSwarmRealizationEngine (ingest_and_validate_cse -> determine_expert_types -> activate_personas -> analyze_gaps_and_invoke_apc -> form_swarm -> run_collaborative_reasoning -> package_unified_intelligence, + _compose_sovereign_deliverable); AutoPersonaConstructor (steps 1–7); NativePersonaRegistry
    - core_architecture/persona_swarm/apc_lifecycle.py       # APC steps 8–10: APCValidationSuite (4-dim), QualityScores (7 gates), PersonaLifecycleRegistry, PersonaSwarmDeployment, PersonaMonitoringEvolution, APCLifecycle
    - core_architecture/persona_swarm/swarm.py               # dataclasses: ValidatedCSEEntry, ExpertTypeRequirement, ActivatedPersona, CapabilityGap, PersonaBlueprint, ConstructedPersona, SwarmFormation, CollaborativeReasoningResult, UnifiedIntelligencePackage
  structural_consultation_path:  # a SECOND, structural-only realization (v1)
    - core_architecture/persona_swarm/persona_swarm_engine.py    # PersonaSwarmEngine (process_handoff -> PersonaSwarmHandoffPackage)
    - core_architecture/persona_swarm/consultation_orchestrator.py  # ConsultationOrchestrator — v1 STRUCTURAL ONLY: one round, no LLM, no free-form reasoning (by design)
    - core_architecture/persona_swarm/contribution_synthesizer.py   # ContributionSynthesizer — bounded structural synthesis
    - core_architecture/persona_swarm/types.py                  # ConsultingPersona, ContributionRecord, ConsultationRoundState, ConsultationResult, PersonaSwarmHandoffPackage
  consultation_council:
    - harness/mission_traverse.py:343  # consultation_council(...) STUB (founder call 2026-07-08); SION re-enters at execution; not built
  weaker_live_apc:
    - genesis/scia_genesis_engine.py:101  # AutoPersonaConstructor (simulated) — currently the live-wired one; faithful APC not swapped in
  code_discrepancy:              # recorded per discipline (blueprint = law; code = evidence)
    - "TWO parallel PersonaSwarm engines exist: PersonaSwarmRealizationEngine (swarm_engine.py, blueprint-faithful) and PersonaSwarmEngine (persona_swarm_engine.py, structural-v1 consultation). Which is canonical is unresolved -> §29."
    - "TWO APCs exist: swarm_engine.AutoPersonaConstructor (faithful) vs genesis.AutoPersonaConstructor (weaker, live-wired). Swap pending -> §29."
    - "Consultation Council is doctrine (Walkthrough Step 10) but code is a STUB."
  mapped_contracts: []           # no formal expert_runtime contract file
  mapped_events: []              # no event bus
  implementation_status: SUBSTANTIVE_AND_WIRED (S3 runs live) — UIP depth shallow; Council unbuilt; faithful APC not swapped in; clean expert_runtime/ folder absent
  constitutional_compliance_status: PARTIALLY_VERIFIED ("No Persona No Use", consensus/escalation, SIG-4, SeedLink boundary honored; Council gate + UIP depth not compliant yet)
  evidence_state: DERIVED
  creator_review_required: true
```

## 29 · Unresolved — `FULL` (Canonical Schema §XXV; HARNESS_08 §29)

```yaml
unresolved:
  - {id: ER-U1, scope: HARNESS,   field: CB-006 ratification, reason: "PERSONASWARM.blueprint is CONVERTED-pending founder confirmation; SeedLink boundary affirmed by Master Doc, so confirmation should be straightforward", evidence_state: AMBIGUOUS, clarification_required: true, blocks_completion: true}
  - {id: ER-U2, scope: COMPONENT, field: Consultation Council, reason: "SION-moderated council + validated-recommendation gate before ExecutionGraph is doctrine (Walkthrough Step 10) but UNBUILT (stub harness/mission_traverse.py:343)", evidence_state: MISSING, clarification_required: true, blocks_completion: true}
  - {id: ER-U3, scope: HARNESS,   field: UIP depth, reason: "UIP is composed-but-shallow; deepening persona reasoning sovereignly (optionally LLM-voiced, never LLM-decided) is real work", evidence_state: DERIVED, clarification_required: false, blocks_completion: true}
  - {id: ER-U4, scope: COMPONENT, field: live APC swap, reason: "two APCs — replace the simulated genesis/ APC with the faithful swarm_engine + apc_lifecycle path", evidence_state: CONFLICTING, clarification_required: true, blocks_completion: true}
  - {id: ER-U5, scope: COMPONENT, field: canonical swarm engine, reason: "two engines (PersonaSwarmRealizationEngine vs PersonaSwarmEngine) — which is the canonical S3 realization is unresolved", evidence_state: CONFLICTING, clarification_required: true, blocks_completion: true}
  - {id: ER-U6, scope: CONTRACT,  field: expert_runtime contract + clean expert_runtime/ harness folder, reason: "no formal contract file; no clean harness folder (harness.py + activation + consultation + methodology_runtime + synthesis + verification)", evidence_state: MISSING, clarification_required: true, blocks_completion: true}
  - {id: ER-U7, scope: HARNESS,   field: deep AUTHORITY specification (A–T), reason: "no S3 analogue of GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md exists yet; pending from creator", evidence_state: MISSING, clarification_required: true, blocks_completion: true}
  - {id: ER-U8, scope: EVENT,     field: event registry (idempotency/ordering/replay) + observability traces, reason: "no event bus; event + trace properties normalized/DERIVED here", evidence_state: DERIVED, clarification_required: true, blocks_completion: false}
  - {id: ER-U9, scope: HARNESS,   field: obligations/quiescence registry, reason: "obligations present across blueprint §2/§8; registry framing normalized here (incl. the unbuilt Council gate)", evidence_state: DERIVED, clarification_required: true, blocks_completion: false}
  - {id: ER-U10, scope: STATE,    field: test-code binding, reason: "tests not yet mapped to this serialization", evidence_state: MISSING, clarification_required: true, blocks_completion: false}
```

## 30 · Completion Gate — `NOT COMPLETE; SERIALIZATION NORMALIZED`

```yaml
completion_gate:
  realization_pipeline_status: IMPLEMENTED_WIRED_VERIFIED (PersonaSwarm + APC gap-fill + APC lifecycle run live)
  seedlink_boundary: RESOLVED
  canonical_00_30_serialization: DONE (this document, CANDIDATE)
  architectural_invention_required: NONE
  newly_normalized_here: [13 capabilities, 15 events, 22 obligations/quiescence, 25 observability,
                          per-assertion evidence classification, SeedLink boundary recorded RESOLVED]
  blocking_for_full_completion:
    - CB-006 ratification (ER-U1)
    - Consultation Council build (ER-U2)
    - UIP depth (ER-U3)
    - live APC swap + canonical engine decision (ER-U4, ER-U5)
    - formal expert_runtime contract + clean harness folder (ER-U6)
    - deep AUTHORITY specification from creator (ER-U7)
  non_blocking_for_serialization:
    - creator admission of DERIVED normalizations (ER-U8, ER-U9)
    - test-code binding (ER-U10)
  status: CANDIDATE — awaiting creator authority admission (Canonical Schema §XIX)
```

---

## Evidence Model — applied assertion-by-assertion (Canonical Schema §XVIII)

> Only assertions that are **derived, ambiguous, conflicting, or missing** are itemized here;
> every dimension marked `EXPLICIT` above is stated directly in the blueprint / reconstruction /
> code and carries that status inline. `creator_review_required` is set on all non-EXPLICIT.

```yaml
evidence_model:
  states: [EXPLICIT, DERIVED, AMBIGUOUS, MISSING, CONFLICTING]
  assertions:
    - {assertion_id: ER-A1, field: blueprint.name, value: "Expert Runtime Harness", evidence_state: DERIVED, reasoning_basis: "target packaging name of S3; organ is 'PersonaSwarm'", evidence: [HARNESS_08 §00–§01], creator_review_required: true}
    - {assertion_id: ER-A2, field: governing_law.status, value: "CB-006 CONVERTED-pending", evidence_state: AMBIGUOUS, evidence: ["PERSONASWARM.blueprint header"], creator_review_required: true}
    - {assertion_id: ER-A3, field: seedlink_boundary, value: "RESOLVED — SeedLink determines/couples; PersonaSwarm realizes/orchestrates", evidence_state: EXPLICIT, evidence: ["Master Doc §7.4", "PERSONASWARM.blueprint §7a"]}
    - {assertion_id: ER-A4, field: components.consultation_council.build_status, value: NOT_BUILT, evidence_state: EXPLICIT, evidence: ["harness/mission_traverse.py:343 stub"]}
    - {assertion_id: ER-A5, field: llm.classification, value: "GOVERNED COGNITIVE PARTICIPANT (advisory; no execution/state/memory/selection authority)", evidence_state: EXPLICIT, reasoning_basis: "sovereignty EXPLICIT in blueprint §4; §XIV mapping applied", evidence: ["PERSONASWARM.blueprint §4", "Canonical Schema §XIV"]}
    - {assertion_id: ER-A6, field: capabilities.registry, value: "15-capability registry with providers", evidence_state: DERIVED, reasoning_basis: "capabilities EXPLICIT in blueprint §3; provider decomposition + registry framing structured, not invented", creator_review_required: true}
    - {assertion_id: ER-A7, field: event_topology.registry, value: "11-event registry", evidence_state: DERIVED, reasoning_basis: "pipeline behavior EXPLICIT; no event bus — registry framing DERIVED; only persona.constructed + uip.packaged have EXPLICIT durability via signing", creator_review_required: true}
    - {assertion_id: ER-A8, field: obligations.registry (incl. council gate), value: "normalized blocking/non-blocking + quiescence", evidence_state: DERIVED, reasoning_basis: "obligations present in blueprint §2/§8; council gate is a REQUIRED but UNBUILT obligation", creator_review_required: true}
    - {assertion_id: ER-A9, field: observability.metrics+gates, value: "6 swarm metrics + 7 APC gates + 4 validation dims", evidence_state: EXPLICIT, evidence: ["PERSONASWARM source", "apc_lifecycle.py"], note: "audit_fields DERIVED; traces + event_bus MISSING"}
    - {assertion_id: ER-A10, field: provenance.sig4_numbering, value: "SIG-4", evidence_state: DERIVED, reasoning_basis: "phase name 'Intelligence Realized' EXPLICIT (persona_swarm/CLAUDE.md:120); SIG-4 numbering not directly stated in code", creator_review_required: true}
    - {assertion_id: ER-A11, field: implementation.two_engines, value: "PersonaSwarmRealizationEngine vs PersonaSwarmEngine", evidence_state: CONFLICTING, evidence: ["swarm_engine.py:449", "persona_swarm_engine.py:94"], creator_review_required: true}
    - {assertion_id: ER-A12, field: implementation.two_apcs, value: "swarm_engine.AutoPersonaConstructor (faithful) vs genesis.AutoPersonaConstructor (live, weaker)", evidence_state: CONFLICTING, evidence: ["swarm_engine.py:229", "genesis/scia_genesis_engine.py:101"], creator_review_required: true}
    - {assertion_id: ER-A13, field: contracts.expert_runtime_file, value: null, evidence_state: MISSING, creator_review_required: true}
    - {assertion_id: ER-A14, field: deep_authority_spec, value: null, evidence_state: MISSING, reasoning_basis: "no S3 analogue of the Governance Authority Spec exists", creator_review_required: true}
    - {assertion_id: ER-A15, field: verification.test_binding, value: null, evidence_state: MISSING, creator_review_required: true}
    - {assertion_id: ER-A16, field: uip.depth, value: "composed-but-shallow", evidence_state: DERIVED, evidence: ["HARNESS_08 §27 honest gap"], creator_review_required: true}
```

```yaml
authority_admission:      # Canonical Schema §XIX — boundary between inferred and accepted
  candidate_state: true
  review_required: true
  reviewed_by: null
  accepted_assertions: []
  rejected_assertions: []
  modified_assertions: []
  unresolved_assertions: [ER-U1, ER-U2, ER-U3, ER-U4, ER-U5, ER-U6, ER-U7, ER-U8, ER-U9, ER-U10]
  authoritative_version: null
  admitted_at: null
```
