# CSS Registry Harness — Canonical 00–30 Serialization (CANDIDATE)

> **What this is.** A **CANDIDATE** canonical 00–30 Cognitive Blueprint serialization of the
> **CSS Registry Harness** (the knowledge-bank access + indexing surface that SeedLink consults
> laterally for candidate knowledge sources). It is produced by **normalizing** existing
> material — it invents no architecture.
>
> **No deep AUTHORITY spec exists yet.** Unlike the Governance Harness (which normalizes a
> founder-authored `GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md`, SCIA-AUTH-H01), the CSS
> Registry has **no A–T authority specification**. This serialization normalizes the
> candidate reconstruction
> `architecture_stabilization/harness_specifications/HARNESS_06_CSS_REGISTRY.md` and grounds
> §28 in **real repository code**. A deep AUTHORITY specification is **pending from the
> creator**; until then every dimension whose truth would come from that spec is marked
> `DERIVED`/`AMBIGUOUS`/`MISSING` with `creator_review_required`.
>
> **Framing note (creator call required).** The **Canonical Schema §VI** lists shared
> constitutional systems where knowledge/CSS naturally reads as a **source** (SeedLink
> "extracts DNA *from* sources"), and `HARNESS_06_CSS_REGISTRY.md` frames CSS as *a source the
> SeedLink harness reads*, not a cognition organ. **Canonical Schema §XXVIII**, however,
> explicitly lists **"CSS Registry Harness → full 00–30 blueprint"** inside the Harness
> Registry. Per the task directive and §XXVIII, this document **treats CSS Registry as a
> harness** and records the source/harness framing tension as an open item (§29 CSR-U1). This
> is a creator call.
>
> **Relationship (per Canonical Schema §IV/§XX):**
> ```
> SCIA Cognitive Blueprint
>   └── harness_registry[CSS Registry Harness]
>          ├── this 00–30 structured representation  (CANDIDATE)
>          ├── → HARNESS_06_CSS_REGISTRY.md           (candidate reconstruction / prose source)
>          └── → intelligence_banks/cognitive_skills/registry/*  (implementation evidence)
> ```
>
> **Normalization scope:** dimensions **13 capabilities · 15 events · 22 obligations/quiescence ·
> 25 observability** are newly normalized here; the **evidence model** is applied
> assertion-by-assertion (§Evidence). Everything else is serialized from `HARNESS_06` prose and
> real code by reference.
>
> **Evidence states:** `EXPLICIT` (stated in HARNESS_06 or directly present in code) ·
> `DERIVED` (structured without adding architecture) · `AMBIGUOUS` · `MISSING` · `CONFLICTING`.
> `creator_review_required` is set wherever a field is DERIVED or MISSING.
>
> **Discipline:** blueprint = law, code = evidence. Where code and the candidate spec disagree
> (notably the skill **counts**), the discrepancy is recorded as `CONFLICTING`, not silently
> reconciled.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint

```yaml
blueprint:
  blueprint_id: SCIA-HARNESS-CSS-REGISTRY
  document_id: SCIA-CAND-H06            # candidate; no AUTHORITY doc id assigned yet
  name: CSS Registry Harness
  version: 0.1
  status: CANDIDATE                     # 00–30 serialization of a candidate reconstruction; deep authority pending
  source_type: HYBRID                   # candidate reconstruction (prose) + REPOSITORY_INGESTION (real code)
  source_authority:
    - constitution/architecture_stabilization/harness_specifications/HARNESS_06_CSS_REGISTRY.md   # primary prose source (CANDIDATE)
  deep_authority_spec: PENDING          # no CSS_REGISTRY_HARNESS_AUTHORITY_SPECIFICATION.md exists; creator to author
  constitutional_source: SCIA Constitution
  parent_runtime_authority: SeedLink Assembly Harness (lateral consumer) / SCIA Master Harness (coordination)
  canonical_spec_version: COGNITIVE_BLUEPRINT_CANONICAL_SCHEMA (§XX 00–30)
  architecture_authority: SCIA Constitution -> SCIA_MASTER_ARCHITECTURE §6/§6.3 -> SEEDLINK.blueprint (CB-005) §5
  framing_note: >
    Canonical Schema §VI frames knowledge/CSS as a SOURCE; §XXVIII admits "CSS Registry Harness"
    into the Harness Registry with a full 00–30 blueprint. Serialized here AS A HARNESS per §XXVIII;
    source-vs-harness status remains a creator call (CSR-U1).
  evidence_linkage: see §Evidence and §28/§29
  admission_linkage: authority_admission pending (Canonical Schema §XIX)
  evidence_state: DERIVED
  creator_review_required: true
```

## 01 · Identity — `DERIVED` (HARNESS_06 §00–01)

```yaml
identity:
  canonical_name: CSS Registry Harness
  harness_id: SCIA-HARNESS-CSS-REGISTRY
  classification: knowledge-bank access + indexing harness (lateral source to SeedLink)
  component_of_record: Cognitive Skill Set (CSS) registry — intelligence_banks/cognitive_skills/registry/css_registry.py
  governing_question: >
    Given an intent/domain/trigger/id, WHICH candidate knowledge records (methodologies, expert
    personas) does the on-disk skill corpus offer, and how well does each score against the intent?
  thesis: >
    SeedLink extracts DNA from real sources; the CSS Registry is the sovereign, on-disk source of
    those sources — never the extractor, never the coupler, never the selector-of-record.
  is_not: [SeedLink (extraction/coupling authority), PersonaSwarm (persona activation),
           methodology executor of record (SeedFlow owns execution), evolution/mutation engine,
           skill converter (scia_converter.py), a keyword matcher, a cognition organ]
  evidence_state: DERIVED           # name/classification DERIVED; component_of_record EXPLICIT (repo)
  creator_review_required: true
```

## 02 · Purpose — `EXPLICIT` (HARNESS_06 §02; css_registry.py docstring)

```yaml
purpose:
  statement: >
    Load, index, and expose the intelligence banks so SeedLink (S2) can retrieve candidate
    knowledge sources for DNA extraction and PersonaSwarm (S3) can resolve persona records.
  why_it_exists: >
    "Without this registry, the cognitive skills are files. With it, they are callable
    intelligence." (css_registry.py). It is the runtime bridge between .skill files on disk and
    the live SCIA pipeline.
  evidence_state: EXPLICIT          # css_registry.py module docstring + HARNESS_06 §02
```

## 03 · Responsibility — `EXPLICIT` (HARNESS_06 §03; css_registry.py)

```yaml
responsibility:
  single_authoritative_responsibility: >
    Parse skill files into SkillRecords, index them by multiple dimensions, and serve
    retrieval + candidate scoring (and deterministic methodology thought-step execution) to
    lateral consumers — surfacing candidates and scores, never deciding fit or coupling.
  owns:
    - parsing .skill files into SkillRecords (_parse_skill_file)
    - multi-index by id/domain/phase/industry/complexity/type (_index_record)
    - retrieval: find_methodologies, find_personas, get_by_id, find_by_activation_trigger
    - candidate scoring: score_methodology_for_intent, score_persona_for_intent
    - ranked selection: select_methodologies_by_intent, select_personas_by_intent
    - optional semantic blend via attached SemanticIndex (_blended)
    - deterministic thought-step execution: execute_methodology, execute_methodology_chain
    - persona lens surfacing: activate_persona (surfaces cognitive profile; NOT PACE activation)
    - health/coverage reporting: health_report
  does_not_own:
    - DNA extraction, expert-type coupling, fit-threshold authority (SeedLink / S2)
    - persona activation/realization (PersonaSwarm / PACE)
    - methodology execution of record (SeedFlow)
    - evolution/mutation (Evolution Domain)
    - skill conversion (scia_converter.py)
  evidence_state: EXPLICIT
```

## 04 · Inputs — `EXPLICIT` (HARNESS_06 §04; repo)

```yaml
inputs:
  on_disk_corpus:                   # what CSSRegistry.load() actually reads
    - intelligence_banks/cognitive_skills/methodology_skills/**/*.skill   # methodology skills
    - intelligence_banks/cognitive_skills/persona_skills/**/*.skill       # expert/persona skills
  manifests:
    - registry/methodology_registry.json   # lightweight manifest (name/domain/industry/sf_phase/file)
    - registry/expert_registry.json        # lightweight manifest
    - registry/contract_registry.json      # 3 SRT-1 contracts (Repo Sandbox / ChangeProposal / FileCell)
    - registry/master_registry.json        # v2.0.0 stats + 7-stage pipeline + SF phase distribution
  query_surface: [intent/request text, domain, industry, sf_phase, activation trigger, skill_id,
                  complexity min/max]
  count_conflict: see §05 / §29 CSR-U2 (three sources disagree on corpus size)
  evidence_state: EXPLICIT
```

## 05 · Outputs — `EXPLICIT` (HARNESS_06 §05; repo) + count conflict recorded

```yaml
outputs:
  products:
    - SkillRecord (frozen dataclass; methodology or expert view)
    - intent-fit score (float; score_*_for_intent)
    - ranked candidate list: List[(SkillRecord, score)] (select_*_by_intent)
    - deterministic execution result dict (execute_methodology / execute_methodology_chain)
    - persona lens dict (activate_persona)
    - health_report dict (counts, domains, phase + complexity distribution)
  downstream_persistence: >
    A candidate selection is persisted downstream as ArtifactKind.METHODOLOGY_SELECTION by
    SeedLink, NOT by the registry (HARNESS_06 §16). EXPLICIT (prose); code_binding MISSING here.
  count_conflict:                   # CONFLICTING — recorded, not reconciled
    evidence_state: CONFLICTING
    creator_review_required: true
    sources:
      - {source: "on-disk .skill files (what CSSRegistry.load reads)", methodology: 511, persona: 1069, total: 1580}
      - {source: "registry/master_registry.json stats",               methodology: 511, expert: 1069, persona: 1069, contract: 3}
      - {source: "registry/methodology_registry.json (total + records)", methodology: 510}
      - {source: "registry/expert_registry.json (total + records)",      expert: 1078}
      - {source: "css_registry.py docstring",                            claims: ["1,588 cognitive skills", "1,580 skills"]}
      - {source: "semantic_index.py docstring",                          claims: ["1,580-skill corpus"]}
      - {source: "methodology_bank/populate_profiles.py docstring",      claims: ["510-methodology bank"]}
    note: >
      The MANIFEST JSONs (510 / 1078) diverge from the ACTUAL LOADED CORPUS (.skill files:
      511 / 1069, matching master_registry stats and the 1,580 semantic corpus). The registry
      loads the .skill directories directly, so 511/1069 is the operative runtime count; the
      manifests are stale/divergent. Authoritative counts are a creator call. → §29 CSR-U2.
```

## 06 · Components — `EXPLICIT` (HARNESS_06 §06; repo)

```yaml
components:
  - {name: CSSRegistry,   role: loader/multi-index/query/scoring/execution + singleton (get_css_registry),
     evidence_state: EXPLICIT, path: intelligence_banks/cognitive_skills/registry/css_registry.py}
  - {name: SkillRecord,   role: frozen parsed view of one .skill (4-organ methodology content OR rich persona content incl. cognitive_contract),
     evidence_state: EXPLICIT}
  - {name: SemanticIndex, role: meaning-space layer (LSA default / optional local-neural), attached via attach_semantic_index; blends into selection,
     evidence_state: EXPLICIT, path: registry/semantic_index.py}
  - {name: JSON manifests, role: methodology/expert/contract/master registries (stats + file pointers), evidence_state: EXPLICIT}
  external_deep_profile_layer:      # exists but UNWIRED into this harness — see §27/§29 CSR-U3
    - {name: MethodologyProfile (14-point), path: intelligence_banks/methodology_bank/methodology_profile.py,
       note: "14 section dataclasses + 1 container; deep authored intelligence",
       wired_into_css_registry: false, evidence_state: EXPLICIT}
    - {name: ExpandedMethodologyProfile, path: intelligence_banks/methodology_bank/universal_profile/expanded_methodology_profile.py,
       carries: [compatible_expert_types, problem_types, decision_conditions, required_persona_traits, complexity_rating, ...],
       wired_into_css_registry: false, evidence_state: EXPLICIT}
  discipline: >
    css_registry.py imports NO methodology_bank / profile module (verified). The deep 14-point
    and expanded profiles live in a SEPARATE bank and are NOT consulted by registry scoring.
  evidence_state: EXPLICIT
```

## 07 · Cross-Harness Systems — `EXPLICIT / DERIVED` (HARNESS_06 §07/§26)

```yaml
cross_harness_systems:
  - {name: SeedLink (S2),                 role: PRIMARY consumer — retrieval for DNA extraction; owns fit-threshold + coupling, mutation_over_banks: none-at-runtime, evidence_state: EXPLICIT}
  - {name: PersonaSwarm (S3),             role: persona-record resolution, mutation_over_banks: none, evidence_state: EXPLICIT}
  - {name: PACE / SeedFlow,               role: activation / methodology execution of record (NOT this harness), evidence_state: EXPLICIT}
  - {name: SRT-1,                         role: may monitor selection fidelity, evidence_state: DERIVED, creator_review_required: true}
  - {name: ACES RM / DataCraft (System B),role: refine/expand + index approved assets back into banks (writeback), evidence_state: DERIVED, creator_review_required: true}
  - {name: Master Harness,                role: coordination/lifecycle (candidate; not evidenced in code), evidence_state: MISSING, creator_review_required: true}
  boundary_note: >
    Not upstream/downstream in the S-state line — it is a LATERAL source SeedLink consults
    (Runtime Walkthrough Step 8: "SeedLink now consults CSS").
  evidence_state: DERIVED
```

## 08 · Processing — `EXPLICIT` (HARNESS_06 §08; css_registry.py)

```yaml
processing:
  canonical_sequence:
    - load(): walk methodology_skills/ + persona_skills/ -> _parse_skill_file -> _index_record (six indices)
    - query: find_* (structured filters) OR select_*_by_intent (scored)
    - score: score_*_for_intent (lexical, additive dimensions) optionally + SemanticIndex blend (_blended)
    - serve: ranked candidates returned to SeedLink (consumes for extraction) / PersonaSwarm (resolves records)
    - execute (on demand): execute_methodology applies each thought-step deterministically to input entities (no LLM)
  scoring_detail:
    lexical_dimensions_methodology: [knowledge_principle x3, framework_logic x2, solution_applications +4/hit,
                                     activation_triggers +3/hit, thought_process +1.5/hit]
    lexical_dimensions_persona: [operational_capabilities (5/2/0.5 by overlap), specialized_knowledge x3,
                                 knowledge_principle x2, activation_triggers +3, background x1, professional_profile weighted]
    semantic_blend_weight: 30.0    # _SEMANTIC_BLEND_WEIGHT; disclosed, empirically chosen; lexical + 30*cosine
    thresholds: {select_methodologies_by_intent: min_score 3.0/limit 8, select_personas_by_intent: min_score 5.0/limit 5}
  evidence_state: EXPLICIT
```

## 09 · Contracts — `EXPLICIT / MISSING` (HARNESS_06 §09)

```yaml
contracts:
  produced: registry            # SkillRecord + scored candidate lists, realized as return types (not a typed layer)
  consumed_by: SeedLink (candidate consumption for extraction)
  formal_typed_layer: MISSING   # no contracts/ typed seam contract for `registry`
  contract_registry_json_note: >
    registry/contract_registry.json holds ONLY 3 SRT-1 contracts (Repo Sandbox / ChangeProposal /
    FileCell) — unrelated to the CSS seam contract.
  code_binding_evidence_state: EXPLICIT   # return types are the de-facto contract
  formal_contract_evidence_state: MISSING
  creator_review_required: true
```

## 10 · State — `EXPLICIT` (HARNESS_06 §10; css_registry.py)

```yaml
state:
  owned_runtime_state:
    - {name: in-memory indices, detail: _by_id/_by_type/_by_domain/_by_phase/_by_industry/_by_complexity + _methodology_by_numeric_id,
       lifetime: process, immutability: SkillRecord is frozen}
    - {name: attached SemanticIndex, detail: optional meaning-space (_semantic_index), lifetime: process}
  durable_state: the .skill banks + JSON manifests on disk (source of truth for the corpus)
  per_mission_runtime_state: none owned (lateral to S0–S10)
  singleton: _REGISTRY_INSTANCE via get_css_registry (loads on first access); reset_css_registry for testing
  supersession_rule: banks re-loaded, not mutated in place at runtime
  evidence_state: EXPLICIT
```

## 11 · Authority — `EXPLICIT` (HARNESS_06 §11)

```yaml
authority:
  granted: [surface candidates, compute scores, run deterministic thought-steps, report health]
  prohibited: [mission authority, coupling/selection-of-record authority, fit-threshold decision,
               execution of real-world action, persona activation, direct bank mutation at runtime]
  authority_holder_of_record: SeedLink owns fit-threshold and coupling; the registry must NOT be
                              mistaken for the selector-of-record (SEEDLINK.blueprint §4/§8)
  parent_authority_chain: [SCIA Constitution, SCIA_MASTER_ARCHITECTURE §6/§6.3, SEEDLINK.blueprint (CB-005) §5]
  evidence_state: EXPLICIT
```

## 12 · Governance (self-governing rules) — `EXPLICIT / DERIVED` (HARNESS_06 §12)

```yaml
governance_rules:
  rules:
    - banks are read-only to the runtime except via the sanctioned regeneration writeback (System B)
    - selection scoring must be HONEST — no popularity/keyword shortcut substituting for SeedLink's real coupling (SEEDLINK.blueprint §4)
    - counts/stats must stay accurate to the banks (currently VIOLATED by manifest drift — §05/§29 CSR-U2)
    - SRT-1 may monitor selection fidelity
    - sovereign — no LLM required to load, index, score, or execute
  cognition_reality_check: >
    execute_methodology is deterministic thought-step APPLICATION (pattern-matched templates in
    _apply_thought_step), not LLM cognition and not real-world action. Disclosed as such; must not
    be mistaken for methodology execution of record (SeedFlow's).
  evidence_state: DERIVED           # rules EXPLICIT in prose; enforcement wiring not evidenced
  creator_review_required: true
```

## 13 · Capabilities — `NORMALIZED` (from HARNESS_06 §13 + css_registry.py methods)

```yaml
capabilities:   # capability -> providing method/component; normalized into a registry
  - {capability: load_and_parse_corpus,        provider: CSSRegistry.load / _parse_skill_file,          evidence_state: EXPLICIT}
  - {capability: multi_index,                  provider: CSSRegistry._index_record (6 indices),         evidence_state: EXPLICIT}
  - {capability: retrieve_by_id,               provider: CSSRegistry.get_by_id,                          evidence_state: EXPLICIT}
  - {capability: retrieve_methodologies,       provider: CSSRegistry.find_methodologies,                 evidence_state: EXPLICIT}
  - {capability: retrieve_personas,            provider: CSSRegistry.find_personas,                      evidence_state: EXPLICIT}
  - {capability: retrieve_by_activation_trigger, provider: CSSRegistry.find_by_activation_trigger,       evidence_state: EXPLICIT}
  - {capability: score_methodology_intent,     provider: CSSRegistry.score_methodology_for_intent,       evidence_state: EXPLICIT}
  - {capability: score_persona_intent,         provider: CSSRegistry.score_persona_for_intent,           evidence_state: EXPLICIT}
  - {capability: select_methodologies_by_intent, provider: CSSRegistry.select_methodologies_by_intent,   evidence_state: EXPLICIT}
  - {capability: select_personas_by_intent,    provider: CSSRegistry.select_personas_by_intent,          evidence_state: EXPLICIT}
  - {capability: semantic_blend,               provider: SemanticIndex (attach_semantic_index/_blended), evidence_state: EXPLICIT}
  - {capability: execute_methodology_deterministic, provider: CSSRegistry.execute_methodology(_chain),   evidence_state: EXPLICIT}
  - {capability: report_health,                provider: CSSRegistry.health_report,                       evidence_state: EXPLICIT}
  not_capable_of: [extract DNA, couple expert-types, activate personas (PACE), plan, execute real-world actions,
                   deep-profile-aware scoring (14-point profiles UNWIRED — §27)]
  no_fabrication_rule: no candidate above threshold -> return empty/degraded honestly; never fabricate a candidate
```

## 14 · Participants — `EXPLICIT` (HARNESS_06 §14)

```yaml
participants:
  sovereignty: load/index/score/execute run with NO LLM (sovereign)
  semantic_layer: SemanticIndex uses local LSA (numpy/scipy, deterministic, offline) by default;
                  optional local-neural backend (fastembed BAAI/bge-small-en-v1.5) if weights load,
                  else honest logged LSA fallback — never a silent downgrade claim
  llm_participation: none required; the registry is not an LLM placement point
  participants_layer_status: MISSING / not-applicable (no governed cognitive participant inside this harness)
  evidence_state: EXPLICIT
```

## 15 · Events — `NORMALIZED` (new Event Registry; HARNESS_06 §15 lists emissions, no bus)

```yaml
event_topology:   # normalized from method behavior; NO event bus exists in code (MISSING)
  events:
    - event_id: css.registry.loaded
      producer: CSSRegistry.load
      consumers: [caller/health monitor]
      durable: false
      ordering_requirement: load precedes any query
      replay_policy: re-run load()
      evidence_state: DERIVED
    - event_id: css.registry.indexed
      producer: CSSRegistry._index_record
      consumers: [internal indices]
      durable: false
      evidence_state: DERIVED
    - event_id: css.candidates.scored
      producer: CSSRegistry.select_*_by_intent
      consumers: [SeedLink, PersonaSwarm]
      durable: false
      ordering_requirement: after load; scoring deterministic per (request, corpus, semantic-attach state)
      replay_policy: recomputed on call (not persisted here)
      evidence_state: DERIVED
    - event_id: css.methodology.executed
      producer: CSSRegistry.execute_methodology(_chain)
      consumers: [caller]
      durable: false
      evidence_state: DERIVED
    - event_id: css.semantic_index.attached
      producer: CSSRegistry.attach_semantic_index
      consumers: [selection methods]
      durable: false
      evidence_state: DERIVED
  bus_status: MISSING — no event bus; "events" are method-return/log boundaries only
  registry_status: MISSING as a first-class artifact in the source; normalized here
  creator_review_required: true
```

## 16 · Artifacts — `EXPLICIT / DERIVED` (HARNESS_06 §16)

```yaml
artifacts:
  produced: [SkillRecord, scored candidate list, methodology-execution result dict, persona lens dict, health_report]
  owned_persistent_artifacts: none (the registry serves; it does not persist mission artifacts)
  downstream: SeedLink persists a selection as ArtifactKind.METHODOLOGY_SELECTION (EXPLICIT prose; code_binding MISSING here)
  immutability: SkillRecord is a frozen dataclass
  evidence_state: EXPLICIT
```

## 17 · Memory — `EXPLICIT / DERIVED` (HARNESS_06 §17)

```yaml
memory:
  banks_as_long_term_storage: the .skill banks + manifests ARE the durable knowledge store
  registry_role: reads/serves; keeps no per-mission memory
  regenerative_writeback: System B (ACES RM / DataCraft) writes approved/indexed assets back into the banks; registry then serves the enriched banks
  prohibited: runtime mutation of banks outside the sanctioned writeback path
  evidence_state: DERIVED           # banks-as-storage EXPLICIT; writeback pathway DERIVED
  creator_review_required: true
```

## 18 · Regenerative Intelligence — `DERIVED` (HARNESS_06 §18; Master Doc §15)

```yaml
regenerative_intelligence:
  role: SINK + SOURCE for System B — ACES RM/DataCraft refine/expand and index new intelligence
        back into these banks; the registry serves the enriched banks to SeedLink
  registry_may_not: [perform SRT-1 reflection, ACES RM refinement, DataCraft construction, decide admission]
  writeback_lineage: should attach provenance on index-back (unconfirmed — §29 CSR-U4)
  evidence_state: DERIVED
  creator_review_required: true
```

## 19 · External Interactions — `EXPLICIT` (HARNESS_06 §19)

```yaml
external_interactions:
  at_runtime: none — banks are on-disk and sovereign; no network calls
  neural_backend_caveat: >
    the OPTIONAL neural SemanticIndex backend needs local model weights; in network-blocked
    environments it is unavailable and falls back to LSA (offline) with a logged notice
  bank_authoring_expansion: an offline System-B concern (not a runtime interaction)
  evidence_state: EXPLICIT
```

## 20 · Execution — `EXPLICIT` (HARNESS_06 §20)

```yaml
execution:
  only_execution: deterministic methodology thought-step application (execute_methodology) — cognition-support, NOT real-world action
  world_actions: none
  boundary: methodology execution OF RECORD belongs to SeedFlow; this is a sovereign no-LLM reasoning aid
  evidence_state: EXPLICIT
```

## 21 · Failure — `EXPLICIT / DERIVED` (HARNESS_06 §21)

```yaml
failure:
  modes:
    - bank/dir missing or unparseable -> logged warning, record skipped (load counts failed), continue
    - no candidate above min_score -> return empty list honestly (no fabricated candidate)
    - semantic index unavailable (neural) -> honest LSA fallback with logged notice
    - unknown skill_id in execute_methodology -> {"executed": false, "error": ...}
    - non-methodology passed to execute_methodology -> {"executed": false, "error": ...}
  downstream: SeedLink then refuses or escalates on empty/degraded candidates (S2 fail)
  invariant: never fabricate a candidate to satisfy a query
  evidence_state: EXPLICIT           # honest-empty EXPLICIT (code); downstream S2 handling DERIVED
```

## 22 · Obligations & Quiescence — `NORMALIZED` (from HARNESS_06 §22 + code)

```yaml
obligations:
  blocking_obligations:              # must hold before candidates may be served as authoritative-to-SeedLink
    - corpus_loaded_truthfully_from_disk
    - indices_built_across_all_dimensions
    - scoring_run_without_popularity_or_keyword_shortcut
    - semantic_blend_state_disclosed (attached vs lexical-only)
    - empty_result_returned_honestly_when_no_candidate_clears_threshold
  non_blocking_obligations:
    - counts_stats_kept_accurate_to_banks   # CURRENTLY UNMET: manifest drift (510/1078) vs corpus (511/1069)
    - serve_regenerated_assets_after_System_B_writeback
    - deep_profile_wiring (aspirational — §27; currently UNMET)
  quiescence_condition: registry loaded + query answered (or honest empty returned); no per-mission state retained
  completion_note: candidate scoring is complete when ranked list (possibly empty) is returned; it is NOT a coupling decision
  evidence_state: DERIVED
  creator_review_required: true
```

## 23 · Security — `DERIVED` (HARNESS_06 §23)

```yaml
security:
  posture: read-mostly on-disk banks beneath Governance / Sovereign Defense
  guarded_surface: the writeback path (System B) is the write surface to protect
  runtime_writes: none from this harness
  evidence_state: DERIVED
  creator_review_required: true
```

## 24 · Provenance — `EXPLICIT / DERIVED` (HARNESS_06 §24)

```yaml
provenance:
  per_record: each SkillRecord carries source fields (origin, file_path, intelligence_amplification)
              + cognitive_contract (persona); execute_methodology emits a provenance block
              (origin, intelligence_amplification, activation_triggers)
  writeback_lineage: regenerated assets SHOULD carry lineage on index-back (unconfirmed — CSR-U4)
  evidence_state: EXPLICIT           # record provenance EXPLICIT; writeback lineage DERIVED
  creator_review_required: true
```

## 25 · Observability — `NORMALIZED` (from HARNESS_06 §25 + health_report)

```yaml
observability:
  health_report_fields:              # CSSRegistry.health_report()
    - loaded (bool)
    - total_skills
    - methodologies: {count, domains, domain_list, complete_4organ, partial}
    - personas: {count, domains, domain_list}
    - phases: per-sf_phase counts
    - complexity_distribution
  properties_available: [total_count, methodology_count, persona_count, is_loaded]
  master_registry_stats: {methodology_domains: 21, expert_domains: 138, SF1: 165, SF2: 219, SF3: 127}
  metrics: MISSING            # no canonical operational metrics spec
  traces: MISSING             # no trace spec
  logging: standard python logging (load counts, semantic backend, fallback notices)
  evidence_state: DERIVED
  creator_review_required: true
```

## 26 · Relationships — `EXPLICIT` (HARNESS_06 §26)

```yaml
relationships:
  primary_consumer: SeedLink (S2)
  other_consumers: [PersonaSwarm (S3) — persona records, SRT-1 — monitoring]
  writeback_producers: [System B / ACES RM + DataCraft]
  topology_note: LATERAL source (not in the S-state line)
  allowed_calls: [SeedLink -> CSS Registry (read/query)]      # Canonical Schema §VIII: ALLOWED
  prohibited_calls: [SeedLink -> CSS Registry mutation]        # Canonical Schema §VIII: PROHIBITED
  evidence_state: EXPLICIT
```

## 27 · Verification — `EXPLICIT` (HARNESS_06 §27; repo evidence)

```yaml
verification:
  verified_behavior:
    - CSSRegistry loads the on-disk banks and indexes SkillRecords
    - score_methodology_for_intent / score_persona_for_intent run against real records
    - select_*_by_intent produce ranked candidate lists
    - SemanticIndex attaches and blends (LSA default; neural optional)
    - execute_methodology runs deterministic thought-steps; execute_methodology_chain feeds context forward
  honest_gap_deep_profiles:         # the keystone gap
    finding: >
      Registry selection rests on SHALLOW SkillRecord fields + lexical/semantic match, NOT the deep
      14-point MethodologyProfile. The 14-point profile (methodology_bank/methodology_profile.py)
      and the ExpandedMethodologyProfile fields (compatible_expert_types, problem_types, ...) live in
      a SEPARATE bank and are NOT imported by css_registry.py (verified: no methodology_bank import).
      The deep intelligence EXISTS but is UNWIRED into scoring.
    evidence_state: EXPLICIT
    note: >
      HARNESS_06 §27 also cites "compatible_expert_types/problem_types empty across ~517 entries,
      module_alignment populated 482/517" — those figures pertain to the methodology_bank profile
      layer (populate_profiles.py speaks of a 510-methodology bank), not the registry manifests;
      exact figures are AMBIGUOUS and left for creator confirmation. Same coupling-depth gap flagged
      in HARNESS_07 §27.
  cross_harness_shared_gap: HARNESS_07 §29.3 (SeedLink coupling depth)
  test_code_binding: intelligence_banks/methodology_bank has tests/test_methodology_enrichment.py,
                     tests/test_methodology_profile_adapter.py (profile layer — NOT registry scoring)
  evidence_state: EXPLICIT
```

## 28 · Implementation — `GROUNDED IN CODE` (Completion Gate)

```yaml
implementation:
  repositories: [scia_isolated]
  mapped_code:
    - path: intelligence_banks/cognitive_skills/registry/css_registry.py
      symbols: [CSSRegistry, SkillRecord, _parse_skill_file, _apply_thought_step, _index_record,
                get_by_id, find_methodologies, find_personas, find_by_activation_trigger,
                score_methodology_for_intent, score_persona_for_intent,
                select_methodologies_by_intent, select_personas_by_intent,
                attach_semantic_index, _blended (_SEMANTIC_BLEND_WEIGHT=30.0),
                execute_methodology, execute_methodology_chain, activate_persona,
                health_report, get_css_registry (singleton), reset_css_registry]
    - path: intelligence_banks/cognitive_skills/registry/semantic_index.py
      symbols: [SemanticIndex, skill_document, _tokenize, _build_lsa, _build_neural,
                _expand_terms (corpus co-occurrence expansion), embed_query,
                similarity, text_similarity, search, defining_terms, determine_domains]
      backends: {default: lsa (numpy/scipy, offline, deterministic), optional: neural (fastembed BAAI/bge-small-en-v1.5)}
  banks_on_disk:
    - {path: intelligence_banks/cognitive_skills/methodology_skills/**/*.skill, count: 511}   # loaded corpus
    - {path: intelligence_banks/cognitive_skills/persona_skills/**/*.skill,     count: 1069}  # loaded corpus
    - {path: registry/methodology_registry.json, total_field: 510, records: 510}   # MANIFEST — diverges from corpus
    - {path: registry/expert_registry.json,      total_field: 1078, records: 1078} # MANIFEST — diverges from corpus
    - {path: registry/contract_registry.json,    total: 3}   # SRT-1 contracts only (Repo Sandbox/ChangeProposal/FileCell)
    - {path: registry/master_registry.json,      stats: {methodology: 511, expert: 1069, persona: 1069, contract: 3}, pipeline_stages: 7}
  external_deep_profile_layer_present_but_unwired:
    - intelligence_banks/methodology_bank/methodology_profile.py            # 14-point (14 sections + container)
    - intelligence_banks/methodology_bank/universal_profile/expanded_methodology_profile.py   # compatible_expert_types/problem_types
    - intelligence_banks/methodology_bank/{populate_profiles.py, module_align.py, profile_to_skill.py, profile_to_dna.py}
  mapped_contracts: []      # `registry` realized as return types; no typed contract layer
  count_discrepancy: CONFLICTING (see §05) — corpus 511/1069 vs manifests 510/1078 vs docstrings 1580/1588
  implementation_status: SUBSTANTIVE + WIRED (SeedLink consults it live); scoring DEPTH SHALLOW (14-point profiles unwired)
  constitutional_compliance_status: >
    serves as a sovereign source; honors "not a keyword matcher" only PARTIALLY until deep profiles
    are wired into scoring (semantic blend mitigates but does not close the gap)
  evidence_state: EXPLICIT       # code paths/symbols directly verified this session
```

## 29 · Unresolved — `FULL` (Completion Gate + Evidence)

```yaml
unresolved:
  - {id: CSR-U1, scope: SYSTEM,   field: harness_vs_source_status, evidence_state: AMBIGUOUS, clarification_required: true, blocks_completion: false,
     note: "Canonical Schema §VI frames CSS as a SOURCE; §XXVIII admits it as a HARNESS. Serialized as harness per §XXVIII; creator call."}
  - {id: CSR-U2, scope: SYSTEM,   field: authoritative_corpus_counts, evidence_state: CONFLICTING, clarification_required: true, blocks_completion: true,
     note: "corpus .skill 511/1069 (=1580) vs manifests 510/1078 vs docstrings 1580 & 1588 vs bank 510. Manifests are stale; reconcile + fix."}
  - {id: CSR-U3, scope: COMPONENT, field: deep_14point_profile_wiring, evidence_state: EXPLICIT, resolved: false, clarification_required: false, blocks_completion: true,
     note: "14-point + expanded profiles (compatible_expert_types/problem_types) exist in methodology_bank but are NOT imported by css_registry scoring. Wire them so selection uses the built intelligence. Shared with HARNESS_07 §29.3."}
  - {id: CSR-U4, scope: STATE,    field: writeback_lineage, evidence_state: DERIVED, clarification_required: true,
     note: "Confirm System-B regeneration attaches provenance when indexing assets back into the banks."}
  - {id: CSR-U5, scope: CONTRACT, field: formal_registry_contract, evidence_state: MISSING, clarification_required: true,
     note: "`registry` seam contract exists only as return types; no typed contract layer. contract_registry.json holds unrelated SRT-1 contracts."}
  - {id: CSR-U6, scope: HARNESS,  field: event_registry_and_bus, evidence_state: MISSING, clarification_required: true,
     note: "No event bus; events normalized from method boundaries only."}
  - {id: CSR-U7, scope: HARNESS,  field: obligations_quiescence_registry, evidence_state: DERIVED, clarification_required: true}
  - {id: CSR-U8, scope: HARNESS,  field: observability_metrics_traces, evidence_state: MISSING, clarification_required: true}
  - {id: CSR-U9, scope: SYSTEM,   field: deep_authority_spec, evidence_state: MISSING, clarification_required: true, blocks_completion: true,
     note: "No CSS_REGISTRY_HARNESS_AUTHORITY_SPECIFICATION.md exists; this 00–30 is a candidate normalization pending the creator's deep authority spec."}
```

## 30 · Completion Gate — `CANDIDATE — 00–30 NORMALIZED; DEEP AUTHORITY PENDING`

```yaml
completion_gate:
  substantive_definition: MODERATE — real code substantiates the harness; prose source is a candidate reconstruction, not an authority spec
  canonical_00_30_serialization: DONE (this document, candidate)
  architectural_invention_required: NONE
  newly_normalized_here: [13 capabilities, 15 events, 22 obligations/quiescence, 25 observability,
                          per-assertion evidence classification]
  grounded_in_code: [css_registry.py, semantic_index.py, the four registry JSONs, on-disk .skill counts,
                     methodology_bank profile layer (as unwired external evidence)]
  blocking_for_full_completion:
    - deep AUTHORITY spec from creator (CSR-U9)
    - authoritative count reconciliation + manifest fix (CSR-U2)
    - deep 14-point profile wiring into scoring (CSR-U3)
    - creator call on harness-vs-source status (CSR-U1)
    - creator admission of DERIVED normalizations (CSR-U6, CSR-U7, CSR-U8) + writeback lineage/contract (CSR-U4, CSR-U5)
  status: CANDIDATE — awaiting creator authority admission (Canonical Schema §XIX)
```

---

## Evidence Model — applied assertion-by-assertion (Canonical Schema §XVIII)

> Only assertions that are implicit, derived, conflicting, or unresolved are itemized; every
> dimension marked `EXPLICIT` above is stated in HARNESS_06 or verified directly in code and
> carries that status inline.

```yaml
assertions:
  - {assertion_id: CSR-A1, field: identity.classification_as_harness, value: "CSS Registry treated as a harness", evidence_state: AMBIGUOUS, evidence: ["Canonical Schema §XXVIII (harness)", "Canonical Schema §VI + HARNESS_06 §00 (source)"], reasoning_basis: "resolved to HARNESS per §XXVIII + task directive", creator_review_required: true}
  - {assertion_id: CSR-A2, field: outputs.count_conflict, value: "corpus 511/1069 vs manifests 510/1078 vs docstrings 1580/1588", evidence_state: CONFLICTING, evidence: ["on-disk .skill counts 511/1069", "master_registry.json 511/1069", "methodology_registry.json total 510", "expert_registry.json total 1078", "css_registry.py docstring '1,588'/'1,580'", "populate_profiles.py '510'"], creator_review_required: true}
  - {assertion_id: CSR-A3, field: verification.deep_profile_wiring, value: "14-point + expanded profiles NOT imported by css_registry scoring", evidence_state: EXPLICIT, evidence: ["grep: css_registry.py has no methodology_bank/profile import", "methodology_profile.py + expanded_methodology_profile.py live in methodology_bank"]}
  - {assertion_id: CSR-A4, field: components.deep_profile_field_location, value: "compatible_expert_types/problem_types in universal_profile/expanded_methodology_profile.py", evidence_state: EXPLICIT, evidence: ["expanded_methodology_profile.py L43/L86/L92"]}
  - {assertion_id: CSR-A5, field: processing.semantic_blend_weight, value: 30.0, evidence_state: EXPLICIT, evidence: ["css_registry.py _SEMANTIC_BLEND_WEIGHT = 30.0"]}
  - {assertion_id: CSR-A6, field: participants.semantic_backends, value: "LSA default (offline), neural optional (fastembed) with honest fallback", evidence_state: EXPLICIT, evidence: ["semantic_index.py _resolve_backend / docstring"]}
  - {assertion_id: CSR-A7, field: contracts.formal_typed_layer, value: null, evidence_state: MISSING, evidence: ["contract_registry.json = 3 SRT-1 contracts only"], creator_review_required: true}
  - {assertion_id: CSR-A8, field: event_topology.registry, value: "normalized 5-event set; no bus", evidence_state: DERIVED, reasoning_basis: "method boundaries structured; no event bus in code", creator_review_required: true}
  - {assertion_id: CSR-A9, field: obligations.registry, value: "normalized blocking/non-blocking/quiescence", evidence_state: DERIVED, reasoning_basis: "obligations present in HARNESS_06 §22 + code behavior; formalized here", creator_review_required: true}
  - {assertion_id: CSR-A10, field: observability.metrics_traces, value: null, evidence_state: MISSING, creator_review_required: true}
  - {assertion_id: CSR-A11, field: capabilities.registry, value: "13-capability registry with providers", evidence_state: EXPLICIT, reasoning_basis: "each capability maps to a verified css_registry.py method", note: "registry FRAMING is DERIVED; capabilities themselves EXPLICIT"}
  - {assertion_id: CSR-A12, field: memory.writeback_pathway, value: "System B writes approved assets back into banks", evidence_state: DERIVED, reasoning_basis: "HARNESS_06 §17/§18 prose; not evidenced in css_registry.py", creator_review_required: true}
  - {assertion_id: CSR-A13, field: cross_harness_systems.master_coordination, value: null, evidence_state: MISSING, creator_review_required: true}
  - {assertion_id: CSR-A14, field: blueprint.deep_authority_spec, value: PENDING, evidence_state: MISSING, reasoning_basis: "no CSS authority spec exists (unlike Governance SCIA-AUTH-H01)", creator_review_required: true}
```
```yaml
authority_admission:      # Canonical Schema §XIX — boundary between inferred and accepted
  candidate_state: true
  review_required: true
  reviewed_by: null
  accepted_assertions: []
  rejected_assertions: []
  modified_assertions: []
  unresolved_assertions: [CSR-U1, CSR-U2, CSR-U3, CSR-U4, CSR-U5, CSR-U6, CSR-U7, CSR-U8, CSR-U9]
  authoritative_version: null
  admitted_at: null
```
