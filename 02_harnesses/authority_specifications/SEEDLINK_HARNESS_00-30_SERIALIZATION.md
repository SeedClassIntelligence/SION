# SeedLink Assembly Harness — Canonical 00–30 Serialization

> **What this is.** A **CANDIDATE** canonical 00–30 Cognitive Blueprint serialization of the
> **SeedLink Assembly Harness** (S2 — intelligence DNA extraction & coupling), produced by
> **normalizing** — not redesigning — the existing SeedLink material. No architecture was
> invented. Each dimension points to its source: the governing blueprint (law), the candidate
> harness reconstruction (structured serialization), or real repository code (evidence).
>
> **Authority ordering (per repo directive):**
> ```
> SCIA Cognitive Blueprint
>   └── harness_registry[SeedLink Assembly Harness]
>          ├── this 00–30 structured representation                     (CANDIDATE serialization)
>          ├── → cognitive_blueprints/SEEDLINK.blueprint.md             (LAW — CONVERTED-pending, CB-005)
>          ├── → architecture_stabilization/harness_specifications/HARNESS_07_SEEDLINK.md (candidate reconstruction)
>          └── → core_architecture/seedlink/*                           (EVIDENCE — live code)
> ```
> When the single SCIA Cognitive Blueprint instance is assembled, this block becomes the
> SeedLink entry of its `harness_registry`.
>
> **Status of the substance:** the SeedLink **blueprint is CONVERTED-pending** (from `.webp`,
> ~90–95% correct per founder; CB-005 not yet RATIFIED). A **deep AUTHORITY specification**
> (the founder-authored `SEEDLINK_HARNESS_AUTHORITY_SPECIFICATION.md` A–T equivalent that the
> Governance Harness already has) **does not yet exist** and is **pending from the creator**.
> This document therefore normalizes existing blueprint + reconstruction + code material and
> **invents nothing**; where the deep spec would resolve a field, that field is marked
> `MISSING`/`AMBIGUOUS` + `creator_review_required`.
>
> **Normalization scope:** dimensions **13 capabilities · 15 events · 22 obligations/quiescence ·
> 25 observability** are newly normalized here; the **evidence model** is applied
> assertion-by-assertion (§Evidence); the **SeedLink↔Expert-Runtime boundary** and the **LLM
> placement** are recorded as RESOLVED per the Canonical Schema and Master Doc.
>
> **Evidence states:** `EXPLICIT` (stated in blueprint/reconstruction) · `DERIVED` (structured
> without adding architecture) · `AMBIGUOUS` · `MISSING` · `CONFLICTING`. `creator_review_required`
> is set wherever a field is DERIVED, AMBIGUOUS, or MISSING. **Discipline:** blueprint = law,
> code = evidence; any blueprint↔code discrepancy is marked, never silently reconciled.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint

```yaml
blueprint:
  blueprint_id: SCIA-HARNESS-SEEDLINK
  document_id: SCIA-HARNESS-07 (candidate 00–30 serialization)
  name: SeedLink Assembly Harness
  version: 0.9
  status: CANDIDATE                # substance CONVERTED-pending; deep AUTHORITY spec not yet authored
  source_type: HYBRID             # CONVERTED blueprint (law) + candidate reconstruction + live-code evidence
  law_authority: constitution/cognitive_blueprints/SEEDLINK.blueprint.md   # CB-005, CONVERTED — PENDING FOUNDER CONFIRMATION
  candidate_reconstruction: constitution/architecture_stabilization/harness_specifications/HARNESS_07_SEEDLINK.md
  deep_authority_spec: null       # SEEDLINK_HARNESS_AUTHORITY_SPECIFICATION.md (A–T) PENDING FROM CREATOR
  constitutional_source: SCIA Constitution
  parent_runtime_authority: SCIA Master Harness
  state_machine_placement: S2 (Intelligence Commitment / SeedLink Mesh)
  canonical_spec_version: COGNITIVE_BLUEPRINT_CANONICAL_SCHEMA (§XX 00–30)
  evidence_linkage: see §Evidence and §28
  admission_linkage: authority_admission pending (Canonical Schema §XIX)
  evidence_state: EXPLICIT        # header/placement stated in SEEDLINK.blueprint §1, §7
```

## 01 · Identity — `FULL` (SEEDLINK.blueprint §1, §7)

```yaml
identity:
  canonical_name: SeedLink Assembly Harness
  organ: SeedLink
  harness_id: SCIA-HARNESS-SEEDLINK
  classification: intelligence-extraction / coupling harness (Runtime Sub-Harness, S2)
  governing_question: >
    From any human knowledge source, what is the true intelligence DNA, and to which
    expert-type should it be coupled for this determined need?
  thesis: "Selection is not enough; extraction is the goal. One engine, any source."
  constitutional_placement: S2 Intelligence Commitment (SeedLink Mesh) — creates the intelligence substrate
  is_not: [popularity selector, keyword matcher, surface-level summarizer, static library lookup,
           persona activator, opinion/preference-driven recommender, black-box recommender,
           cognition engine (SeedFlow), planner (Execution Graph), execution system]
  name_note: >
    "SeedLink Assembly Harness" is DERIVED — "Assembly" names the CoupledStack assembly step
    (pipeline step 8); the organ itself is "SeedLink" in the blueprint.
  evidence_state: EXPLICIT   # organ + thesis + non-identity EXPLICIT; "Assembly Harness" naming DERIVED
```

## 02 · Purpose — `FULL` (SEEDLINK.blueprint §1–§2)

```yaml
purpose:
  statement: >
    Retrieve, decompose, extract, validate, and COUPLE intelligence DNA from any human
    knowledge source, binding it to the correct expert-type — producing a CoupledStackEntry
    for realization by PersonaSwarm.
  why_it_exists: >
    Prevent shallow selection (popularity/keyword/label) from being mistaken for true
    intelligence: capture the thinking, not the words; make intelligence transferable and
    contextual; couple it to the right wielder; reveal when a source should NOT be used.
  core_principles: [truth over popularity, intelligence over information,
                    contextual & transferable, expert-type coupling, no assumptions,
                    anti-correlation by design]
  evidence_state: EXPLICIT
```

## 03 · Responsibility — `FULL` (SEEDLINK.blueprint §2, §4; Master Doc §6, §7.4)

```yaml
responsibility:
  single_authoritative_responsibility: >
    Own the 9-step extraction+coupling pipeline that turns a structured Need Profile plus
    knowledge sources into a validated, fit-scored, signed CoupledStackEntry — and DETERMINE
    which expert-type(s)/methodologies the intelligence should be coupled to.
  owned_pipeline:   # 9 steps, EXPLICIT (SEEDLINK.blueprint §2)
    - Need Profile Reception
    - Knowledge Source Retrieval
    - DNA Decomposition
    - DNA Extraction (4 organs)
    - Intelligence Reconstruction
    - Expert-Type Coupling
    - Validation & Fit Scoring
    - CoupledStackEntry Creation
    - Handoff to PersonaSwarm
  determination_ownership: >
    SeedLink DECIDES which expert-types + methodologies and emits that alignment in the CSE.
  non_ownership: [cognition (SeedFlow S1), persona activation/realization (PersonaSwarm S3),
                  planning (Execution Graph), execution/action, memory admission authority]
  evidence_state: EXPLICIT
```

## 04 · Inputs — `FULL` (SEEDLINK.blueprint §5; Walkthrough Step 8)

```yaml
inputs:
  entry_contract:
    - name: StructuredNeedProfile (from SeedFlow S1)
      carries: [structured need, context, constraints, objectives, success criteria,
                ERI/Requirement Graph, confidence, readiness, engaged_domains (when SeedFlow determined them)]
      signed: true
      evidence_state: EXPLICIT
  knowledge_sources:   # "One engine. Any source." — SEEDLINK.blueprint §5
    - methodologies_and_frameworks
    - documents_and_literature
    - expert_knowledge
    - conversations_and_dialogues
    - experiences_and_case_studies
    - systems_and_processes
    - data_and_observations
    - prior_execution_traces / SCM_contributions / DataCraft_outputs
    - any_other_knowledge_form
  css_bank: CSS (Cognitive Skill Set) knowledge bank consulted for candidate sources/personas
  readiness_rule: SeedLink refuses to fabricate a source; zero candidates -> honest refusal (NoKnowledgeSourceFound)
  evidence_state: EXPLICIT
```

## 05 · Outputs — `FULL / NAMING AMBIGUOUS` (SEEDLINK.blueprint §5; Master Doc §6.5)

```yaml
outputs:
  primary_output:
    name: CoupledStackEntry (CSE)
    six_parts:   # EXPLICIT (SEEDLINK.blueprint §5; dna.py CoupledStackEntry)
      - intelligence_dna (4-organ model)
      - expert_type_coupling (best-fit expert-type + competency rationale + role expectations)
      - fit_score_and_justification
      - applicability_map (domains, contexts, use cases, conditions)
      - constraints_and_boundaries (explicit limits, failure modes, anti-patterns, do-not-use conditions)
      - lineage_and_trace (source -> extraction -> coupling -> validation, signed)
    consumer: PersonaSwarm (S3)
    evidence_state: EXPLICIT
  naming_ambiguity_1:   # -> §29 SL-U1
    field: output_artifact_name
    blueprint_name: CoupledStackEntry (CSE)
    walkthrough_name: SeedLinkExecutionStack (Walkthrough Step 8; code execution_stack.py)
    question: same coupling artifact under two names, or a stack that CONTAINS the CSE?
    evidence_state: AMBIGUOUS
    creator_review_required: true
  naming_ambiguity_2:   # -> §29 SL-U2 (code-level, dna.py docstring)
    field: dna_package_acronym
    candidates: [IDM (Intelligence DNA Model — Full Organism Map v2.0),
                 OPMR (DNA PACKAGE — Runtime Organism chart)]
    code_resolution: dna.py treats "IDM" as canonical on internal-consistency grounds (O-E-P-R,
                     not O-P-M-R) but flags this is NOT independently verified
    evidence_state: AMBIGUOUS
    creator_review_required: true
```

## 06 · Components — `FULL` (SEEDLINK.blueprint §2–§3)

```yaml
components:
  - {name: Need-Profile Reception,         evidence_state: EXPLICIT}
  - {name: Knowledge-Source Retrieval,     evidence_state: EXPLICIT}
  - {name: DNA Decomposition Engine,       evidence_state: EXPLICIT}
  - {name: DNA Extraction (4 organs),      evidence_state: EXPLICIT,
     organs: [Ontology (reality model), Epistemology (knowledge logic),
              Procedure (execution logic), Reflexivity (adaptation logic)]}
  - {name: Intelligence Reconstruction,    evidence_state: EXPLICIT}   # folds into the DNA object in code
  - {name: Expert-Type Coupling,           evidence_state: EXPLICIT}
  - {name: Validation & Fit Scoring,       evidence_state: EXPLICIT, includes: [anti-correlation check]}
  - {name: CSE Assembly,                   evidence_state: EXPLICIT}
  - {name: Handoff (to PersonaSwarm),      evidence_state: EXPLICIT}
  derived_additive_off_path:   # present in code, NOT in the blueprint — see §28 / §29 SL-U3
    - {name: Module-first routing layer, path: core_architecture/seedlink/modules/,
       role: "objective-based narrowing layer (SeedLink selection mechanics, not an organ)",
       disposition_evidence_state: AMBIGUOUS, creator_review_required: true}
    - {name: SeedLinkModuleSelector, path: core_architecture/seedlink/seedlink_selection.py}
    - {name: Universal Module Standard, path: core_architecture/seedlink/universal_module_standard/}
  evidence_state: EXPLICIT
```

## 07 · Cross-Harness Systems — `FULL` (SEEDLINK.blueprint §6)

```yaml
cross_harness_systems:
  - {name: SeedFlow (S1),        role: supplies StructuredNeedProfile / ERI, direction: upstream}
  - {name: SION,                 role: mission intent / classification / constraints}
  - {name: CSS / knowledge bank, role: source library (methodologies, personas, skills)}
  - {name: PersonaSwarm (S3),    role: receives CSE for activation, direction: downstream}
  - {name: SRT-1,                role: monitors fidelity/drift/corruption}
  - {name: Seed Signature,       role: SIG-3 "DNA Extracted" on the CSE}
  - {name: Memory System,        role: stores extracted DNA/outcomes; supplies history/patterns}
  - {name: ACES RM / DataCraft,  role: consume extracted DNA; supply approved indexed assets back}
  evidence_state: EXPLICIT
```

## 08 · Processing — `FULL` (SEEDLINK.blueprint §2; Walkthrough Step 8; dna_engine.py)

```yaml
processing:
  canonical_sequence_ref: 9-step   # receive need -> retrieve/rank candidate sources -> decompose
                                    #  -> extract 4 DNA organs -> reconstruct unified DNA
                                    #  -> couple to expert-type(s) -> validate & fit-score (anti-correlation)
                                    #  -> assemble CSE -> sign (SIG-3) -> handoff to PersonaSwarm
  scope_rule: no execution; no personas speak — only coupling (Walkthrough Step 8)
  code_binding: core_architecture/seedlink/dna_engine.py SeedLinkDnaEngine (one public method per step; run() = full pipeline)
  evidence_state: EXPLICIT
```

## 09 · Contracts — `FULL (artifacts) / DERIVED (formal layer)` (SEEDLINK.blueprint §5)

```yaml
contracts:
  consumes: seedflow contract (ERI / StructuredNeedProfile)
  produces: seedlink contract (CoupledStackEntry) -> PersonaSwarm
  formal_typed_contract_file: MISSING   # no formal contracts/ layer; CSE is a dataclass in dna.py
  code_binding: core_architecture/seedlink/dna.py (CoupledStackEntry + 4-organ DNA dataclasses)
  code_name_reconciliation: required     # CSE vs SeedLinkExecutionStack (§05, §29 SL-U1)
  evidence_state: EXPLICIT
  formal_contract_evidence_state: MISSING
  creator_review_required: true
```

## 10 · State — `FULL` (repo: SeedLinkDnaEngine)

```yaml
state:
  owned_state:
    - {name: NeedProfileState,     note: received need profiles, immutability: frozen dataclass}
    - {name: ExtractedDnaState,    note: per-source 4-organ IntelligenceDNA + fidelity_score}
    - {name: ExpertTypeCouplingState}
    - {name: FitScoreState}
    - {name: CoupledStackEntryState, immutability_point: on CSE assembly (signed lineage)}
  scope: per-mission extraction/coupling state until the CSE is assembled
  does_not_own: [sequencing, downstream execution/realization state]
  code_binding: dna_engine.py internal registries (_need_profiles, _dna_registry, _cse_registry)
  evidence_state: EXPLICIT
```

## 11 · Authority — `FULL` (SEEDLINK.blueprint §8)

```yaml
authority:
  parent_authority_chain: [SCIA Constitution, Runtime Law, SCIA Master Harness, SeedFlow-established valid S1 handoff]
  granted:
    - refuse coupling below the fit threshold ("fit below threshold = do not use"; FIT_THRESHOLD = 0.75 in code)
    - apply anti-correlation (reveal when a source should NOT be used)
    - determine which expert-type(s)/methodologies the intelligence couples to
    - refuse to fabricate a knowledge source (honest coverage refusal)
  prohibited:
    - execution authority (SeedLink couples; it does not act)
    - persona activation/realization (PersonaSwarm)
    - independently activate another harness
    - admit memory / determine registry authority
  boundary_with_expert_runtime: see §26 (RESOLVED)
  evidence_state: EXPLICIT
```

## 12 · Governance (self-governing rules) — `FULL` (SEEDLINK.blueprint §8)

```yaml
governance_rules:
  enforcement_rules:   # all EXPLICIT (SEEDLINK.blueprint §8; enforced structurally in dna_engine.py)
    - SL-R1 no CoupledStackEntry without 4-organ DNA extraction
    - SL-R2 no persona activated without a valid CoupledStackEntry
    - SL-R3 no intelligence fragment used without validation and scoring
    - SL-R4 all extractions traceable and signable
    - SL-R5 fit below threshold = do not use
    - SL-R6 boundaries respected and enforced
    - SL-R7 anti-correlation logic must be applied
    - SL-R8 everything monitored by SRT-1
  code_enforcement_evidence:
    - SL-R1: MissingDnaExtraction raised on zero-fidelity / non-extracted DNA (dna_engine.py)
    - SL-R2: PersonaSwarmHandoff.ready_for_activation = False when CSE below threshold
    - SL-R5: FitBelowThreshold in strict mode; FIT_THRESHOLD = 0.75
    - SL-R7: _anti_correlation_check (see §25 note — NOT applied to methodology source per founder ruling)
  evidence_state: EXPLICIT
  discrepancy_note:   # blueprint = law, code = evidence
    field: SL-R7 application scope
    detail: >
      Blueprint states anti-correlation "must be applied." Code retains _anti_correlation_check
      but deliberately does NOT call it on the methodology source (founder ruling 2026-07-08:
      methodology is domain-agnostic transferable intelligence; coverage is judged upstream on the
      expert side via SeedFlow domain determination). This is a founder-directed refinement of WHERE
      the rule applies, recorded as a code↔blueprint nuance, not a violation.
    evidence_state: EXPLICIT
    creator_review_required: true
```

## 13 · Capabilities — `NORMALIZED` (from SEEDLINK.blueprint §2–§3, "Key Capabilities"; code)

```yaml
capabilities:   # capability -> providing component; normalized into a registry (was prose, not enumerated)
  - {capability: receive_need_profile,          provider: Need-Profile Reception,        evidence_state: EXPLICIT}
  - {capability: retrieve_knowledge_sources,    provider: Knowledge-Source Retrieval,    evidence_state: EXPLICIT}
  - {capability: multi_source_extraction,       provider: DNA Decomposition Engine,      evidence_state: EXPLICIT}  # "any source"
  - {capability: extract_four_organ_dna,        provider: DNA Extraction (4 organs),     evidence_state: EXPLICIT}
  - {capability: reconstruct_unified_dna,       provider: Intelligence Reconstruction,   evidence_state: EXPLICIT}
  - {capability: couple_expert_type,            provider: Expert-Type Coupling,          evidence_state: EXPLICIT}
  - {capability: validate_and_fit_score,        provider: Validation & Fit Scoring,      evidence_state: EXPLICIT}
  - {capability: apply_anti_correlation,        provider: Validation & Fit Scoring,      evidence_state: EXPLICIT}
  - {capability: assemble_coupled_stack_entry,  provider: CSE Assembly,                  evidence_state: EXPLICIT}
  - {capability: preserve_lineage_and_trace,    provider: Traceability & Lineage,        evidence_state: EXPLICIT}
  - {capability: sign_extraction,               provider: Seed Signature (consumed, SIG-3), evidence_state: EXPLICIT}
  - {capability: handoff_to_persona_swarm,      provider: Handoff,                       evidence_state: EXPLICIT}
  - {capability: honest_coverage_refusal,       provider: Retrieval + Coupling,          evidence_state: EXPLICIT}  # refuse to fabricate
  not_capabilities: [activate personas, plan, execute, select by keyword/popularity]
  registry_status: normalized here from prose capability lists; provider decomposition DERIVED
  evidence_state: DERIVED
  creator_review_required: true
```

## 14 · Participants — `FULL` (sovereignty; SEEDLINK.blueprint §4)

```yaml
participants:
  sovereign_coupling: no participant/LLM is required for coupling; SeedLink is not a black-box recommender
  llm:
    classification: LLM Alignment Participant (advisory only)   # Canonical Schema §XIV canonical placement
    permitted: [semantic association, rapid analysis, natural-language support]
    prohibited: [selection authority, coupling authority, state mutation, execution authority]
    selection_authority: false   # "nothing in selection may depend on an LLM" (founder ruling; semantic_index is sovereign LSA, not an LLM)
  participant_identity_irrelevant_to_authority: [SION, Codex, Claude Code, Hermes, open-source LLM, other]
  evidence_state: EXPLICIT
```

## 15 · Events — `NORMALIZED` (new Event Registry; source has no event bus)

```yaml
event_topology:   # consolidated from pipeline-step outputs; properties DERIVED (no event bus in source)
  events:
    - {event_id: seedlink.need.received,       producer: SeedFlow,   consumers: [SeedLink],      durable: false, evidence_state: DERIVED}
    - {event_id: seedlink.source.retrieved,    producer: SeedLink,   consumers: [SeedLink],      durable: false, evidence_state: DERIVED}
    - {event_id: seedlink.dna.extracted,       producer: SeedLink,   consumers: [SeedLink, SRT-1], durable: true (SIG-3 signable), evidence_state: DERIVED}
    - {event_id: seedlink.expert.coupled,      producer: SeedLink,   consumers: [SeedLink],      durable: false, evidence_state: DERIVED}
    - {event_id: seedlink.fit.scored,          producer: SeedLink,   consumers: [SeedLink, SRT-1], durable: false, evidence_state: DERIVED}
    - {event_id: seedlink.anticorrelation.veto, producer: SeedLink,  consumers: [SeedLink, SRT-1], durable: true, note: "do-not-use revealed", evidence_state: DERIVED}
    - {event_id: seedlink.cse.assembled,       producer: SeedLink,   consumers: [PersonaSwarm],  durable: true (signed), evidence_state: DERIVED}
    - {event_id: seedlink.handoff.delivered,   producer: SeedLink,   consumers: [PersonaSwarm],  durable: true, note: "ready_for_activation flag", evidence_state: DERIVED}
    - {event_id: seedlink.coverage.refused,    producer: SeedLink,   consumers: [SION, SeedFlow], durable: true, note: "no source / no team — honest refusal", evidence_state: DERIVED}
  registry_status: MISSING as a first-class artifact in the source (§15 reconstruction: "No event bus"); normalized here
  evidence_state: DERIVED
  creator_review_required: true
```

## 16 · Artifacts — `FULL` (SEEDLINK.blueprint §5; dna.py)

```yaml
artifacts:
  owned:
    - {name: CoupledStackEntry (CSE), signature_required: true (SIG-3 "DNA Package"), immutable_after_signature: true}
    - {name: IntelligenceDNA (4-organ, "Unified Intelligence DNA Model"), signable: true}
    - {name: PersonaSwarmHandoff, carries: [CSE, ready_for_activation, handoff_notes]}
  signature: SIG-3 ("DNA Extracted" / "DNA Package")
  package_label_ambiguity: IDM vs OPMR (see §05, §29 SL-U2)
  memory_eligible: extracted DNA/outcomes stored to Memory (not automatic admission)
  evidence_state: EXPLICIT
```

## 17 · Memory — `FULL` (SEEDLINK.blueprint §6)

```yaml
memory:
  reads: history / patterns / prior extractions from Memory
  writes: extracted DNA and outcomes to Memory for future use
  admission_authority: NOT owned by SeedLink (memory admission is a governed operation elsewhere)
  evidence_state: EXPLICIT
```

## 18 · Regenerative Intelligence — `FULL` (SEEDLINK.blueprint §6; Master Doc §15.5)

```yaml
regenerative_intelligence:
  role: SeedLink's extracted DNA is CONSUMED BY ACES RM / DataCraft (System B); receives approved indexed assets back
  seedlink_does_not_regenerate: true   # SeedLink extracts+couples; it is not the regenerator
  route_back: "route back through DNA extraction" (Master Doc §15.5)
  evidence_state: EXPLICIT
```

## 19 · External Interactions — `FULL` (SEEDLINK.blueprint)

```yaml
external_interactions:
  may: extract from external knowledge sources (documents, data) AS SOURCES
  may_not: call external models to perform the coupling (coupling is sovereign)
  evidence_state: EXPLICIT
```

## 20 · Execution — `FULL` (Walkthrough Step 8)

```yaml
execution:
  rule: NONE. SeedLink couples; it does not act. No execution occurs in S2.
  evidence_state: EXPLICIT
```

## 21 · Failure — `FULL` (SEEDLINK.blueprint §8; State Machine; dna_engine.py errors)

```yaml
failure:
  modes:
    - {mode: no_valid_source,        response: NoKnowledgeSourceFound — refuse to fabricate a source}
    - {mode: zero_fidelity_dna,      response: MissingDnaExtraction — no CSE from a hollow extraction}
    - {mode: fit_below_threshold,    response: FitBelowThreshold (strict) / not-ready handoff}
    - {mode: anti_correlation_veto,  response: do-not-use revealed in justification}
    - {mode: no_engaged_domains,     response: honest coverage refusal ("SCIA does not fabricate a team it does not have")}
  state_machine: S2 fail -> return to S1 or escalate to S3
  discipline: honest refusal, surfaced not forced — never a fabricated coupling
  evidence_state: EXPLICIT
```

## 22 · Obligations & Quiescence — `NORMALIZED` (from §8 enforcement rules + pipeline)

```yaml
obligations:
  blocking_obligations:   # must complete before a valid CSE / handoff
    - need_profile_received_and_valid
    - at_least_one_knowledge_source_retrieved (else honest refusal)
    - four_organ_dna_extracted (SL-R1)
    - expert_type_coupled
    - fit_validated_and_scored (SL-R3)
    - anti_correlation_applied (SL-R7, per §12 scope nuance)
    - cse_assembled_with_all_six_parts
    - lineage_signed (SIG-3, SL-R4)
  non_blocking_obligations:
    - srt1_monitoring_signal_emission
  quiescence_condition: CSE assembled+signed AND handoff delivered (or an honest refusal returned)
  completion_note: >
    A handoff with ready_for_activation=False is a COMPLETED-but-not-activatable outcome, not a
    silent pass — PersonaSwarm must not activate on it (SL-R2).
  evidence_state: DERIVED
  creator_review_required: true
```

## 23 · Security — `FULL` (SEEDLINK.blueprint §8)

```yaml
security:
  posture: beneath Sovereign Defense + SRT-1 monitoring; all extractions signable/traceable
  rule: no coupling below the fit threshold; anti-correlation reveals unsafe/irrelevant sources
  evidence_state: EXPLICIT
```

## 24 · Provenance — `FULL` (SEEDLINK.blueprint §5)

```yaml
provenance:
  signature: SIG-3 on the CSE
  lineage_covers: [source_ref, extraction_path, transformations, validations, signature]
  full_trace: source -> extraction -> coupling -> validation, carried in the CSE's Lineage & Trace part
  code_binding: dna.py LineageAndTrace (signed=True, sha256 signature)
  evidence_state: EXPLICIT
```

## 25 · Observability — `NORMALIZED` (from §8 quality metrics + SRT-1)

```yaml
observability:
  quality_metrics:   # SRT-1-monitored — EXPLICIT (SEEDLINK.blueprint §8)
    - DNA Fidelity Score
    - Expert-Type Fit Score
    - Applicability Confidence Score
    - Boundary Integrity Score
  metric_code_binding:
    dna_fidelity: dna.py IntelligenceDNA.fidelity_score (organ-completeness measure)
    expert_type_fit: dna_engine.py couple_expert_type match_confidence
    applicability_confidence: retrieve_knowledge_sources retrieval_score / determined-domain score
    boundary_integrity: validate_and_score_fit 4-check integrity measure
  fit_threshold: 0.75 (FIT_THRESHOLD; founder ruling 2026-07-08)
  audit_fields:   # DERIVED — what an auditor should be able to determine
    - what_source_was_selected
    - what_dna_was_extracted (4 organs)
    - which_expert_type_was_coupled_and_why
    - what_fit_score_and_dimension_breakdown
    - whether_anti_correlation_vetoed
    - whether_signed_and_handed_off
  traces: MISSING (no canonical trace spec in source)
  disclosed_limitation:   # honest gap, from code notes
    detail: >
      Three of four fit dimensions are near-constant (~0.88 fidelity / ~0.8 expert-fit / 1.0
      integrity) for ANY well-formed bank skill — they measure "is this skill well-formed," not
      "does it fit THIS mission." Anti-correlation supplies the mismatch veto; the surviving fit
      NUMBER is not yet a strong per-mission discriminator (deferred to a dedicated pass).
    evidence_state: EXPLICIT
  evidence_state: DERIVED
  creator_review_required: true
```

## 26 · Relationships — `FULL` (SEEDLINK.blueprint §6; Master Doc §6.6, §7.4)

```yaml
relationships:
  upstream: SeedFlow (S1) -> StructuredNeedProfile / ERI
  downstream: PersonaSwarm (S3) <- CoupledStackEntry
  also: [SION (mission intent), Memory, SRT-1, ACES RM/DataCraft, CSS knowledge bank]
  boundary_with_persona_swarm:   # RESOLVED
    rule: >
      SeedLink DETERMINES / COUPLES; PersonaSwarm REALIZES / ORCHESTRATES. PersonaSwarm consumes
      the coupling and does not re-determine it.
    evidence_state: EXPLICIT   # Master Doc §6.6, §7.4; PersonaSwarm.blueprint §7a affirmed
  boundary_with_expert_runtime:   # RESOLVED (this session's directive)
    rule: >
      SeedLink determines/couples the intelligence (which expert-types + methodologies, emitted in
      the CSE); the Expert Runtime Harness (PersonaSwarm) realizes/orchestrates the experts. SeedLink
      does not realize or orchestrate; Expert Runtime does not re-determine the coupling.
    evidence_state: EXPLICIT
  llm_placement:   # RESOLVED
    rule: LLM = Alignment Participant at SeedLink — advisory only, NO selection authority (Canonical Schema §XIV)
    evidence_state: EXPLICIT
```

## 27 · Verification — `FULL (live) / MISSING (clean harness)` (repo, this session)

```yaml
verification:
  verified_live:
    - the 9-step SeedLinkDnaEngine runs end-to-end on real missions (real CSS coupling +
      semantic selection + 0.75 fit bar + anti-correlation veto), producing a real CSE handed to PersonaSwarm
    - module-routing layer verified (tests/test_module_routing.py 7/7) and SeedLink module selection
      (tests/test_seedlink_module_selection.py 5/5); 58/58 repo-wide at last recorded run
  honest_gap:   # EXPLICIT (reconstruction §27; repo evidence)
    - coupling/fit still rest on lexical + semantic (LSA) matching over SHALLOW fields, not the deep
      14-point profiles / DNA organs (which exist but are not wired into selection)
    - module_alignment populated 482/517; compatible_expert_types / problem_types empty across 517
  not_verified_as_clean_harness: >
    no clean seedlink/ harness folder (harness.py + candidate_filter + semantic_alignment +
    compatibility + selector + assembler) — MISSING
  evidence_state: EXPLICIT
  test_code_binding_evidence_state: EXPLICIT (named test files exist)
```

## 28 · Implementation — `SUBSTANTIVE + WIRED; DEPTH SHALLOW` (evidence)

```yaml
implementation:
  repositories: [scia_isolated]
  law_source: constitution/cognitive_blueprints/SEEDLINK.blueprint.md   # CB-005 CONVERTED-pending
  mapped_organ_code:
    - core_architecture/seedlink/dna_engine.py     # SeedLinkDnaEngine: 9-step pipeline (receive_need_profile ->
                                                   #  retrieve_knowledge_sources -> decompose_and_extract ->
                                                   #  couple_expert_type -> validate_and_score_fit ->
                                                   #  create_coupled_stack_entry -> handoff_to_persona_swarm; run())
    - core_architecture/seedlink/dna.py            # CoupledStackEntry + 4-organ IntelligenceDNA + FitScore + lineage
  derived_additive_off_live_path:   # preserved, NOT in the blueprint (SEEDLINK.blueprint §9)
    - core_architecture/seedlink/modules/                    # module-first router (12 v1 modules, classifier, filters, orchestrator)
    - core_architecture/seedlink/seedlink_selection.py       # SeedLinkModuleSelector + module-narrowed coupling flow
    - core_architecture/seedlink/execution_stack.py          # SeedLinkExecutionStack + AutoPersonaRequest (naming ambiguity source)
    - core_architecture/seedlink/universal_module_standard/  # Modules/Profiles/Capability-Graph taxonomy (schemas + docs)
  parallel_live_contract:   # untouched, pre-existing
    - core_architecture/seedlink/stack.py + intelligence.py  # smaller live SeedLink -> PACE family-tag contract (mission_runner.py)
  css_bank:
    - intelligence_banks/cognitive_skills/registry/css_registry.py    # ~510 methodologies / ~1,067 personas / 14-point profiles
    - intelligence_banks/cognitive_skills/registry/semantic_index.py  # sovereign LSA (TF-IDF+SVD), offline, no LLM
  mapped_contracts: [CoupledStackEntry (dataclass — no formal typed contract file)]
  mapped_states: [S2]
  mapped_events: []   # none in code (event registry normalized in §15, not implemented)
  mapped_calls: [ERI -> dna_engine 9-step -> CSE -> PersonaSwarm]
  implementation_status: SUBSTANTIVE + wired (S2 runs live); coupling depth SHALLOW; clean seedlink/ harness folder ABSENT; parallel derived module-router exists off-path
  constitutional_compliance_status: 4-organ extraction + fit-threshold + anti-correlation present and verified; "no persona from shallow labels" honored via the CSE handoff; DEEP AUTHORITY spec not yet authored to gauge full compliance
  evidence_state: EXPLICIT
```

## 29 · Unresolved — `FULL`

```yaml
unresolved:
  - {id: SL-U1, scope: CONTRACT, field: output_artifact_name (CoupledStackEntry vs SeedLinkExecutionStack),
     evidence_state: AMBIGUOUS, blocks_completion: true, clarification_required: true,
     note: "same artifact under two names, or a stack that contains the CSE?"}
  - {id: SL-U2, scope: ARTIFACT, field: dna_package_acronym (IDM vs OPMR),
     evidence_state: AMBIGUOUS, blocks_completion: false, clarification_required: true,
     note: "code treats IDM canonical on internal-consistency grounds; not independently verified"}
  - {id: SL-U3, scope: COMPONENT, field: module-first router disposition (modules/, seedlink_selection.py, universal_module_standard/),
     evidence_state: AMBIGUOUS, blocks_completion: true, clarification_required: true,
     note: "derived-additive, off-path per blueprint §9; founder later LOCKED it as SeedLink's narrowing layer (CLAUDE.md) — ratify/retire/keep-off-path?"}
  - {id: SL-U4, scope: HARNESS, field: coupling depth (deep 14-point profiles / DNA organs unwired into selection),
     evidence_state: DERIVED, blocks_completion: true, clarification_required: true,
     note: "compatible_expert_types/problem_types empty across 517; fit dimensions near-constant per-mission"}
  - {id: SL-U5, scope: CONTRACT, field: formal typed seedlink contract file, evidence_state: MISSING, blocks_completion: true, clarification_required: true}
  - {id: SL-U6, scope: HARNESS, field: clean seedlink/ harness folder (harness.py + candidate_filter + semantic_alignment + compatibility + selector + assembler),
     evidence_state: MISSING, blocks_completion: true, clarification_required: true}
  - {id: SL-U7, scope: SYSTEM, field: CB-005 confirmation (SEEDLINK.blueprint still CONVERTED-pending -> RATIFIED),
     evidence_state: MISSING, blocks_completion: true, clarification_required: true}
  - {id: SL-U8, scope: SYSTEM, field: deep AUTHORITY specification (A–T equivalent) not yet authored by creator,
     evidence_state: MISSING, blocks_completion: true, clarification_required: true}
  - {id: SL-U9, scope: EVENT, field: canonical event registry (idempotency/ordering/replay), evidence_state: DERIVED, blocks_completion: false, clarification_required: true}
  - {id: SL-U10, scope: HARNESS, field: obligations/quiescence + observability normalizations, evidence_state: DERIVED, blocks_completion: false, clarification_required: true}
  - {id: SL-U11, scope: COMPONENT, field: SL-R7 anti-correlation application scope (blueprint "must apply" vs code not-on-methodology),
     evidence_state: EXPLICIT (founder-directed) , blocks_completion: false, clarification_required: true,
     note: "recorded as code↔blueprint nuance for creator confirmation"}
```

## 30 · Completion Gate — `SUBSTANTIVE + WIRED; SERIALIZATION NORMALIZED; NOT COMPLETE`

```yaml
completion_gate:
  substantive_definition: HIGH (extraction+coupling doctrine + S2 pipeline implemented, wired, verified)
  canonical_00_30_serialization: DONE (this document, CANDIDATE)
  architectural_invention_required: NONE
  newly_normalized_here: [13 capabilities, 15 events, 22 obligations/quiescence, 25 observability,
                          per-assertion evidence classification]
  boundaries_resolved: [SeedLink<->PersonaSwarm, SeedLink<->Expert Runtime, LLM = Alignment Participant]
  blocking_for_full_completion:
    - deep AUTHORITY specification pending from creator (SL-U8)
    - CB-005 ratification (SL-U7)
    - output naming reconciliation CSE vs SeedLinkExecutionStack (SL-U1)
    - module-router disposition (SL-U3)
    - coupling-depth gap: deep profiles/DNA organs unwired (SL-U4)
    - formal typed contract + clean harness folder (SL-U5, SL-U6)
    - creator admission of DERIVED normalizations (SL-U9, SL-U10, SL-U11)
  status: CANDIDATE — awaiting creator authority admission (Canonical Schema §XIX)
```

---

## Evidence Model — applied assertion-by-assertion (Canonical Schema §XVIII)

> Only assertions that are implicit, derived, ambiguous, or missing are itemized here; every
> dimension marked `EXPLICIT` above is stated directly in the blueprint / reconstruction and
> carries that status inline.

```yaml
assertions:
  - {assertion_id: SL-A1, field: identity.name "SeedLink Assembly Harness", evidence_state: DERIVED, reasoning_basis: "'Assembly' names pipeline step 8; organ is 'SeedLink'", creator_review_required: true}
  - {assertion_id: SL-A2, field: outputs.artifact_name, value: "CoupledStackEntry vs SeedLinkExecutionStack", evidence_state: AMBIGUOUS, evidence: ["SEEDLINK.blueprint §5", "Walkthrough Step 8", "execution_stack.py"], creator_review_required: true}
  - {assertion_id: SL-A3, field: artifacts.dna_package_acronym, value: "IDM vs OPMR", evidence_state: AMBIGUOUS, evidence: ["dna.py docstring", "Full Organism Map v2.0", "Runtime Organism chart"], creator_review_required: true}
  - {assertion_id: SL-A4, field: components.module_router, value: "derived-additive off-path", evidence_state: AMBIGUOUS, evidence: ["SEEDLINK.blueprint §9", "core_architecture/seedlink/CLAUDE.md LOCKED CORRECTION"], reasoning_basis: "blueprint excludes it; founder CLAUDE.md later locks it as narrowing layer — disposition unresolved", creator_review_required: true}
  - {assertion_id: SL-A5, field: capabilities.registry, value: "13-capability registry with providers", evidence_state: DERIVED, reasoning_basis: "capabilities EXPLICIT in blueprint prose; registry framing + provider decomposition structured, not invented", creator_review_required: true}
  - {assertion_id: SL-A6, field: event_topology.registry, value: "9-event registry", evidence_state: DERIVED, reasoning_basis: "pipeline-step outputs EXPLICIT; no event bus in source (reconstruction §15 'MISSING')", creator_review_required: true}
  - {assertion_id: SL-A7, field: obligations.blocking/non_blocking/quiescence, value: "normalized registry", evidence_state: DERIVED, reasoning_basis: "obligations present in §8 enforcement rules + pipeline; formalized here", creator_review_required: true}
  - {assertion_id: SL-A8, field: observability.audit_fields, value: "6 audit fields", evidence_state: DERIVED, reasoning_basis: "quality metrics EXPLICIT; audit-field framing structured", creator_review_required: true}
  - {assertion_id: SL-A9, field: observability.traces, value: null, evidence_state: MISSING, creator_review_required: true}
  - {assertion_id: SL-A10, field: contracts.formal_typed_contract_file, value: null, evidence_state: MISSING, creator_review_required: true}
  - {assertion_id: SL-A11, field: verification.coupling_depth, value: "shallow-field matching, deep profiles/DNA organs unwired", evidence_state: EXPLICIT, evidence: ["reconstruction §27", "core_architecture/seedlink/CLAUDE.md", "css_registry evidence"], note: "honest gap, stated as EXPLICIT because the gap itself is directly evidenced"}
  - {assertion_id: SL-A12, field: governance.SL-R7_scope, value: "anti-correlation not applied to methodology source", evidence_state: EXPLICIT, evidence: ["dna_engine.py validate_and_score_fit note", "CLAUDE.md founder ruling 2026-07-08"], reasoning_basis: "code↔blueprint nuance, founder-directed", creator_review_required: true}
  - {assertion_id: SL-A13, field: relationships.expert_runtime_boundary, value: "SeedLink determines/couples; Expert Runtime realizes/orchestrates", evidence_state: EXPLICIT, evidence: ["Master Doc §6.6/§7.4", "reconstruction §26"]}
  - {assertion_id: SL-A14, field: participants.llm_placement, value: "Alignment Participant, no selection authority", evidence_state: EXPLICIT, evidence: ["Canonical Schema §XIV", "CLAUDE.md 'nothing in selection may depend on an LLM'"]}
  - {assertion_id: SL-A15, field: implementation.deep_authority_spec, value: null, evidence_state: MISSING, reasoning_basis: "no SEEDLINK_HARNESS_AUTHORITY_SPECIFICATION.md authored yet", creator_review_required: true}
```
```yaml
authority_admission:      # Canonical Schema §XIX — boundary between inferred and accepted
  candidate_state: true
  review_required: true
  reviewed_by: null
  accepted_assertions: []
  rejected_assertions: []
  modified_assertions: []
  unresolved_assertions: [SL-U1, SL-U2, SL-U3, SL-U4, SL-U5, SL-U6, SL-U7, SL-U8, SL-U9, SL-U10, SL-U11]
  authoritative_version: null
  admitted_at: null
```
