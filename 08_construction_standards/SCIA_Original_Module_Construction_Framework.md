# SCIA MODULE CONSTRUCTION FRAMEWORK

This section defines the mandatory construction anatomy for all three higher-order SCIA module types.

These are production structures.

Do not reduce them to summaries of source personas or methodologies.

---

# I. MODULE TYPE 1 — MODULE OF INTELLIGENCE

## Definition

A **Module of Intelligence (MI)** is a reusable bounded package of cognitive intelligence required to competently understand, interpret, reason about, evaluate, diagnose, or judge a class of situations.

It answers:

> What intelligence must be present to think correctly about this type of problem?

It is primarily derived from the reusable cognitive intelligence contained within Expert Personas / Cognitive Identities.

One persona may contribute to multiple Intelligence Modules.

One Intelligence Module may draw from multiple personas.

A Module of Intelligence is **not a persona**.

---

# II. MODULE OF INTELLIGENCE — REQUIRED FRAMEWORK

Every completed MI must contain the following.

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

The name must describe the intelligence capability.

Prefer:

```text
Evidence Conflict Reasoning
Fiduciary Risk Judgment
Financial Anomaly Recognition
Organizational Authority Reasoning
Causal Diagnostic Intelligence
```

Do not simply reuse persona titles.

---

## 2. Intelligence Purpose

State clearly:

- what this intelligence enables;
- what kind of problem it helps understand;
- why this intelligence exists;
- what cognitive deficiency would exist without it.

Required field:

```text
intelligence_purpose
```

---

## 3. Competence Scope

Define:

```text
primary_domains[]
secondary_domains[]
problem_classes[]
situations_supported[]
excluded_scope[]
```

This prevents a module from claiming universal intelligence.

---

## 4. Cognitive Objective

State what competent reasoning using this module should accomplish.

Examples:

```text
identify conflicting evidence
determine organizational authority
recognize patterns suggesting fraud
evaluate causal relationships
assess credibility
distinguish material from immaterial facts
```

---

## 5. Core Domain Understanding

Capture the concepts that must be understood.

```text
core_concepts[]
domain_principles[]
important_relationships[]
structural_models[]
governing_rules_or_frameworks[]
```

This is not intended to duplicate an entire knowledge base.

It identifies what conceptual structures the intelligence depends upon.

---

## 6. Reasoning Orientations

Define how the intelligence approaches problems.

```text
reasoning_orientations[]
```

Possible examples:

- evidentiary;
- causal;
- systems;
- adversarial;
- probabilistic;
- fiduciary;
- diagnostic;
- comparative;
- strategic;
- chronological;
- counterfactual.

---

## 7. Mental Models

Each relevant mental model must define:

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

Define what competent intelligence should notice.

```text
high_priority_signals[]
weak_signals[]
hidden_risk_signals[]
irrelevant_or_low_value_signals[]
attention_triggers[]
```

This is important because expertise is partly knowing what deserves attention.

---

## 9. Diagnostic Patterns

For each pattern:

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

Define:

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

Define:

```text
what_is_material[]
what_is_immaterial[]
relevance_tests[]
dependency_rules[]
contextual_relevance_rules[]
```

---

## 12. Judgment Criteria

Define how conclusions are evaluated.

```text
judgment_dimensions[]
sufficiency_tests[]
materiality_tests[]
confidence_tests[]
decision_thresholds[]
```

---

## 13. Risk Recognition

Define:

```text
risk_patterns[]
early_warning_signals[]
severity_logic[]
escalation_signals[]
critical_risks[]
```

---

## 14. Contradiction Reasoning

Define:

```text
contradiction_types[]
detection_logic[]
reconciliation_logic[]
unresolved_conflict_rules[]
```

---

## 15. Uncertainty Handling

Define:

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

Capture useful expert heuristics.

Each must contain:

```text
heuristic
purpose
appropriate_context
limitations
exception_conditions
```

Do not treat heuristics as universal laws.

---

## 17. Cognitive Failure Modes

Define:

```text
common_reasoning_failures[]
misleading_signals[]
bias_risks[]
overreach_conditions[]
false_certainty_conditions[]
```

---

## 18. Cognitive Verification

Define how this intelligence challenges itself.

```text
internal_checks[]
disconfirmation_methods[]
alternative_hypothesis_checks[]
consistency_checks[]
confidence_validation[]
```

---

## 19. Required Inputs

Define what the intelligence needs before it can function competently.

```text
required_input_types[]
minimum_context[]
required_evidence[]
optional_inputs[]
```

---

## 20. Expected Cognitive Outputs

Examples:

```text
diagnostic assessment
risk interpretation
evidence evaluation
reasoned judgment
problem framing
causal assessment
uncertainty statement
```

Define:

```text
expected_outputs[]
```

---

## 21. Source Intelligence

Every MI must identify all contributing source assets.

```text
source_personas[]
source_cognitive_identities[]
supporting_methodologies[] if applicable
source_fragments[]
```

Every important element must retain provenance.

---

## 22. Relationships to Other Intelligence Modules

Classify related modules:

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

State what the module covers and does not cover.

```text
coverage_dimensions[]
coverage_strength
known_gaps[]
supplemental_intelligence_needed[]
```

Do not use arbitrary percentage scores unless there is a defined scoring basis.

---

## 24. Constraints and Prohibited Uses

```text
limitations[]
prohibited_uses[]
requires_human_review_when[]
```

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

# III. MODULE TYPE 2 — MODULE OF KNOW-HOW

## Definition

A **Module of Know-How (MKH)** is a reusable bounded package of operational competence describing how a class of work is competently performed.

It answers:

> How is this work actually done?

It is primarily derived from methodologies, procedural capabilities, skills, workflow patterns, verification procedures, and related operational assets.

A Methodology is not automatically a Know-How Module.

A Know-How Module may orchestrate several methodologies.

---

# IV. MODULE OF KNOW-HOW — REQUIRED FRAMEWORK

## 1. Module Identity

```text
module_id
module_type = MKH
module_name
module_version
status
```

Names should describe operational competence.

Examples:

```text
Board Authority Reconstruction
Root Cause Investigation
Evidence Chain Validation
Property Transfer Readiness
Organizational Record Reconciliation
```

---

## 2. Operational Purpose

Define:

```text
operational_purpose
```

What work does the module perform?

What outcome does it exist to produce?

---

## 3. Competency Objective

Describe what successful competent performance means.

---

## 4. Applicability

```text
problem_classes[]
applicability_conditions[]
domain_scope[]
context_requirements[]
contraindications[]
```

---

## 5. Preconditions

What must be true before execution?

```text
required_state[]
required_authority[]
required_information[]
required_evidence[]
required_resources[]
required_prior_artifacts[]
```

---

## 6. Required Inputs

For each:

```text
input_name
input_type
required_or_optional
quality_requirement
validation_rule
```

---

## 7. Operational Stages

This is one of the most important sections.

Every MKH must describe the actual competent workflow.

```text
Stage 1
objective
inputs
operation
methodology
decision_points
output
verification
failure_route

Stage 2
...

Stage N
...
```

---

## 8. Procedure

Define the actual sequence.

```text
procedural_steps[]
```

Each step should identify:

```text
step_id
operation
required_input
method_or_methodology
responsible_capability
expected_output
completion_condition
```

---

## 9. Methodology Orchestration

List the canonical methodologies involved.

For each:

```text
methodology_id
role
when_used
why_used
input
output
relationship_to_other_methods
```

The MKH must explain **how methodologies cooperate**.

Do not merely provide a list.

---

## 10. Decision Logic

Each major decision must define:

```text
decision_question
evidence_required
decision_options
branch_conditions
consequence
escalation_condition
```

---

## 11. Branching Logic

Represent alternative lawful workflows.

```text
IF X → branch A
IF Y → branch B
IF insufficient information → return/clarify
IF high risk → escalate
```

---

## 12. Evidence Requirements

```text
evidence_needed[]
evidence_quality[]
sufficiency_rules[]
missing_evidence_behavior[]
conflicting_evidence_behavior[]
```

---

## 13. Skills Required

Where existing skill assets exist:

```text
required_skills[]
optional_skills[]
```

If mapping does not yet exist:

```text
skill_mapping_status = PENDING
```

Do not invent it.

---

## 14. Tool Capability Requirements

Describe capability before specific vendor/tool.

```text
tool_capabilities_required[]
```

Examples:

- document retrieval;
- data comparison;
- calculation;
- database lookup;
- web retrieval;
- file transformation.

Specific tool mappings may be attached separately.

---

## 15. Intermediate Artifacts

Identify what must be produced during the process.

Examples:

```text
evidence matrix
authority timeline
risk register
causal map
comparison table
decision record
```

---

## 16. Final Artifact

Every MKH should specify what successful execution produces.

```text
final_artifact_type
required_sections
quality_requirements
acceptance_requirements
```

---

## 17. Verification Steps

For each:

```text
what_is_verified
verification_method
standard
pass_condition
failure_response
```

---

## 18. Completion Criteria

Explicitly define:

```text
completion_conditions[]
```

A procedure is not complete merely because the last step was attempted.

---

## 19. Failure Conditions

Define:

```text
failure_conditions[]
```

---

## 20. Recovery Logic

```text
retry_conditions[]
repair_paths[]
return_upstream_conditions[]
rollback_conditions[]
```

---

## 21. Escalation

```text
escalation_conditions[]
required_authority[]
human_review_conditions[]
```

---

## 22. Stop Conditions

Conditions under which continuing would be inappropriate.

---

## 23. Complementary Methods / Modules

```text
complements[]
requires[]
optional_extensions[]
```

---

## 24. Conflicts / Substitutions

```text
conflicts_with[]
substitutes[]
alternative_methods[]
```

---

## 25. Operational Failure Modes

Examples:

- missing critical evidence;
- incorrect sequencing;
- wrong methodology applied;
- unsupported assumption;
- failure to verify;
- premature completion.

---

## 26. Source Assets

```text
source_methodologies[]
source_procedures[]
source_skills[]
source_verification_assets[]
supporting_personas[] if applicable
```

---

## 27. Coverage

```text
competence_covered[]
competence_not_covered[]
known_gaps[]
supplemental_modules_needed[]
```

---

## 28. Validation / Certification

Same lifecycle:

```text
DRAFT
ASSEMBLED
VALIDATED
CERTIFIED
PROVISIONAL
DEPRECATED
REVOKED
```

---

## 29. Provenance / Lineage

Full traceability back to source methodologies and other contributing assets.

---

# V. MODULE TYPE 3 — MODULE OF INTELLIGENT KNOW-HOW

## Definition

A **Module of Intelligent Know-How (MIKH)** is an integrated competence package combining the intelligence required to understand and judge a class of problem with the know-how required to competently perform the associated work.

It answers:

> What must SCIA understand, how must it reason, and how must it operate to competently handle this class of mission?

A MIKH is the highest reusable competence package before mission-specific SeedLink assembly.

---

# VI. MODULE OF INTELLIGENT KNOW-HOW — REQUIRED FRAMEWORK

## 1. Module Identity

```text
module_id
module_type = MIKH
module_name
module_version
status
```

---

## 2. Integrated Competence Definition

State clearly:

> This module equips SCIA to competently ______.

This must describe an actual competence.

Not a profession.

Not a persona.

Not a broad topic.

---

## 3. Mission / Problem Classes

```text
supported_mission_classes[]
supported_problem_classes[]
excluded_problem_classes[]
```

---

## 4. Intelligence Requirements

Identify incorporated Modules of Intelligence.

```text
intelligence_modules[]
```

For each:

```text
module_id
role
required_or_optional
coverage_contribution
```

---

## 5. Know-How Requirements

Identify incorporated Know-How Modules.

```text
knowhow_modules[]
```

For each:

```text
module_id
role
required_or_optional
coverage_contribution
```

---

## 6. Integrated Competence Map

Explicitly map:

```text
WHAT MUST BE UNDERSTOOD
        ↓
WHAT JUDGMENTS MUST BE MADE
        ↓
WHAT WORK MUST BE PERFORMED
        ↓
HOW IT IS VERIFIED
```

This prevents MI and MKH from merely being bundled without integration.

---

## 7. Competence Dependencies

```text
required_knowledge[]
required_skills[]
required_tools[]
required_verification_assets[]
required_authority[]
```

Pending mappings remain explicitly pending.

---

## 8. Persona Realization Requirements

Important distinction:

The MIKH does not automatically activate every persona that contributed intelligence.

Define:

```text
full_persona_required[]
persona_optional[]
persona_not_required_but_source[]
```

If full expert identity is unnecessary, Expert Runtime may realize the intelligence without activating the source persona.

---

## 9. Methodology Realization Requirements

Likewise:

```text
required_methodologies[]
conditional_methodologies[]
embedded_methodology_logic[]
```

---

## 10. Input Profile

Define the minimum mission information needed.

```text
required_inputs[]
optional_inputs[]
required_context[]
required_evidence[]
```

---

## 11. Mission Preconditions

What must be true for the MIKH to be appropriate?

---

## 12. Operating Boundaries

What is inside and outside this competence?

```text
scope[]
out_of_scope[]
jurisdictional_limits[]
risk_limits[]
authority_limits[]
```

---

## 13. Competence Workflow

A MIKH must contain a high-level integrated operating sequence.

Example:

```text
UNDERSTAND
↓
DIAGNOSE
↓
ASSESS EVIDENCE
↓
DETERMINE AUTHORITY
↓
IDENTIFY GAPS
↓
PERFORM PROCEDURE
↓
VERIFY
↓
PRODUCE ARTIFACT
```

The detailed procedural logic remains in its MKH components.

---

## 14. Intelligence-to-Know-How Coupling

For each major operational stage identify:

```text
stage
intelligence_needed
judgment_required
knowhow_module_used
methodologies_used
verification_required
```

This is one of the defining features of the MIKH.

---

## 15. Coverage Profile

Describe:

```text
intelligence_coverage[]
knowhow_coverage[]
domain_coverage[]
verification_coverage[]
known_gaps[]
```

---

## 16. Gap Handling

If the MIKH covers only part of a mission:

```text
supplemental_MI_needed[]
supplemental_MKH_needed[]
supplemental_MIKH_needed[]
atomic_assets_needed[]
persona_gap[]
methodology_gap[]
```

SeedLink may supplement rather than rebuild the module.

---

## 17. Compatibility Rules

Define what other modules can safely combine with it.

```text
compatible_modules[]
incompatible_modules[]
requires_modules[]
preferred_supplements[]
```

---

## 18. Conflict Resolution

If included modules disagree:

```text
conflict_type
affected_components
resolution_rule
escalation_requirement
```

A MIKH may not silently hide internal contradictions.

---

## 19. Verification Architecture

A MIKH must specify:

```text
cognitive_verification
procedural_verification
artifact_verification
mission_fit_verification
```

---

## 20. Expected Outputs

What does this integrated competence produce?

```text
expected_outputs[]
```

---

## 21. Completion Conditions

Define what it means for the competence to have fulfilled its responsibility.

---

## 22. Failure Modes

Examples:

```text
insufficient intelligence coverage
insufficient knowhow coverage
missing jurisdiction competence
invalid assumptions
unavailable evidence
required persona unavailable
required methodology conflict
verification failure
```

---

## 23. Escalation / Supplemental Assembly

Specify when SeedLink must supplement or reassemble.

---

## 24. Source Composition

Full lineage:

```text
source_MI[]
source_MKH[]
source_personas[]
source_methodologies[]
source_skills[]
source_tools[]
source_knowledge[]
source_verification[]
```

---

## 25. Certification

A MIKH should only become a preferred high-order SeedLink asset after validation.

```text
certification_status
validation_tests
validation_results
known_limits
```

---

## 26. Runtime History

Once used:

```text
missions_used
successful_uses
partial_failures
validation_findings
known_runtime_gaps
```

This must not automatically modify the module.

It provides evidence for future controlled improvement.

---

# VII. THREE-MODULE STACK RELATIONSHIP

The construction hierarchy is:

```text
PERSONA INTELLIGENCE
        ↓
Modules of Intelligence
        │
        │
        ├──────────────┐
        │              │
        ▼              │
                    MIKH
        ▲              │
        │              │
        ├──────────────┘
        │
Modules of Know-How
        ↑
METHODOLOGY KNOW-HOW
```

MI and MKH remain independently reusable.

They are not merely temporary ingredients discarded after MIKH creation.

---

# VIII. MODULE CONSTRUCTION RULES

## Rule 1 — Competence boundary first

Never begin with:

> Which assets can we bundle?

Begin with:

> What bounded intelligence or operational competence exists in these assets?

---

## Rule 2 — Many-to-many relationships are expected

```text
Persona → many MI
Many Personas → one MI

Methodology → many MKH contributions
Many Methodologies → one MKH

MI → many MIKH
MKH → many MIKH
```

Do not force one-to-one conversion.

---

## Rule 3 — Preserve specialization

Similarity does not automatically equal duplication.

Classify:

```text
DUPLICATE
VARIANT
SPECIALIZATION
COMPLEMENT
CONFLICT
DISTINCT
```

---

## Rule 4 — No invented competence

If source material does not establish required intelligence:

```text
GAP
```

not fabrication.

---

## Rule 5 — Higher-order modules require added value

An MI must do more than repeat persona text.

An MKH must do more than repeat methodology text.

A MIKH must do more than list MI + MKH IDs.

Each level must add structured competence.

---

# IX. BATCH PROCESS — 25 ASSETS AT A TIME

Process in controlled increments.

For each batch:

```text
25 SOURCE ASSETS
       ↓
EXTRACT
       ↓
COMPARE AGAINST EXISTING MODULE CORPUS
       ↓
identify:
NEW intelligence
DUPLICATE intelligence
VARIANTS
SPECIALIZATIONS
CONFLICTS
COMPLEMENTS
       ↓
UPDATE MODULE CANDIDATES
       ↓
VALIDATE
       ↓
GENERATE BATCH REPORT
```

Do not treat every group of 25 as an isolated universe.

Batch 2 must compare against Batch 1.

Batch 3 compares against Batches 1–2.

The intelligence registry progressively matures.

---

# X. RECOMMENDED PROCESSING ORDER

Do not randomly mix source types.

### Persona pass

Process expert personas in groups of 25.

Generate and progressively refine:

```text
Modules of Intelligence
```

### Methodology pass

Process methodologies in groups of 25.

Generate and progressively refine:

```text
Modules of Know-How
```

### Integration pass

Once meaningful MI/MKH populations exist:

```text
MI + MKH
↓
MIKH candidates
```

Do not wait until every one of the 1,000+ personas and all 510 methodologies are processed before testing MIKH composition.

Begin integration after enough related coverage exists to make coherent competence modules.

---

# XI. EACH 25-ASSET BATCH MUST RETURN ONLY USEFUL INSPECTION DATA

For every batch report:

```text
Batch ID
Source IDs processed
Source count

New MI/MKH candidates
Existing modules enriched
Duplicates detected
Specializations discovered
Conflicts detected
Unresolved gaps
Rejected module candidates

Registry counts before
Registry counts after

Validation failures
Human/founder decisions required
```

Do not generate a large prose report for every batch unless there is an exception requiring explanation.

---

# XII. FOUNDER REVIEW SHOULD FOCUS ON EXCEPTIONS

Do not ask the founder to approve every extraction.

Surface:

```text
ambiguous module boundaries
high-impact mergers
source contradictions
major new competence families
potentially incorrect abstractions
sensitive/high-authority modules
unresolved architecture questions
```

Routine extractions should proceed under the framework.

---

# XIII. END CONDITION

This process should ultimately produce:

```text
Persona Bank
        ↓
MI Registry
        │
        ├──────┐
        │      │
        ▼      ▼
             MIKH Registry
        ▲      ▲
        │      │
        ├──────┘
        │
MKH Registry
        ↑
Methodology Bank
```

with complete provenance back to the canonical sources.

The three composed registries then become the higher-order intelligence substrate searched by SeedLink under:

```text
REUSE
→ COMPOSE
→ CONSTRUCT
```