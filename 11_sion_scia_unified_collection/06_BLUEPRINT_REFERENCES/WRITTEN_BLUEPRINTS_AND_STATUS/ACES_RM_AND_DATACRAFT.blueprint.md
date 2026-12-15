# ACES RM + DataCraft — Cognitive Blueprint

**Authoritative source:** founder-supplied *Canonical Developer Architecture
Description* — `sources/ACES_RM_and_DataCraft__Canonical_Developer_Architecture.pdf`
(2026-07-10). This Cognitive Blueprint is a **faithful conversion of that source**;
it invents nothing. Per founder directive it **supersedes the earlier
`constitution/blueprints/ACES RM AND DATACRAFT.webp`** for this organ (that image's
description was declared inaccurate).

**Status:** **RATIFIED (founder, 2026-07-10)** · registered in
`COGNITIVE_BLUEPRINT_REGISTRY.md` · supersedes `../blueprints/ACES RM AND
DATACRAFT.webp`. Design-only; no code changed.

**CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

**Founder-confirmed framing (2026-07-10):** ACES RM + DataCraft are **not generic
processing modules** — they are a **coordinated alternative-to-fine-tuning
intelligence pipeline.** ACES RM performs canonical structuring; DataCraft performs
regeneration **and synthetic expansion**. Any description that treats ACES RM as the
expansion engine, or DataCraft as a simple simulator, is architecturally wrong and
must not survive in authoritative documentation or production code. Confirmed
end-to-end sequence:

```
Raw or accumulated intelligence
  ↓ Full Seed-Class Intelligence processing
  ↓ ACES RM canonical structuring
  ↓ DataCraft regeneration and synthetic expansion
  ↓ SRT-1 reflection, drift detection, and candidate evaluation
  ↓ Governed memory / dataset / inference-time intelligence assets
  ↓ Reusable by any LLM without model-weight fine-tuning
```

---

## 1. Identity & core definition

ACES RM and DataCraft are the **regenerative knowledge-processing pair** of SCIA.
They work together but are **not the same module**. Division of responsibility:

- **ACES RM = structures intelligence** (creates the strong, canonical,
  machine-usable format).
- **DataCraft = regenerates intelligence from that structure** (new datasets,
  variations, simulations, benchmarks, and other reusable intelligence assets).

They operate **downstream of the complete Seed-Class cognitive process.** Neither
replaces SeedFlow; neither accepts unprocessed external knowledge directly into the
trusted ecosystem; neither fine-tunes the attached LLM.

## 2. Foundational doctrine

> Nothing external enters the trusted Seed-Class intelligence ecosystem without
> first passing through the Seed-Class Intelligence Architecture.

External data/documents/datasets/model-outputs/knowledge-bases/API-results/human
contributions/enterprise info must first traverse the required SCIA path:

```
External Data/Knowledge → SION Intake / SeedPacket → SeedFlow P1 → P2 → P3 →
SeedLink / Intelligence Assembly → Methodology & Persona Application →
Validation & Reflection → Validated Seed-Class Intelligence → ACES RM → DataCraft
```

By the time information reaches ACES RM it is already understood, classified,
methodologically processed, validated, and represented as Seed-Class Intelligence.

## 3. ACES RM

**Purpose:** the canonical intelligence **structuring and formatting engine.** Takes
validated intelligence and converts it into a stable, structured, reusable form any
compatible LLM/subsystem/persona/methodology/execution process can use **without
fine-tuning.** It improves the *structure* of intelligence, not the model weights.

**Is NOT:** the initial intake gate · a raw-data acceptance layer · a replacement
for SeedFlow · the primary ethical validator · the methodology selector · the
persona selector · a generic vector database · a simple file converter · a
fine-tuning engine. (It may perform technical integrity checks, but does not decide
whether external knowledge is aligned enough to enter SCIA — that is upstream.)

**Inputs:** any intelligence source that has already completed SCIA processing
(external datasets/docs/APIs/model outputs after processing) **and** internally
generated validated SCIA intelligence (methodologies, execution records, persona
definitions/performance, skills, SeedFlow outputs, ExecutionGraph traces, tool
results, SRT-1 reflections, MCO correction events, mission outcomes, failure/success
patterns, Seed Signatures, lineage).

**Processing responsibilities:**
1. **Canonical formatting** — standard SCIA representation supporting stable IDs,
   source/lineage refs, version, domain classification, methodology/persona/skill
   associations, semantic relationships, execution context, confidence, temporal
   metadata, validation status, usage constraints; portable across LLMs.
2. **Structural normalization** — resolve field-name/format/schema/terminology/
   granularity/metadata/relationship/organization differences **without erasing
   meaningful differences**; preserve source meaning and provenance.
3. **Knowledge decomposition** — break large inputs into reusable cognitive units
   (facts, claims, procedures, principles, decision rules, methodologies, skills,
   patterns, examples, constraints, exceptions, outcomes, failure modes,
   relationships) **with preserved context** (not arbitrary chunking).
4. **Relationship mapping** — encode `depends on · derived from · contradicts ·
   supports · extends · requires · applies to · validated by · executed by ·
   produced by · supersedes · related to` so intelligence is retrievable by
   relationship, not just text similarity.
5. **Methodology & persona association** — record which methodologies shaped it,
   which personas contributed, which SeedFlow phase produced each part, which
   ExecutionGraph node generated it, which tools/validations applied.
6. **Provenance preservation** — every asset stays linked to original source, Seed
   Signature, Lineage Index record, mission/session, transformation + validation
   history, version lineage. **Never produce untraceable "cleaned" intelligence.**
7. **LLM-agnostic packaging** — assets consumable via open-source/proprietary/local/
   cloud/future models, retrieval systems, persona systems, or deterministic SCIA
   components; remain useful when the attached model changes.

**Crawl / background processing (controlled):** may systematically discover
accessible knowledge sources (files, APIs, repositories, retrieval indexes, explicit
model outputs, authorized interfaces). **It cannot crawl a model's inaccessible
training corpus or latent weights.** The crawler *discovers and queues*; it does
**not** grant trusted status — every discovered source still enters the normal SCIA
path (Discovery → Registration → Seed Signature/Lineage init → SION/SeedFlow →
Methodology/Expert → Validation → ACES RM → DataCraft).

**Outputs:** canonical Seed-Class Intelligence objects — structured knowledge
records, methodology/persona intelligence records, skill objects, execution
templates, reasoning structures, domain datasets, decision-rule objects, validated
scenario records, task blueprints, reusable ExecutionGraph fragments,
DataCraft-ready source packages — **deterministic in schema, traceable, versioned,
portable, reusable, regeneration-ready.**

**Ownership statement (verbatim intent):** ACES RM owns canonical restructuring,
normalization, relationship mapping, provenance preservation, and LLM-agnostic
packaging of validated Seed-Class Intelligence. It does **not** own initial
ingestion approval, SeedFlow cognition, methodology/persona selection, long-term
storage, synthetic generation, or autonomous activation of new intelligence.

## 4. DataCraft

**Purpose:** the intelligence **regeneration and dataset-creation engine.** Receives
strong, structured intelligence from ACES RM and uses that structure to create new
Seed-Class Intelligence assets. Its power **depends on the structural strength of
ACES RM's output** (weak structure → weak regeneration).

**Is NOT:** a random text generator · an unrestricted synthetic-data engine · a
replacement for ACES RM · the initial source validator · a methodology/persona
selector · an autonomous authority for modifying the canonical intelligence banks.
It generates from governed source structures; it does not decide by itself that a
generated asset is canonical.

**Inputs:** structured packages from ACES RM (each with schema version, source
lineage, Seed Signature, domain tags, usage constraints, validation status,
generation permissions, quality requirements).

**Processing responsibilities:**
1. **Synthetic dataset generation** — training/evaluation/testing/scenario/
   benchmark/edge-case/counterexample/balanced/domain-specific/cross-domain datasets
   (tied to originating structures).
2. **Dataset expansion** — controlled variation, scenario diversification,
   difficulty scaling, demographic/contextual variation, domain transfer, exception
   generation, failure-case generation (preserving the governing logic).
3. **Knowledge regeneration** — regenerate knowledge into other useful forms (policy
   → implementation scenarios → decision examples → failure cases → evaluation
   questions → training records → execution templates), staying linked to source.
4. **Methodology-based dataset creation** — demonstrate how/when a methodology is
   applied or not, successful/conflicting combinations, misuse patterns, domain
   adaptations, outcomes → for methodology testing/benchmarking/training and
   selection-engine improvement.
5. **Persona-based dataset creation** — domain-reasoning examples, consultation,
   collaboration scenarios, red-team challenges, expert-disagreement cases,
   skill-development examples (candidate intelligence for governed review; must not
   silently redefine a persona).
6. **Skill regeneration** — practice examples, assessment items, execution
   scenarios, competency tests, compound-skill combinations, difficulty levels,
   missing-skill candidates.
7. **ExecutionGraph regeneration** — from success/failure traces: reusable workflow
   templates, alternative/recovery paths, stress-test graphs, optimized sequences,
   failure simulations (testable candidates, not a replacement for the
   authoritative ExecutionGraph).
8. **Cross-domain synthesis** — combine validated structures across domains
   (preserving source boundaries, conflicts, cultural constraints, domain
   limitations, lineage).

**Ownership statement (verbatim intent):** DataCraft owns governed regeneration,
synthesis, expansion, simulation, benchmarking, and dataset creation on canonical
intelligence produced by ACES RM. It does **not** own raw external ingestion,
cognitive validation, memory persistence, live methodology/persona selection, or
unilateral modification of SCIA's canonical intelligence banks.

## 5. The pair as one coordinated unit + regenerative loop

```
Validated Seed-Class Intelligence → ACES RM → Canonical Structured Intelligence →
DataCraft → Regenerated Intelligence Assets
```

Full loop: `External/Internal Knowledge → Full SCIA Processing → Validated SCI →
SRT-1 Reflection & Qualification → ACES RM Structuring → DataCraft Regeneration →
Generated Candidate Assets → Validation & Human/Governance Review →
Regenerative Memory → SeedLink / CSS Registry Availability → Future Missions.`

**Not every generated asset auto-enters the live banks.** Generated-asset states:
`GENERATED → VALIDATING → REVIEW_REQUIRED → APPROVED → INDEXED → ACTIVE`
(rejected/low-confidence → archived or discarded).

**Internal SCIA regeneration** (emergent capability): ACES RM/DataCraft can process
SCIA's own intelligence — all **510 methodologies**, all expert personas, all
skills, successful/failed ExecutionGraphs, MCO interventions, SRT-1 reflections,
SeedFlow outcomes, tool performance, mission results — to produce
methodology-combination datasets, persona-methodology compatibility maps,
missing-skill candidates, collaboration patterns, recovery templates, benchmark
suites, cross-domain packages.

## 6. Relationships (connected organs)

- **SeedFlow** — owns cognitive transformation (what input means, how transformed/
  validated). ACES RM structures the validated result; DataCraft regenerates.
  `SeedFlow = cognitive transformation · ACES RM = canonical structuring · DataCraft
  = regeneration.`
- **SeedLink** — owns intelligence assembly/selection. ACES RM/DataCraft supply
  approved, indexed assets; a generated asset becomes SeedLink-selectable **only
  after** required review + registry controls. They do not own live mission selection.
- **SRT-1** — determines what experience is worth preserving/regenerating; ACES RM
  structures the qualified intelligence; DataCraft expands it. SRT-1 does not format
  the final dataset; ACES RM does not decide which lesson matters; DataCraft does not
  reflect.
- **Reflex Memory** — short-lived operational state (active jobs, transformation/
  generation state, intermediate validation). **Regenerative Memory** — durable
  repository (approved structured intelligence, approved datasets, reusable
  templates, validated modules, version histories, regeneration lineage). ACES RM/
  DataCraft are **processors, not the memory store.**
- **Lineage Index + Seed Signature** — every ACES RM transformation and DataCraft
  generation records full lineage; each significant artifact carries a Seed
  Signature. The Lineage Index can answer "what source/methodology/persona/mission/
  transformation/generation-config created this, and who approved activation."

## 7. Human-in-the-loop

Human/governance approval required before DataCraft-generated assets can: modify the
canonical methodology bank, modify persona definitions, become a permanent skill,
alter ethical/cultural doctrine, influence autonomous execution policy, replace a
validated dataset, or become active enterprise knowledge. DataCraft may generate
candidates automatically; it must not autonomously legislate canonical intelligence.

## 8. Engineering contracts (from the source)

`ValidatedIntelligencePackage` (package_id, seed_signature_id, lineage_id,
source_type, source_ids, domain_tags, methodology_ids, persona_ids,
validation_status, content, metadata) · `CanonicalIntelligenceObject` (object_id,
object_type, schema_version, canonical_content, relationships, source_package_id,
seed_signature_id, lineage_id, created_at) · `ACESRMJob` (job_id, input_package_id,
transformation_profile, requested_outputs, approval_chain_id, status, created_at,
expires_at) · `DataCraftSpecification` (specification_id, source_object_ids,
generation_type, target_domain, target_count, constraints, quality_thresholds,
cultural_requirements, human_review_required) · `GeneratedIntelligenceAsset`
(asset_id, asset_type, source_object_ids, content, quality_scores,
validation_status, activation_status, seed_signature_id, lineage_id, created_at) ·
`RegenerationBatch` (batch_id, specification_id, generated_asset_ids,
accepted_asset_ids, rejected_asset_ids, review_status, completed_at).

## 9. Suggested runtime pipeline (16 steps, from the source)

Source discovered/submitted → SION SeedPacket → SeedFlow P1 → P2 → P3 → SeedLink
supplies methodologies/skills/personas → SCIA produces validated intelligence →
SRT-1 identifies reusable value → ACES RM accepts validated package → ACES RM
produces canonical objects → DataCraft receives approved canonical objects →
DataCraft generates candidate assets → validation & governance review → approved
assets → Regenerative Memory → approved selectable assets indexed into SeedLink/CSS
Registry → Lineage Index records the entire chain.

## 10. Current repository reality (from the source — unresolved, NOT this phase)

The audited repo does **not** yet implement this end-to-end lifecycle: ACES RM
exists but has no production callers; DataCraft is tested in isolation, not called
by the mission pipeline; post-runtime regeneration creates labels/result dicts but
submits no real jobs into ACES RM / invokes DataCraft; several ACES RM extractors
are placeholders; parts of DataCraft cannot import (unresolved deps/paths); there is
no governed activation path from generated assets into the methodology/persona/skill
registries. **The architecture exists; parts of both modules exist; the integration
does not yet exist.** Current code must not be represented as a working regenerative
loop. (Corrective wiring is out of scope for the comprehension phase.)
