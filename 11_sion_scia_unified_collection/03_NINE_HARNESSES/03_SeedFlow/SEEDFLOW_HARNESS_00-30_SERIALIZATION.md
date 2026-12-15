# SeedFlow Cognitive Harness — Canonical 00–30 Serialization

> **What this is.** The canonical 00–30 Cognitive Blueprint serialization of the SeedFlow
> Cognitive Harness, produced by **normalizing** — not redesigning — existing SCIA material.
> Nothing was invented. This is a **CANDIDATE 00–30 serialization**: SeedFlow's organ
> blueprint is **RATIFIED** (`cognitive_blueprints/SEEDFLOW.blueprint.md`, CB-004,
> founder-confirmed 2026-07-10 — "SeedFlow is correct"), but the deep per-harness **AUTHORITY
> specification** (the Governance-style `..._AUTHORITY_SPECIFICATION.md` with sections A–T)
> is **still pending from the creator**. Until that authority spec exists, this file
> normalizes the RATIFIED organ blueprint plus the CANDIDATE harness reconstruction and the
> real repository code; it does not stand in for the missing authority spec.
>
> **Sources normalized (in authority order):**
> ```
> 1. cognitive_blueprints/SEEDFLOW.blueprint.md                                  (CB-004, RATIFIED — LAW)
> 2. architecture_stabilization/harness_specifications/HARNESS_04_SEEDFLOW.md    (CANDIDATE reconstruction)
> 3. core_architecture/seedflow/*.py + intelligence_banks/.../seedflow_skills    (CODE — evidence only)
> ```
> **Blueprint = law. Code = evidence.** Where code diverges from the RATIFIED blueprint, the
> divergence is recorded as a discrepancy (CONFLICTING) and the blueprint prevails; code is
> never treated as authority.
>
> **Relationship (per creator directive):**
> ```
> SCIA Cognitive Blueprint
>   └── harness_registry[SeedFlow Cognitive Harness]
>          ├── this 00–30 structured representation
>          ├── → SEEDFLOW.blueprint.md            (RATIFIED organ law)
>          └── → SEEDFLOW_HARNESS_AUTHORITY_SPECIFICATION.md   (PENDING — creator to author)
> ```
> When the single SCIA Cognitive Blueprint instance is assembled, this block becomes the
> SeedFlow entry of its `harness_registry` (schema §IV / §XX).
>
> **Normalization scope (creator crosswalk):** dimensions **13 capabilities · 15 events ·
> 22 obligations/quiescence · 25 observability** are newly normalized here; the **evidence
> model** is applied assertion-by-assertion (§Evidence). Because the organ blueprint is
> RATIFIED, most substantive dimensions are `EXPLICIT`; the newly normalized structural
> registries are `DERIVED`, and repository-packaging items are `MISSING`.
>
> **Evidence states:** `EXPLICIT` (stated in the RATIFIED blueprint / verbatim source) ·
> `DERIVED` (structured from source without adding architecture) · `AMBIGUOUS` · `MISSING` ·
> `CONFLICTING`. `creator_review_required` is set wherever a field is DERIVED or MISSING.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint

```yaml
blueprint:
  blueprint_id: SCIA-HARNESS-SEEDFLOW
  document_id: SCIA-AUTH-H03            # provisional; authority spec not yet issued by creator
  name: SeedFlow Cognitive Harness
  version: 1.0
  status: CANDIDATE            # organ law RATIFIED; 00–30 serialization + harness authority spec pending admission
  source_type: HYBRID          # RATIFIED organ blueprint + CANDIDATE harness reconstruction + repository evidence
  law_authority: constitution/cognitive_blueprints/SEEDFLOW.blueprint.md    # CB-004 RATIFIED
  candidate_reconstruction: constitution/architecture_stabilization/harness_specifications/HARNESS_04_SEEDFLOW.md
  authority_specification: PENDING    # SEEDFLOW_HARNESS_AUTHORITY_SPECIFICATION.md not yet authored by creator
  constitutional_source: SCIA Constitution
  parent_runtime_authority: SCIA Master Harness
  canonical_spec_version: COGNITIVE_BLUEPRINT_CANONICAL_SCHEMA (§XX 00–30)
  architecture_authority: SCIA Constitution -> SeedFlow organ law (CB-004) -> harness packaging
  state_machine_placement: S1 (Structured Understanding)
  evidence_linkage: see §Evidence and §28/§29
  admission_linkage: authority_admission pending (Canonical Schema §XIX)
  evidence_state: EXPLICIT     # blueprint header + CB-004 ratification
```

## 01 · Identity — `FULL` (blueprint §1, §6)

```yaml
identity:
  canonical_name: SeedFlow Cognitive Harness
  organ: SeedFlow (the thinking engine of SCIA)
  harness_id: SCIA-HARNESS-SEEDFLOW
  classification: Cognition Sub-Harness (S1) — one of 8 coordinated by the Master Harness
  governing_question: >
    What is this really, what does it mean, and how should we execute? — i.e. how is raw,
    authorized input transformed into execution-ready intelligence?
  constitutional_placement: S1 Structured Understanding boundary of SCIA (owner: SeedFlow Engine)
  tagline: "from raw input to execution-ready intelligence"
  is_not: [knowledge lookup, solver, guesser, yes/no router, executor, truth-bypass, intake (SION),
           methodology/expert coupling (SeedLink), realization (PersonaSwarm)]
  harness_name_evidence_state: DERIVED   # "SeedFlow Cognitive Harness" is target packaging per schema §IV
  organ_identity_evidence_state: EXPLICIT
  evidence_state: EXPLICIT
```

## 02 · Purpose — `FULL` (blueprint §1)

```yaml
purpose:
  statement: >
    Transform raw, ambiguous, unstructured — but authorized and locked — input into
    structured understanding, validated reasoning, and execution-ready intent, enforcing
    truth at every step.
  why_it_exists: >
    Ensure nothing unprocessed enters deeper layers of SCIA. No raw input passes SeedFlow;
    the system does not act on confusion, guesswork, or unvalidated assumptions.
  core_principle: "We understand. We reason. We validate. Then — and only then — we prepare to act."
  evidence_state: EXPLICIT
```

## 03 · Responsibility — `FULL` (blueprint §2, §3, FC5)

```yaml
responsibility:
  single_authoritative_responsibility: >
    Run the 3-phase cognitive pipeline — UNDERSTAND -> UCS, REASON -> VRM, PREPARE -> ERI —
    over authorized input, producing execution-ready intent for SeedLink.
  owns:
    - the 3-phase pipeline (P1 UNDERSTAND / P2 REASON / P3 PREPARE)
    - execution of the 43 deterministic methodologies (13 P1 + 17 P2 + 13 P3), a subset of the 510 bank
    - truth enforcement + threshold-based progression blocking within cognition
  does_not_own:
    - intake / input authorization (SION)
    - methodology + expert coupling / selection (SeedLink)
    - persona realization (PersonaSwarm)
    - execution / action (Execution System)
  non_responsibilities: [knowledge lookup, solving, guessing, yes/no routing, executing, bypassing truth]
  evidence_state: EXPLICIT
```

## 04 · Inputs — `FULL` (blueprint §4, §3)

```yaml
inputs:
  entry_rule: only authorized, locked input arriving via SION (S0 output); NO raw input passes SeedFlow
  entry_contract_code: CognitiveHandoffPackage (core_architecture.sion.intent_lock) — required at every public entry point
  input_types:            # all arrive via SION
    - user_input
    - system_triggered_input
    - scm_input (co-creation)
    - external_systems
    - environment_signals
    - memory_context
  rejection_rule: bare strings / un-authorized input raise RawInputBypass (code enforcement of blueprint §3)
  entry_rule_evidence_state: EXPLICIT
  entry_contract_code_evidence_state: EXPLICIT   # verified in seedflow_organ.py
  evidence_state: EXPLICIT
```

## 05 · Outputs — `FULL` (blueprint §2, §4)

```yaml
outputs:
  ordered_artifacts:
    - {name: UCS (Understood Context Structure), produced_by: Phase 1 UNDERSTAND}
    - {name: VRM (Validated Reasoning Map),      produced_by: Phase 2 REASON}
    - {name: ERI (Execution-Ready Intent),       produced_by: Phase 3 PREPARE}
  eri_payload: [Structured Need Profile, context, constraints, objectives, prioritized action frames,
                expert/expertise needs, risk assessment]
  primary_consumer: SeedLink (receives the ERI as the SeedFlow -> SeedLink handoff)
  secondary_consumers:
    - {system: Memory,        payload: understanding / reasoning / lessons}
    - {system: SRT-1,         payload: validations / scores / truth logs}
    - {system: State Machine, payload: transition context}
  handoff_packet_boundary: >
    SeedLinkHandoffPacket carries selection CRITERIA only — it MUST NOT contain
    selected_methodology, selected_identity, selected_persona, selected_expert, or final_stack.
    "SeedFlow filters. SeedLink selects. No selection occurs inside SeedFlow." (skillset hard_rule)
  evidence_state: EXPLICIT
```

## 06 · Components — `FULL` (blueprint §2)

```yaml
components:
  phase_1_understand:     # "what is this really?" -> UCS
    - context_acquisition
    - decomposition
    - intent_inference
    - ambiguity_detection
    - information_structuring
    - understanding_check
  phase_2_reason:         # "what does it mean?" -> VRM
    - relationship_mapping
    - causal_and_logical_analysis
    - constraint_identification
    - scenario_exploration
    - evidence_evaluation
    - truth_validation (SRT-1)
  phase_3_prepare:        # "how should we execute?" -> ERI
    - objective_clarification
    - prioritization
    - action_frame_generation
    - expert_expertise_needs
    - risk_assessment
    - execution_intent_formation
  methodology_layer:
    total: 43 deterministic methodologies (subset of the 510 bank)
    distribution: {P1: 13, P2: 17, P3: 13}
    execution: fixed order, no skipping, no branching, no selection (deterministic; no LLM required)
  six_sub_components_per_phase_evidence_state: EXPLICIT
  methodology_count_evidence_state: EXPLICIT   # blueprint FC5 (LAW); see §29 SF-U1 for a code discrepancy
  evidence_state: EXPLICIT
```

## 07 · Cross-Harness Systems — `FULL` (blueprint §4, §5, §7)

```yaml
cross_harness_systems:
  - {name: SRT-1,          role: truth validation at every reasoning step; "everything monitored by SRT-1", mutation_over_seedflow_state: none}
  - {name: Memory System,  role: supplies history/patterns/lessons in; receives understanding/reasoning/lessons out, mutation_over_seedflow_state: none}
  - {name: Seed Signature, role: signs the structured output (SIG-2 "Blueprint Created / Structured Blueprint"), mutation_over_seedflow_state: none, evidence_state: DERIVED, creator_review_required: true}
  - {name: State Machine,  role: receives transition context; S1 placement + S1-fail reprocess loop, mutation_over_seedflow_state: none}
  - {name: SION,           role: upstream authority — supplies authorized/locked input only, mutation_over_seedflow_state: none}
  - {name: SeedLink,       role: downstream consumer of the ERI, mutation_over_seedflow_state: none}
  - {name: ACES RM / DataCraft, role: downstream regenerators that USE SeedFlow outputs (System B); SeedFlow does not regenerate, mutation_over_seedflow_state: none}
  sig2_note: >
    SIG-2 signature attribution comes from the CANDIDATE reconstruction + Harness Section Map,
    not directly from the RATIFIED organ blueprint; code shows seed_signature fields on outputs
    (seedflow_orchestrator_complete.py, seedflow_unified_architecture.py) but not a confirmed
    SIG-2 stage label. Marked DERIVED pending the authority spec.
  evidence_state: EXPLICIT   # except sig2_note (DERIVED)
```

## 08 · Processing — `FULL` (blueprint §2, §7)

```yaml
processing:
  canonical_sequence:
    - UNDERSTAND  (P1)  # loop: ambiguity > threshold -> back to decomposition
    - REASON      (P2)  # loop: truth score < threshold -> re-evaluate / request info
    - PREPARE     (P3)  # loop: risk > threshold -> refine strategy
    - emit ERI -> SeedLink
  entry_point: SeedFlowOrgan.run(handoff) -> understand -> reason -> prepare -> ERI (verified in code)
  determinism: 43 methodologies run in fixed order; same input -> same output; no LLM in the reasoning path
  scope_rule: SeedFlow filters/structures; it does NOT select (SeedLink) and does NOT execute
  evidence_state: EXPLICIT
```

## 09 · Contracts — `FULL doctrine / SOME MISSING code layer` (blueprint §2, §4; schema §VII)

```yaml
contracts:
  consumes: intake contract — Locked Intent Package / Seed Packet (CognitiveHandoffPackage in code)
  produces: seedflow contract — carries UCS / VRM / ERI; the ERI is the SeedFlow -> SeedLink handoff (SeedLinkHandoffPacket)
  artifact_dataclasses:   # code evidence (cognitive_structures.py)
    - UnderstoodContextStructure (UCS)
    - ValidatedReasoningMap (VRM)
    - ExecutionReadyIntent (ERI)
    - {supporting: [AmbiguityGapReport, TruthValidationResult, ActionFrame, CognitiveStepRecord, SeedFlowQualityMetrics]}
  formal_typed_contract_file: MISSING   # no dedicated `seedflow` contract in a contracts/ layer; artifacts are dataclasses
  contract_doctrine_evidence_state: EXPLICIT
  code_binding_evidence_state: EXPLICIT   # dataclasses exist and are wired
  formal_contract_layer_evidence_state: MISSING
  creator_review_required: true
```

## 10 · State — `FULL` (blueprint §6; schema §IX)

```yaml
state:
  state_machine_placement: S1 Structured Understanding (owner: SeedFlow Engine), phases P1 -> P3
  owned_state:
    - {name: per-mission cognitive state, contents: [UCS, VRM, ERI], immutability_point: on ERI finalization + signature}
  held_in_code: SeedFlowOrgan holds UCS/VRM/ERI across the phase run (verified)
  does_not_own: [runtime sequencing, downstream state, intake state, selection state]
  supersession_rule: re-processing on S1 failure produces new state; no silent mutation of finalized ERI
  supersession_rule_evidence_state: DERIVED   # standard SCIA discipline; not verbatim in organ blueprint
  evidence_state: EXPLICIT
```

## 11 · Authority — `FULL` (blueprint §7; HARNESS_04 §11)

```yaml
authority:
  parent_authority_chain: [SCIA Constitution, SeedFlow organ law (CB-004), Master-established valid runtime state]
  granted_authority:
    - block progression when understanding/truth/risk thresholds are not met
    - refuse to emit output without a full understanding attempt
    - refuse to finalize intent with unresolved critical ambiguity
  prohibited_authority:
    - execute / act (no execution authority)
    - select methodologies, personas, or experts (SeedLink's jurisdiction)
    - authorize intake or redefine SION's authorization
    - bypass truth validation
  master_relationship:
    master_may: [activate SeedFlow at S1, route authorized input, receive UCS/VRM/ERI, apply valid transitions]
    master_may_not: [override a truth-threshold block, force intent past unresolved critical ambiguity]
  evidence_state: EXPLICIT
```

## 12 · Governance (self-governing rules) — `FULL` (blueprint §7 — the eight enforcement rules)

```yaml
governance_rules:
  enforcement_rules:      # verbatim from blueprint §7 / code (enforced structurally, not just documented)
    - SF-R1 no output without a full understanding attempt
    - SF-R2 no reasoning accepted without SRT-1 truth validation
    - SF-R3 no intent finalized with unresolved critical ambiguity
    - SF-R4 all assumptions surfaced and validated
    - SF-R5 confidence scored for every conclusion
    - SF-R6 truth score below threshold blocks progression
    - SF-R7 all cognitive steps logged and traceable
    - SF-R8 everything monitored by SRT-1
  loop_rules:
    - ambiguity > threshold -> back to decomposition
    - truth score < threshold -> re-evaluate
    - risk > threshold -> refine strategy
  code_enforcement: SeedFlowRefusal / RawInputBypass raised structurally (seedflow_organ.py)
  evidence_state: EXPLICIT
```

## 13 · Capabilities — `NORMALIZED` (from blueprint §2/§3; HARNESS_04 §13)

```yaml
capabilities:   # capability -> providing phase/component; normalized into a registry
  - {capability: acquire_context,             provider: P1/context_acquisition,          evidence_state: EXPLICIT}
  - {capability: decompose_input,             provider: P1/decomposition,                 evidence_state: EXPLICIT}
  - {capability: infer_intent,                provider: P1/intent_inference,              evidence_state: EXPLICIT}
  - {capability: detect_ambiguity,            provider: P1/ambiguity_detection,           evidence_state: EXPLICIT}
  - {capability: structure_information,       provider: P1/information_structuring,       evidence_state: EXPLICIT}
  - {capability: check_understanding,         provider: P1/understanding_check,           evidence_state: EXPLICIT}
  - {capability: map_relationships,           provider: P2/relationship_mapping,          evidence_state: EXPLICIT}
  - {capability: analyze_causal_logical,      provider: P2/causal_and_logical_analysis,   evidence_state: EXPLICIT}
  - {capability: identify_constraints,        provider: P2/constraint_identification,     evidence_state: EXPLICIT}
  - {capability: explore_scenarios,           provider: P2/scenario_exploration,          evidence_state: EXPLICIT}
  - {capability: evaluate_evidence,           provider: P2/evidence_evaluation,           evidence_state: EXPLICIT}
  - {capability: validate_truth,              provider: P2/truth_validation (SRT-1),      evidence_state: EXPLICIT}
  - {capability: clarify_objectives,          provider: P3/objective_clarification,       evidence_state: EXPLICIT}
  - {capability: prioritize,                  provider: P3/prioritization,                evidence_state: EXPLICIT}
  - {capability: generate_action_frames,      provider: P3/action_frame_generation,       evidence_state: EXPLICIT}
  - {capability: determine_expert_needs,      provider: P3/expert_expertise_needs,        evidence_state: EXPLICIT}
  - {capability: assess_risk,                 provider: P3/risk_assessment,               evidence_state: EXPLICIT}
  - {capability: form_execution_intent,       provider: P3/execution_intent_formation,    evidence_state: EXPLICIT}
  prohibited_capabilities: [look_up_knowledge, solve, guess, route_yes_no, execute, select_assets]
  registry_framing_evidence_state: DERIVED   # capabilities EXPLICIT in blueprint; registry decomposition normalized here
  creator_review_required: true
```

## 14 · Participants — `FULL` (blueprint sovereignty; schema §XIII/§XIV)

```yaml
participants:
  seedflow_cognition: DETERMINISTIC SOVEREIGN — no participant/LLM required to reason
  llm:
    classification: OPTIONAL, NON-AUTHORITATIVE voice only (via LLM Interface, when authorized)
    permitted: [optional natural-language expression of already-structured output]
    prohibited: [perform the reasoning, run/replace the 43 methodologies, alter truth validation,
                 select assets, finalize intent]
  governing_principle: SeedFlow runs the 43 deterministic methodologies sovereignly; any LLM is voice, never the reasoner
  participants_layer_evidence_state: EXPLICIT   # sovereignty explicit; formal participant registry not applicable here
  evidence_state: EXPLICIT
```

## 15 · Events — `NORMALIZED` (new Event Registry; distributed across blueprint §2/§7)

```yaml
event_topology:   # consolidated; properties DERIVED where not explicit; no event bus exists (shared gap)
  events:
    - event_id: seedflow.phase1.ucs.ready
      producer: SeedFlow P1
      consumers: [SeedFlow P2, State Machine]
      durable: false
      ordering_requirement: strictly before REASON
      evidence_state: DERIVED
    - event_id: seedflow.phase2.vrm.ready
      producer: SeedFlow P2
      consumers: [SeedFlow P3, SRT-1, State Machine]
      durable: false
      ordering_requirement: strictly before PREPARE
      evidence_state: DERIVED
    - event_id: seedflow.phase3.eri.ready
      producer: SeedFlow P3
      consumers: [SeedLink, Memory, State Machine]
      durable: true (signed structured output, SIG-2)
      ordering_requirement: terminal; must precede SeedLink coupling
      evidence_state: DERIVED
    - event_id: seedflow.loop.ambiguity_exceeded
      producer: SeedFlow P1
      consumers: [SeedFlow P1 decomposition]
      trigger: ambiguity > threshold
      replay_policy: re-decompose (bounded)
      evidence_state: DERIVED   # loop behavior EXPLICIT; event framing DERIVED
    - event_id: seedflow.loop.truth_below_threshold
      producer: SeedFlow P2 (SRT-1)
      consumers: [SeedFlow P2 re-evaluation]
      trigger: truth score < threshold (blocks progression)
      evidence_state: DERIVED
    - event_id: seedflow.loop.risk_exceeded
      producer: SeedFlow P3
      consumers: [SeedFlow P3 strategy refinement]
      trigger: risk > threshold
      evidence_state: DERIVED
    - event_id: seedflow.truth.validation_recorded
      producer: SeedFlow / SRT-1
      consumers: [SRT-1, Memory]
      durable: true
      evidence_state: DERIVED
  event_bus: MISSING   # no event bus in the codebase (shared across harnesses)
  registry_status: MISSING as a first-class artifact in the source; normalized here; creator_review_required: true
```

## 16 · Artifacts — `FULL` (blueprint §2, §4)

```yaml
artifacts:
  owned: [UCS (Understood Context Structure), VRM (Validated Reasoning Map), ERI (Execution-Ready Intent)]
  supporting: [AmbiguityGapReport, TruthValidationResult, ActionFrame, CognitiveStepRecord, SeedFlowQualityMetrics]
  rules: {logged_and_traceable: true, signed: SIG-2 "Structured Blueprint" on structured output,
          memory_eligible: understanding/reasoning/lessons only (not the S8 mission commit)}
  signature_required: [ERI / structured output]   # SIG-2
  signature_stage_evidence_state: DERIVED   # SIG-2 label from reconstruction/section map, not organ blueprint verbatim
  artifacts_ownership_evidence_state: EXPLICIT
  evidence_state: EXPLICIT
```

## 17 · Memory — `FULL` (blueprint §4)

```yaml
memory:
  reflex_memory: {read: memory context (history / patterns) for understanding,
                  write: understanding / reasoning / lessons}
  scope_limit: SeedFlow writes lessons/understanding to Memory; it does NOT perform the S8 mission commit
  prohibited_ops: [treat remembered conclusions as current validated truth without re-validation,
                   bypass truth validation via memory]
  provenance_required: cognitive steps logged/traceable (SF-R7)
  memory_read_write_evidence_state: EXPLICIT
  s8_boundary_evidence_state: EXPLICIT
  evidence_state: EXPLICIT
```

## 18 · Regenerative Intelligence — `FULL` (blueprint §5; schema §XVI)

```yaml
regenerative_intelligence:
  seedflow_role: PRODUCER of source intelligence only — SeedFlow does NOT regenerate
  downstream_consumers: [ACES RM, DataCraft]   # System B uses SeedFlow outputs for refinement/expansion
  seedflow_may_not: [perform SRT-1 reflection as an owner, ACES RM refinement, DataCraft candidate construction,
                     write CSS Registry or Regenerative Memory directly]
  evidence_state: EXPLICIT
```

## 19 · External Interactions — `FULL` (blueprint sovereignty)

```yaml
external_interactions:
  required_external_systems: NONE (sovereign, deterministic cognition)
  optional: LLM only via the LLM Interface, when authorized — never as the reasoner
  provider_tool_use: none (SeedFlow does not call providers or tools; it prepares intent)
  evidence_state: EXPLICIT
```

## 20 · Execution — `FULL` (blueprint §3)

```yaml
execution:
  rule: SeedFlow PREPARES intent; it does NOT act — "not an executor"
  prohibited_call: SeedFlow -/-> ToolInvoker / Execution System (execution is a downstream harness's authority)
  evidence_state: EXPLICIT
```

## 21 · Failure — `FULL` (blueprint §7; HARNESS_04 §21)

```yaml
failure:
  modes:
    - ambiguity > threshold        -> return to decomposition (P1)
    - truth score < threshold      -> re-evaluate / request info (P2); progression blocked
    - risk > threshold             -> refine strategy (P3)
    - raw / unauthorized input     -> RawInputBypass refusal (no processing)
    - understanding incomplete     -> SeedFlowRefusal (no output)
  state_machine_rule: S1 failure -> return to S1 (reprocess)
  invariants: [no output on incomplete understanding, no progression below truth threshold,
               no intent finalized with unresolved critical ambiguity]
  every_failure: {logged_and_traceable: true, returns_truthful_disposition: true}
  evidence_state: EXPLICIT
```

## 22 · Obligations & Quiescence — `NORMALIZED` (from blueprint §7; schema §XVII)

```yaml
obligations:
  blocking_obligations:      # must complete before a valid ERI is emitted
    - authorized_input_received (no raw input; CognitiveHandoffPackage present)
    - full_understanding_attempt_completed (UCS produced)
    - truth_validation_passed (VRM; truth score >= threshold — SRT-1)
    - critical_ambiguity_resolved (no unresolved critical ambiguity)
    - assumptions_surfaced_and_validated
    - confidence_scored_for_every_conclusion
    - risk_assessed_and_within_threshold (or strategy refined)
    - execution_intent_formed (ERI) and logged/traceable
  non_blocking_obligations:
    - lessons/understanding write to Memory
    - transition-context delivery to State Machine
  quiescence_condition: ERI emitted to SeedLink with all blocking obligations satisfied; no open loop pending
  completion_note: >
    Structural completion of the phase run is NOT cognitive completion — sub-threshold truth,
    unresolved critical ambiguity, or a raw-input bypass each withhold quiescence.
  evidence_state: DERIVED    # obligations present verbatim as rules; registry framing normalized here
  creator_review_required: true
```

## 23 · Security — `FULL` (blueprint §3, §7)

```yaml
security:
  requirements:
    - no raw input passes SeedFlow (input-authorization boundary enforced structurally)
    - SRT-1 truth validation intrinsic to every phase
    - operates beneath the Sovereign Defense System (SPDI + SSIU + Guardian)
  rule: SeedFlow invents no security policy; truth enforcement is its intrinsic security contribution
  sovereign_defense_placement_evidence_state: DERIVED   # from HARNESS_04 §23; not organ-blueprint verbatim
  evidence_state: EXPLICIT
```

## 24 · Provenance — `FULL` (blueprint §7)

```yaml
provenance:
  cognitive_steps_logged: true (SF-R7 — all steps logged and traceable; CognitiveStepRecord in code)
  output_signed: SIG-2 on the structured output (see §16 signature_stage caveat)
  confidence_scoring: every conclusion carries a confidence score (SF-R5)
  quality_metrics_recorded: SeedFlowQualityMetrics (see §25)
  signature_evidence_state: DERIVED
  logging_evidence_state: EXPLICIT
  evidence_state: EXPLICIT
```

## 25 · Observability — `NORMALIZED` (from blueprint quality metrics; HARNESS_04 §25)

```yaml
observability:
  quality_metrics:   # SRT-1-monitored; verbatim from blueprint / SeedFlowQualityMetrics (code)
    - understanding_depth_score
    - reasoning_coherence_score
    - truth_validation_score (SRT-1)
    - ambiguity_resolution_score
    - execution_readiness_score
  audit_fields:      # DERIVED — what an auditor must be able to determine
    - what_was_input (authorized package ref)
    - which_methodologies_ran (43, fixed order)
    - what_UCS_VRM_ERI_were_produced
    - truth_score_and_whether_it_passed_threshold
    - which_loops_fired (ambiguity / truth / risk)
    - was_output_signed_and_traceable
  metrics_evidence_state: EXPLICIT   # the five quality metrics are named in the source
  audit_fields_evidence_state: DERIVED
  traces: MISSING            # no canonical trace spec in source
  creator_review_required: true
  evidence_state: DERIVED
```

## 26 · Relationships — `FULL` (blueprint §5; schema §VIII)

```yaml
relationships:
  upstream: SION / Intake (S0) — supplies authorized, locked input only
  downstream:
    - SeedLink (S2) — consumes the ERI (primary)
    - Memory — receives understanding/reasoning/lessons
    - SRT-1 — receives validations/scores/truth logs
    - State Machine — receives transition context
    - ACES RM / DataCraft — use SeedFlow outputs downstream
  permitted_calls: [SION -> SeedFlow (authorized input), SeedFlow -> SeedLink (ERI handoff),
                    SeedFlow -> Memory/SRT-1/State Machine]
  prohibited_calls: [SeedFlow -> ToolInvoker/Execution, SeedFlow performing SeedLink selection,
                     SeedFlow redefining SION intake, SeedFlow self-activating a harness]
  boundary_note: "SeedFlow filters/structures; SeedLink selects. No selection occurs inside SeedFlow."
  evidence_state: EXPLICIT
```

## 27 · Verification — `FULL doctrine / PARTIAL structure` (blueprint §7; repo evidence)

```yaml
verification:
  verified_in_repo:
    - SeedFlowOrgan.run() executes S1 end-to-end producing UCS -> VRM -> ERI on real missions (EXPLICIT)
    - the 43-methodology deterministic filter runs sovereignly via CSSRegistry.execute_methodology_chain() (EXPLICIT)
    - no-raw-input rule enforced structurally (RawInputBypass) (EXPLICIT)
    - truth-threshold blocking present (EXPLICIT)
  honest_depth_caveat: >
    Current phase cognition is structural/registry-driven (methodology content pulled from the
    real per-processor bank), not deep semantic authoring — sovereign but shallow. The organ
    module WRAPS the real executor when a CSSRegistry is supplied; without one it falls back to
    logged, degraded heuristics that are never passed off as canonical. Deepening cognition is
    sovereign work (no LLM). (EXPLICIT — repo evidence + code docstring.)
  not_verified:
    - a clean `seedflow/` harness folder (harness.py + phase_1/2/3a + readiness) — target folder absent;
      logic lives in core_architecture/seedflow/ (MISSING)
    - a formal typed `seedflow` contract file (MISSING)
  test_code_binding: no dedicated test suite mapped this session (MISSING)
  evidence_state: EXPLICIT
  test_code_binding_evidence_state: MISSING
  creator_review_required: true
```

## 28 · Implementation — `SUBSTANTIVE + WIRED; structural gaps remain`

```yaml
implementation:
  repositories: [scia_isolated]
  entry_files:
    - core_architecture/seedflow/seedflow_organ.py            # SeedFlowOrgan.run/understand/reason/prepare; 8 enforcement rules; RawInputBypass
    - core_architecture/seedflow/seedflow_phase_executor.py   # real deterministic phase executor over CSSRegistry.execute_methodology_chain()
  source_files:
    - core_architecture/seedflow/cognitive_structures.py      # UCS/VRM/ERI + AmbiguityGapReport/TruthValidationResult/ActionFrame/CognitiveStepRecord/SeedFlowQualityMetrics
    - core_architecture/seedflow/phases.py                    # phase logic
    - core_architecture/seedflow/frames.py
    - core_architecture/seedflow/seedflow_engine.py
    - core_architecture/seedflow/seedflow_unified_architecture.py
    - core_architecture/seedflow/seedflow_complete_system.py
    - core_architecture/seedflow/seedflow_orchestrator_complete.py
    - core_architecture/seedflow/seedflow_seedlink_consolidation.py
    - core_architecture/seedflow/scia_seedflow_knowledge.py
    - core_architecture/seedflow/CLAUDE.md                    # per-folder blueprint restatement
  methodology_bank:
    - intelligence_banks/cognitive_skills/seedflow_skills/seedflow_three_phase_filter.skillset  # 3-phase filter: 13/17/13 = 43, fixed order
    - intelligence_banks/cognitive_skills/methodology_skills/seedflow_executive/                # 44 .skill files (see SF-U1 discrepancy)
  integration_point:
    - harness/mission_runner.py :: _stage_seedflow (S1 stage; calls execute_methodology_chain)
  mapped_states: [S1 Structured Understanding]
  mapped_events: []          # no event bus
  mapped_contracts: []       # UCS/VRM/ERI are dataclasses; no formal seedflow contract file
  still_unmapped:
    - clean `seedflow/` harness folder (harness.py + phase_1/2/3a + readiness)
    - formal typed `seedflow` contract
    - dedicated SeedFlow test suite mapping
    - confirmed SIG-2 signature stage in code
  implementation_status: SUBSTANTIVE_AND_WIRED (S1 runs live in the traverse; cognition depth structural/sovereign-shallow)
  constitutional_compliance_status: >
    3-phase pipeline + 43-methodology structure present and verified; truth-threshold blocking present;
    no-raw-input rule honored. Structural harness-packaging items outstanding. RATIFIED organ law satisfied
    in substance; depth-of-cognition deepening remains sovereign work.
  evidence_state: EXPLICIT
  creator_review_required: true
```

## 29 · Unresolved — `FULL` (Completion Gate + Evidence)

```yaml
unresolved:
  - {id: SF-U1, scope: COMPONENT, field: methodology_count, evidence_state: CONFLICTING, blocks_completion: false, clarification_required: true,
     note: "RATIFIED blueprint (LAW) = 43 (13 P1 + 17 P2 + 13 P3), matched by the .skillset (13/17/13). CODE DISCREPANCY: seedflow_phase_executor.py docstring says 14 SF1 + 17 SF2 + 13 SF3 = 44, and intelligence_banks/.../seedflow_executive/ holds 44 .skill files. Blueprint prevails (43); the extra executive skill / 14-SF1 count is a code-side discrepancy to reconcile — NOT a change to law."}
  - {id: SF-U2, scope: CONTRACT,  field: formal typed `seedflow` contract file, evidence_state: MISSING, clarification_required: true,
     note: "UCS/VRM/ERI exist as dataclasses; no dedicated contract in a contracts/ layer."}
  - {id: SF-U3, scope: SYSTEM,    field: clean `seedflow/` harness folder (harness.py + phase_1/2/3a + readiness), evidence_state: MISSING, clarification_required: true,
     note: "Target harness wrapper folder does not exist; logic lives in core_architecture/seedflow/."}
  - {id: SF-U4, scope: HARNESS,   field: sovereign cognition depth, evidence_state: DERIVED, blocks_completion: false, clarification_required: false,
     note: "Phases apply methodologies via registry/word-overlap matching, not deep semantic reasoning. A gap, not a conflict; deepening (still no LLM) is real sovereign work."}
  - {id: SF-U5, scope: EVENT,     field: event registry + event bus, evidence_state: DERIVED (registry) / MISSING (bus), clarification_required: true}
  - {id: SF-U6, scope: HARNESS,   field: obligations/quiescence registry, evidence_state: DERIVED, clarification_required: true}
  - {id: SF-U7, scope: HARNESS,   field: observability audit fields + traces, evidence_state: DERIVED (audit) / MISSING (traces), clarification_required: true}
  - {id: SF-U8, scope: COMPONENT, field: SIG-2 signature stage, evidence_state: DERIVED, clarification_required: true,
     note: "SIG-2 label from reconstruction/section map; code has seed_signature fields but no confirmed SIG-2 stage."}
  - {id: SF-U9, scope: HARNESS,   field: SeedFlow harness AUTHORITY specification (Governance-style A–T), evidence_state: MISSING, blocks_completion: true, clarification_required: true,
     note: "The deep per-harness authority spec is pending from the creator; this 00–30 file normalizes existing material but does not substitute for it."}
```

## 30 · Completion Gate — `NEAR-COMPLETE on doctrine; PARTIAL on structure`

```yaml
completion_gate:
  substantive_definition: VERY HIGH — organ blueprint is RATIFIED (CB-004); S1 pipeline implemented, wired, verified
  canonical_00_30_serialization: DONE (this document)
  architectural_invention_required: NONE
  newly_normalized_here: [13 capabilities, 15 events, 22 obligations/quiescence, 25 observability,
                          per-assertion evidence classification]
  blocking_for_full_completion:
    - creator authoring the SeedFlow harness AUTHORITY specification (SF-U9)
    - repository packaging: clean seedflow/ harness folder + formal seedflow contract (SF-U2, SF-U3)
    - reconcile the 43-vs-44 methodology code discrepancy against RATIFIED 43 (SF-U1)
    - creator admission of DERIVED normalizations (SF-U5, SF-U6, SF-U7, SF-U8)
    - sovereign-cognition depth deepening (SF-U4 — quality, not a completion blocker)
  status: CANDIDATE — organ law RATIFIED; harness serialization awaiting creator authority admission (Canonical Schema §XIX)
```

---

## Evidence Model — applied assertion-by-assertion (Canonical Schema §XVIII)

> Only assertions that are **derived, ambiguous, conflicting, or missing** are itemized here;
> every dimension marked `EXPLICIT` above is stated directly in the RATIFIED organ blueprint
> (SEEDFLOW.blueprint.md) and carries that status inline.

```yaml
assertions:
  - {assertion_id: SF-A1, field: identity.harness_name, value: "SeedFlow Cognitive Harness", evidence_state: DERIVED, reasoning_basis: "organ is RATIFIED; 'Cognitive Harness' packaging per Canonical Schema §IV/§XXVIII", creator_review_required: true}
  - {assertion_id: SF-A2, field: responsibility.methodology_count, value: "43 (13 P1 + 17 P2 + 13 P3)", evidence_state: EXPLICIT, evidence: ["SEEDFLOW.blueprint §2/FC5", "seedflow_three_phase_filter.skillset"]}
  - {assertion_id: SF-A3, field: components.methodology_count.code, value: "44 executive skills / 14 SF1 in phase_executor docstring", evidence_state: CONFLICTING, evidence: ["seedflow_phase_executor.py:8", "seedflow_executive/ = 44 .skill files"], reasoning_basis: "code diverges from RATIFIED 43; blueprint = law", creator_review_required: true}
  - {assertion_id: SF-A4, field: contracts.formal_seedflow_contract, value: null, evidence_state: MISSING, reasoning_basis: "UCS/VRM/ERI are dataclasses; no contracts/ layer file", creator_review_required: true}
  - {assertion_id: SF-A5, field: state.supersession_rule, value: "new state on reprocess; no silent mutation", evidence_state: DERIVED, reasoning_basis: "standard SCIA discipline; not organ-blueprint verbatim", creator_review_required: true}
  - {assertion_id: SF-A6, field: cross_harness_systems.SeedSignature.SIG-2, value: "SIG-2 on structured output", evidence_state: DERIVED, evidence: ["HARNESS_04 §07/§24", "seedflow_orchestrator_complete.py seed_signature field"], reasoning_basis: "SIG-2 label from reconstruction; code has seed_signature fields, no confirmed stage label", creator_review_required: true}
  - {assertion_id: SF-A7, field: capabilities.registry, value: "18-capability registry with providers", evidence_state: DERIVED, reasoning_basis: "capabilities EXPLICIT in blueprint §2/§3; per-component decomposition normalized here", creator_review_required: true}
  - {assertion_id: SF-A8, field: event_topology.registry, value: "7-event registry", evidence_state: DERIVED, reasoning_basis: "phase/loop behavior EXPLICIT; event framing structured, not invented", creator_review_required: true}
  - {assertion_id: SF-A9, field: event_topology.event_bus, value: null, evidence_state: MISSING, creator_review_required: true}
  - {assertion_id: SF-A10, field: obligations.blocking/non_blocking/quiescence, value: "normalized registry", evidence_state: DERIVED, reasoning_basis: "eight enforcement rules + loop rules EXPLICIT; obligations framing normalized per creator directive", creator_review_required: true}
  - {assertion_id: SF-A11, field: observability.quality_metrics, value: "5 SRT-1 quality metrics", evidence_state: EXPLICIT, evidence: ["SEEDFLOW source quality metrics", "SeedFlowQualityMetrics dataclass"]}
  - {assertion_id: SF-A12, field: observability.audit_fields, value: "derived audit field set", evidence_state: DERIVED, creator_review_required: true}
  - {assertion_id: SF-A13, field: observability.traces, value: null, evidence_state: MISSING, creator_review_required: true}
  - {assertion_id: SF-A14, field: verification.cognition_depth, value: "structural/registry-driven, sovereign but shallow", evidence_state: EXPLICIT, evidence: ["seedflow_organ.py docstring CORRECTION 2026-07-06", "HARNESS_04 §27"]}
  - {assertion_id: SF-A15, field: implementation.harness_folder, value: null, evidence_state: MISSING, reasoning_basis: "logic in core_architecture/seedflow/; no clean seedflow/ harness wrapper", creator_review_required: true}
  - {assertion_id: SF-A16, field: blueprint.authority_specification, value: null, evidence_state: MISSING, reasoning_basis: "Governance-style A–T authority spec pending from creator", creator_review_required: true}
```
```yaml
authority_admission:      # Canonical Schema §XIX — boundary between inferred and accepted
  candidate_state: true
  review_required: true
  reviewed_by: null
  accepted_assertions: []
  rejected_assertions: []
  modified_assertions: []
  unresolved_assertions: [SF-U1, SF-U2, SF-U3, SF-U4, SF-U5, SF-U6, SF-U7, SF-U8, SF-U9]
  authoritative_version: null
  admitted_at: null
```
