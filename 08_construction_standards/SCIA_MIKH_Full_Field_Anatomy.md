# SCIA — ORIGINAL MIKH COMPLETE FIELD ANATOMY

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

