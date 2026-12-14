# SCIA — ORIGINAL MKH COMPLETE FIELD ANATOMY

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

