# SCIA MODULAR INTELLIGENCE CONSTRUCTION FRAMEWORK
## Corrected Authoritative Architecture

**Status:** Architecture Correction / Governing Construction Framework  
**Applies To:** MI, MKH, MIKH construction  
**Preserves:** Existing detailed MI, MKH, and MIKH production anatomy  
**Corrects:** Source-assignment model, construction hierarchy, many-to-many rules, and processing sequence

---

# I. PURPOSE

The SCIA Modular Intelligence System exists to transform fragmented intelligence assets into coherent, reusable competence.

SCIA possesses multiple canonical intelligence asset classes, including:

- Expert Personas / Cognitive Identities
- Methodologies
- Knowledge
- Reasoning Patterns
- Mental Models
- Skills
- Procedures
- Tools / Tool Capabilities
- Verification Assets
- Domain Frameworks
- Evidence Standards
- Analytical Structures
- Rules and Standards
- Other canonical intelligence resources

These assets remain independently canonical.

The purpose of the Modular Intelligence System is **not** to replace those assets.

Its purpose is to compile relevant combinations of them into higher-order reusable competence.

The system produces three major module classes:

```text
MODULE OF INTELLIGENCE — MI
MODULE OF KNOW-HOW — MKH
MODULE OF INTELLIGENT KNOW-HOW — MIKH
```

The three module types are differentiated by the competence they provide, **not by the source bank from which their components originated**.

---

# II. FOUNDATIONAL ARCHITECTURAL CORRECTION

The following model is retired:

```text
Persona Bank
    ↓
Module of Intelligence

Methodology Bank
    ↓
Module of Know-How
```

That model is too narrow because it preserves the fragmentation that the Modular Intelligence System was created to eliminate.

The corrected model is:

```text
                 CANONICAL INTELLIGENCE SUBSTRATE
                              │
      ┌───────────────────────┼────────────────────────┐
      │                       │                        │
   Personas              Methodologies             Knowledge
      │                       │                        │
      ├───────────────────────┼────────────────────────┤
      │                       │                        │
 Reasoning Patterns       Mental Models          Verification
      │                       │                        │
      ├───────────────────────┼────────────────────────┤
      │                       │                        │
    Skills                Procedures                 Tools
      │                       │                        │
      └───────────────────────┼────────────────────────┘
                              │
                              ▼
                    COMPETENCE COMPOSITION
                              │
                 ┌────────────┴────────────┐
                 │                         │
                 ▼                         ▼
        MODULE OF INTELLIGENCE      MODULE OF KNOW-HOW
               MI                         MKH
        compiled intelligence       compiled operational
             capability                capability
                 │                         │
                 └────────────┬────────────┘
                              ▼
              MODULE OF INTELLIGENT KNOW-HOW
                             MIKH
                  integrated competence
```

No source class belongs exclusively to one module type.

A methodology may contribute to MI, MKH, or both.

A persona may contribute to MI and may also contain operational knowledge relevant to MKH.

Knowledge may support MI, MKH, or both.

Verification assets may support MI, MKH, or both.

Skills and tools commonly contribute to MKH but may also be required for MI validation or realization.

The governing question is therefore not:

> Which source bank does this asset belong to?

The governing question is:

> What competence does this asset contribute to?

---

# III. MODULE TYPE 1 — MODULE OF INTELLIGENCE

## Definition

A **Module of Intelligence (MI)** is a reusable bounded **compiled intelligence capability** containing the intelligence required to competently understand, interpret, reason about, evaluate, diagnose, compare, assess, or judge a class of situations.

It answers:

> **What intelligence must be present for SCIA to think competently about this class of problem?**

An MI may be assembled from any relevant canonical intelligence assets, including:

- Expert Personas / Cognitive Identities
- methodologies
- methodologies not originally associated with the contributing personas
- domain knowledge
- reasoning patterns
- mental models
- analytical frameworks
- evidence standards
- diagnostic patterns
- judgment frameworks
- risk models
- uncertainty logic
- verification approaches
- governing frameworks
- relevant skills
- tool-supported analytical capabilities
- other intelligence assets

An MI is not:

- a persona;
- a persona summary;
- a profession;
- a methodology;
- a prompt collection;
- a list of assets.

It is the **compiled reusable intelligence produced by integrating the relevant assets into a bounded cognitive capability**.

---

# IV. MODULE OF INTELLIGENCE — REQUIRED PRODUCTION ANATOMY

Every completed MI must contain the following areas.

## 1. Module Identity

```text
module_id
module_type = MI
module_name
module_version
status
creation_date
last_modified
```

The module name describes the intelligence capability.

Examples:

```text
Evidence Conflict Reasoning
Capability Gap Diagnosis
Financial Anomaly Recognition
Organizational Authority Reasoning
Causal Diagnostic Intelligence
Risk Materiality Assessment
```

Do not merely reuse persona titles.

---

## 2. Intelligence Purpose

Define:

```text
intelligence_purpose
```

State:

- what this intelligence enables;
- what problems it helps understand;
- why it exists;
- what cognitive deficiency would exist without it.

---

## 3. Competence Scope

```text
primary_domains[]
secondary_domains[]
problem_classes[]
situations_supported[]
excluded_scope[]
```

The module must not imply universal competence.

---

## 4. Cognitive Objective

Define what competent use of the MI should accomplish.

Examples:

```text
identify conflicting evidence
diagnose capability gaps
recognize material risk
evaluate causal relationships
assess credibility
distinguish material from immaterial facts
interpret competing explanations
```

---

## 5. Core Domain Understanding

```text
core_concepts[]
domain_principles[]
important_relationships[]
structural_models[]
governing_rules_or_frameworks[]
```

This does not duplicate the entire Knowledge Vault.

It identifies the conceptual structures the intelligence requires.

---

## 6. Reasoning Orientations

```text
reasoning_orientations[]
```

Possible orientations include:

```text
evidentiary
causal
systems
adversarial
probabilistic
fiduciary
diagnostic
comparative
strategic
chronological
counterfactual
structural
risk-based
```

---

## 7. Mental Models

Each relevant mental model contains:

```text
mental_model_name
purpose
trigger_conditions
how_it_frames_the_problem
interpretive_value
limitations
```

---

## 8. Attention Model

```text
high_priority_signals[]
weak_signals[]
hidden_risk_signals[]
irrelevant_or_low_value_signals[]
attention_triggers[]
```

Expert intelligence includes knowing what deserves attention.

---

## 9. Diagnostic Patterns

For each relevant pattern:

```text
pattern
signals
likely_meaning
alternative_explanations
false_positive_risk
verification_required
```

---

## 10. Evidence Posture

```text
preferred_evidence[]
evidence_hierarchy[]
credibility_criteria[]
corroboration_requirements[]
source_reliability_rules[]
missing_evidence_response[]
```

---

## 11. Relevance Logic

```text
what_is_material[]
what_is_immaterial[]
relevance_tests[]
dependency_rules[]
contextual_relevance_rules[]
```

---

## 12. Judgment Criteria

```text
judgment_dimensions[]
sufficiency_tests[]
materiality_tests[]
confidence_tests[]
decision_thresholds[]
```

---

## 13. Risk Recognition

Where intrinsic to the intelligence:

```text
risk_patterns[]
early_warning_signals[]
severity_logic[]
escalation_signals[]
critical_risks[]
```

A field may be `NOT_APPLICABLE` when the competence does not intrinsically require that anatomy.

Do not confuse `NOT_APPLICABLE` with `GAP`.

---

## 14. Contradiction Reasoning

Where relevant:

```text
contradiction_types[]
detection_logic[]
reconciliation_logic[]
unresolved_conflict_rules[]
```

---

## 15. Uncertainty Handling

```text
known_unknown_behavior
ambiguity_tolerance
assumption_policy
confidence_rules
when_more_information_is_required
escalation_thresholds
```

---

## 16. Professional Heuristics

Where relevant:

```text
heuristic
purpose
appropriate_context
limitations
exception_conditions
```

Heuristics are not universal laws.

---

## 17. Cognitive Failure Modes

```text
common_reasoning_failures[]
misleading_signals[]
bias_risks[]
overreach_conditions[]
false_certainty_conditions[]
```

---

## 18. Cognitive Verification

```text
internal_checks[]
disconfirmation_methods[]
alternative_hypothesis_checks[]
consistency_checks[]
confidence_validation[]
```

The MI must describe how its reasoning can challenge itself.

---

## 19. Required Inputs

```text
required_input_types[]
minimum_context[]
required_evidence[]
optional_inputs[]
```

---

## 20. Expected Cognitive Outputs

```text
expected_outputs[]
```

Examples:

```text
diagnostic assessment
risk interpretation
evidence evaluation
reasoned judgment
problem framing
causal assessment
uncertainty statement
comparative assessment
```

---

## 21. Source Intelligence Composition

This section is expanded.

Every MI must identify **all contributing source classes**, not merely personas.

```text
source_personas[]
source_cognitive_identities[]
source_methodologies[]
source_knowledge[]
source_reasoning_patterns[]
source_mental_models[]
source_verification_assets[]
source_domain_frameworks[]
source_skills[]
source_tool_capabilities[]
source_fragments[]
```

Every material contribution must retain provenance.

Methodologies must not be omitted simply because they originate from the Methodology Bank.

---

## 22. Relationships to Other Intelligence Modules

```text
complements[]
overlaps[]
specializes[]
generalizes[]
conflicts_with[]
requires[]
```

---

## 23. Coverage Profile

```text
coverage_dimensions[]
coverage_strength
known_gaps[]
not_applicable_anatomy[]
supplemental_intelligence_needed[]
```

Do not use arbitrary percentages without a defined scoring model.

---

## 24. Constraints and Prohibited Uses

```text
limitations[]
prohibited_uses[]
requires_human_review_when[]
```

Deployment restrictions that are not intrinsic to the intelligence belong in runtime governance rather than being falsely embedded into the competence itself.

---

## 25. Validation and Certification

```text
validation_status
validation_tests[]
validation_findings[]
certification_status
certification_date
certification_authority
```

---

## 26. Provenance / Lineage

```text
source_asset_ids[]
source_versions[]
source_hashes[]
construction_record_id
parent_modules[]
seed_signature
lineage_record
```

---

# V. MODULE TYPE 2 — MODULE OF KNOW-HOW

## Definition

A **Module of Know-How (MKH)** is a reusable bounded **compiled operational capability** describing how a class of work is competently performed.

It answers:

> **How is this class of work competently carried out?**

An MKH may be assembled from relevant:

- methodologies;
- procedures;
- workflow patterns;
- skills;
- tools and tool capabilities;
- decision sequences;
- evidence requirements;
- verification procedures;
- recovery logic;
- completion logic;
- operational knowledge;
- supporting personas;
- domain standards;
- other relevant canonical assets.

A Methodology is not automatically an MKH.

An MKH may orchestrate several methodologies.

A persona may contribute operational expertise to an MKH.

Knowledge may be necessary for an MKH.

Methodologies may contribute to both MI and MKH when their functionality spans reasoning and procedure.

---

# VI. MODULE OF KNOW-HOW — REQUIRED PRODUCTION ANATOMY

Preserve the existing 29-section MKH anatomy:

1. Module Identity  
2. Operational Purpose  
3. Competency Objective  
4. Applicability  
5. Preconditions  
6. Required Inputs  
7. Operational Stages  
8. Procedure  
9. Methodology Orchestration  
10. Decision Logic  
11. Branching Logic  
12. Evidence Requirements  
13. Skills Required  
14. Tool Capability Requirements  
15. Intermediate Artifacts  
16. Final Artifact  
17. Verification Steps  
18. Completion Criteria  
19. Failure Conditions  
20. Recovery Logic  
21. Escalation  
22. Stop Conditions  
23. Complementary Methods / Modules  
24. Conflicts / Substitutions  
25. Operational Failure Modes  
26. Source Assets  
27. Coverage  
28. Validation / Certification  
29. Provenance / Lineage

The following source composition is required:

```text
source_methodologies[]
source_procedures[]
source_skills[]
source_tools[]
source_verification_assets[]
source_knowledge[]
supporting_personas[]
source_domain_frameworks[]
source_reasoning_assets[] if operationally relevant
```

The MKH must explain how methodologies cooperate.

It may not merely list methodologies.

---

# VII. METHODOLOGY CLASSIFICATION RULE

Every methodology considered during module construction must be classified according to its functional contribution.

Allowed classifications:

```text
COGNITIVE
OPERATIONAL
BOTH
NOT_RELEVANT
```

## COGNITIVE

The methodology primarily contributes to:

- reasoning;
- analysis;
- diagnosis;
- interpretation;
- comparison;
- judgment;
- evaluation;
- risk analysis;
- causal understanding;
- evidence assessment.

It may contribute to an MI.

---

## OPERATIONAL

The methodology primarily contributes to:

- workflow;
- implementation;
- procedure;
- execution sequencing;
- artifact production;
- process completion.

It may contribute to an MKH.

---

## BOTH

The methodology has material cognitive and operational components.

It may contribute to both MI and MKH.

Its contribution must be represented differently according to the role it performs in each module.

---

## NOT_RELEVANT

The methodology does not materially contribute to the bounded competence.

It is not included merely because of topical similarity.

---

# VIII. MODULE TYPE 3 — MODULE OF INTELLIGENT KNOW-HOW

## Definition

A **Module of Intelligent Know-How (MIKH)** is a reusable integrated competence package combining:

```text
compiled intelligence
+
compiled operational know-how
```

It answers:

> **What must SCIA understand, how must it reason, and how must it operate to competently handle this class of mission?**

A MIKH is the highest reusable competence structure before mission-specific SeedLink assembly.

A MIKH is not:

- a persona;
- an agent;
- an LLM;
- a profession;
- a list of MI and MKH references.

It must integrate intelligence and know-how into a coherent competence.

---

# IX. MIKH REQUIRED PRODUCTION ANATOMY

Preserve the existing 26-section MIKH anatomy:

1. Module Identity  
2. Integrated Competence Definition  
3. Mission / Problem Classes  
4. Intelligence Requirements  
5. Know-How Requirements  
6. Integrated Competence Map  
7. Competence Dependencies  
8. Persona Realization Requirements  
9. Methodology Realization Requirements  
10. Input Profile  
11. Mission Preconditions  
12. Operating Boundaries  
13. Competence Workflow  
14. Intelligence-to-Know-How Coupling  
15. Coverage Profile  
16. Gap Handling  
17. Compatibility Rules  
18. Conflict Resolution  
19. Verification Architecture  
20. Expected Outputs  
21. Completion Conditions  
22. Failure Modes  
23. Escalation / Supplemental Assembly  
24. Source Composition  
25. Certification  
26. Runtime History

The defining relationship remains:

```text
WHAT MUST BE UNDERSTOOD
        ↓
WHAT MUST BE JUDGED
        ↓
WHAT WORK MUST BE PERFORMED
        ↓
HOW THE WORK IS VERIFIED
```

The detailed procedure remains in MKH.

The detailed cognitive architecture remains in MI.

The MIKH explicitly couples them.

---

# X. CROSS-ASSET CONSTRUCTION DOCTRINE

## Rule 1 — Competence Boundary First

Never begin with:

> Which assets can we bundle?

Begin with:

> What bounded intelligence or operational competence needs to exist?

Then search the canonical substrate for every asset that materially contributes to that competence.

---

## Rule 2 — Source Type Does Not Dictate Module Type

Do not use:

```text
Persona = MI
Methodology = MKH
```

Instead determine the functional contribution.

---

## Rule 3 — Many-to-Many Relationships Are Expected

Correct relationship model:

```text
One Persona → many MI contributions
Many Personas → one MI

One Persona → possible MKH contributions
Many Personas → one MKH

One Methodology → many MI contributions
One Methodology → many MKH contributions
Many Methodologies → one MI
Many Methodologies → one MKH

Knowledge Asset → many MI/MKH contributions
Verification Asset → many MI/MKH contributions
Skill → many MKH or MI realization contributions
Tool Capability → many MKH or MI validation contributions

MI → many MIKH
MKH → many MIKH
Many MI + many MKH → one MIKH
```

Do not force one-to-one conversion.

---

## Rule 4 — Preserve Specialization

Classify relationships as:

```text
DUPLICATE
VARIANT
SPECIALIZATION
COMPLEMENT
CONFLICT
DISTINCT
ENRICHMENT
```

Similarity is not automatic duplication.

---

## Rule 5 — No Invented Competence

If the relevant available source material does not establish something:

```text
GAP
```

If the anatomy does not apply to the competence:

```text
NOT_APPLICABLE
```

Never use `GAP` and `NOT_APPLICABLE` interchangeably.

Never fabricate intelligence simply to populate a schema.

---

## Rule 6 — Higher-Order Modules Must Add Value

An MI must do more than repeat persona or methodology text.

An MKH must do more than reproduce methodology procedures.

A MIKH must do more than list MI and MKH identifiers.

Each composition level must add reusable structured competence.

---

## Rule 7 — Full Asset Search Before Completed Assembly

A candidate module may not be labeled fully `ASSEMBLED` merely because one source class has been processed.

Before full assembly:

```text
relevant persona sources searched
relevant methodology sources searched
relevant knowledge assets searched
relevant reasoning assets searched
relevant verification assets searched
other relevant canonical assets searched
```

If some source classes have not yet been processed, the module must disclose that limitation.

---

# XI. CORRECTED CONSTRUCTION PROCESS

The previous sequence:

```text
Persona pass → MI
Methodology pass → MKH
Integration → MIKH
```

is retired as a production model.

Personas and methodologies may still be processed in batches for discovery and indexing, but **module construction is cross-asset**.

The corrected process is:

## PASS A — COMPETENCE DISCOVERY

Use personas, methodologies, and other assets to identify candidate competence boundaries.

Examples:

```text
Capability Gap Diagnosis
Evidence Sufficiency Judgment
Operational Performance Diagnosis
Root Cause Investigation
Governance Authority Reconstruction
```

This stage discovers the competence.

It does not yet prove complete module assembly.

---

## PASS B — PERSONA / COGNITIVE CONTRIBUTION EXTRACTION

For each candidate competence:

```text
identify relevant personas
extract cognitive patterns
extract mental models
extract domain understanding
extract judgment logic
extract attention models
extract heuristics
extract diagnostic patterns
preserve provenance
```

---

## PASS C — METHODOLOGY CROSSWALK

Search the complete Methodology Bank for methods relevant to the competence.

Do not restrict the search to methodologies historically associated with the source personas.

Classify every material methodology:

```text
COGNITIVE
OPERATIONAL
BOTH
NOT_RELEVANT
```

Use cognitive contributions for MI.

Use operational contributions for MKH.

Use hybrid contributions appropriately in both.

---

## PASS D — OTHER CANONICAL ASSET ENRICHMENT

Search relevant:

```text
knowledge assets
reasoning patterns
mental models
verification assets
skills
procedures
tools
domain frameworks
rules
standards
other canonical resources
```

Determine whether each contributes to:

```text
MI
MKH
BOTH
NEITHER
```

---

## PASS E — MI ASSEMBLY

Compile all justified cognitive contributions into the MI.

The MI should now represent:

```text
persona intelligence
+
cognitive methodologies
+
knowledge
+
reasoning structures
+
mental models
+
evidence standards
+
diagnostics
+
judgment logic
+
verification intelligence
+
other justified cognitive assets
```

Only then may the module become a true assembled MI.

---

## PASS F — MKH ASSEMBLY

Compile the operational capability from:

```text
operational methodologies
+
procedures
+
skills
+
tools
+
workflow stages
+
decision logic
+
evidence requirements
+
verification
+
recovery
+
completion logic
+
other operational assets
```

---

## PASS G — MIKH COMPOSITION

When sufficient MI and MKH coverage exists:

```text
MI + MKH
↓
coupling analysis
↓
coverage analysis
↓
compatibility
↓
verification
↓
MIKH candidate
```

MIKH construction does not have to wait until the entire Persona Bank or Methodology Bank is processed.

---

# XII. BATCH PROCESSING

The 25-asset batch mechanism remains useful for discovery.

However:

> A source batch is an ingestion unit, not a module boundary.

For each new batch:

```text
25 source assets
↓
extract contributions
↓
compare against all accumulated competence boundaries
↓
identify:
    NEW
    ENRICHMENT
    DUPLICATE
    VARIANT
    SPECIALIZATION
    COMPLEMENT
    CONFLICT
↓
update candidate map
↓
do not automatically create new module
```

Later batches must compare against the entire accumulated module corpus.

---

# XIII. BATCH 001 RECLASSIFICATION

The current 24 Batch 001 MI records are preserved.

They are not deleted.

Their current construction meaning is reclassified as:

```text
PERSONA-SEEDED MI CANDIDATE
REQUIRES CROSS-ASSET ENRICHMENT
```

unless a specific record can demonstrate that all relevant available canonical source classes have already been searched and incorporated.

The Batch 001 records remain valuable because they establish:

- candidate MI boundaries;
- persona-derived intelligence;
- source provenance;
- known gaps;
- preliminary relationships;
- construction history.

They are starting structures for complete MI assembly.

They are not certified production intelligence.

---

# XIV. REQUIRED STATUS DISTINCTION

Module status should distinguish stages such as:

```text
DISCOVERED
PERSONA_SEEDED
CROSS_ASSET_ASSEMBLING
ASSEMBLED
SOURCE_VALIDATED
COMPETENCE_VALIDATED
CERTIFIED
PROVISIONAL
DEPRECATED
REVOKED
```

Exact naming may be normalized later, but the architecture must distinguish:

```text
boundary discovered
≠
source populated
≠
cross-asset assembled
≠
validated
≠
certified
```

---

# XV. THREE LEVELS OF MODULE TRUTH

## 1. Boundary Truth

Does the reusable competence appear to exist?

---

## 2. Source Composition Truth

Are the contents actually supported by relevant source assets?

---

## 3. Competence Truth

Does the resulting module actually perform competently when tested?

These levels must never be collapsed.

---

# XVI. CSS RELATIONSHIP

CSS should expose two broad classes of assets:

```text
FOUNDATIONAL / ATOMIC REGISTRIES

Personas
Methodologies
Skills
Tools
Knowledge
Verification
Reasoning Patterns
Other canonical assets
```

and:

```text
COMPOSED INTELLIGENCE REGISTRIES

MI Registry
MKH Registry
MIKH Registry
```

CSS answers:

> What intelligence assets exist?

CSS does not decide what a mission should use.

---

# XVII. SEEDLINK RELATIONSHIP

SeedLink performs mission-specific competence assembly.

Its governing selection doctrine remains:

```text
REUSE
→ COMPOSE
→ CONSTRUCT
```

## REUSE

If an existing validated/certified MIKH sufficiently covers the mission:

```text
reuse it
```

## COMPOSE

If no single MIKH is sufficient:

```text
combine MIKH
+
MI
+
MKH
```

as needed.

## CONSTRUCT

Only when higher-order assets do not provide sufficient competence should SeedLink descend to:

```text
personas
methodologies
knowledge
skills
tools
verification
reasoning assets
```

for mission-specific construction.

---

# XVIII. EXPERT RUNTIME RELATIONSHIP

SeedLink selects and assembles.

Expert Runtime realizes.

A source persona does not need to be activated simply because its intelligence contributed to an MI.

Likewise, a methodology may be embedded in the module's reasoning or procedure without necessarily being independently instantiated unless runtime requirements demand it.

Expert Runtime receives the resulting Coupled Intelligence Stack and realizes the competence.

---

# XIX. EXECUTION AUTHORITY SEPARATION

MI, MKH, and MIKH provide competence.

They do not provide execution authority.

A module may know:

```text
what should be understood
what should be judged
what should be done
how it should be done
```

without having authority to perform the action.

Execution authority remains governed by SCIA runtime law, ExecutionGraph, authorization boundaries, SION execution coordination, BoundaryGate, and associated runtime governance.

---

# XX. GOVERNING CONSTRUCTION DOCTRINE

The governing doctrine of the SCIA Modular Intelligence System is:

> **SCIA modules are compiled competence structures created from all relevant canonical intelligence assets, not one-to-one transformations of source banks. A Module of Intelligence combines the assets necessary to think and judge competently within a bounded problem class. A Module of Know-How combines the assets necessary to competently perform a bounded class of work. A Module of Intelligent Know-How integrates both into reusable mission-ready competence. Source assets remain canonical, provenance is preserved, unsupported competence is never invented, and no module becomes trusted merely because its schema is populated.**

---

# XXI. IMMEDIATE CODEX DIRECTIVE

Before continuing Batch 002 or generating additional MI production records:

1. Preserve the existing Batch 001 candidate records.
2. Reclassify their construction meaning as persona-seeded candidates requiring cross-asset enrichment.
3. Do not certify them.
4. Do not delete existing provenance or GAP fields.
5. Add `NOT_APPLICABLE` handling distinctly from `GAP`.
6. Search the canonical Methodology Bank against each Batch 001 MI boundary.
7. Classify methodology contributions as `COGNITIVE`, `OPERATIONAL`, `BOTH`, or `NOT_RELEVANT`.
8. Enrich MI records with justified cognitive methodology contributions.
9. Begin identifying corresponding MKH boundaries where operational competence is present.
10. Search other available canonical intelligence asset classes before declaring a module completely assembled.
11. Preserve all canonical source banks unchanged.
12. Do not alter PACE, APC, SION, SCM, CIM, SeedFlow, SeedLink, CSS, Expert Runtime, or other unresolved architecture as part of this correction.
13. Return founder review only for genuine architecture exceptions, major boundary conflicts, uncertain mergers, or high-impact changes.

This framework supersedes the old source-bank-to-module construction assumption while preserving the valid production anatomy already established for MI, MKH, and MIKH.
---

# XXII. SEEDLINK KNOWLEDGE-BASE REPLACEMENT / COMPOSED INTELLIGENCE END STATE

> Provided by the creator in the same message as the file above (2026-11-21); recorded verbatim below.

The completed Modular Intelligence System is intended to replace SeedLink's routine dependence on the raw 1,500+ source-asset knowledge base as its primary mission-assembly surface.

The underlying expert and methodology banks remain canonical source assets, but once sufficiently mature MI, MKH, and MIKH registries exist, SeedLink should normally operate against the composed intelligence layer first.

## Source substrate

The primary source reservoirs presently include:

```
Expert Personas / Cognitive Identities
≈ 1,067+ canonical expert records

Methodology Bank
510 canonical methodologies

plus related:
knowledge assets
reasoning patterns
skills
procedures
verification assets
tools / tool capabilities
domain frameworks
standards
```

These source assets are the construction, provenance, enrichment, and recovery substrate of the Modular Intelligence System.
They are not discarded.
They remain authoritative underlying sources.

## Composed intelligence layer

The source substrate is compiled into:

```
MI Registry
Modules of Intelligence

MKH Registry
Modules of Know-How

MIKH Registry
Modules of Intelligent Know-How
```

These composed registries become SeedLink's primary reusable competence base.
The architectural transition is:

```
OLD PRIMARY SEEDLINK SEARCH SURFACE

1,500+ fragmented source assets
        ↓
SeedLink repeatedly reconstructs competence
for each mission
```

becoming:

```
NEW PRIMARY SEEDLINK SEARCH SURFACE

1,500+ canonical source assets
        ↓
Modular Intelligence Construction System
        ↓
MI + MKH + MIKH Registries
        ↓
SeedLink
        ↓
mission-specific competence assembly
```

## Governing retrieval order

Once the modular intelligence substrate has sufficient validated coverage, SeedLink should follow this default hierarchy:

```
1. REUSE CERTIFIED / APPROVED MIKH
        ↓
2. COMPOSE EXISTING MI + MKH + MIKH
        ↓
3. SUPPLEMENT WITH LOWER-ORDER MODULES
        ↓
4. DESCEND TO RAW ATOMIC SOURCE ASSETS
   ONLY FOR UNRESOLVED GAPS
```

This is the operational meaning of:

```
REUSE
→ COMPOSE
→ CONSTRUCT
```

## Raw-source fallback

SeedLink retains access to the underlying source substrate when:

* no existing module adequately covers the mission;
* a module contains a known competence gap;
* a specialization is required that has not yet been modularized;
* conflicting module evidence requires inspection of original sources;
* new expert or methodology assets have not yet been compiled;
* provenance must be inspected;
* regeneration or enrichment is authorized;
* module failure requires reconstruction from lower-order assets.

Therefore:

```
RAW SOURCE ACCESS
≠ NORMAL PRIMARY SEARCH PATH
```

It becomes the fallback, provenance, enrichment, and reconstruction path.

## Why this matters

The Modular Intelligence System exists in large part because the original SeedLink knowledge base became increasingly fragmented as SCIA accumulated:

```
1,000+ experts
+
hundreds of methodologies
+
skills
+
knowledge
+
verification
+
tools
+
reasoning structures
```

Without modularization, SeedLink would repeatedly have to determine:

```
Which experts?
Which methodologies?
Which methods complement each other?
Which knowledge is necessary?
Which verification applies?
Which skills are needed?
Which tools are appropriate?
Which combinations conflict?
What competence is still missing?
```

The modular layer performs much of that integration before runtime.
As a result, SeedLink can reason primarily in terms of reusable competence rather than raw asset fragments.

## Architectural doctrine

The MI/MKH/MIKH registries are intended to become SeedLink's primary composed intelligence and competence substrate. The underlying Expert Persona/Cognitive Identity Bank, Methodology Bank, and associated atomic assets remain canonical source-of-truth repositories for provenance, enrichment, auditing, regeneration, specialization, and unresolved gap construction. SeedLink should not routinely reconstruct competence from the raw source banks when an adequately validated higher-order module already exists.

## Important distinction

This does not mean:

```
delete the Persona Bank
delete the Methodology Bank
hide atomic assets from SeedLink
```

It means:

```
ATOMIC ASSETS
become the source substrate

MODULAR INTELLIGENCE
becomes the normal operational substrate
```

## End-state relationship

```
             CANONICAL SOURCE SUBSTRATE
                       │
       ┌───────────────┼────────────────┐
       │               │                │
   1,067+ Experts  510 Methods      Other Assets
       │               │                │
       └───────────────┼────────────────┘
                       ▼
          MODULAR INTELLIGENCE COMPILER
                       │
           ┌───────────┼───────────┐
           │           │           │
           ▼           ▼           ▼
          MI          MKH         MIKH
           │           │           │
           └───────────┼───────────┘
                       ▼
                COMPOSED INTELLIGENCE
                     SUBSTRATE
                       │
                       ▼
                    SEEDLINK
                       │
             REUSE → COMPOSE
                  → CONSTRUCT
                       │
                       ▼
             COUPLED INTELLIGENCE
                     STACK
                       │
                       ▼
                 EXPERT RUNTIME
```

This is the intended mature-state architecture of the Modular Intelligence System.
