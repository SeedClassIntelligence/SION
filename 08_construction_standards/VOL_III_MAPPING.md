# Vol III (MIKH Master Construction Schema & Builder Protocol, Draft v0.1) — mapping to the build

**Status of this note:** analysis only. Vol III is **not adopted** as law. It changes nothing in the code. Adoption is a founder
decision (proposed below, held).

**Creator:** William Darnell Jernigan IV — Patent USPTO #63/827,977

## Source facts (verified)
* File: `LAW/SCIA_MIKH_Master_Construction_Schema_Builder_Protocol_Vol_III_Draft_v0.1.pdf`, sha256 `8f8ad1a2…`, 10 pages.
* Page 1 begins "ChatGPT said:". PDF title metadata is "Analyze YouTube Video" (HTML-to-PDF capture).
* The document calls itself "Draft v0.1", "a schema blueprint, not yet a formally validated JSON Schema", and
  "architectural pseudocode, not a working implementation" (§III, §X, §XIII).
* **Two sections are truncated in the PDF.** §III master schema stops after `intelligence: knowledge_units: [] cognitive capabilities: []`.
  §X pseudocode starts mid-call (`)`) and stops at `identify_missing_competence(boundary, reconciled`. The full schema and the full
  algorithm are not in the repository. They cannot be followed "to a T" until the complete text is supplied.

## Mapping
| Vol III | Current build | Fit |
|---|---|---|
| §I pipeline 1 Boundary | Pass A discovery, `declare_boundary`, held exceptions | Matches |
| §I 2–3 Ingest / extract | Substrate (pinned banks, verbatim hashed segments), Pass B–D extraction | Partial: extraction is phrase/segment based. Vol III's per-passage `extraction_record` (nonexclusive 7-way classification, mechanism, conditions, limits) does not exist |
| §I 4 / §V Reconciliation, six classes | `vocab.py` has DUPLICATE…DISTINCT; crosswalk uses them | Partial: no `reconciliation` decision record (comparison_basis, preserved_specializations, unresolved_conflicts, rationale) |
| §IV.3 "separate source evidence from elaboration" | Origin types SOURCE_GROUNDED / COMPETENCE_INFERRED / FRAMEWORK_REQUIRED (Synthesis Ruling), inference basis + author + review | Matches; stronger (owner-signed review) |
| §II record types with stable IDs | Slots are typed sub-records inside the 26/29/26 sections; no cross-record IDs | Gap: KnowledgeUnit, IntelligenceCapability, MethodologyMechanism, ProcedureStage, DecisionRule, SkillContract, ToolContract, VerificationRule, SourceRecord, IntegrationLink, ValidationCase are not first-class records |
| §VI intelligence record | MI sections (mental models, reasoning, evidence, failure modes) | Content present in prose/records; no ids, no `verification_rule_ids`, no `operational_links` |
| §VII methodology record, cross-pattern test | MKH methodology slots, MIKH §9 `embedded_methodology_logic` | Partial: no `transferable_mechanisms` / `domain_specific_adaptations` split |
| §VIII procedure record | MKH §7 `operational_stages{…failure_route}`, §17 verification steps | Close; lacks per-step `skill_ids`, `tool_ids`, `verification_rule_ids`, LLM-vs-tool/authorisation distinction |
| §IX integration link (success/failure/uncertainty transitions) | MIKH §14 coupling {stage, intelligence_needed, judgment_required, knowhow_module_used, methodologies_used, verification_required} | Partial: no transitions, no evidence requirements per link |
| §XI gate 1–7 | Passes E/F/G, structural law, truth-level gates | Partial; gates check presence and lineage, not "substantively specified" |
| §XI gate 8 Scenario testing / ValidationCase | Registry `run_competence_suite` (owner-signed suites) | Mechanism exists; **no suites exist** (framework defines none) |
| §XI gate 9 Certification | CERTIFIED needs signed approval + validated suite | Matches |
| §XII output contract (5 deliverables) | One module record + lineage + review renders | Gap: no competence graph, no separate operational / validation package |
| §XIII end-to-end reconstruction comparison | Not done | Gap |

## The one structural conflict
Vol III: "the finished MIKH must contain the substantive intelligence and know-how … not merely references".
Current MIKH anatomy (`LAW/SCIA_MIKH_Full_Field_Anatomy.md` §4–§5) composes an MIKH from MI and MKH **by module id**, and the
compiler follows that. Under Vol III those sections would have to embed the content. Both cannot be followed at once.
I did not choose between them.

## Proposed (held for the founder)
1. Supply the complete Vol III text (§III and §X are cut off), or confirm the truncated text is the whole of it.
2. Decide its authority: adopt as law for MIKH construction, adopt as guidance, or keep as reference only.
3. If adopted: rule on the conflict above (embed vs reference), then I add the §II records as typed, id-linked sub-records
   under the existing 26 MIKH sections (Vol III itself keeps the 26 sections as the parent), tests first, under FORGE.
