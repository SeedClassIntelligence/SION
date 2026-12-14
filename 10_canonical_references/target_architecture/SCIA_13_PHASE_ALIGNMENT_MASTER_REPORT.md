# SCIA Thirteen-Phase Alignment Master Report

**Report version:** 1.0  
**Governing directive:** Founder sequence dated 2026-07-19  
**Format law:** This is the single cumulative report for all thirteen phases. No separate phase reports will be created.  
**Current status:** `ALL 13 PHASES COMPLETE - A08 PRODUCTION ENTRY IMPLEMENTED - CANONICAL VERIFICATION COMPLETE - FINAL MONOLITHIC LEGACY RERUN INCOMPLETE DUE RUNNER STALLS`  
**Authority boundary:** Target architecture governs; observed code supplies evidence only.

## Report controls

1. Execute one phase at a time and in numerical order.
2. Append each phase's evidence, findings, decisions, deliverables, and gate result to this report.
3. Do not begin a phase before the previous phase passes its exit gate.
4. Reuse verified recent audits; repeat work only where a documented evidence gap exists.
5. Separate known, inferred, assumed, conflicting, and unknown claims.
6. Record unresolved architecture explicitly; never settle it through implementation convenience.
7. Preserve provenance, rollback, recoverability, and founder authority.
8. No movement, deletion, renaming, archiving, rewiring, or implementation promotion before its authorized phase.

## Thirteen-phase register

| Phase | Purpose | Cumulative report section/deliverables | Exit gate | Status |
|---|---|---|---|---|
| 1 | Freeze architectural authority | Versioned authority set, hashes, frozen rules, open decisions, no-change law | Authority complete, versioned, hashed; unknowns explicit | **COMPLETE** |
| 2 | Complete repository inventory | SCIA Repository Source Inventory covering every relevant object and behavior | Coverage reconciles to repository; records carry evidence/confidence | **COMPLETE** |
| 3 | Trace current runtime | Entry paths, actual call graph, state-flow map, contract-flow map | Every observed entry reaches a terminal outcome or explicit unknown | **COMPLETE** |
| 4 | Classify components | Module/Harness Preliminary Compliance Matrix at file and sub-file responsibility level | Every inventoried responsibility classified or escalated | **COMPLETE** |
| 5 | Define canonical placement | Folder and Package Placement Matrix | Every responsibility has permitted/forbidden contents, dependencies, interfaces, tests, sources | **COMPLETE** |
| 6 | Define dependency rules | Machine-readable dependency/call policy and enforcement design | Every target component covered; Level 2 call matrix preserved | **COMPLETE** |
| 7 | Formalize contracts | Contract Inventory/Gap Report and versioned specifications | Every transfer has schema, provenance, readiness, rejection, immutability, signatures, compatibility | **COMPLETE** |
| 8 | Map loops | Loop Ownership and Control Register | Every loop has owner, entry/exit, maximum, state, artifacts, failure, escalation, human/re-entry rules | **COMPLETE** |
| 9 | Separate harness/module authority | Harness Activation and Containment Matrix | Modules, contracts, state, containment, next calls, and no-bypass rules verified | **COMPLETE** |
| 10 | Plan migration | Incremental Migration/Rewiring Plan and rollback units | Every unit has path, symbols, imports, contracts, state, tests, adapter, rollback, approval | **COMPLETE** |
| 11 | Rewire canonical spine | Canonical Runtime Implementation Map and migration ledger | One end-to-end spine works; alternate paths classified; rollback retained | **COMPLETE** |
| 12 | Enforce architectural compliance | Compliance Test Specification and implemented boundary tests | Ownership, calls, ordering, provenance, failure, regeneration tests pass | **COMPLETE** |
| 13 | Prove and freeze conformance | Final Code Compliance Matrix, traceability, archive/removal ledger, canonical freeze | Every requirement maps to implementation, contract, test, and status | **COMPLETE** |

## Mutation authority by phase

| Phases | Permitted activity |
|---|---|
| 1 | Authority documentation only |
| 2–4 | Read-only inventory, static inspection, and controlled non-mutating execution |
| 5–9 | Placement, dependency, contract, loop, and harness specifications only |
| 10 | Migration planning only; no movement yet |
| 11 | Controlled code/file changes only through approved migration units |
| 12 | Controlled compliance test and necessary conforming implementation changes |
| 13 | Evidence/freeze documentation; removal only through separately approved ledger entries |

---

# Phase 1 — Freeze Architectural Authority

## Phase objective

Freeze canonical names, module and harness responsibilities, contract ownership, calls, runtime sequences, state, memory, regeneration, and placement laws before implementation intervention.

## Frozen authority set

| Artifact | Level | Version | SHA-256 |
|---|---:|---:|---|
| `SCIA_CONSTITUTION_TARGET_AUTHORITY.md` | 1 | 1.0 | `E3E2037A055D943B7C65B80DB7454F4767DDCD2B2AA0786960D8BDF0120D1B7D` |
| `SCIA_ARCHITECTURE_AUTHORITY_DOCUMENT.md` | 2 | 1.0 | `44996EC7AEC60E9DEB446DCBDAE73B0DFE55785999C3350F267455E14ADBB63F` |
| `SCIA_ARCHITECTURAL_COMPLIANCE_STANDARD.md` | Level 2 control | 1.0 | `FF9469D2E876F4024C6E0844C262AAAD37C964A94F0807940F435FD91F263F14` |
| `SCIA_DESIGN_AUTHORITY_HIERARCHY.md` | Authority index | 1.0 | `C5DE0CD4EA943F9825DBC908451824227C315AA116E3F745AD13C06EFDD9CE41` |

Any byte change invalidates its recorded hash and requires a versioned amendment before the changed artifact is treated as frozen authority.

## Frozen decisions

- Level 1→5 authority hierarchy and upward conformance.
- Canonical target module names, sole responsibilities, and explicit non-responsibilities.
- SION greets/carries intent and later executes/delivers an approved plan; it does not think or plan.
- SeedFlow performs mandatory Phases 1–3 and all 43 required methodologies before selection.
- CSS exposes governed assets; SeedLink selects and assembles after valid handoff.
- Expert Runtime performs bounded cognition but cannot self-authorize.
- ExecutionGraph plans and records; it cannot grant permission.
- Governance authorization and required human approval precede execution.
- Per-action checks may narrow or deny authority but never broaden it.
- SCM and CIM remain distinct.
- Plans are versioned/immutable; traces are append-only; terminal outcomes are recorded.
- Post-runtime sequence is SRT-1 → ACES RM → DataCraft → Validation → approved registry and Regenerative Memory admission.
- Regeneration operates on derived copies and never overwrites history.
- Uniform compliance profiles, evidence standards, dispositions, acceptance gates, and drift controls.

## Frozen placement laws

Exact folders are deferred to Phase 5. The governing placement laws are frozen:

1. Folders express architecture; they do not define it.
2. Canonical packages contain only their component's authorized behavior.
3. Harness coordination and module capability remain separate.
4. Contracts are centrally discoverable but retain explicit producer/consumer ownership.
5. Execution adapters remain separate from SION, planning, cognition, and authorization.
6. Reflex Memory and Regenerative Memory remain distinct.
7. Security/Runtime Law remains separate from SRT-1 continuity/reflection.
8. Post-runtime regeneration remains separate from the active mission runtime.
9. Historical, superseded, duplicate, and removed code requires a lineage ledger.
10. Final paths cannot be approved until Phases 2–4 provide repository evidence.

## Open architectural decisions

| ID | Open issue | Current boundary | Resolution point |
|---|---|---|---|
| OAD-001 | Harness count terminology | Directive says eight but names Master plus eight specialized harnesses. Preserve Master as meta-harness plus all eight subordinate responsibilities; do not merge/delete to force a count. | Founder amendment or later explicit confirmation |
| OAD-002 | “Conversation Module / session record” in Phase 11 | May mean CIM, intake/session infrastructure, or a generic record. No new module may be invented; CIM cannot be merged with SCM or session custody. | Phase 7 contract clarification or founder ruling |
| OAD-003 | ACES versus Master/Execution Harness seam | ACES owns approved-work lifecycle state only; no planning, authorization, cognition, or adapter ownership. | Phase 9 |
| OAD-004 | PACE disposition | PACE is not a target canonical module. Preserve it and classify its behaviors; no deletion/promotion/merge. | Phases 2–5 |
| OAD-005 | CIM lifecycle entry | CIM remains distinct and may not lock intent, bypass SeedFlow, execute tools, or absorb SCM. | Phase 7 |
| OAD-006 | SRT-1 continuity/reflection implementation split | Responsibility is frozen; internal service separation remains below Level 2. Security enforcement and MCO oversight may not be reassigned to SRT-1. | Level 3 and Phases 7/9 |

## Phase 1 no-change law

Until Phase 10 approves a migration unit and Phase 11 activates it, prohibit:

- code movement, deletion, renaming, or archiving;
- canonical implementation promotion;
- import or runtime-spine rewiring;
- schema or contract implementation that silently settles an open decision.

## Phase 1 exit gate

| Requirement | Result |
|---|---|
| Names and responsibilities frozen | PASS |
| Harness responsibilities frozen | PASS, with OAD-001 explicit |
| Contract ownership and transfer chain frozen architecturally | PASS; field schemas correctly deferred to Phase 7 |
| Allowed calls frozen | PASS |
| Runtime and regeneration sequences frozen | PASS |
| State and memory boundaries frozen | PASS |
| Placement laws frozen | PASS; exact paths correctly deferred to Phase 5 |
| Unresolved issues explicit | PASS — OAD-001 through OAD-006 |
| Authority versioned and hashed | PASS |
| Code/runtime mutation avoided | PASS |

## Phase 1 disposition

`PHASE 1 COMPLETE — AUTHORITY FROZEN WITH SIX EXPLICIT OPEN DECISIONS`

The only next permitted work is Phase 2: complete read-only repository inventory. All Phase 2 results will be appended below in this same master report.

---

# Phase 2 — Complete Repository Inventory

**Status:** `COMPLETE`

## Phase objective and scope

Establish a repository-wide, read-only source census before runtime tracing or architectural classification. The census covers the workspace tree at `scia-reconstruction-branch`, including the intentionally segmented `scia_isolated` tree, root-level implementations, duplicate package families, tests, documentation, generated material, and quarantined/archive material.

This phase inventories what exists. It does **not** decide what is canonical, compliant, obsolete, safe to delete, or architecturally authoritative.

## Evidence method

| Evidence channel | Observation | Confidence/use |
|---|---|---|
| Filesystem census | Recursive file enumeration excluding cache directories | High; repository coverage denominator |
| Python static census | AST parsing of every actual `.py` file | High for parseable syntax; five explicit exceptions |
| Text/pattern census | Names and declarations for tests, routes, contracts, schemas, registries, loops, pipelines, harnesses, models, and persistence | Medium; discovery index, not architectural classification |
| Content hashes | SHA-256 equality groups across all files | High for byte identity; duplication meaning remains unclassified |
| Preserved Git manifest | `SCIA_PRE_CONVERSION_FILE_MANIFEST.json` at commit `f747ce0...` | High for its declared `scia_isolated` snapshot |
| Prior repository audits | Existing inventories and runtime-universe documents | Supporting evidence only; Phase 3/4 must revalidate behavioral and classification claims |

## Repository identity and provenance

The active filesystem copy has no discoverable `.git` directory at either the workspace root or `scia-reconstruction-branch`. Therefore current branch, current commit, remote, and working-tree status are **UNKNOWN from this copy** and are not inferred.

The preserved pre-conversion manifest records:

| Field | Preserved value |
|---|---|
| Tree root | `scia_isolated` |
| Branch at snapshot | `claude/friendly-pascal-t86q52` |
| Commit at snapshot | `f747ce022a6b7db617d564645aa60ae0e8db4a33` |
| Files at snapshot | 1,997 |

These values identify the historical snapshot only; they do not establish current Git state.

## Whole-repository file census

**Coverage denominator:** 2,457 files after excluding `__pycache__` and `.pytest_cache` contents.

| Top-level area | Files | Inventory interpretation |
|---|---:|---|
| `scia_isolated` | 2,043 | Segmented implementation/documentation tree; explicitly included |
| `_archive_phase0` | 124 | Quarantined historical/extracted material; preserved and inventoried |
| `scia` | 110 | Parallel package family requiring later comparison |
| Repository root | 98 | Root-level implementations, records, and support files |
| `.seed-signatures` | 31 | Signature artifacts |
| `seedlink` | 26 | Root-level SeedLink family |
| `seedflow` | 12 | Root-level SeedFlow family |
| `sion` | 6 | Root-level SION family |
| `scm` | 2 | Root-level SCM family |
| `runtime` | 2 | Runtime support |
| `.github`, `tool_ecosystem`, `scripts` | 1 each | Repository support areas |

| File type | Count |
|---|---:|
| `.skill` | 1,580 |
| `.py` | 576 |
| `.md` | 142 |
| `.json` | 69 |
| `.webp` | 31 |
| `.pdf` | 19 |
| `.zip` | 13 |
| `.html` | 5 |
| `.yaml` / `.yml` | 5 |
| `.txt` | 4 |
| `.csv` | 4 |
| Other observed extensions | 9 |

## Python structure and behavior census

| Object/behavior family | Observed count | Evidence boundary |
|---|---:|---|
| Python source files | 576 | Filesystem |
| Successfully AST-parsed files | 571 | Static syntax |
| Parse exceptions | 5 | All isolated to archive/quarantine paths |
| Package markers (`__init__.py`) | 76 | Package candidates, not canonical packages |
| Class declarations | 2,014 | AST |
| Function/method declarations | 6,853 | AST |
| Import statements | 4,028 | AST; dependency authority deferred to Phase 6 |
| Loop constructs | 2,276 | AST; architectural loop ownership deferred to Phase 8 |
| Dataclass decorators | approximately 797 | Static discovery |
| Main guards | approximately 128 | Entry candidates; runtime status deferred to Phase 3 |
| API route decorators | 27 total | 9 active-tree memory routes, 9 quarantined copies, 9 security routes |
| Test files | 18 | 16 in `scia_isolated`, 2 quarantined |
| Configuration/data files | 74 | 69 JSON, 4 YAML, 1 YML |

Name/declaration discovery also found contract, schema, registry, model, persistence, pipeline, loop, and harness references. Those hits are retained as Phase 3-9 discovery candidates; their names alone do not establish responsibility or authority.

## Parse-exception ledger

The five files below are inventoried at file level but cannot supply trustworthy AST-level symbol evidence:

1. `_archive_phase0/_extracted_QUARANTINED/SEEDLINK/SEEDLINK/cross_domain_validation.py` - indentation error at line 1.
2. `_archive_phase0/_extracted_QUARANTINED/SEEDLINK/SEEDLINK/cultural_knowledge_integration.py` - indentation error at line 1.
3. `_archive_phase0/_extracted_QUARANTINED/SEEDLINK/SEEDLINK/modular_intelligence_library.py` - indentation error at line 2.
4. `_archive_phase0/_extracted_QUARANTINED/scia_core_sion_node.py/scia_core_sion_node.py/sion_manager.py` - unterminated string at line 112.
5. `_archive_phase0/_extracted_QUARANTINED/genesis_engine.py/genesis_engine.py/llm_analyst.py` - syntax error at line 853.

Disposition remains `PRESERVE / UNKNOWN BEHAVIOR`. Their quarantined location does not authorize deletion.

## Baseline reconciliation for `scia_isolated`

| Measure | Count |
|---|---:|
| Preserved baseline rows | 1,997 |
| Current files | 2,043 |
| Current paths not present in baseline spelling | 47 |
| Baseline paths not present in current spelling | 1 |
| Actual evidenced deletions | 0 |

The one apparent missing path is the Git-escaped spelling of `greta_muller.skill` with the `u` represented by UTF-8 escape bytes; the current Unicode-named file exists and appears among the 47 additions under its decoded spelling. This is a normalization/display artifact, not an evidenced removal. Net current growth relative to the manifest is therefore 46 files.

The additions consist primarily of constitution/reconstruction evidence (32), state-machine and reflection/persona-swarm implementation additions (8), memory state artifacts (3), integrity-domain files (3), and the decoded Unicode skill-path reconciliation.

## Duplicate and historical-family census

SHA-256 comparison across all 2,457 files found:

| Measure | Count |
|---|---:|
| Duplicate content groups | 149 |
| Files participating in duplicate groups | 347 |
| Copies beyond one representative per group | 198 |
| Archive/legacy/quarantine path matches | 195 |

Observed duplicate families include SeedLink implementations, methodology-evolution code, memory code, persona data, empty package markers, and copies shared between active-looking and quarantined trees. Byte identity is verified; canonicality, reachability, and disposition are not. No duplicate was moved or removed.

## Reused prior evidence

The following existing artifacts prevent repetition while remaining subordinate to the frozen authority:

- `MASTER_COMPONENT_INVENTORY.md` and `COMPREHENSION_INVENTORY.md` - prior component/file discovery.
- `SCIA_RUNTIME_CODE_UNIVERSE.md` - 258 previously identified runtime candidates.
- `SCIA_RUNTIME_CODE_UNIVERSE_CLASSIFIED.md` - prior reachability labels to be revalidated, not adopted as current architectural truth.
- Runtime source, entry-path, responsibility, contract, and call-graph audits under `constitution/runtime_reconstruction` - inputs to Phase 3 evidence expansion.

## Phase 2 evidence rules carried forward

Every later statement must distinguish at least these channels: observed in code, observed in tests, observed in founder-ratified authority, observed in comments/docs, observed only in Cognitive Blueprints, inferred, and unknown. Terms such as `live`, `canonical`, `sovereign`, `dead`, or `obsolete` are prohibited unless their required evidence has been established in the relevant later phase.

## Phase 2 exit gate

| Requirement | Result |
|---|---|
| Entire repository tree included, including `scia_isolated` | PASS |
| Coverage reconciled to filesystem denominator | PASS - 2,457/2,457 files enumerated |
| Python objects and behaviors statically enumerated | PASS - 571/576 parsed; five explicit quarantined exceptions |
| Baseline manifest reconciled | PASS - Unicode spelling artifact isolated; no evidenced deletion |
| Tests, configs, routes, packages, archives, generated and duplicate material included | PASS |
| Prior audits reused without promoting their conclusions | PASS |
| Evidence/confidence boundaries explicit | PASS |
| Runtime or code mutation avoided | PASS |

## Phase 2 disposition

`PHASE 2 COMPLETE - REPOSITORY CENSUS RECONCILED WITH FIVE EXPLICIT QUARANTINED PARSE EXCEPTIONS`

The only next permitted work is Phase 3: trace the current runtime exactly. Phase 3 will reuse the prior call-graph artifacts, verify them against the present tree, and append its results below in this same report.

---

# Phase 3 - Trace Current Runtime Exactly

**Status:** `COMPLETE`

## Phase objective and language control

Trace repository-observed entry paths, calls, state transfers, contract transfers, authorization branches, and terminal outcomes without promoting any implementation to canonical architectural authority.

`Repository-observed entry` means a callable definition, self-entry block, or repository caller exists. It does not mean production entry, deployment entry, founder-ratified entry, or canonical runtime.

## Revalidated entry-family matrix

| Entry family | Code | Tests | Founder authority | Comments/docs | Blueprint | Current evidence status |
|---|---|---|---|---|---|---|
| Bootstrap: `python -m scia.bootstrap` / `bootstrap_scia()` | Definition and `__main__` caller observed in both `scia` and `scia_isolated` | No dedicated current test located | No mission-entry ratification | Described as ignition/readiness | Not established as mission lifecycle | Repository-observed startup entry; separate from mission processing |
| `MissionRunner.run(MissionInput)` | Definition and complete staged call path observed | Direct callers across SeedLink, PACE, and LLM integration tests | Not ratified as canonical mission entry | Implementation describes a complete mission runner | Partial conceptual overlap | Repository-observed, test-called mission path |
| `run_governed_mission()` / `StateMachineDriver.run_governed()` | Definition and S0-S8 call path observed | No direct automated caller found | Not ratified as canonical entry | Self-declares "sovereign live entry" | State terminology overlaps prior blueprint material | Executable declared entry; sovereign/canonical claim unverified |
| `MissionTraverse.begin_mission()` | Definition; called by `StateMachineDriver` | No direct test caller found | Not independently ratified as entry | Described as S0-S3 composition | Partial organ-sequence overlap | Repository-observed internal entry behind driver |
| Root orchestrator/self-entry family | Multiple `__main__` and self-entry definitions | No current governed-suite callers found | None identified | Historical/legacy claims vary | Unknown | Self-entry candidates; external/deployment status unknown |

Repository-wide reference search found no caller of `run_governed_mission()` beyond its definition. It found direct `MissionRunner` construction and execution in three current test modules. This proves different repository use, not architectural precedence.

## Repository-observed MissionRunner path

`MissionRunner.run()` currently invokes or coordinates this sequence:

1. Intake classification.
2. `SionOrchestrator.birth()` and `begin_cognition()` when SION is available.
3. SPDI instance creation and per-stage validation.
4. SeedFlow processing.
5. SeedLink selection.
6. PACE processing.
7. Methodology execution.
8. Persona consultation through the runner's swarm processor path.
9. Output shaping.
10. Reflection.
11. Execution decision.
12. SION cognition completion and reclamation.
13. Conditional code-generation enrichment and `SionOrchestrator.execute()` when authorization and a compiled action plan exist.
14. Result construction, memory recording, SION continuation, lineage summary, and growth-system handoff metadata.

Each stage contract failure returns a `MissionResult` with `success=False`. The normal path returns a `MissionResult` whose success is computed from all recorded stage execution flags. SION birth, reclamation/execution, memory recording, continuation, and several provenance operations catch exceptions as non-blocking; therefore a returned mission result does not by itself prove those side effects succeeded.

### MissionRunner state and artifact flow

| Transfer | Repository-observed artifact/state | Evidence boundary |
|---|---|---|
| Intake -> SeedFlow | Intake stage output | Code and tests |
| SeedFlow -> SeedLink | SeedFlow stage output | Code and tests |
| SeedLink -> PACE/methodology/persona | SeedLink output reused by three downstream stages | Code and tests; target ownership deferred |
| PACE -> persona consultation | `pace_output` | Code and tests |
| Methodology + persona -> output shaping | Two stage outputs plus SeedLink output | Code and tests |
| Stage set -> reflection | Recorded stages plus shaped/swarm output | Code; partial tests |
| Reflection -> execution decision | Reflection output | Code |
| Decision -> SION reclamation | Decision plus serialized stage records | Code; world-action branch not directly proven by governed suite |
| Result -> memory/provenance | `MissionResult`, memory record attempt, lineage and growth handoff metadata | Code; persistence failure is non-blocking |

## Repository-observed StateMachineDriver path

`StateMachineDriver.run_governed()` currently implements these branches:

1. S0-S3 through `MissionTraverse.begin_mission()`, or through an injected UIP.
2. Front-half refusal -> memory commit attempt -> `blocked_pre_plan` result.
3. S4 -> `ExecutionGraphEngine.run()` and an execution-plan package.
4. S5 -> signature-chain append and `S5AuthorizationGate.evaluate()`.
5. Gate denial -> memory commit attempt -> `blocked_at_gate` result; S6 is not invoked.
6. Gate approval without supplied `approved_steps` -> S6 recorded as skipped -> memory commit attempt -> `authorized_awaiting_steps`.
7. Gate approval with supplied steps -> `SionExecutionAuthority.run_execution()` via a tool registry.
8. Executed branch -> enforcement and reflection through two SRT-1-facing implementations.
9. SRT-1/reflection halt -> `halted_by_srt1`; otherwise `executed`.
10. All implemented terminal branches attempt S8 memory commit and return `GovernedMissionResult`.

The code catches memory persistence errors and returns a non-persisted error object while still recording the S8 trace state as passed. Therefore `memory_committed=True` in the driver law score means the trace contains the S8 passed record; it does **not** independently prove durable persistence.

### StateMachineDriver contract flow

| Transfer | Repository-observed contract/artifact | Status |
|---|---|---|
| S0-S3 -> S4 | Unified Intelligence Package | Code observed; direct driver test absent |
| S4 -> S5 | Execution plan package, signature, risk/rollback map | Code observed |
| S5 -> S6 | Gate decision plus externally supplied `approved_steps` | Code observed; source of approval list external/unknown |
| S6 -> S7 | Execution response | Code observed only when steps supplied |
| S7 -> S8 | Enforcer decision, reflection report, mission reflection | Code observed |
| Any terminal branch -> S8 | Memory record attempt plus state trace | Code observed; durable persistence not guaranteed |

## Parallel implementation conflicts preserved for Phase 4+

| Responsibility | MissionRunner family | StateMachineDriver family | Evidence-bounded result |
|---|---|---|---|
| Mission entry | Test-called `MissionRunner.run()` | Uncalled wrapper `run_governed_mission()` | Multiple repository-observed entry forms; canonicality unresolved |
| Front-half composition | Runner-specific stages/processors | `MissionTraverse` organ composition | Different implementations |
| Persona realization | PACE plus `SwarmProcessor` | PersonaSwarm through Traverse | Relationship unresolved |
| Planning | Earlier planning-like stages and SION compiled plan | Explicit ExecutionGraph S4 | Ownership/order conflict |
| Authorization | SION reclamation plus `BoundaryGate` | S5 gate plus signature chain | Multiple gates; scope relationship unresolved |
| Execution | `WorldActionsExecutor` through SION | `SionExecutionAuthority` plus `ToolRegistry` | Multiple execution adapters |
| Reflection | Runner reflection stage before execution decision | SRT-1 reflection/enforcement after execution | Ordering and responsibility conflict |
| Memory | `MemoryProcessor` during result construction | Mandatory S8 memory attempt | Contract equivalence and persistence semantics unresolved |
| Termination | `MissionResult` after stage/result builder | Named governed outcomes ending in S8 trace | No single repository-wide termination contract |

## Controlled test observations

| Command/scope | Observation | Authorized conclusion |
|---|---|---|
| `python -m pytest --collect-only -q tests` | 78 current tests collected | Governed test denominator is 78 |
| `python -m pytest -vv tests` | 75 tests visibly passed before the 180-second command limit at the first of the final three tests | No failure observed in those 75; full-command completion not established |
| Final three SeedLink module-selection tests run separately | 3 passed with 6 warnings | All 78 collected tests are accounted for as passing across the split execution |
| Broad `python -m pytest -q` | Collection stopped on two archived POC files missing `bs4` and one security test importing absent `security.seed_signature` | Repository-wide unscoped pytest is not green |

Warnings include deprecated `datetime.utcnow()` use and three tests returning booleans instead of asserting. Passing tests establish exercised behavior only; they do not ratify architecture.

## Explicit runtime unknowns

1. Which entry, if any, is used by an external deployment or caller outside this repository.
2. Whether `run_governed_mission()` was an incomplete migration intended to replace `MissionRunner`.
3. Which mission entry is founder-ratified as production authority.
4. Whether `BoundaryGate` and S5 are nested scopes, alternatives, or generations.
5. Whether the two execution adapters have distinct authorized domains.
6. Whether the two memory paths share a durable contract.
7. Whether a trace-level S8 pass may lawfully coexist with failed persistence.
8. How S9/S10 post-runtime work is invoked; neither observed mission family establishes a complete automatic regeneration path.
9. Runtime status of self-entry root orchestrators outside tests and repository callers.

## Phase 3 exit gate

| Requirement | Result |
|---|---|
| Repository-observed startup and mission entry families identified | PASS |
| Actual calls tied to implementation rather than architectural labels | PASS |
| State and artifact transfers recorded | PASS |
| Authorization and execution branches recorded | PASS |
| Observed mission branches reach a returned terminal result or explicit unknown | PASS |
| Test evidence distinguished from code, founder authority, docs, and blueprints | PASS |
| Parallel implementations preserved without canonical selection | PASS |
| External/deployment and self-entry uncertainty explicit | PASS |
| Runtime/code mutation avoided | PASS |

## Phase 3 disposition

`PHASE 3 COMPLETE - TWO DISTINCT MISSION FAMILIES VERIFIED; CANONICAL ENTRY AND DEPLOYMENT AUTHORITY REMAIN UNRESOLVED`

The only next permitted work is Phase 4: classify every inventoried responsibility against the frozen authority at file and sub-file level. Classification will not itself move, merge, archive, or delete code.

---

# Phase 4 - Classify Components Against Frozen Authority

**Status:** `COMPLETE`

## Classification law

This phase applies the directive's dispositions: `CONFORMANT`, `PARTIALLY CONFORMANT`, `MISPLACED`, `RESPONSIBILITY DRIFT`, `DUPLICATE`, `ORPHANED`, `STUB`, `LEGACY-COMPATIBLE`, `SUPERSEDED`, `CONTRADICTORY`, `UNKNOWN`, `ARCHIVE-ONLY`, and `REMOVE`.

A classification is not movement or deletion authority. In particular:

- `DUPLICATE` requires later canonical selection.
- `ORPHANED` requires proof of intended ownership before reconnection or archiving.
- `SUPERSEDED` requires verified replacement.
- `REMOVE` is not assigned in this phase because approval and replacement verification do not yet exist.
- One file may receive multiple responsibility-level classifications.

## Runtime and harness responsibility matrix

| File/component | Responsibility examined | Classification | Authority comparison and required later action |
|---|---|---|---|
| `harness/mission_runner.py` | End-to-end lifecycle coordination and staged contract checks | PARTIALLY CONFORMANT | Preserves ordered stages, lineage, result, and memory attempts; later retain only authorized Master/sub-harness coordination through formal contracts |
| same | Direct ownership of intake, SeedFlow, SeedLink, PACE, methodology execution, persona consultation, output, reflection, authorization/execution | RESPONSIBILITY DRIFT | Decompose by target harness/module owner; the runner must not implement their cognition or policy |
| same | Reflection before execution decision and possible action | CONTRADICTORY | Target reflection consumes completed immutable plan/trace/result; move pre-execution quality review to the correct runtime gate and reserve SRT-1 reflection for post-execution |
| same | Success result despite non-blocking memory/SION side-effect failures | PARTIALLY CONFORMANT | Terminal contract must distinguish result construction, verified delivery, durable commit, and partial failure |
| `core_architecture/state_machine/state_machine_driver.py` | Explicit S0-S8 state progression and gate-before-execution | PARTIALLY CONFORMANT | Sequence is closer to target but contracts and ownership are incomplete |
| same | Raw input accepted directly into `MissionTraverse` | CONTRADICTORY | Frozen target requires admitted/confirmed IntentLock and signed CognitiveHandoffPackage before SeedFlow |
| same | `approved_steps` supplied as an argument | CONTRADICTORY | Replace with verified immutable ApprovedExecutionPackage and exact plan/version/authority envelope |
| same | SRT-1 reflection/enforcement and trace-level S8 pass after persistence error | RESPONSIBILITY DRIFT | Separate security/runtime enforcement from SRT-1 interpretation; durable commit status must reflect actual persistence |
| `harness/mission_traverse.py` | SION/SeedFlow/SeedLink/PersonaSwarm composition | LEGACY-COMPATIBLE | Useful organ adapters exist, but direct composition bypasses frozen harness and transfer boundaries; adapt behind contracts |
| `harness/sion_orchestrator.py` | Mission custody, reclamation, authorized execution, delivery/lineage coordination | PARTIALLY CONFORMANT | Preserve bookend custody/execution responsibilities after contract formalization |
| same | Cognition lifecycle, compiled action-plan creation/mutation, knowledge-gap/genesis behavior | RESPONSIBILITY DRIFT | SION cannot think, plan, select, or generate personas; separate these behaviors to their canonical owners |
| `harness/boundary_gate.py` | Per-action boundary decision | PARTIALLY CONFORMANT | Candidate BoundaryGate behavior; scope must be subordinated to ApprovedExecutionPackage and may only narrow authority |
| `security/s5_authorization_gate.py`, `s5_gate_engine.py` | Plan authorization | PARTIALLY CONFORMANT | Candidate Governance/S5 behavior; must consume the formal plan and approval contracts |
| `harness/reflection_processor.py` | Pre-result pipeline reflection | MISPLACED | Quality/completeness checks may remain pre-execution under verification; post-execution interpretation belongs to SRT-1 |
| `harness/memory_processor.py` | Mission result persistence | PARTIALLY CONFORMANT | Candidate terminal-record adapter; working, immutable execution, and durable regenerative stores must be separated |
| `harness/swarm_processor.py` | Persona consultation/synthesis | MISPLACED | Capability belongs behind PersonaSwarm/Expert Runtime, not inside a general runner |
| `harness/pace_processor.py` and `core_architecture/pace/*` | Persona activation/construction/gap behaviors | LEGACY-COMPATIBLE | PACE is not a canonical target module; distribute valid retrieval/fit/APC/activation behavior to SeedLink, APC, and PersonaSwarm after contract mapping |
| Root orchestration files (`scia_*orchestrator.py`, `scia_wired_pipeline.py`) | Older self-entry runtimes | ORPHANED | No current governed-suite callers; preserve until deployment/external use is resolved |

## Canonical module implementation-family matrix

| Frozen component | Observed implementation families | Classification | Principal evidence gap/action |
|---|---|---|---|
| SION | `harness/sion_orchestrator.py`; `core_architecture/sion/*`; root `sion/*`; older SION/SCION files | DUPLICATE + PARTIALLY CONFORMANT + RESPONSIBILITY DRIFT | Select bounded custody/execution behavior; remove cognition/planning only through migration |
| ACES Execution Engine | `aces_execution_engine.py` and lifecycle/routing references | ORPHANED / UNKNOWN | Runtime relationship and distinction from ACES RM require Phase 7/9 contract proof |
| SeedFlow | `harness/seedflow_processor.py`; `core_architecture/seedflow/*`; root `seedflow/*`; archived alternative | DUPLICATE + PARTIALLY CONFORMANT | No observed family yet proves mandatory 13/17/13 execution with all 43 signed receipts |
| SeedLink | runner registry/stack path; `core_architecture/seedlink/*`; root `seedlink/*`; archived legacy clusters | DUPLICATE + PARTIALLY CONFORMANT | Preserve post-SeedFlow extraction/selection; formal handoff, eligibility, fit, versioning, and refusal contracts are incomplete |
| PersonaSwarm | `harness/swarm_processor.py`; `core_architecture/persona_swarm/*`; root/legacy persona swarm files | DUPLICATE + PARTIALLY CONFORMANT | Separate SeedLink selection/APC activation from bounded expert consultation and synthesis |
| ExecutionGraph | `security/execution_graph.py`; `core_architecture/execution_graph/*` | DUPLICATE + PARTIALLY CONFORMANT | Consolidate immutable plan graph and append-only trace graph without authorization or dispatch |
| ToolInvoker/ToolChain | `world_actions/world_actions_executor.py`; `tool_ecosystem/*`; SION execution-engine adapters | DUPLICATE + LEGACY-COMPATIBLE | Establish adapter registry, single-use directive, idempotency, trace, rollback, and verification contracts |
| Seed Signature / Lineage | signature engines/chains, `.seed-signatures`, lineage index | PARTIALLY CONFORMANT | Multiple signature models need one contract and key/trust policy; current lineage behavior is useful but fragmented |
| Security / Runtime Law | SPDI, S5, boundary, sovereign-defense, SRT enforcement files | RESPONSIBILITY DRIFT + PARTIALLY CONFORMANT | Separate authorization, per-action boundary, security enforcement, and post-runtime reflection |
| SRT-1 | `core_architecture/srt1_reflection/*`; `security/srt1*`; runner reflection | DUPLICATE + RESPONSIBILITY DRIFT | Preserve post-execution reflection/continuity; move runtime enforcement to Security/Runtime Law |
| Reflex Memory | active mission memory/context references | UNKNOWN | No single bounded working-context implementation and contract established |
| Regenerative Memory | `memory/state/regenerative_memory.json` and memory services | PARTIALLY CONFORMANT / UNKNOWN | Admission enforcement, immutable versioning, and separation from mission memory require proof |
| ACES RM | `aces_rm/*` refinement/extraction/ingestion families | PARTIALLY CONFORMANT + ORPHANED | Valid derived-copy refinement candidates exist; active-runtime reachability is mostly absent, which is not itself a defect for post-runtime work |
| DataCraft | `datacraft/*` plus current tests | PARTIALLY CONFORMANT | Candidate construction and validation behavior is tested; direct-registry exclusion and signed admission chain need contracts |
| MCO | metacognitive/autopoietic engine families | DUPLICATE + UNKNOWN | Whole-system observation must be separated from self-mutation and runtime authority |
| CSS Registry | CSS registry/loader and skill banks | PARTIALLY CONFORMANT | Large asset bank exists; eligibility, version, admission, exposure, and query contracts need consolidation |
| SCM | `scm/*`, `scia/scm_domain/*`, root SCM files | DUPLICATE + PARTIALLY CONFORMANT | Preserve consent/contribution behavior; separate ideation and mission execution |
| CIM | `conversation_ideation_mode.py` and conversational orchestrator candidates | ORPHANED + UNKNOWN | Bounded ideation contract and relationship to intake/SCM are not established; OAD-002 remains open |
| APC | `apc_lifecycle.py`, PACE gap/construction files, genesis/persona factory candidates | DUPLICATE + RESPONSIBILITY DRIFT | APC may act only on verified CapabilityGapRequest and cannot self-admit personas |
| Teams Mode | team/persona collaboration references | UNKNOWN | No authoritative bounded collaboration package identified |
| Provider Interface | LLM/provider interfaces and code-generation bridge | PARTIALLY CONFORMANT + RESPONSIBILITY DRIFT | Provider calls require explicit caller authorization and bounded payload; provider must not silently plan or expand scope |

## Contract and state classification

| Observed object/state family | Classification | Reason |
|---|---|---|
| Plain-dictionary stage outputs passed by MissionRunner | LEGACY-COMPATIBLE | Transfer behavior exists but lacks frozen schemas, readiness, signatures, immutability, and compatibility fields |
| MissionInput / MissionResult / StageResult | PARTIALLY CONFORMANT | Useful runtime envelopes, but they collapse multiple authoritative contracts and terminal statuses |
| Driver `GovernedMissionResult` / state trace | PARTIALLY CONFORMANT | Explicit outcomes and sequence exist; trace/persistence truth and target contract names diverge |
| UIP and execution-plan package | LEGACY-COMPATIBLE | Candidate inputs to ExpertRuntimeResult/ExecutionPlanGraph migration; equivalence not assumed |
| ExecutionGraph plan objects | PARTIALLY CONFORMANT | Planning structures exist; immutable submission/version and separate trace requirements incomplete |
| Gate decisions and action requests | PARTIALLY CONFORMANT | Authorization evidence exists; ApprovedExecutionPackage is absent |
| `approved_steps` list | CONTRADICTORY | A raw list cannot carry frozen authority, expiry, signatures, scope, and plan-version binding |
| Memory JSON/state records | UNKNOWN | Presence is verified; ownership, durability, admission, privacy, and mutation semantics require Phase 7 |
| Growth-system handoff dictionary | PARTIALLY CONFORMANT | Correctly avoids synchronous growth calls, but is not the formal ReflectionArtifact/refinement chain |

## Loop classification

The Phase 2 AST census found 2,276 loop constructs. Most are local iteration and are not architectural loops. Their owner follows their enclosing classified responsibility. The following architectural loop families require dedicated Phase 8 treatment:

| Loop family | Preliminary classification |
|---|---|
| SeedFlow three-phase/43-method completion | PARTIALLY CONFORMANT / UNKNOWN completeness |
| SeedLink fit/reselection/gap handling | PARTIALLY CONFORMANT |
| Persona consultation/conflict resolution | PARTIALLY CONFORMANT |
| Execution replan/retry/rollback | PARTIALLY CONFORMANT / fragmented |
| SRT-1 reflection/continuity | RESPONSIBILITY DRIFT across pre- and post-execution paths |
| ACES RM/DataCraft regeneration | ORPHANED from a verified automatic post-runtime controller |
| MCO evolution proposal | UNKNOWN; automatic mutation would be CONTRADICTORY |

No loop is authorized as unbounded or self-authorizing.

## Non-runtime repository-family coverage

| Inventory family | Classification | Coverage rule |
|---|---|---|
| 1,580 `.skill` assets and intelligence-bank data | UNKNOWN pending CSS admission/eligibility proof | Preserve; content presence is not active eligibility |
| Frozen target authority documents | CONFORMANT authority artifacts | Govern lower levels; modification requires amendment |
| Older blueprints/audits/doctrine documents | LEGACY-COMPATIBLE, SUPERSEDED, or UNKNOWN by their existing authority markers | Preserve provenance; they cannot overrule Levels 1-2 |
| 18 governed/current and quarantined test files | PARTIALLY CONFORMANT | Current scoped suite supplies evidence; archived/broken tests remain explicit |
| Archive/quarantine tree | ARCHIVE-ONLY unless a current importer is later proven | Preserve as historical evidence; no restoration/deletion implied |
| Root and `scia` parallel source families | DUPLICATE, LEGACY-COMPATIBLE, or UNKNOWN | File-level reachability ledger retained; canonical selection deferred |
| Images, PDFs, ZIPs, CSVs, JSON/YAML and signatures | ARCHIVE-ONLY, SUPPORTING EVIDENCE, or UNKNOWN according to enclosing authority/owner | Preserve and validate provenance before use |
| Five unparsable quarantined Python files | ARCHIVE-ONLY + UNKNOWN behavior | No active promotion; no deletion authority |

The existing 258-row runtime universe remains the file-level reachability index beneath this responsibility matrix. Its labels describe imports/callers only. This Phase 4 section supplies architectural disposition by behavior and covers remaining repository assets through explicit family rules.

## Escalation register

| ID | Decision requiring later authority | Current classification |
|---|---|---|
| P4-E01 | Canonical mission entry and migration relationship between the two mission families | UNKNOWN |
| P4-E02 | Canonical implementation within each duplicate organ family | DUPLICATE |
| P4-E03 | BoundaryGate versus S5 scope | UNKNOWN / PARTIALLY CONFORMANT |
| P4-E04 | CIM/session-record ownership | UNKNOWN |
| P4-E05 | ACES execution lifecycle seam | UNKNOWN |
| P4-E06 | Reflex versus mission versus regenerative memory implementation ownership | UNKNOWN |
| P4-E07 | SRT-1 continuity/reflection versus security enforcement split | RESPONSIBILITY DRIFT |
| P4-E08 | External/deployment use of root self-entry orchestrators | ORPHANED / UNKNOWN |
| P4-E09 | Admission status of skill-bank assets | UNKNOWN |

## Phase 4 exit gate

| Requirement | Result |
|---|---|
| Runtime files and families tied to prior file-level reachability index | PASS |
| Classification performed by behavior, including mixed files | PASS |
| Canonical module families classified | PASS |
| Harness, contract, state, loop, test, archive, data, and documentation families classified | PASS |
| Unknowns escalated rather than silently decided | PASS - P4-E01 through P4-E09 |
| No classification treated as movement/deletion authority | PASS |
| Code/runtime mutation avoided | PASS |

## Phase 4 disposition

`PHASE 4 COMPLETE - RESPONSIBILITY-LEVEL CLASSIFICATION ESTABLISHED; NO FILE DISPOSITION EXECUTED`

The only next permitted work is Phase 5: define the canonical folder and package placement matrix. Exact paths will be specifications only; no file will move in Phase 5.

---

# Phase 5 - Canonical Folder and Package Placement Matrix

**Status:** `COMPLETE`

## Placement law

The paths below are the target physical expression of the frozen architecture. They do not promote current files merely because their names resemble a target package. Migration sources remain in place until an approved Phase 10 unit is executed in Phase 11.

The canonical import root is `scia`. `scia_isolated`, root-level organ folders, and current parallel packages are migration sources, not final package authorities.

## Canonical repository topology

```text
scia/
  constitution/
  bootstrap/
  contracts/
    mission/ cognition/ intelligence/ execution/
    governance/ memory/ regeneration/ collaboration/ infrastructure/
  harnesses/
    master/ governance/ intake/ seedflow_cognitive/
    handoff/ css_registry/ seedlink_assembly/
    expert_runtime/ execution_continuity/
  modules/
    sion/ aces/ seedflow/ seedlink/ persona_swarm/ execution_graph/
    seed_signature/ security_runtime_law/ srt1/ aces_rm/ datacraft/
    mco/ css_registry/ scm/ cim/ cognitive_reconstitution/
    apc/ teams_mode/ provider_interface/ cross_platform/
  execution/
    tool_invoker/ tool_chain/ adapters/
  memory/
    reflex/ regenerative/
  interfaces/
    human/ delivery/ providers/ tools/ platform/
  persistence/
    events/ artifacts/ lineage/ runtime_state/ durable_memory/
  registries/
    adapters/ schemas/ contract_versions/
  validation/
  tests/
    architecture/ contracts/ harnesses/ modules/ runtime/ regeneration/ migration/
  archive/
```

`archive/` is a lineage-preserving destination defined here but unavailable for use until a migration/disposition unit is approved. Cognitive assets belong in versioned stores exposed through CSS, not mixed into module implementation packages.

## Authority and infrastructure placement

| Component | Canonical package | Permitted contents | Forbidden contents | Public interface / state | Tests and migration sources |
|---|---|---|---|---|---|
| Constitution | `scia.constitution` | Frozen authority, amendment records, compliance profiles | Runtime behavior, mutable policy shortcuts | Read-only authority/version lookup; no runtime mission state | Hash/freeze and supersession tests; current target-authority documents |
| Bootstrap | `scia.bootstrap` | Configuration loading, environment/startup checks, dependency assembly, process ignition | Mission cognition, planning, authorization, tool dispatch | `bootstrap_scia(config) -> SciaApp`; startup state only | Startup/failure tests; current `scia*/bootstrap/*` |
| Contracts | `scia.contracts.<domain>` | Versioned immutable schemas, validators, compatibility metadata | Module algorithms, orchestration, persistence implementations | Contract constructors/validators; no owned business state | Round-trip, rejection, version, signature tests; current dataclasses/plain dictionaries as migration inputs |
| Interfaces | `scia.interfaces.<boundary>` | Ports/protocols for human, delivery, provider, tool, platform boundaries | Concrete adapters, cognition, policy decisions | Stable abstract interfaces; no persistent state | Conformance/fake-adapter tests; current provider/tool/delivery abstractions |
| Persistence | `scia.persistence.<store>` | Store implementations, transactions, append/version mechanics | Architectural ownership decisions, cognition, authorization | Repository/store ports; owns storage mechanics, not semantic authority | Durability, atomicity, immutability tests; current memory/frame/signature stores |
| Registries | `scia.registries.<kind>` | Technical registries for adapters, schemas, and contract versions | CSS cognitive selection/admission, mission reasoning | Register/resolve/version interfaces | Collision/version tests; current tool/schema registries |
| Validation | `scia.validation` | Cross-contract truth, safety, provenance, quality, admission validators | Candidate generation, automatic admission, tool execution | ValidationResult and AdmissionDecision production | Negative/adversarial tests; current validation engines |

## Harness placement matrix

| Harness | Canonical package | Permitted contents | Forbidden contents | Public interface and state | Required contracts/tests | Migration sources |
|---|---|---|---|---|---|---|
| Master meta-harness | `scia.harnesses.master` | Lifecycle activation, ordered routing, containment, terminal routing | Cognition, selection, planning, authorization policy, adapters | `run(MissionEnvelope) -> TerminalMissionRecord`; lifecycle state only | All transfer contracts; no-bypass and every-terminal-path tests | `harness/mission_runner.py`, driver coordination portions |
| Governance | `scia.harnesses.governance` | Policy orchestration, S5/human approval routing, decision evidence | Planning, cognition, tool dispatch | `authorize(ExecutionPlanGraph) -> ApprovedExecutionPackage/refusal`; approval workflow state | Plan/approval/signature contracts; deny-by-default tests | S5/boundary/security orchestration portions |
| Intake | `scia.harnesses.intake` | Admission, clarification, IntentLock lifecycle, mission custody handoff | SeedFlow cognition, stack selection, tools | `admit(RawRequest) -> CognitiveHandoffPackage/refusal`; intake state | RawRequest through CognitiveHandoffPackage; ambiguity/consent tests | intake stage and bounded SION intake portions |
| SeedFlow Cognitive | `scia.harnesses.seedflow_cognitive` | Enforce three phases/43 methods, receipts, completion | Stack/persona selection, planning, authorization | `cognize(CognitiveHandoffPackage) -> EpistemologicalPackage`; phase/receipt state | Receipt completeness/order tests | SeedFlow processor/phase coordination portions |
| Handoff/Package | `scia.harnesses.handoff` | Readiness, completeness, provenance, signature and immutability validation | Cognition, selection, execution | `validate(EpistemologicalPackage) -> SeedLinkHandoffPackage/refusal`; transfer state only | Mutation/replay/rejection tests | current live-contract validators and handoff code |
| CSS Registry | `scia.harnesses.css_registry` | Governed exposure and admission workflow coordination | Mission selection, candidate generation, direct truth decision | query/admit coordination; registry transaction state | AssetExposure/Admission contracts; unvalidated-exclusion tests | CSS loaders/registry coordination |
| SeedLink Assembly | `scia.harnesses.seedlink_assembly` | Extraction, fit, eligibility, selection, APC requests, stack assembly | SeedFlow cognition, expert synthesis, authorization | `assemble(SeedLinkHandoffPackage) -> ActiveIntelligenceStack/refusal`; assembly state | Fit/gap/version/provenance tests | runner SeedLink stage, core/root SeedLink families, PACE selection portions |
| Expert Runtime | `scia.harnesses.expert_runtime` | Activate approved stack, bounded consultation/conflict resolution/synthesis | Asset selection from raw banks, permission, tools | `consult(ActiveIntelligenceStack) -> ExpertRuntimeResult`; consultation state | Attribution/conflict/gap/quality tests | SwarmProcessor and PersonaSwarm coordination portions |
| Execution/Continuity | `scia.harnesses.execution_continuity` | Approved execution routing, trace, verification, delivery, SRT-1/memory/regeneration handoffs | Plan invention, permission creation, candidate admission | `execute(ApprovedExecutionPackage) -> TerminalMissionRecord`; execution lifecycle state | Per-action boundary, trace, rollback, delivery, commit tests | driver back half, SION execution coordination, result builder portions |

## Runtime module and execution placement matrix

| Component | Canonical package | Permitted / forbidden contents | Public interface and owned state | Required contracts/tests | Migration sources |
|---|---|---|---|---|---|
| SION | `scia.modules.sion` | Mission custody, intent carrying, approved execution coordination, verified delivery / no cognition, selection, planning, self-authorization, adapters | intake and execute/deliver ports; mission custody and append-only delivery/execution records | IntentLock, CognitiveHandoffPackage, ApprovedExecutionPackage, ExecutionDirective, VerifiedExecutionResult, DeliveryArtifact; no-plan-mutation tests | `harness/sion_orchestrator.py`, `core_architecture/sion/*`, root `sion/*` |
| ACES | `scia.modules.aces` | Approved internal job lifecycle/routing / no governance, cognition, permission, unapproved external dispatch | lifecycle service; ExecutionLifecycleRecord | lifecycle transition/authorization inheritance tests | ACES execution-engine families |
| SeedFlow | `scia.modules.seedflow` | Deterministic phases 1-3 and 43 methods / no selection, persona activation, planning, tools | cognition service; phase state and receipts | CognitiveHandoffPackage/EpistemologicalPackage; 13/17/13 receipt tests | SeedFlow processor/core/root/archive families |
| SeedLink | `scia.modules.seedlink` | Post-SeedFlow extraction, eligibility, fit, selection, correlation, composition / no SeedFlow cognition, final synthesis, tools | assembly capabilities; ActiveIntelligenceStack ownership under harness | SeedLinkHandoffPackage/ActiveIntelligenceStack; timing/fit/gap tests | core/root/runner SeedLink families |
| PersonaSwarm | `scia.modules.persona_swarm` | Qualified expert realization, consultation, conflict resolution, synthesis / no self-selection, permission, tools | expert runtime service; contribution/synthesis state | ActiveIntelligenceStack/ExpertRuntimeResult; boundedness/attribution tests | swarm processor and persona-swarm families |
| ExecutionGraph | `scia.modules.execution_graph` | Immutable planning and append-only execution history / no permission, tool dispatch, cognition | plan and trace services; owns graph versions/events | ExpertRuntimeResult, ExecutionPlanGraph, ExecutionTraceEvent; immutability/append tests | both execution-graph families |
| ToolInvoker | `scia.execution.tool_invoker` | Validate/dispatch one authorized adapter / no planning, initiation, authority expansion | invoke port; single-call state and result | ExecutionDirective/ToolResult; idempotency/scope tests | WorldActionsExecutor single-action behavior, tool engine portions |
| ToolChain | `scia.execution.tool_chain` | Approved sequencing, dependencies, retry, rollback, aggregation / no authorization or plan invention | chain port; chain state/compensation trace | ExecutionDirective/AggregatedToolResult; retry/rollback tests | tool ecosystem and SION chain portions |
| Adapters | `scia.execution.adapters.<capability>` | Concrete bounded external capability adapters | No policy, orchestration, cognition, embedded credentials | Tool adapter protocol; adapter-local transient state | Contract/sandbox/failure tests | current file/API/communication/project/data/shell/Git dispatchers |
| Seed Signature | `scia.modules.seed_signature` | Signing, verification, lineage binding / no truth, permission, cognition | sign/verify ports; signature records | SignatureRecord and lineage contracts; tamper/key/version tests | signature-chain/engine and lineage families |
| Security/Runtime Law | `scia.modules.security_runtime_law` | Policy, permission, risk, isolation, enforcement, escalation / no cognition, selection, planning, execution | evaluate/enforce ports; policy decision records | PlanAuthorizationRequest, BoundaryDecision, SecurityEvent; deny/escalation tests | S5, BoundaryGate, SPDI, sovereign-defense, SRT enforcement portions |

## Memory, regeneration, and oversight placement

| Component | Canonical package | Permitted / forbidden contents | Public interface and owned state | Required tests | Migration sources |
|---|---|---|---|---|---|
| SRT-1 | `scia.modules.srt1` | Continuity plus post-execution interpretation over immutable evidence / no runtime permission/enforcement, history mutation, admission | continuity/reflect ports; append-only ReflectionArtifact | source-hash, uncertainty, no-mutation tests | `core_architecture/srt1_reflection/*`, non-enforcement SRT portions |
| Reflex Memory | `scia.memory.reflex` | Active mission working context and recall / no durable truth or authorization | scoped read/write snapshot; working context | isolation, expiry, least-privilege tests | active context portions of memory services |
| Regenerative Memory | `scia.memory.regenerative` | Validated durable intelligence / no unvalidated admission, history overwrite, reasoning | admit/read-version ports; durable admitted records | AdmissionDecision-required, version/history tests | regenerative state/store portions |
| ACES RM | `scia.modules.aces_rm` | Derived-copy normalization/refinement / no original mutation, active execution, self-admission | refine port; RefinementArtifact | original-hash and provenance tests | `aces_rm/*` refinement families |
| DataCraft | `scia.modules.datacraft` | Candidate reusable knowledge generation / no original mutation, self-validation, direct registry write | construct port; CandidateKnowledgeAsset | candidate-only and no-direct-admission tests | DataCraft engines/tests |
| MCO | `scia.modules.mco` | Whole-system observation and governed proposals / no silent mutation, permission, admission | observe/propose ports; observation/proposal records | read-only and approval-required tests | metacognitive/autopoietic families |
| CSS Registry module | `scia.modules.css_registry` | Discover/index/version/expose eligible assets / no mission selection or unvalidated admission | query/version/admit-after-decision ports; catalog state | eligibility/version/admission tests | CSS registries, loaders, intelligence banks |
| Cognitive Reconstitution | `scia.modules.cognitive_reconstitution` | Validated post-runtime repair/evolution of derived cognition / no active mission changes or self-approval | reconstitute/propose ports; candidate evolution records | offline-only, approval, no-history-mutation tests | cognitive reconstitution/methodology evolution families |

## Collaboration and extension placement

| Component | Canonical package | Permitted / forbidden contents | Interface/state/tests | Migration sources |
|---|---|---|---|---|
| SCM | `scia.modules.scm` | Consented co-creation, attribution, licensing, candidate seed publication / no CIM ownership, mission execution, auto-admission | contribution port; consent/attribution state; consent/licensing/no-direct-admission tests | all SCM families |
| CIM | `scia.modules.cim` | Bounded ideation and occurrence packaging / no SCM absorption, IntentLock, SeedFlow bypass, tools | ideate port; occurrence state; separation/no-execution tests | conversation ideation and bounded conversational candidates |
| APC | `scia.modules.apc` | Candidate persona construction after verified capability gap / no team selection, self-registration, permission | construct/refuse port; candidate state; verified-gap/no-self-admission tests | APC lifecycle, PACE construction/gap, genesis candidates |
| Teams Mode | `scia.modules.teams_mode` | Governed participant collaboration / no module authority, selection, permission, security policy | collaborate port; participant/workflow state; scope/consent tests | team collaboration candidates |
| Provider Interface | `scia.modules.provider_interface` plus `scia.interfaces.providers` | Explicitly authorized bounded provider calls / no architectural or reasoning authority | invoke-provider port; request/result only; authorization/data-minimization tests | LLM interfaces, augmenters, code-generation bridge provider portions |
| Cross-Platform Deployment | `scia.modules.cross_platform` plus `scia.interfaces.platform` | Protocol translation, portable packages, governed state carryover / no authority weakening or architecture changes | translate/export/import ports; mapping state; equivalence/security tests | bridge/deployment/export candidates |

## Physical separation invariants

1. Harness packages may import module public interfaces and contracts, never module internals.
2. Modules may not import harness implementations.
3. `execution.adapters` cannot import cognition, planning, or governance implementations.
4. `memory.reflex` and `memory.regenerative` share no writable store.
5. Security enforcement is not placed under SRT-1.
6. CSS technical exposure is distinct from SeedLink mission selection.
7. Candidate generation packages cannot import registry or durable-memory write implementations.
8. Archived or migration-source packages cannot be imported by the canonical runtime.
9. Tests mirror the authoritative component and boundary being tested.
10. Contracts are centrally discoverable but their producer, consumer, and state owner remain explicit.

## Phase 5 exit gate

| Requirement | Result |
|---|---|
| Canonical folder and package defined for every frozen component | PASS |
| Master plus eight subordinate harnesses placed | PASS |
| Permitted and forbidden contents specified | PASS |
| Public interfaces and state ownership specified | PASS |
| Required contract/test families specified | PASS |
| Migration-source families identified without canonical promotion | PASS |
| Infrastructure and archive boundaries included | PASS |
| No files moved, renamed, archived, or deleted | PASS |

## Phase 5 disposition

`PHASE 5 COMPLETE - CANONICAL PHYSICAL PLACEMENT SPECIFIED; REPOSITORY REMAINS UNMOVED`

The only next permitted work is Phase 6: define machine-readable dependency and call rules plus their enforcement design. No package migration is authorized by this placement matrix alone.

---

# Phase 6 - Dependency and Call Policy

**Status:** `COMPLETE`

## Policy model

The dependency model is default-deny. An import or runtime call is lawful only when an explicit rule allows the source component to depend on the target boundary. Permission to import an interface does not grant permission to call every operation on its implementation.

Policy evaluation order:

1. Deny archive and migration-source imports from canonical packages.
2. Deny module-to-harness implementation imports.
3. Deny adapter-to-policy/cognition imports.
4. Apply explicit component deny rules.
5. Apply explicit allow rules for public interfaces and contracts.
6. Deny any unmatched dependency.

## Machine-readable policy specification

The YAML below is the authoritative Phase 6 policy source embedded in this single report. Phase 12 may extract it mechanically but may not reinterpret it.

```yaml
policy:
  id: SCIA-DEPENDENCY-POLICY
  version: 1.0
  mode: default_deny
  canonical_root: scia
  public_boundary_suffixes: [api, ports, protocols, contracts]

global_denies:
  - {from: "scia.*", to: "scia.archive.*"}
  - {from: "scia.*", to: "scia_isolated.*"}
  - {from: "scia.*", to: "seedflow.*|seedlink.*|sion.*|scm.*"}
  - {from: "scia.modules.*", to: "scia.harnesses.*"}
  - {from: "scia.execution.adapters.*", to: "scia.modules.*|scia.harnesses.*"}
  - {from: "scia.contracts.*", to: "scia.modules.*|scia.harnesses.*|scia.execution.*|scia.persistence.*"}
  - {from: "scia.interfaces.*", to: "scia.modules.*|scia.harnesses.*|scia.execution.adapters.*"}

layer_rules:
  scia.constitution: [scia.contracts.infrastructure]
  scia.contracts: []
  scia.interfaces: [scia.contracts]
  scia.persistence: [scia.contracts, scia.interfaces]
  scia.execution.adapters: [scia.contracts.execution, scia.interfaces.tools]
  scia.modules: [scia.contracts, scia.interfaces]
  scia.harnesses: [scia.contracts, scia.interfaces, scia.modules]
  scia.validation: [scia.contracts, scia.interfaces, scia.modules.seed_signature]
  scia.bootstrap: [scia.constitution, scia.contracts, scia.interfaces, scia.persistence, scia.execution, scia.modules, scia.harnesses, scia.validation]

component_rules:
  scia.modules.sion:
    allow: [scia.contracts.mission, scia.contracts.execution, scia.contracts.governance, scia.interfaces.human, scia.interfaces.delivery, scia.interfaces.tools, scia.modules.seed_signature]
    deny: [scia.modules.seedflow.internal, scia.modules.seedlink.internal, scia.modules.persona_swarm.internal, scia.modules.execution_graph.planning_internal, scia.modules.aces_rm, scia.modules.datacraft]
  scia.modules.aces:
    allow: [scia.contracts.execution, scia.interfaces.tools]
    deny: [scia.harnesses.governance, scia.modules.seedflow, scia.modules.seedlink, scia.modules.security_runtime_law.internal]
  scia.modules.seedflow:
    allow: [scia.contracts.mission, scia.contracts.cognition, scia.modules.seed_signature, scia.memory.reflex.ports]
    deny: [scia.modules.seedlink.internal, scia.modules.persona_swarm, scia.modules.execution_graph, scia.modules.sion, scia.execution, scia.memory.regenerative]
  scia.modules.seedlink:
    allow: [scia.contracts.cognition, scia.contracts.intelligence, scia.modules.css_registry.ports, scia.modules.apc.ports, scia.modules.seed_signature]
    deny: [scia.modules.seedflow.internal, scia.modules.persona_swarm.internal, scia.modules.security_runtime_law, scia.execution]
  scia.modules.persona_swarm:
    allow: [scia.contracts.intelligence, scia.modules.apc.ports, scia.memory.reflex.ports, scia.modules.seed_signature]
    deny: [scia.modules.css_registry.internal, scia.modules.security_runtime_law, scia.modules.sion, scia.execution]
  scia.modules.execution_graph:
    allow: [scia.contracts.intelligence, scia.contracts.execution, scia.modules.seed_signature, scia.persistence.events.ports, scia.persistence.lineage.ports]
    deny: [scia.modules.security_runtime_law.internal, scia.execution.adapters, scia.modules.seedflow, scia.modules.seedlink]
  scia.execution.tool_invoker:
    allow: [scia.contracts.execution, scia.interfaces.tools, scia.execution.adapters, scia.persistence.events.ports]
    deny: [scia.modules.seedflow, scia.modules.seedlink, scia.modules.persona_swarm, scia.modules.execution_graph.planning_internal, scia.harnesses.governance]
  scia.execution.tool_chain:
    allow: [scia.contracts.execution, scia.execution.tool_invoker.ports, scia.persistence.events.ports]
    deny: [scia.execution.adapters.direct, scia.modules.security_runtime_law.internal, scia.modules.execution_graph.planning_internal]
  scia.modules.seed_signature:
    allow: [scia.contracts.governance, scia.persistence.lineage.ports, scia.interfaces.infrastructure]
    deny: [scia.modules.security_runtime_law.policy, scia.modules.seedflow, scia.modules.seedlink, scia.execution]
  scia.modules.security_runtime_law:
    allow: [scia.contracts.governance, scia.contracts.execution, scia.modules.seed_signature, scia.persistence.events.ports, scia.interfaces.human]
    deny: [scia.modules.seedflow.internal, scia.modules.seedlink.internal, scia.modules.persona_swarm.internal, scia.modules.execution_graph.planning_internal, scia.execution.adapters]
  scia.modules.srt1:
    allow: [scia.contracts.execution, scia.contracts.memory, scia.contracts.regeneration, scia.persistence.events.ports, scia.persistence.artifacts.ports, scia.memory.reflex.ports, scia.memory.regenerative.read_ports, scia.modules.seed_signature]
    deny: [scia.modules.security_runtime_law.internal, scia.execution, scia.modules.css_registry.write_ports, scia.memory.regenerative.write_ports]
  scia.memory.reflex:
    allow: [scia.contracts.memory, scia.persistence.runtime_state.ports]
    deny: [scia.memory.regenerative.internal, scia.modules.security_runtime_law, scia.execution]
  scia.memory.regenerative:
    allow: [scia.contracts.memory, scia.contracts.regeneration, scia.persistence.durable_memory.ports, scia.modules.seed_signature]
    deny: [scia.modules.datacraft, scia.modules.aces_rm, scia.execution, scia.harnesses.expert_runtime]
  scia.modules.aces_rm:
    allow: [scia.contracts.regeneration, scia.persistence.artifacts.ports, scia.modules.datacraft.ports, scia.modules.seed_signature]
    deny: [scia.execution, scia.modules.sion, scia.memory.regenerative.write_ports, scia.modules.css_registry.write_ports]
  scia.modules.datacraft:
    allow: [scia.contracts.regeneration, scia.persistence.artifacts.ports, scia.modules.seed_signature]
    deny: [scia.execution, scia.modules.css_registry.write_ports, scia.memory.regenerative.write_ports, scia.modules.security_runtime_law.authorization]
  scia.modules.mco:
    allow: [scia.contracts.infrastructure, scia.contracts.regeneration, scia.persistence.events.read_ports, scia.persistence.artifacts.read_ports]
    deny: [scia.execution, scia.harnesses.governance, scia.modules.css_registry.write_ports, scia.memory.regenerative.write_ports]
  scia.modules.css_registry:
    allow: [scia.contracts.intelligence, scia.contracts.regeneration, scia.persistence.artifacts.ports, scia.modules.seed_signature]
    deny: [scia.modules.seedlink.selection_internal, scia.modules.persona_swarm, scia.execution]
  scia.modules.scm:
    allow: [scia.contracts.collaboration, scia.modules.seed_signature, scia.validation.ports, scia.interfaces.human]
    deny: [scia.modules.cim.internal, scia.modules.sion.execution, scia.execution, scia.modules.css_registry.write_ports]
  scia.modules.cim:
    allow: [scia.contracts.collaboration, scia.interfaces.human, scia.modules.seed_signature]
    deny: [scia.modules.scm.internal, scia.harnesses.intake.intent_lock_internal, scia.modules.seedflow, scia.execution]
  scia.modules.cognitive_reconstitution:
    allow: [scia.contracts.regeneration, scia.persistence.artifacts.ports, scia.validation.ports, scia.modules.seed_signature]
    deny: [scia.harnesses.master, scia.execution, scia.modules.css_registry.write_ports, scia.memory.regenerative.write_ports]
  scia.modules.apc:
    allow: [scia.contracts.intelligence, scia.persistence.artifacts.ports, scia.validation.ports, scia.modules.seed_signature]
    deny: [scia.modules.seedlink.selection_internal, scia.modules.persona_swarm.team_selection, scia.modules.css_registry.write_ports, scia.execution]
  scia.modules.teams_mode:
    allow: [scia.contracts.collaboration, scia.interfaces.human, scia.modules.seed_signature]
    deny: [scia.modules.seedlink, scia.modules.security_runtime_law.policy, scia.execution]
  scia.modules.provider_interface:
    allow: [scia.contracts.infrastructure, scia.interfaces.providers, scia.modules.seed_signature]
    deny: [scia.harnesses, scia.modules.security_runtime_law.internal, scia.execution.adapters]
  scia.modules.cross_platform:
    allow: [scia.contracts.infrastructure, scia.interfaces.platform, scia.modules.seed_signature, scia.validation.ports]
    deny: [scia.constitution.write, scia.modules.security_runtime_law.bypass, scia.execution]

harness_call_rules:
  master: [governance, intake, seedflow_cognitive, handoff, css_registry, seedlink_assembly, expert_runtime, execution_continuity]
  governance: [security_runtime_law, seed_signature, human_approval, execution_continuity]
  intake: [sion.intake, seed_signature, seedflow_cognitive]
  seedflow_cognitive: [seedflow, seed_signature, handoff]
  handoff: [seed_signature, seedlink_assembly]
  css_registry: [css_registry, validation, seed_signature]
  seedlink_assembly: [seedlink, css_registry.query, apc, seed_signature, expert_runtime]
  expert_runtime: [persona_swarm, reflex_memory, execution_graph, seed_signature, governance]
  execution_continuity: [sion.execution, boundary_gate, tool_chain, execution_graph.trace, verification, delivery, srt1, reflex_memory, regenerative_handoff]
```

## Runtime-call preconditions

Static import permission is insufficient for these calls:

| Call | Required precondition |
|---|---|
| Intake -> SeedFlow | Valid signed CognitiveHandoffPackage referencing confirmed IntentLock |
| Handoff -> SeedLink | Complete signed EpistemologicalPackage with all 43 receipts |
| SeedLink -> APC | Verified CapabilityGapRequest |
| SeedLink -> Expert Runtime | Ready, signed ActiveIntelligenceStack |
| Expert Runtime -> ExecutionGraph | Valid signed ExpertRuntimeResult |
| ExecutionGraph -> Governance | Immutable versioned ExecutionPlanGraph |
| Governance -> SION execution | Current signed ApprovedExecutionPackage, including required human approval |
| SION -> ToolInvoker/ToolChain | Single-use ExecutionDirective bound to approved plan/node and successful boundary decision |
| Tool execution -> delivery | VerifiedExecutionResult; failures and residual risks retained |
| Execution/Continuity -> SRT-1 | Completed immutable plan, trace, result, and continuity context |
| SRT-1 -> ACES RM | Signed ReflectionArtifact and derived-copy authorization |
| DataCraft -> validation | Non-authoritative CandidateKnowledgeAsset |
| Validation -> CSS/Regenerative Memory | Signed approved AdmissionDecision |

## Cycle and direction rules

1. Runtime direction is forward through contracts; rejection returns a new result, not a mutable backward reference.
2. Replanning creates a new ExecutionPlanGraph version; it never mutates the submitted graph.
3. ExecutionGraph may receive append-only trace events from execution infrastructure but cannot call an adapter.
4. SeedLink may request APC and retry assembly under a bounded harness loop; APC cannot call SeedLink selection internals.
5. SRT-1 may send findings to the regeneration handoff; ACES RM/DataCraft cannot call active mission harnesses.
6. CSS may notify future discovery after admission; it cannot trigger the mission that produced the candidate.
7. MCO produces proposals only; no proposal edge may terminate directly in code, policy, registry, or durable-memory mutation.

## Enforcement design

| Control | Phase 12 implementation target | Failure behavior |
|---|---|---|
| AST import-boundary test | Resolve every canonical import to package/component and apply YAML rules | CI hard failure with source, target, and violated rule |
| Dependency graph test | Build directed package graph and detect forbidden edges/cycles | CI hard failure; graph artifact retained |
| Public-boundary test | Reject imports of another component's non-public modules | CI hard failure |
| Archive isolation test | Reject canonical imports from archive or migration sources | CI hard failure |
| Contract precondition tests | Exercise every cross-component call with missing/invalid/stale/unsigned contracts | Deny/refuse expected; bypass fails test |
| Runtime call tracing | Emit source component, target component, contract ID/version, run ID, decision | Missing/illegal edge halts or quarantines according to contract |
| Adapter containment test | Ensure adapters expose only registered tool protocol and cannot import policy/cognition | CI hard failure |
| Candidate admission test | Prove DataCraft/APC/Reconstitution cannot write CSS or Regenerative Memory | CI hard failure and runtime denial |
| Plan/trace immutability test | Mutation attempts fail; trace accepts append only | CI hard failure |
| Policy drift hash | Hash extracted policy and compare to authority version | Build fails until a versioned authority amendment exists |

## Current-tree conformance boundary

The current repository does not yet implement these canonical packages, so this policy is a migration target, not a claim that current imports conform. Phase 3 and Phase 4 already establish representative violations: modules/harness logic are mixed in `MissionRunner`; SION performs planning/cognition-adjacent work; driver execution accepts raw `approved_steps`; execution adapters and authorization exist in parallel families; and SRT-1 reflection/enforcement are conflated.

Phase 10 will bind each violation to a migration unit. Phase 11 will rewire packages. Phase 12 will implement the checks. No import was changed in Phase 6.

## Phase 6 exit gate

| Requirement | Result |
|---|---|
| Default-deny machine-readable policy defined | PASS |
| Every frozen module and execution component covered | PASS |
| Master plus eight harness call scopes covered | PASS |
| Level 2 allowed/forbidden call matrix preserved | PASS |
| Runtime contract preconditions separated from import permission | PASS |
| Cycle/direction rules explicit | PASS |
| Static, runtime, and CI enforcement design specified | PASS |
| Current conformance not falsely claimed | PASS |
| No imports or runtime code changed | PASS |

## Phase 6 disposition

`PHASE 6 COMPLETE - DEFAULT-DENY DEPENDENCY AND CALL POLICY SPECIFIED; ENFORCEMENT DEFERRED TO PHASE 12`

The only next permitted work is Phase 7: formalize every authoritative transfer contract and record gaps between those specifications and current objects.

---

# Phase 7 - Formal Contract Specifications and Gap Inventory

**Status:** `COMPLETE`

## Contract law

Every cross-component transfer uses an immutable versioned envelope. Plain dictionaries may be accepted only by an explicitly temporary migration adapter; they are never authoritative contracts merely because their keys resemble one.

All contracts use UTC timestamps, globally unique contract IDs, stable correlation/run IDs, canonical component identities, deterministic content hashing, explicit readiness, provenance, and signature records. A change to required meaning creates a new major version. Additive optional fields create a minor version. Consumers must reject unknown major versions and preserve unknown optional fields when relaying a compatible minor version.

## Common immutable envelope

| Field | Type / rule | Required purpose |
|---|---|---|
| `contract_name` | canonical enum/string | Identifies the authoritative contract |
| `contract_version` | semantic version | Compatibility decision |
| `contract_id` | UUID/ULID | Globally unique artifact identity |
| `correlation_id` | immutable ID | Links the end-to-end mission/regeneration chain |
| `run_id` | immutable ID | Identifies this execution or post-runtime run |
| `producer` / `intended_consumer` | canonical component IDs | Prevents boundary ambiguity |
| `created_at` / `expires_at` | UTC; expiry nullable only when contract permits | Freshness and replay control |
| `parent_contract_ids` | ordered immutable IDs | Transfer lineage |
| `source_artifact_refs` | hash-bound references | Evidence provenance without source mutation |
| `readiness` | `draft`, `ready`, `blocked`, `rejected`, `expired`, `superseded` | No inference from field presence |
| `limitations` / `unresolved_items` | immutable lists | Required uncertainty disclosure |
| `content_hash` | canonical serialization hash | Tamper detection |
| `signature_records` | one or more SignatureRecord refs | Producer/approval integrity |
| `extensions` | namespaced map | Forward-compatible optional data only |

Once `readiness=ready` and signed, content is immutable. Correction produces a new contract with `supersedes_contract_id`; it never overwrites the prior artifact.

## Standard rejection envelope

Every validator returns either an accepted contract reference or `ContractRejection` containing: `rejection_id`, rejected contract ID/version/hash, validator identity/version, rejection code, evidence paths, human-readable reason, recoverability (`correct`, `clarify`, `replan`, `reauthorize`, `quarantine`, `terminal`), retry limit, required next owner, timestamp, and signature.

Common rejection codes include `SCHEMA_INVALID`, `VERSION_UNSUPPORTED`, `SIGNATURE_INVALID`, `PROVENANCE_INCOMPLETE`, `NOT_READY`, `EXPIRED`, `REPLAY_DETECTED`, `SCOPE_MISMATCH`, `MISSING_APPROVAL`, `FIT_BELOW_THRESHOLD`, `CAPABILITY_GAP`, `POLICY_DENIED`, `VERIFICATION_FAILED`, `ADMISSION_DENIED`, and `STATE_CONFLICT`.

## Mission, cognition, and intelligence contracts

| Contract v1.0 | Producer -> consumer | Contract-specific required fields | Ready/signature rule | Rejection and current gap |
|---|---|---|---|---|
| `RawRequest` | Human/interface -> Intake | occurrence ID, exact user language, channel, consent/privacy context, attachments/refs, locale | Captured without semantic rewriting; source occurrence signed/attested | Reject missing consent/source identity where required. Current `MissionInput` partly maps but adds interpreted fields and lacks the full envelope |
| `IntakeGateResult` | Admission Gate -> SION/Intake | admission status/reasons, safety and source facts, clarification questions, allowed scope | Ready only as admitted or clarification-required; gate signature | Reject/quarantine unsafe or unverifiable intake. No single current equivalent |
| `IntentLock` | SION/Intake -> SeedFlow entry | confirmed intent in user language, scope, constraints, outcomes, exclusions, assumptions approved by user, authority context, confirmation occurrence | User-confirmed version; user/intake attestation plus Seed Signature | Ambiguity returns clarification. Current runner passes raw request; driver lacks IntentLock |
| `CognitiveHandoffPackage` | SION/Intake -> SeedFlow | mission/session IDs, IntentLock ref/version/hash, permitted context refs, memory-access scope, SIG-0, lineage head | Complete, signature-valid, non-expired | Return to intake/halt on invalidity. No current formal equivalent |
| `EpistemologicalPackage` | SeedFlow -> Handoff Harness | phase 1/2/3 outputs, exactly 13/17/13 methodology receipts, structured requirements, assumptions, risks, evidence, provenance | All 43 receipts independently verifiable; SeedFlow signature | Rework SeedFlow; false completion forbidden. Current SeedFlow stage output does not prove complete signed receipts |
| `SeedLinkHandoffPackage` | Handoff -> SeedLink | EpistemologicalPackage ref/hash, need/capability profile, mission constraints, eligible query scope, readiness evidence | Handoff validator and signature verification passed | Reject/return on malformed or unready input. Current handoff dictionaries are legacy-compatible only |
| `AssetExposure` | CSS Registry -> SeedLink/Expert Runtime | query ID, eligible asset IDs/versions/types, provenance, restrictions, fit metadata allowed for selection, registry snapshot/version | Only admitted, current, eligible assets; registry signature | Exclude unvalidated/restricted/expired asset. Current bank/registry loaders lack one proven envelope |
| `CapabilityGapRequest` | SeedLink/PersonaSwarm -> APC | missing capability, evidence, required role/constraints, search attempts, fit threshold, mission/stack refs | Gap verified by owning harness; signed | Refuse speculative/unverified gap. Current PACE/genesis gap objects are not established as equivalent |
| `CandidatePersonaPackage` | APC -> validation/SeedLink | candidate identity, capabilities, construction sources, methodology associations, limitations, validation plan, no-admission flag | Always non-authoritative; APC signature | Quarantine/reject on fabricated provenance or unsafe persona. Current constructed persona pathways require adapters |
| `ActiveIntelligenceStack` | SeedLink -> Expert Runtime | selected asset IDs/versions, personas, methodologies/modules, correlation graph, fit scores/thresholds, gaps/dispositions, constraints, source exposure ref | Fit/readiness/gap policy passed; versioned and signed | Re-select, APC, escalate, or refuse. Current execution stack/UIP candidates are partial |
| `ExpertRuntimeResult` | Expert Runtime -> ExecutionGraph | attributable contributions, conflicts, resolution record, synthesis, recommendation, evidence refs, uncertainty, unresolved issues, execution requirements | Quality/verification gate passed; expert runtime signature | Re-consult/reassemble/refuse. Current persona and methodology outputs remain split dictionaries |

## Planning, authorization, execution, and delivery contracts

| Contract v1.0 | Producer -> consumer | Contract-specific required fields | Ready/signature rule | Rejection and current gap |
|---|---|---|---|---|
| `ExecutionPlanGraph` | ExecutionGraph -> Governance | graph/plan ID, version, immutable nodes, dependencies, resources/tools, inputs/outputs, risk, rollback/compensation, verification criteria, critical path, assumptions | Internally complete, cycle-valid, resource-valid; ExecutionGraph signature | Replan as new version. Current graph package is partial but cannot be equated automatically |
| `PlanAuthorizationRequest` | ExecutionGraph/Expert Harness -> Governance | plan ref/version/hash, requested authority class/scope, risk evidence, policy refs, human-approval requirements, proposed expiry | Exact immutable plan bound; requester signature | Reject scope mismatch/incomplete risk. Current ActionRequest is a migration candidate |
| `ApprovalRecord` | Governance/human approver -> Governance | subject plan/hash, approver identity/authority, decision, permitted scope, constraints, timestamp, expiry, evidence | Required approvers complete; non-repudiable signature | Deny missing/expired/conflicting approval. Current supplied `approved_steps` contains none of this authority |
| `ApprovedExecutionPackage` | Governance -> SION execution | plan ref/version/hash, authority scope, constraints, allowed tools/resources, approval refs, policy decision, expiry, revocation status, signatures | All law/security/provenance/human gates passed and current | Hard stop/replan/escalate. No current formal equivalent |
| `BoundaryDecision` | BoundaryGate -> SION/ToolInvoker | approved package ref, exact node/action, resolved parameters hash, scope/risk checks, allow/deny/narrow result, reason, validity window | May narrow or deny only; boundary signature | Deny on mismatch or stale authority. Current BoundaryGate decisions require formal binding |
| `ExecutionDirective` | SION -> ToolInvoker/ToolChain | approved package and node refs, adapter/capability ID/version, resolved parameters, boundary decision ref, expected effects/verification, idempotency key, timeout | Single-use, unexpired, exact-scope; SION and boundary signatures | Deny replay, unregistered adapter, mismatch. Current action dictionaries and execution contracts are partial |
| `ToolResult` | ToolInvoker -> ToolChain/verification | directive/idempotency refs, adapter version, start/end, status, outputs/effects refs, errors, rollback capability/result, audit events | Adapter and invoker signatures; outputs hash-bound | Mark failed/partial; never conceal effects/errors. Current executor results require normalization |
| `ExecutionTraceEvent` | Runtime participant -> ExecutionGraph trace | event ID, plan/node/directive refs, actor, event type, monotonic sequence, timestamps, input/output/effect hashes, prior-event hash | Append-only, sequence-valid, actor signature | Reject duplicate/out-of-order/tampered event; never edit history. Current trace implementations are fragmented |
| `VerifiedExecutionResult` | Verification -> SION/delivery | plan/trace/tool-result refs, per-criterion results/evidence, actual effects, failures, residual risk, rollback status, overall verified outcome | All required checks resolved; verifier signature | Disclose partial/failure, rollback/halt. No single current formal equivalent |
| `DeliveryArtifact` | SION -> human/output channel | IntentLock ref, verified-result ref, faithful summary, actions/effects, evidence links, failures/residual risk, next requirements | Must match verified result; SION delivery signature | Block misleading/incomplete delivery. Current `MissionResult` is partial and may coexist with failed side effects |
| `TerminalMissionRecord` | Master/Execution Continuity -> persistence | final lifecycle state, all authoritative refs/hashes, delivery status, memory commit status, failure/escalation, completion timestamp | All terminal facts internally consistent; terminal signature | Reject false completion. Current runner and driver terminal semantics diverge |

## Reflection, regeneration, admission, and collaboration contracts

| Contract v1.0 | Producer -> consumer | Contract-specific required fields | Ready/signature rule | Rejection and current gap |
|---|---|---|---|---|
| `WorkingContextSnapshot` | Reflex Memory -> authorized runtime caller | subject scope, permitted context refs, active seeds, retention/expiry, privacy scope | Least-privilege, current, scoped; memory signature | Deny cross-mission/excessive/stale access. No single current formal equivalent |
| `ReflectionArtifact` | SRT-1 -> ACES RM/continuity | immutable plan/trace/result/delivery refs and hashes, continuity findings, fidelity/drift, uncertainty, unresolved items, source-integrity verification | Sources verified; append-only derived artifact; SRT-1 signature | Inconclusive/escalate; source mutation forbidden. Current reflection outputs are split and sometimes pre-execution |
| `RefinementArtifact` | ACES RM -> DataCraft/validation | source/reflection refs, derived-copy hash, normalization/refinement operations, quality evidence, limitations, original hash comparison | Original unchanged; refinement gates passed; ACES RM signature | Reject/quarantine on provenance or original mutation |
| `CandidateKnowledgeAsset` | DataCraft/Reconstitution/APC/SCM -> validation | candidate type/purpose/content ref, source/refinement/contribution refs, limitations, risk/safety metadata, intended eligibility, non-authoritative flag | Candidate schema/safety prechecks passed; producer signature | Reject/quarantine/rework; cannot enter active truth directly |
| `AdmissionDecision` | Validation/Governance -> CSS/Regenerative Memory | candidate ref/hash, decision, truth/safety/provenance/quality/policy evidence, restrictions, target version, approver identities | All required checks and approvals passed; immutable signatures | Candidate remains excluded on any non-approval |
| `RegistryAndMemoryAdmission` | CSS/Regenerative Memory -> future discovery | AdmissionDecision ref, admitted ID/version, lineage, eligibility, retention, supersession, storage/index refs | Decision reverified; store/registry signatures | Refuse write and alert on conflict/duplicate/invalid decision |
| `DurableMemoryRecord` | Regenerative Memory -> governed readers | admitted artifact/version refs, decision/lineage refs, retention/privacy, supersession chain, integrity status | Admitted and persistently verified | Reject unvalidated or history-rewriting write |
| `CandidateSeedContribution` | SCM -> validation | contributor/consent/attribution/licensing refs, contribution content/hash, intended use, restrictions, withdrawal policy | Human ownership and consent verified; SCM signature | Refuse missing consent/attribution/license |
| `IdeationOccurrencePackage` | CIM -> caller/SCM/intake | occurrence ID, prompt/context, branches/ideas, provenance, consent/privacy, non-intent-lock and non-authoritative flags | Bounded scope and caller contract; CIM signature | Refuse unauthorized context; cannot become IntentLock implicitly |
| `TeamInteractionRecord` | Teams Mode -> governed workflow | participants/roles/consents, mission/workflow refs, messages/actions, attribution, boundaries, outcome | Participant scope and consent valid; Teams signature | Refuse unauthorized participant/action; no execution authority |
| `ProviderAuthorization` | Approved caller/Governance -> Provider Interface | caller identity, provider/model/capability, purpose, allowed fields, prohibited data, retention, budget, expiry | Explicit, current, least-data authorization; signature | Deny absent/excessive/stale authorization |
| `ProviderResult` | Provider Interface -> caller | authorization/request refs, provider/model/version, bounded output, usage, safety/provenance metadata, limitations | Output bound to authorization; provider-interface signature | Quarantine malformed/out-of-scope output; informational until owning module validates |
| `PortabilityPackage` | Cross-Platform -> target platform | architecture/contract versions, artifact/state refs, mapping, security equivalence evidence, unsupported features | No weakened invariant; source/target signatures | Refuse lossy or control-weakening translation |

## Signature and lineage contract

`SignatureRecord v1.0` contains signature ID, artifact contract ID/version/hash, signer canonical ID, signer authority/capability, algorithm and key ID/version, signed-at UTC, validity/revocation state, prior lineage signature ID, and verification policy version. It proves integrity and signer attribution only; it does not independently prove truth, readiness, or authorization.

## Current contract-gap summary

| Gap | Current evidence | Required disposition |
|---|---|---|
| Raw dictionaries cross stage boundaries | MissionRunner stage outputs and growth handoff | Temporary adapters only; replace transfer by transfer |
| No confirmed IntentLock/CognitiveHandoff boundary | Both observed mission families | Implement before SeedFlow can be canonical |
| No verified 43-receipt EpistemologicalPackage | Current SeedFlow families | Complete deterministic receipt contract and tests |
| Multiple stack/UIP shapes | SeedLink/PersonaSwarm families | Map fields, select canonical semantics, version adapters |
| Multiple graph and gate objects | Two execution graphs, BoundaryGate, S5 | Bind immutable plan to authorization and trace contracts |
| Raw `approved_steps` accepted | StateMachineDriver | Prohibit in canonical spine; require ApprovedExecutionPackage |
| Execution result/delivery/terminal truth conflated | MissionResult and GovernedMissionResult | Separate ToolResult, VerifiedExecutionResult, DeliveryArtifact, TerminalMissionRecord |
| Trace reports S8 pass after persistence error | Driver law scoring | Make memory commit status evidence-based |
| Reflection split and misordered | Runner reflection plus SRT/security variants | Adopt post-execution ReflectionArtifact; separate enforcement |
| Candidate/admission chain not end-to-end | ACES RM/DataCraft/CSS/memory families | Require signed AdmissionDecision before registry/durable write |
| Consent/collaboration contracts incomplete | SCM/CIM/Teams candidates | Implement explicit occurrence/contribution/interaction envelopes |
| Provider authorization implicit | Augmenters/LLM interfaces/code bridge | Require ProviderAuthorization for every call |

## Compatibility and migration rules

1. Legacy adapters are named `<LegacyType>To<CanonicalContract>Adapter` and live only in migration infrastructure.
2. An adapter records source type/version/hash, field mapping, defaults, dropped fields, uncertainty, and adapter version.
3. Missing required authority, consent, provenance, signature, readiness, or approval cannot be defaulted.
4. Adapter output is rejected if semantic equivalence cannot be demonstrated.
5. Dual-read may be temporary; dual-write to authoritative stores is prohibited unless a migration unit defines reconciliation and rollback.
6. Major contract versions may coexist only through explicit adapters and consumer allowlists.
7. Contract telemetry must report legacy use until it reaches zero before removal approval.

## Phase 7 exit gate

| Requirement | Result |
|---|---|
| Common versioned envelope and rejection schema defined | PASS |
| Producer and consumer defined for every meaningful transfer | PASS |
| Required fields, provenance, correlation/run IDs defined | PASS |
| Readiness, validation, rejection, expiry, and replay rules defined | PASS |
| Immutability and signature requirements defined | PASS |
| Backward-compatibility and adapter rules defined | PASS |
| Current object gaps recorded without false equivalence | PASS |
| No schema/runtime implementation performed | PASS |

## Phase 7 disposition

`PHASE 7 COMPLETE - AUTHORITATIVE CONTRACT CATALOG AND CURRENT GAP INVENTORY ESTABLISHED`

The only next permitted work is Phase 8: map every architectural loop, its owner, bounds, state, artifacts, failure behavior, escalation, human approval, and lawful re-entry.

---

# Phase 8 - Loop Ownership and Control Register

**Status:** `COMPLETE`

## Loop law

Every loop has exactly one lifecycle owner. Participating modules may return results but may not decide whether the loop repeats. An iteration consumes an immutable input contract and produces a new immutable attempt artifact. Retry never overwrites the prior attempt.

Default controls:

- Attempt counters are persisted in the owning harness state and included in terminal records.
- `maximum iterations` means total attempts in one run unless stated otherwise.
- A retry requires a classified recoverable rejection and a material input/state change.
- Identical-input retry is prohibited except for an explicitly transient infrastructure failure with an idempotency key.
- Exhaustion produces a signed terminal/escalation artifact; it never silently falls through.
- Human approval does not reset a counter unless it creates a new run ID and superseding source contract.
- No loop may increase authority, expand scope, weaken validation, or self-admit its output.

## Active mission loop register

| Loop | Owner | Entry -> successful exit | Max | State modified / artifacts | Failure, escalation, human rule, re-entry |
|---|---|---|---:|---|---|
| Intake clarification | Intake Harness | `IntakeGateResult=clarification_required` -> confirmed `IntentLock` and ready `CognitiveHandoffPackage` | 3 clarification rounds | Intake session only; new RawRequest occurrence, gate result, IntentLock version | Exhaustion -> `TERMINAL_UNRESOLVED_INTENT`; escalate to human intake owner. Human response required each round. Re-entry allowed only with new occurrence; no automatic guessing |
| SeedFlow phase progression | SeedFlow Cognitive Harness | Valid CognitiveHandoffPackage -> all phases 1, 2, 3 complete | 1 forward pass per package; phase correction max 1 | Phase state/receipts; EpistemologicalPackage or ContractRejection | Missing/invalid phase -> one correction from failed phase with new receipts; second failure blocks. Human cannot waive 43-method completion. New package version may re-enter |
| Methodology traversal | SeedFlow Cognitive Harness | Phase-specific method set -> exactly 13/17/13 valid receipts | 43 executions; one retry per method only for classified transient failure | Per-method attempt/receipt; completion ledger | Semantic/validation failure blocks phase; transient retry once. Human may resolve missing dependency but cannot fabricate receipt. Resume allowed from signed checkpoint |
| SeedLink fit and assembly | SeedLink Assembly Harness | Ready SeedLinkHandoffPackage + AssetExposure -> ready ActiveIntelligenceStack | 3 assembly attempts | Query snapshot, fit/gap records, stack versions | Below threshold -> alter query/selection once per new evidence; then APC/escalate/refuse. Human may narrow requirements, creating new handoff version. No same-input reselection |
| APC capability-gap resolution | SeedLink Assembly Harness (APC performs capability) | Verified CapabilityGapRequest -> validated CandidatePersonaPackage returned for governed consideration | 2 candidate attempts | Gap state; candidate persona versions/validation results | Failure -> human/expert escalation or mission refusal. APC cannot register candidate. Re-entry requires new gap evidence or requirements version |
| Expert consultation/conflict resolution | Expert Runtime Harness | Ready ActiveIntelligenceStack -> quality-passed ExpertRuntimeResult | 3 consultation rounds | Contribution ledger, conflict record, synthesis versions | Unresolved material conflict/quality failure -> one focused re-consultation then stack reassembly/escalation. Human may clarify objectives but not force false consensus. New stack version resets as new run |
| Execution planning/replanning | Expert Runtime Harness coordinating ExecutionGraph | ExpertRuntimeResult -> complete immutable ExecutionPlanGraph submitted to Governance | 3 plan versions | Plan versions, validation/rejection records | Invalid plan -> replan with cited defects; policy denial may replan only if scope/plan materially changes. Human approval cannot mutate submitted plan. Re-entry is new version only |
| Authorization correction | Governance Harness | PlanAuthorizationRequest -> ApprovedExecutionPackage | 2 submissions per plan version | Authorization case, policy/human approval records | Denial is terminal for unchanged plan. Missing evidence may be corrected once. Human may approve only within authority and cannot bypass hard law. New plan version may re-enter |
| Per-action boundary evaluation | Execution/Continuity Harness | Ready directive candidate -> BoundaryDecision allow/narrow | 1 decision per exact action snapshot | Boundary evaluation record | Denial has no automatic retry. Reauthorization or new plan/node/parameters required. Human cannot expand beyond ApprovedExecutionPackage |
| Tool transient retry | ToolChain Manager | Valid ExecutionDirective + transient classified failure -> successful ToolResult | 3 attempts total by default; contract may lower, never raise above 5 | Chain attempt state, idempotency ledger, ToolResults, trace events | Non-transient, uncertain side effect, or retry exhaustion -> halt/rollback/escalate. Human approval required before retry if effect status unknown. Re-entry requires same idempotency scope or new authorized directive |
| Chain compensation/rollback | ToolChain Manager | Failed/aborted authorized chain -> verified compensated or disclosed residual state | 1 rollback attempt per affected node, reverse dependency order | Compensation state, rollback ToolResults, trace | Rollback failure -> immediate Security/Governance/human escalation; never loop rollback. New corrective mission required for further action |
| Execution verification | Execution/Continuity Harness | Completed ToolResults/trace -> VerifiedExecutionResult | 2 verification passes | Criterion evidence and verification versions | Missing evidence may be recollected once without new world action; failed criterion triggers rollback/halt/replan. Human may adjudicate only explicitly subjective criteria. Re-execution needs new authorization |
| Delivery correction | Execution/Continuity Harness with SION delivery | VerifiedExecutionResult -> faithful signed DeliveryArtifact | 2 formatting/completeness attempts | Delivery draft versions and validation | Cannot change verified facts. Persistent mismatch -> block delivery and escalate. Human may request presentation change, not factual alteration |
| Terminal memory commit | Execution/Continuity Harness | TerminalMissionRecord candidate -> durable terminal persistence acknowledgment | 3 idempotent persistence attempts | Commit attempt ledger and storage acknowledgment | Exhaustion -> terminal outcome `COMPLETED_UNPERSISTED` or failure equivalent, alert operations/human; never record commit as passed. Re-entry allowed only with same hash/idempotency key |
| Provider transient call | Calling harness owns loop; Provider Interface performs call | ProviderAuthorization + bounded request -> valid ProviderResult | 2 attempts unless authorization sets 1 | Provider attempt/usage ledger | Scope/safety/schema denial is non-retryable; transient transport may retry. Budget/expiry cannot be extended automatically. New authorization required for re-entry |

## Post-runtime and regeneration loop register

| Loop | Owner | Entry -> successful exit | Max | State modified / artifacts | Failure, escalation, human rule, re-entry |
|---|---|---|---:|---|---|
| SRT-1 evidence completion/reflection | Execution/Continuity post-runtime controller | Verified immutable mission artifacts -> signed ReflectionArtifact | 2 reflection passes | Reflection attempt state/artifacts only; source read-only | Missing evidence -> one recollection request; uncertainty remains explicit. No source rewrite. Human may supply referenced evidence, creating new source set/version |
| ACES RM refinement | Regeneration controller | ReflectionArtifact + authorized derived copies -> quality-passed RefinementArtifact | 3 refinement versions | Derived-copy workspace and refinement artifacts | Original hash mismatch -> quarantine and stop. Quality failure -> bounded refinement; exhaustion escalates to human regeneration owner. Re-entry requires new reflection or approved refinement strategy |
| DataCraft candidate construction | Regeneration controller | RefinementArtifact -> schema/safety-ready CandidateKnowledgeAsset | 3 candidate versions | Candidate workspace/artifacts only | Failure -> rework within source limits or reject. Human may set purpose/constraints, not declare truth. Never writes registry/memory |
| Validation correction | Validation workflow owner | CandidateKnowledgeAsset -> signed AdmissionDecision | 2 submissions per candidate version | Validation evidence/decisions | Denial terminal for unchanged candidate. Correctable schema/evidence gap may resubmit once. Human approval cannot override hard truth/safety/provenance failure |
| Registry and regenerative admission | CSS Registry Harness coordinating CSS/Regenerative Memory | Approved AdmissionDecision -> RegistryAndMemoryAdmission and DurableMemoryRecord | 2 idempotent transaction attempts | Admission transaction, version/index/durable refs | Conflict/duplicate/invalid decision -> refuse and alert. Human may resolve identity/version conflict through new decision. No partial silent admission; compensation required |
| MCO evolution proposal | Governance-controlled evolution workflow | Observation threshold -> reviewed evolution proposal disposition | 1 proposal per evidence set; 2 review revisions | Observation/proposal/review records | No automatic code/policy/architecture mutation. Unapproved proposal closes or awaits new evidence. Founder/governance approval required for authority changes |
| Cognitive reconstitution | Regeneration controller | Approved reconstitution request -> validated CandidateKnowledgeAsset/evolution package | 3 derived versions | Derived cognition candidate state | Cannot touch active mission or admitted original. Exhaustion rejects/escalates. Admission follows normal Validation loop; no direct re-entry into runtime |

## Collaboration loop register

| Loop | Owner | Bounds and control |
|---|---|---|
| SCM co-creation | SCM workflow owner | Maximum 5 contribution/revision rounds per contribution run; each preserves consent, attribution, and licensing. Withdrawal or missing consent terminates. Candidate output enters validation only |
| CIM ideation | CIM | Maximum 5 bounded ideation branches/rounds per occurrence package; user may stop at any time. No branch becomes IntentLock, mission input, SCM contribution, or executable action without a new explicit contract |
| Teams interaction | Teams Mode | Maximum set by TeamInteraction authorization, hard platform cap 20 interaction turns per run; scope/participant/consent breach terminates and escalates. No participant action gains execution authority |

## Cross-loop prohibitions

1. Intake clarification cannot call SeedFlow until IntentLock is confirmed.
2. SeedFlow correction cannot reduce the required methodology count.
3. SeedLink/APC loops cannot manufacture eligibility or self-register a candidate.
4. Expert consultation cannot authorize execution.
5. Replanning cannot mutate or reuse an already submitted plan version.
6. Tool retry cannot repeat an action whose side effect is unknown without explicit human and governance handling.
7. Verification cannot repair execution evidence by inventing success.
8. Reflection cannot trigger active-world action.
9. Refinement and candidate construction cannot write authoritative stores.
10. Admission cannot start a new regeneration cycle automatically from its own admitted output.
11. MCO cannot close its proposal loop through automatic architecture or code changes.
12. A terminal mission may begin a separately authorized post-runtime run, but the post-runtime run cannot reopen the completed execution trace.

## Current-loop repair map

| Current evidence | Risk | Required migration repair |
|---|---|---|
| MissionRunner stages return early on contract failure | Terminal persistence and explicit escalation are inconsistent | Route every refusal/failure through Master terminal handling and evidence-based commit |
| Driver marks S8 passed even if persistence returns an error object | False terminal truth | Commit loop must require storage acknowledgment before `committed`; otherwise record `COMPLETED_UNPERSISTED` |
| `approved_steps` enables execution branch | Approval provenance and loop ownership absent | Replace with ApprovedExecutionPackage; execution loop cannot begin from raw steps |
| SeedLink/PACE gap and construction paths overlap | Selection, gap, and candidate loops may self-cross | SeedLink Assembly owns retry; APC returns candidate only; validation/admission remain separate |
| Runner reflection occurs before possible execution | Reflection loop consumes incomplete evidence | Move SRT-1 mission reflection after verified execution/terminal evidence; retain pre-execution quality checks under verification/governance |
| Regeneration components mostly lack verified controller reachability | Risk of orphaned or ad hoc self-training | Introduce explicit post-runtime controller with separate run ID and no automatic re-entry |
| Broad exception swallowing in runner side effects | Hidden retry/failure state | Replace with classified failure artifacts, bounded retries, and truthful terminal status |

## Loop telemetry requirements

Every attempt emits: loop ID/version, owner, correlation/run ID, source contract ID/hash, attempt number/max, entry reason, state transition, produced artifact IDs/hashes, rejection/failure class, authority/human decision refs, next action, and terminal status. Loop telemetry is append-only and joins the ExecutionTraceGraph for runtime loops or the regeneration audit trace for post-runtime loops.

## Phase 8 exit gate

| Requirement | Result |
|---|---|
| Runtime, post-runtime, regeneration, collaboration, and evolution loops named | PASS |
| Exactly one owner assigned to every loop | PASS |
| Entry, success exit, and maximum iterations defined | PASS |
| Modified state and produced artifacts defined | PASS |
| Failure, escalation, and human intervention rules defined | PASS |
| Re-entry allowance/prohibition defined | PASS |
| Uncontrolled self-training and authority expansion prohibited | PASS |
| Current loop risks mapped to later repairs | PASS |
| No runtime loop implementation changed | PASS |

## Phase 8 disposition

`PHASE 8 COMPLETE - ALL ARCHITECTURAL LOOPS BOUNDED, OWNED, AND GIVEN TERMINAL CONTROL RULES`

The only next permitted work is Phase 9: separate harness activation/containment authority from module capability and prove the allowed next-call structure.

---

# Phase 9 - Harness Activation and Containment Matrix

**Status:** `COMPLETE`

## Separation law

A module owns one bounded capability. A harness owns when and how that capability participates in a governed runtime. A harness may validate, activate, sequence, contain, and route; it may not implement or redefine the module's sovereign algorithm. A module may validate its own inputs and refuse work; it may not activate a peer module, choose the next harness, expand runtime authority, or persist another component's state.

Every activation uses `HarnessActivation v1.0` containing: activation ID, harness identity/version, target module public capability/version, source contract ID/version/hash, allowed operation, state scope, resource limits, deadline, retry/loop context, authority refs where applicable, expected output contract, permitted next route, and harness signature.

A module returns only its declared output contract or a signed `CapabilityRefusal`. It never calls the next runtime component directly.

## Master meta-harness

| Control | Authoritative rule |
|---|---|
| Activates | The eight subordinate harnesses only; never module internals |
| Validates | MissionEnvelope, lifecycle transition record, subordinate terminal/result envelopes |
| Carries | Correlation/run ID, current lifecycle state, active harness, authoritative contract refs, terminal status |
| Contains | Harness crash, invalid transition, timeout, missing output, illegal next route |
| May invoke next | Governance for startup policy as required; Intake; then the next harness named by the canonical lifecycle; terminal persistence |
| Must never bypass | Any required subordinate harness, Governance/S5, Handoff readiness, verification, terminal commit |
| Must not absorb | Intake interpretation, SeedFlow cognition, SeedLink selection, expert reasoning, planning, authorization policy, tool logic, reflection, admission |

The Master meta-harness is the only component that advances the top-level active mission lifecycle. Subordinate harnesses return a next-route recommendation constrained by their contract; Master validates and performs the transition.

## Eight subordinate harnesses

| Harness | Modules/capabilities it may activate | Contracts it validates | State it carries | Failures it contains | Lawful next harnesses | Never bypass / never absorb |
|---|---|---|---|---|---|---|
| Governance | Security/Runtime Law evaluation, Seed Signature verification; human approval interface | PlanAuthorizationRequest, ExecutionPlanGraph, ApprovalRecord, policy/security evidence | Authorization case, policy versions, requested/granted scope, approval status, expiry/revocation | Policy denial, missing/expired approval, signature/provenance failure, approver conflict | Master for refusal; Execution/Continuity with ApprovedExecutionPackage; Expert Runtime for replan request through Master | Never call tools/SION execution; never invent/modify plan; never perform cognition |
| Intake | Admission Gate, bounded SION intake role, Seed Signature; human clarification interface | RawRequest, IntakeGateResult, IntentLock, CognitiveHandoffPackage | Intake occurrence, clarification counter, mission custody, confirmed intent version | Ambiguity, consent/source failure, unsafe/unadmitted request, clarification exhaustion | Master terminal/refusal or SeedFlow Cognitive | Never call SeedLink, PersonaSwarm, ExecutionGraph, tools; never perform SeedFlow cognition |
| SeedFlow Cognitive | SeedFlow only, plus Seed Signature and scoped Reflex Memory read port | CognitiveHandoffPackage, methodology receipts, EpistemologicalPackage | Phase index, 43-method ledger, checkpoint, permitted context refs | Missing receipt, invalid phase transition, deterministic method failure, incomplete package | Master terminal/refusal or Handoff | Never select assets/personas, call CSS/SeedLink, plan, authorize, execute; never weaken 13/17/13 |
| Handoff/Package | Contract validators, Seed Signature/Lineage verification | EpistemologicalPackage, SeedLinkHandoffPackage | Validation case, source hashes, readiness/provenance/signature status | Schema/readiness/signature/provenance/immutability failure | Master back to SeedFlow for correctable rejection; SeedLink Assembly on acceptance; terminal on exhaustion | Never perform cognition, query/select assets, consult experts, or call tools |
| CSS Registry | CSS Registry module, validation/admission port, Seed Signature | AssetExposure query, AdmissionDecision, RegistryAndMemoryAdmission registry side | Registry snapshot/version, query/admission transaction, eligibility/index state | Invalid query, stale snapshot, unvalidated asset, duplicate/version conflict, partial admission | SeedLink Assembly or Expert Runtime for read exposure; Execution/Continuity post-runtime for admission result | Never select mission assets, construct candidates, consult, authorize, execute; never expose unadmitted assets |
| SeedLink Assembly | SeedLink; CSS query port; APC only on verified gap; Seed Signature | SeedLinkHandoffPackage, AssetExposure, CapabilityGapRequest, CandidatePersonaPackage validation result, ActiveIntelligenceStack | Assembly attempt, query snapshot, candidates, fit/gap ledger, stack version | Inadequate fit, unresolved gap, invalid source/version, APC refusal, readiness failure | Master terminal/refusal; CSS Registry for governed query; Expert Runtime with ready stack | Never call SeedFlow internals, self-register APC output, perform expert synthesis, plan, authorize, execute |
| Expert Runtime | PersonaSwarm; APC on verified runtime gap; scoped Reflex Memory; ExecutionGraph planning capability | ActiveIntelligenceStack, WorkingContextSnapshot, ExpertRuntimeResult, ExecutionPlanGraph | Consultation/contribution/conflict state, synthesis version, planning request/plan refs | Expert refusal, unresolved conflict, quality failure, capability gap, invalid plan | SeedLink Assembly through Master for reassembly; Governance with immutable plan; terminal refusal | Never select from raw CSS, approve plan, call SION execution/tools, mutate submitted plan |
| Execution/Continuity | Bounded SION execution/delivery; BoundaryGate; ToolInvoker/ToolChain; ExecutionGraph trace append; verification; SRT-1; Reflex/terminal memory ports; post-runtime controller | ApprovedExecutionPackage, BoundaryDecision, ExecutionDirective, ToolResult, trace events, VerifiedExecutionResult, DeliveryArtifact, TerminalMissionRecord, ReflectionArtifact and regeneration handoffs | Execution lifecycle, exact approved plan/version/scope, directive/idempotency state, trace head, verification/delivery/commit status, separate post-runtime run refs | Boundary denial, tool/rollback failure, verification failure, delivery mismatch, commit failure, reflection/regeneration handoff failure | Governance for reauthorization; Expert Runtime through Master for replan; CSS Registry post-runtime admission; terminal delivery/persistence | Never invent/mutate plan, broaden authority, admit candidate directly, hide failure, mark persistence successful without acknowledgment |

## Module capability/activation boundary

| Module | Capability it owns | Activation authority | Output boundary | Forbidden peer activation |
|---|---|---|---|---|
| SION | Carry confirmed intent; coordinate already approved execution; deliver verified result | Intake or Execution/Continuity only | CognitiveHandoffPackage, ExecutionDirective, DeliveryArtifact | SeedFlow, SeedLink, PersonaSwarm, ExecutionGraph planning, Governance, regeneration modules |
| ACES | Approved internal job lifecycle/routing | Master or Execution/Continuity within existing authority | ExecutionLifecycleRecord | Governance, cognition, unapproved adapters |
| SeedFlow | Three-phase/43-method cognition | SeedFlow Cognitive only | EpistemologicalPackage/receipts | CSS, SeedLink, PersonaSwarm, ExecutionGraph, tools |
| SeedLink | Eligible extraction/selection/assembly capability | SeedLink Assembly only | ActiveIntelligenceStack candidate/refusal | SeedFlow internals, PersonaSwarm consultation, Governance, tools |
| PersonaSwarm | Bounded expert consultation/synthesis | Expert Runtime only | ExpertRuntimeResult/refusal | CSS selection, Governance, SION execution, tools |
| ExecutionGraph | Immutable plans and append-only traces | Expert Runtime for plan; Execution/Continuity for trace append | ExecutionPlanGraph or accepted trace event | Governance decisions, ToolInvoker/adapters, cognition |
| ToolInvoker | One authorized adapter call | Execution/Continuity or ToolChain using a valid directive | ToolResult | Governance, planning, other modules |
| ToolChain | Approved sequencing/retry/rollback | Execution/Continuity only | Aggregated ToolResult/chain trace | Governance, plan mutation, unregistered adapters |
| Seed Signature | Sign/verify/bind lineage | Any harness through public port within signer authority | SignatureRecord/verification | Truth, readiness, permission or workflow decisions |
| Security/Runtime Law | Policy/risk/permission/enforcement decision | Governance or Execution/Continuity | Signed decision/refusal | Cognition, planning, execution adapters |
| SRT-1 | Continuity and post-execution interpretation | Execution/Continuity post-runtime only | ReflectionArtifact/continuity finding | Security enforcement, execution, admission |
| Reflex Memory | Scoped active context | Authorized runtime harness only | WorkingContextSnapshot | Durable memory, authorization, peer activation |
| Regenerative Memory | Store approved durable intelligence | Execution/Continuity post-runtime admission flow only | DurableMemoryRecord/refusal | DataCraft/ACES RM, active runtime, CSS selection |
| ACES RM | Refine derived copies | Post-runtime controller under Execution/Continuity | RefinementArtifact/refusal | DataCraft activation outside controller, active mission, admission |
| DataCraft | Construct candidate knowledge | Post-runtime controller only | CandidateKnowledgeAsset/refusal | Validation decision, CSS/Regenerative writes |
| MCO | Observe and propose | Master/Governance observation schedule | Observation/EvolutionProposal | Code/policy mutation, authorization, admission |
| CSS Registry | Store/version/expose eligible assets | CSS Registry Harness only | AssetExposure/admission acknowledgment | SeedLink selection, validation decision, execution |
| SCM | Govern co-creation capability | Master/SCM entry workflow | CandidateSeedContribution/refusal | CIM internals, mission execution, direct admission |
| CIM | Bounded ideation | Master/human collaboration entry | IdeationOccurrencePackage | Intake IntentLock, SCM mutation, SeedFlow/tools |
| Cognitive Reconstitution | Produce candidate cognition evolution | Post-runtime controller after approval | CandidateKnowledgeAsset/evolution package | Active runtime, direct admission, architecture mutation |
| APC | Construct candidate persona for verified gap | SeedLink Assembly or Expert Runtime | CandidatePersonaPackage/refusal | Team selection, CSS write, PersonaSwarm activation |
| Teams Mode | Governed participant collaboration | Master or SCM workflow | TeamInteractionRecord | Governance decisions, selection, execution |
| Provider Interface | Bounded external provider invocation | The calling harness named in ProviderAuthorization | ProviderResult/refusal | Other modules/harnesses, planning/selection authority |
| Cross-Platform | Protocol/package translation | Master/deployment workflow | PortabilityPackage/refusal | Constitution changes, weakened security, execution |

## State custody rules

1. Harness state contains control facts and authoritative contract references, not copies that become alternate truth.
2. Module working state exists only for one activation and is returned or discarded according to its contract.
3. Long-lived semantic state belongs to its named owner: mission custody to Intake/SION, plans/traces to ExecutionGraph, working context to Reflex Memory, durable admitted intelligence to Regenerative Memory, CSS catalog to CSS Registry.
4. Harnesses may checkpoint loop state but cannot persist module internals as reusable intelligence.
5. Module output becomes transferable only after the owning harness validates and signs the corresponding contract.
6. Failure containment never converts a failed capability result into success; it selects refusal, retry under Phase 8 bounds, escalation, rollback, or terminal routing.

## No-bypass invariants

1. Human/interface -> Intake Harness -> SION intake; no raw request reaches SeedFlow.
2. SeedFlow -> Handoff Harness -> SeedLink Assembly; no direct SeedFlow-to-SeedLink internal call.
3. CSS Registry Harness exposes; SeedLink Assembly selects.
4. SeedLink Assembly activates PersonaSwarm only through Expert Runtime.
5. PersonaSwarm returns ExpertRuntimeResult; only Expert Runtime activates ExecutionGraph planning.
6. ExecutionGraph submits a plan; only Governance returns authorization.
7. SION execution receives ApprovedExecutionPackage only through Execution/Continuity.
8. Every tool action receives a fresh BoundaryDecision and ExecutionDirective.
9. Tool results flow through trace and verification before SION delivery.
10. SRT-1 begins only from immutable completed evidence under the post-runtime controller.
11. ACES RM -> DataCraft -> Validation -> admission is harness-controlled; modules cannot call authoritative write ports.
12. SCM, CIM, Teams, provider, and portability paths cannot enter execution without returning through normal intake/governance contracts.

## Current separation violations and migration targets

| Current location/behavior | Separation violation | Phase 10 migration target |
|---|---|---|
| `harness/mission_runner.py` implements all stage capabilities | Master/harness absorbs module algorithms and performs direct module sequencing | Extract control shell; activate subordinate harness interfaces only |
| `harness/sion_orchestrator.py` holds cognition/compiled-plan/genesis behaviors | SION absorbs SeedFlow/ExecutionGraph/APC responsibilities | Split custody/execution/delivery from foreign capability code |
| `harness/mission_traverse.py` directly composes four organs | Handoff, CSS, assembly, and expert-runtime controls can be bypassed | Replace direct organ calls with contract-returning harness transitions |
| StateMachineDriver builds gate request and execution contract internally | State controller absorbs Governance/SION/Execution Continuity policy | Move authorization and directive construction to owning harnesses |
| Runner SeedLink stage feeds PACE, methodology, and swarm processors | Selection and expert realization boundaries overlap | Route ready stack to Expert Runtime; APC only on verified gap |
| Runner result builder performs memory, lineage, genesis, and growth handoff | Terminal coordination absorbs persistence, APC, and regeneration behaviors | Use terminal record/persistence port; separate post-runtime controller |
| Security SRT-1 engine and reflection organ share SRT naming | Runtime enforcement and post-execution interpretation are conflated | Security/Runtime Law owns enforcement; SRT-1 owns reflection/continuity |
| Data/registry/memory families expose direct implementation access | Harness and admission controls may be bypassed | Expose ports only; deny direct writes through Phase 6 rules |

## Harness verification requirements

For each harness, Phase 12 tests must prove: only allowlisted module public ports can be activated; wrong input contract/version/readiness/signature is rejected; state remains within declared custody; contained failure produces a truthful artifact; only allowlisted next routes occur; module internals cannot invoke another harness/module; and every terminal path reaches a truthful TerminalMissionRecord.

## Phase 9 exit gate

| Requirement | Result |
|---|---|
| Master and all eight subordinate harnesses profiled | PASS |
| Activated modules/capabilities specified | PASS |
| Validated contracts and carried state specified | PASS |
| Contained failures and lawful next harnesses specified | PASS |
| Never-bypass boundaries specified | PASS |
| Every module capability separated from activation authority | PASS |
| Current responsibility bleed mapped to migration targets | PASS |
| No harness/module implementation changed | PASS |

## Phase 9 disposition

`PHASE 9 COMPLETE - HARNESS CONTROL AUTHORITY AND MODULE CAPABILITY AUTHORITY SEPARATED`

The only next permitted work is Phase 10: define incremental migration units with source/destination paths, symbols, imports, contracts, state, tests, adapters, rollback, removal conditions, and approval status. No movement begins until a migration unit is explicitly approved for Phase 11 execution.

---

# Phase 10 - Incremental Migration and Rewiring Plan

**Status:** `COMPLETE - ALL MUTATION UNITS ON HOLD PENDING APPROVAL`

## Migration law

Each migration unit follows this sequence:

`copy or extract -> connect behind compatibility interface -> run tests -> switch one canonical caller -> observe -> remove old runtime call -> archive only after replacement proof`

No unit begins from a bulk folder move. Current files remain authoritative only for the behavior their existing callers use until a tested cutover occurs. Copying does not make the copy canonical. Canonicality changes only at the caller-switch step recorded in the migration ledger.

## Recommended spine strategy

The recommended target is a new contract-driven Master spine assembled from bounded, tested responsibilities rather than promotion of either current runner wholesale:

- Use the StateMachineDriver's explicit state/terminal concepts as design input, not as direct canonical promotion.
- Use tested MissionRunner processor behavior as migration donors behind module/harness interfaces, not as a retained all-in-one runner.
- Preserve both current mission paths behind compatibility entry adapters until the new spine passes its gates and observation window.
- Do not accept raw `approved_steps`, direct raw-input-to-SeedFlow, SION plan invention, pre-execution SRT-1 reflection, or trace-only persistence success in the canonical path.

This is a recommendation under frozen authority, not founder ratification of an entry implementation.

## Approval statuses

| Status | Meaning |
|---|---|
| `PROPOSED/HOLD` | Fully specified but no filesystem/runtime mutation authorized |
| `APPROVED-EXTRACT` | May add destination code/tests and adapters; no caller cutover |
| `APPROVED-CUTOVER` | Named caller may switch after extraction gate passes |
| `OBSERVING` | New caller active under defined observation window; rollback retained |
| `VERIFIED` | Acceptance and observation gates pass |
| `REMOVAL-ELIGIBLE` | Legacy call path may be separately proposed for disposition |

All units below are `PROPOSED/HOLD` at Phase 10 completion.

## Foundation migration units

| Unit | Source -> destination; symbols/responsibility | Imports/contracts/state | Tests/adapter | Rollback/removal condition | Status |
|---|---|---|---|---|---|
| MU-00 Evidence baseline | Current entire tree and scoped tests -> no runtime destination; capture exact pre-mutation hashes, environment, test collection and entry-call evidence | No import change; records baseline current test/runtime state | Repeat 78 scoped tests, broad collection exceptions, bootstrap and controlled no-action mission probes | Rollback reference is untouched current tree plus manifest; never removed | PROPOSED/HOLD |
| MU-01 Canonical package shell | No behavioral source -> Phase 5 `scia/*` package skeleton | Only package markers/public API placeholders; no runtime state | Architecture package-presence and archive-isolation tests; no adapter | Delete newly added empty shell if gate fails; shell removal only if migration abandoned | PROPOSED/HOLD |
| MU-02 Contract core | Current dataclasses/dictionaries in runner, driver, organ and security files -> `scia.contracts.*` schemas from Phase 7 | Contracts import standard library/types only; immutable envelope and rejection state | Serialization, immutability, version, hash, signature, rejection tests; legacy adapters initially read-only | Remove destination schemas/adapters and retain old objects; legacy objects removable only after zero telemetry use | PROPOSED/HOLD |
| MU-03 Ports and persistence boundaries | Current tool/provider/memory/lineage interfaces -> `scia.interfaces.*`, `scia.persistence.*` | Contracts/interfaces only; store mechanics separated from semantic owners | Fake-port, durability, append-only, failure-injection tests; adapters wrap current stores | Restore direct old ports by caller toggle; remove wrappers only after canonical stores verified | PROPOSED/HOLD |
| MU-04 Dependency-policy harness | Embedded Phase 6 YAML -> architecture test loader under `tests/architecture` | Read-only policy extraction/hash; no production import | Parser/hash, known-allow and known-deny tests | Remove test loader only; policy remains in authority | PROPOSED/HOLD |

## Front-half migration units

| Unit | Source -> destination; symbols/responsibility | Imports/contracts/state | Tests/adapter | Rollback/removal condition | Status |
|---|---|---|---|---|---|
| MU-05 Intake and bounded SION intake | Intake portions of `harness/mission_runner.py`, `harness/sion_orchestrator.py`, SION intent-lock candidates -> `scia.harnesses.intake`, `scia.modules.sion` | RawRequest, IntakeGateResult, IntentLock, CognitiveHandoffPackage; mission custody only | Ambiguity/consent/confirmation/no-cognition tests; `MissionInputToRawRequestAdapter` | Caller toggle returns old intake; old intake removal only after both legacy entries adapt through new intake | PROPOSED/HOLD |
| MU-06 SeedFlow capability and harness | Runner SeedFlow processor plus `core_architecture/seedflow/*`, root `seedflow/*` -> `scia.modules.seedflow`, `scia.harnesses.seedflow_cognitive` | CognitiveHandoffPackage/EpistemologicalPackage; phase and 43-receipt state | Determinism, 13/17/13, receipt, no-selection/import tests; legacy SeedFlow output adapter only where complete | Switch back to old SeedFlow stage; donors remain until all receipts and legacy callers verified | PROPOSED/HOLD |
| MU-07 Handoff and CSS exposure | Live-contract validators, handoff code, CSSRegistry/loaders/banks -> `scia.harnesses.handoff`, `scia.modules.css_registry`, `scia.harnesses.css_registry` | EpistemologicalPackage, SeedLinkHandoffPackage, AssetExposure; validation and registry snapshot state | Malformed/unready/unsigned rejection, eligibility/version/no-selection tests; legacy registry read adapter | Disable new handoff/CSS caller; preserve old registry; old exposure removable after query equivalence and admission controls pass | PROPOSED/HOLD |
| MU-08 SeedLink and APC | Runner/core/root/legacy SeedLink plus PACE gap/construction and APC lifecycle -> `scia.modules.seedlink`, `scia.harnesses.seedlink_assembly`, `scia.modules.apc` | SeedLinkHandoffPackage, AssetExposure, CapabilityGapRequest, CandidatePersonaPackage, ActiveIntelligenceStack; bounded assembly state | Fit, provenance, gap, APC no-self-admission, bounded retry tests; execution-stack/UIP adapters | Route legacy caller to old SeedLink/PACE; removal after canonical selection semantics and telemetry equivalence verified | PROPOSED/HOLD |
| MU-09 Expert Runtime | `harness/swarm_processor.py`, PersonaSwarm families, valid methodology/persona consultation behavior -> `scia.modules.persona_swarm`, `scia.harnesses.expert_runtime` | ActiveIntelligenceStack, WorkingContextSnapshot, ExpertRuntimeResult; contribution/conflict/synthesis state | Attribution, conflict, gap, quality, no-tool/no-authorization tests; UIP/result adapter | Switch expert caller to legacy swarm path; donors stay until canonical outputs verified | PROPOSED/HOLD |

## Planning, governance, and execution migration units

| Unit | Source -> destination; symbols/responsibility | Imports/contracts/state | Tests/adapter | Rollback/removal condition | Status |
|---|---|---|---|---|---|
| MU-10 ExecutionGraph | `security/execution_graph.py`, `core_architecture/execution_graph/*` -> `scia.modules.execution_graph` | ExpertRuntimeResult, ExecutionPlanGraph, ExecutionTraceEvent; immutable plan versions and append-only trace | DAG/resource/risk/rollback/immutability/append-only/no-permission tests; current graph-package adapters | Caller feature flag selects prior graph; neither prior graph removed until plan/trace parity and history migration verified | PROPOSED/HOLD |
| MU-11 Governance and runtime law | S5, BoundaryGate, SPDI, sovereign defense, security enforcement portions -> `scia.modules.security_runtime_law`, `scia.harnesses.governance` | PlanAuthorizationRequest, ApprovalRecord, ApprovedExecutionPackage, BoundaryDecision; authorization case state | Deny-by-default, human approval, expiry/revocation, scope/narrow-only tests; ActionRequest adapter cannot invent approval | Revert governance caller while no new execution occurred; after action, rollback governed by plan. Old gates remain until scope relation verified | PROPOSED/HOLD |
| MU-12 SION execution, ToolInvoker and ToolChain | Execution/delivery portions of SionOrchestrator, WorldActionsExecutor, tool ecosystem/SionExecutionAuthority -> `scia.modules.sion`, `scia.execution.tool_invoker`, `tool_chain`, `adapters` | ApprovedExecutionPackage, BoundaryDecision, ExecutionDirective, ToolResult, trace events; idempotency/chain state | Registered-adapter, scope, replay, retry, rollback, sandbox/no-plan tests; current action/plan adapters | Default to dry/fake adapters; caller toggle before real effects. Real-world cutover requires separate high-impact approval. Legacy executors retained through observation | PROPOSED/HOLD |
| MU-13 Verification, delivery, terminal record | Runner output/result builder, driver result/law scoring, verification/output files -> `scia.harnesses.execution_continuity`, `scia.interfaces.delivery` | VerifiedExecutionResult, DeliveryArtifact, TerminalMissionRecord; truthful verification/delivery/commit state | Partial/failure disclosure, no-false-success, persistence acknowledgment, every-terminal-path tests; MissionResult/GovernedMissionResult outward adapters | Restore legacy result adapter/caller; no legacy terminal removal until consumers migrate and persistence truth verified | PROPOSED/HOLD |

## Post-runtime and supporting-path migration units

| Unit | Source -> destination; symbols/responsibility | Imports/contracts/state | Tests/adapter | Rollback/removal condition | Status |
|---|---|---|---|---|---|
| MU-14 SRT-1 and memory separation | SRT reflection, security SRT enforcement, MemoryProcessor/memory stores -> `scia.modules.srt1`, `scia.memory.reflex`, `scia.memory.regenerative`; enforcement stays Runtime Law | WorkingContextSnapshot, ReflectionArtifact, DurableMemoryRecord; three separate state owners | Post-execution-only, no-history-mutation, persistence truth, store isolation tests; legacy memory read adapters | Disable post-runtime activation and retain legacy reads; old mixed SRT/memory code removable only after state migration/reconciliation | PROPOSED/HOLD |
| MU-15 Regeneration/admission | ACES RM, DataCraft, validation, cognitive reconstitution, CSS/memory admission candidates -> canonical modules and post-runtime controller within Execution/Continuity | ReflectionArtifact, RefinementArtifact, CandidateKnowledgeAsset, AdmissionDecision, RegistryAndMemoryAdmission | Original-hash, candidate-only, no-direct-write, admission transaction/compensation tests; no adapter may fabricate AdmissionDecision | Disable controller; preserve candidates and sources; admitted writes require transactional rollback plan. Legacy path removal after zero bypass writes | PROPOSED/HOLD |
| MU-16 Collaboration/extensions | SCM/CIM/APC/Teams/provider/cross-platform families -> Phase 5 packages | Collaboration, provider and portability contracts; consent/scope state | Separation, consent, no-execution, provider authorization, portability-equivalence tests; legacy UI/API adapters | Disable each extension independently; old path remains until external consumers identified and migrated | PROPOSED/HOLD |
| MU-17 MCO observation only | Metacognitive/autopoietic families -> `scia.modules.mco` | Observation and EvolutionProposal contracts; read-only evidence state | No-mutation/no-authorization/approval-required tests | Disable observer; no active runtime dependency; old auto-mutation behavior never migrated | PROPOSED/HOLD |

## Spine assembly and cutover units

| Unit | Source -> destination; symbols/responsibility | Imports/contracts/state | Tests/adapter | Rollback/removal condition | Status |
|---|---|---|---|---|---|
| MU-18 Subordinate harness assembly | Coordination behavior from MissionRunner/driver/traverse -> eight canonical harnesses | Phase 6 calls and Phase 7 contracts only; each harness owns Phase 9 state | Harness activation, containment, wrong-contract, no-peer-activation, no-bypass tests; legacy entry adapters call Master only | Feature flag routes each stage to legacy family; no donor removed | PROPOSED/HOLD |
| MU-19 Master spine | MissionRunner control shell and driver state concepts -> `scia.harnesses.master` | MissionEnvelope/TerminalMissionRecord and subordinate harness ports; top-level lifecycle state | End-to-end deterministic no-action, refusal, replan, authorized fake execution, rollback, delivery, commit, regeneration-handoff tests | One configuration switch restores both legacy entries; new records remain readable; no legacy removal during observation | PROPOSED/HOLD |
| MU-20 Entry adapters and canonical caller switch | `MissionRunner.run`, `run_governed_mission`, bootstrap/external candidates -> compatibility entry adapters -> Master | Converts legacy inputs/results without fabricating authority; entry telemetry | Caller equivalence, no raw bypass, external API compatibility tests | Immediate switch back to prior caller; canonical switch approved separately per entry surface | PROPOSED/HOLD |
| MU-21 Observation and conformance | New Master spine -> no new location; gather trace/contract/policy telemetry | Read-only metrics, failure and legacy-use counters | Phase 12 suite plus bounded observation missions with fake adapters | Any invariant violation triggers cutback; observation restarts after new version | PROPOSED/HOLD |
| MU-22 Legacy runtime disposition | Verified unused callers/files -> `scia/archive/<date>/<lineage-id>` only after ledger approval | Remove imports only after zero-use proof; preserve hashes/history/readme | Full suite, dependency graph, external caller check, restore drill | Restore archived unit and caller mapping from ledger | PROPOSED/HOLD; not removal-approved |

## Required execution order

1. MU-00.
2. MU-01 through MU-04.
3. MU-05 through MU-09 in order.
4. MU-10 and MU-11 before MU-12.
5. MU-13 and MU-14.
6. MU-15 through MU-17 independently after their prerequisites.
7. MU-18, then MU-19.
8. MU-20 one entry surface at a time.
9. MU-21 observation.
10. MU-22 only after Phase 13 and separate disposition approval.

No unit may skip a prerequisite because its source code already imports successfully.

## Unit acceptance template

Before an approved unit changes status to `VERIFIED`, its migration-ledger row must record: exact source hashes; created/modified destination files; moved/extracted symbols; old/new import edges; contract and state mappings; adapter version and telemetry; test commands/results; failure injection results; data migration/reconciliation; caller switch timestamp/approver; observation evidence; rollback rehearsal; unresolved risks; and removal eligibility.

## Approval gates required before Phase 11

| Gate | Scope | Required decision |
|---|---|---|
| A-01 | MU-00 through MU-04 | Approve baseline capture and additive canonical foundation/tests |
| A-02 | MU-05 through MU-09 | Approve front-half extraction with no caller cutover |
| A-03 | MU-10 through MU-14 | Approve planning/governance/execution/terminal extraction; real adapters remain disabled |
| A-04 | MU-15 through MU-17 | Approve post-runtime/supporting extraction |
| A-05 | MU-18 and MU-19 | Ratify new Master spine assembly strategy |
| A-06 | MU-20 | Ratify canonical entry surface and authorize one caller switch |
| A-07 | MU-21 | Approve observation protocol and success thresholds |
| A-08 | MU-22 | Separate future archive/disposition approval; not grantable now |

The founder must also resolve or expressly carry OAD-001 through OAD-006 and P4-E01 through P4-E09 where they affect an approved unit. Most critically, A-05/A-06 cannot be inferred from the code's "sovereign" comments or test usage.

## Phase 10 exit gate

| Requirement | Result |
|---|---|
| Incremental units cover foundation, full runtime, post-runtime, extensions, cutover, observation, and disposition | PASS |
| Every unit identifies sources, destinations, responsibility/symbol scope | PASS |
| Imports, contracts, and state effects specified | PASS |
| Tests and compatibility adapters specified | PASS |
| Rollback and legacy-removal conditions specified | PASS |
| Dependency order and acceptance ledger defined | PASS |
| Approval status explicit | PASS - all units `PROPOSED/HOLD` |
| No file movement or runtime mutation performed | PASS |

## Phase 10 disposition

`PHASE 10 COMPLETE - TWENTY-THREE REVERSIBLE MIGRATION UNITS SPECIFIED; ALL HELD FOR EXPLICIT APPROVAL`

Phase 11 may begin only after at least A-01 is explicitly approved. Approving A-01 authorizes additive foundation work only; it does not authorize execution rewiring, real-world adapter activation, canonical caller cutover, or legacy disposition.

---

# Phase 11 - Canonical Runtime Reconstruction Ledger

**Status:** `IN PROGRESS - APPROVAL GATES A-01 AND A-02 VERIFIED; A-03 ON HOLD`

## Approval record A-01

The founder's 2026-07-19 instruction `PROCEED`, issued immediately after the A-01 scope was presented, is recorded as approval for MU-00 through MU-04 only. It did not authorize front-half extraction, runtime rewiring, real-world adapters, caller cutover, or legacy disposition.

## MU-00 baseline ledger

| Evidence | Recorded value |
|---|---|
| Pre-A-01 files, excluding caches and this cumulative report | 2,456 |
| Aggregate sorted path/hash/size manifest SHA-256 | `C1C2554A92724B67981F0F6CA01BB3EBB2FAD9FCF3407390FD65D22423FD899E` |
| Capture time | `2026-07-19T15:14:32.3550562Z` |
| Existing `scia` condition | Populated older package families already existed; none were overwritten, moved, renamed, or promoted |
| Governed legacy test denominator | 78 tests under `scia_isolated/tests` |
| Known broad collection exceptions | Archived POC files require absent `bs4`; legacy security test imports absent module |

The aggregate excludes cache directories and this living report so report appends do not invalidate implementation comparison.

## MU-01 through MU-04 implementation ledger

| Unit | Added implementation | Runtime effect | Result |
|---|---|---|---|
| MU-01 | Additive canonical namespaces: `scia.contracts`, `harnesses`, `modules`, `execution`, `memory`, `interfaces`, `persistence`, `registries`, `validation` | None; namespace declarations only | VERIFIED |
| MU-02 | Immutable `CanonicalContract`, `ContractRejection`, `Readiness`, signature references, 35-contract v1 catalog and validator | None; no legacy caller imports it | VERIFIED after one contained serialization repair |
| MU-03 | Protocol-only Tool, Provider, Artifact, append-only event, versioned record and durable-memory ports | None; no concrete I/O or store implementation | VERIFIED |
| MU-04 | Default-deny dependency policy extraction plus five foundation architecture tests | Test-time only | VERIFIED |

## Files added

| Path | SHA-256 |
|---|---|
| `scia/contracts/__init__.py` | `71E16C408B6E30606867C3EE0FB8FF6CD8BFD6F350A22E005CDA00F702F846E0` |
| `scia/contracts/base.py` | `9E9D077F21572C5265776752B9CB34169AF4260FEC4698D4058D0D52F8B0D51F` |
| `scia/contracts/catalog.py` | `A50C9741C66341DE8A86BCADE35B500DAB7C0B024C4554A5A4CF819B4E751C58` |
| `scia/harnesses/__init__.py` | `696EC37544F8799550D748C27F81CCA9C8544668629C369A6EB7B26A7856CA82` |
| `scia/modules/__init__.py` | `5F91755BDC839DEA226AD697EE8F3A10783EDD9FF9BE1F30E76B645C3C83DF2B` |
| `scia/execution/__init__.py` | `580297B99DBCEA6F7890C49CF2980509BF1604494F1693158FFCB08C66C7A18D` |
| `scia/memory/__init__.py` | `7BF0F01761CC9BFB13782163A537E46D54DB89C02CB7B951115BC83089A74AD7` |
| `scia/interfaces/__init__.py` | `D72567698CCAAE7F676F8CEC6DFEE70C1B339C00DA8489DAFF73C8FDDF2EDE08` |
| `scia/interfaces/ports.py` | `BA59AE2C8D5CFC5E177B27FA36ADFD7AC3995629F2B9AE1FDC3C8C4F144DB2F1` |
| `scia/persistence/__init__.py` | `1A0D8ECF3B704AAB3E6C7628B63FF94A80C4FABB0BF140AFB9004E4F145EF04F` |
| `scia/persistence/ports.py` | `055C906BC7C8BDC778F707C6BF9465F557C59659D11C3BFA66D8512F0C35C7E8` |
| `scia/registries/__init__.py` | `314259DD021535F60AF91DA237D968BAB35098415BB4E9B4C3999893BDF51C8B` |
| `scia/validation/__init__.py` | `99AF0DEA28BFF2B6BEAACFCAD8DAF35C869BC4AFF997FEC2C8D78C3D5E13984A` |
| `scia/constitution/dependency_policy.json` | `12B03A865907ED11A7AF9F73B1816276414474386F7DA078638060B58367568E` |
| `tests/architecture/test_foundation.py` | `FDC045B3617F01AE7E511532891D809751FE8122C7FBF57F4E912F9F9E871932` |

## Verification evidence

| Command | Result |
|---|---|
| Root `python -m pytest -q tests/architecture/test_foundation.py` | `5 passed` |
| Root `python -m pytest -q tests` | `5 passed`; currently only the additive architecture suite exists at root |
| `scia_isolated`: `python -m pytest -q tests` | `78 passed, 465 warnings` in 195.04 seconds |

The first foundation run produced one failure because a read-only `mappingproxy` payload could not be re-serialized while constructing a signed contract. `base.py` was repaired by recursively normalizing mapping/list/tuple values before canonical JSON serialization. The rerun passed. No production runtime caller was involved.

Warnings in the legacy suite predate A-01 and primarily concern `datetime.utcnow()` deprecation and test functions returning booleans instead of asserting. They remain migration/test-quality evidence; A-01 did not modify them.

## Post-A-01 state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,471 |
| Net additive files | 15 |
| Post-A-01 aggregate manifest SHA-256 | `9F19A7320F055C2103217C749D5ACEC4A6A5761B9DB3BFB307C4DAAA39779196` |
| Legacy runtime callers changed | 0 |
| Imports rewired | 0 |
| Real adapters activated | 0 |
| Files moved/renamed/archived/deleted | 0 |

## A-01 rollback

Rollback consists only of removing the 15 added files listed above. No legacy restoration, state conversion, caller reversal, or external-effect rollback would be required. Rollback has not been executed because all A-01 gates pass.

## A-01 disposition

`A-01 / MU-00 THROUGH MU-04 VERIFIED - ADDITIVE FOUNDATION ONLY`

Phase 11 remains incomplete. The next possible gate is A-02, authorizing MU-05 through MU-09 front-half extraction with no caller cutover. A-02 is not inferred from A-01 and remains on hold until explicitly approved.

## Approval record A-02

The founder's subsequent `PROCEED` is recorded as approval for MU-05 through MU-09 only. The approved scope was additive front-half extraction behind injected capability boundaries with no legacy caller cutover.

## MU-05 through MU-09 implementation ledger

| Unit | Canonical implementation added | Boundary preserved | Result |
|---|---|---|---|
| MU-05 Intake/SION | Intake Harness, bounded SION intent lock and CognitiveHandoff creation | No confirmation -> clarification result; SION carries supplied confirmed intent without cognition/planning | VERIFIED |
| MU-06 SeedFlow | SeedFlow capability port and cognitive harness enforcing 13/17/13 traversal | Exactly 43 independently identified completion receipts required; method semantics injected through adapter | VERIFIED structurally; no legacy caller cutover |
| MU-07 Handoff/CSS | Handoff receipt/readiness validator; CSS admitted-asset exposure and query harness | Handoff does not select; CSS excludes unadmitted assets and does not select mission assets | VERIFIED |
| MU-08 SeedLink/APC | Pure eligible-asset selection/assembly; candidate-only APC | Capability gaps refuse; APC output carries `no_admission=true`; no registry write | VERIFIED |
| MU-09 Expert Runtime | PersonaSwarm contribution capability and Expert Runtime harness | Requires ready ActiveIntelligenceStack; returns ExpertRuntimeResult; no planning, authorization, or tools | VERIFIED |

## A-02 files and responsibility groups

Twenty-eight additive files were created across:

- `scia/contracts/boundary.py` and the harness compatibility re-export;
- `scia/modules/sion` and `scia/harnesses/intake`;
- `scia/modules/seedflow` and `scia/harnesses/seedflow_cognitive`;
- `scia/harnesses/handoff`;
- `scia/modules/css_registry` and `scia/harnesses/css_registry`;
- `scia/modules/apc`;
- `scia/modules/seedlink` and `scia/harnesses/seedlink_assembly`;
- `scia/modules/persona_swarm` and `scia/harnesses/expert_runtime`;
- `scia/interfaces/legacy_front_half.py`;
- `tests/architecture/test_front_half.py`.

Existing `scia/contracts/__init__.py` and `tests/architecture/test_foundation.py` were amended to export/test the new boundaries. No file in `scia_isolated`, the existing `scia/core_architecture`, `scia/harness`, or any root legacy runtime was modified.

Representative final hashes:

| Path | SHA-256 |
|---|---|
| `scia/contracts/boundary.py` | `5E0717FF63577EC8168DDDD13273999EC5F6076CA87CB7A25003FA084D8556E2` |
| `scia/harnesses/_support.py` | `854EFFFF03628B751436DF14A98AE69A4AEEF0B35459E57CE96B90C0EC16572A` |
| `scia/interfaces/legacy_front_half.py` | `5A794DB4EDCE51757E7305B5A7EF4B76A04910E19018299B8933854A92481CEF` |
| `tests/architecture/test_foundation.py` | `3583822220FB5E5187E9A3E2AC21AF39A40764694A9D1A92925C33C9C09B13EE` |
| `tests/architecture/test_front_half.py` | `922F5B7495535186FF9D29BBC8FB36270A43503F8C2A5839ADE877E6122B3E8F` |

The complete per-file hash set was captured during execution; the aggregate below is the authoritative repository comparison value for this gate.

## A-02 defect and correction record

The initial implementation placed shared contract construction in `scia.harnesses._support`, causing SION/APC modules to import a harness helper. Although the first ten tests passed, this contradicted Phase 6. The utility was moved to `scia.contracts.boundary`; `_support.py` now only re-exports it for compatibility. A static AST test proves no canonical module imports `scia.harnesses`.

This correction is material: passing functional tests did not excuse an architectural boundary violation.

## A-02 verification evidence

| Check | Result |
|---|---|
| Root architecture suite | `12 passed` |
| Compile check over contracts/harnesses/modules/interfaces/persistence | PASS |
| Module-to-harness import scan | PASS - zero violations |
| Explicit confirmation before handoff | PASS |
| SeedFlow receipt count | PASS - 13/17/13 and 43 total |
| CSS admission exclusion and no selection | PASS |
| SeedLink gap refusal | PASS |
| Signed/ready contract chain validation | PASS |
| Legacy MissionInput adapter refuses inferred consent | PASS |
| Unchanged `scia_isolated/tests` suite | `78 passed, 465 warnings` in 213.72 seconds |

The SeedFlow architecture test uses an injected deterministic methodology executor. It proves traversal, receipt identity, count, contract, and containment. It does not prove that every existing legacy methodology implementation is semantically correct or canonical. Legacy methodology behavior can enter only through `LegacyMethodologyExecutorAdapter`, which rejects results missing receipt identity/status. No legacy caller currently uses that adapter.

## Post-A-02 state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,499 |
| Post-A-02 aggregate manifest SHA-256 | `7A1CC563F5C25CA517932734CAD316B7795719F61A9B17CF5C33BCE8935E156B` |
| Legacy runtime callers changed | 0 |
| Existing front-half implementation files modified | 0 |
| Imports rewired into canonical front half | 0 |
| Real providers/tools/adapters activated | 0 |
| Files moved/renamed/archived/deleted | 0 |

## A-02 rollback and disposition

Rollback removes only the A-02 additive files and reverts the two additive A-01 files amended during A-02. No legacy caller or persisted runtime state would require restoration.

`A-02 / MU-05 THROUGH MU-09 VERIFIED - CONTRACT-DRIVEN FRONT HALF ADDED WITH ZERO CALLER CUTOVER`

Phase 11 remains incomplete. The next possible gate is A-03, authorizing MU-10 through MU-14: ExecutionGraph, Governance/Runtime Law, disabled execution infrastructure, truthful terminal handling, SRT-1 separation, and memory boundaries. A-03 does not authorize real-world adapter activation or canonical caller cutover.

## Approval record A-03

The founder's subsequent `PROCEED` is recorded as approval for MU-10 through MU-14 only. Real-world adapters and legacy/canonical caller switches remained outside the approved scope.

## MU-10 through MU-14 implementation ledger

| Unit | Canonical implementation added | Constitutional control | Result |
|---|---|---|---|
| MU-10 ExecutionGraph | Immutable plan construction, dependency/cycle validation, append-only in-memory trace boundary | Planning cannot authorize or invoke tools; trace requires monotonic sequence and prior hash | VERIFIED |
| MU-11 Governance/Runtime Law | Plan authorization request, approval verification, ApprovedExecutionPackage and BoundaryDecision | Missing approval denies; boundary may deny but cannot widen scope | VERIFIED |
| MU-12 SION execution/ToolInvoker/ToolChain | Bounded directive construction, registered adapter interface, idempotency, sequential chain | SION cannot invent plan/authority; unauthorized tools deny; ToolInvoker disabled by default | VERIFIED with no real adapter registered |
| MU-13 Verification/delivery/terminal | VerifiedExecutionResult, faithful DeliveryArtifact and TerminalMissionRecord construction | Failure/residual risk retained; unpersisted completion cannot claim `completed` | VERIFIED |
| MU-14 SRT-1/memory separation | Post-execution SRT-1 reflection; separate Reflex and Regenerative Memory packages | SRT-1 consumes verified evidence; Reflex owns active scope; Regenerative rejects non-approved admission | VERIFIED |

Twenty additive files were created across ExecutionGraph, Runtime Law, Governance, SION execution, ToolInvoker/ToolChain, Execution/Continuity, SRT-1, Reflex Memory, Regenerative Memory, and the back-half architecture tests. No existing runtime file was modified except the additive canonical `scia.modules.sion.__init__` export.

## Representative A-03 hashes

| Path | SHA-256 |
|---|---|
| `scia/modules/execution_graph/service.py` | `B185FFA7D52FB45FE8841A6F8545C28F04092BF4B326C64E9D359DEB1969C941` |
| `scia/modules/security_runtime_law/service.py` | `CC2E6F79763C285ADFFC9E741B07CCBB822DF99D5013721C342663455E7F30AA` |
| `scia/harnesses/governance/service.py` | `3110D98FA0EAE7A37D0C9AAFC4265A933938E7F6E8527FFEB6B9319642281B82` |
| `scia/modules/sion/execution.py` | `FF86BFAC76E13B5301987FD5A588CA4DB8C50E209D724B62AE2A8488CFDD9D04` |
| `scia/execution/tool_invoker/service.py` | `B6702B0B31B6C8E7A5890CDCF18F1100744B28DA245CD8F5CCA8D6AEF207BDEB` |
| `scia/execution/tool_chain/service.py` | `FCB15F8D90637CE6C073C21112002346927FB1D0536E36A84C6D5E1DF2F5FACC` |
| `scia/harnesses/execution_continuity/service.py` | `31ED45EBCF336265D20EDDE8937BB2D7D1821619E89A548323B989F3A181D83B` |
| `scia/modules/srt1/service.py` | `A107A8F831E6FC272C6ACCB8C0A47E712419F76CB01A1850139CB233C638E29A` |
| `scia/memory/reflex/service.py` | `0061B8BCA4BBA09A152E3214E7439BFAF7A13496774FB604580F35DA0275C3F4` |
| `scia/memory/regenerative/service.py` | `F6FA08A4098684C350775C742E67592A4807252C2BB5B5CD3F54F2DEDFAC0B28` |
| `tests/architecture/test_back_half.py` | `DBF50F110E1E8407DA54904BF11EC4120E5FCB572E32CCB72D2AD47CC737B2D6` |

## A-03 verification evidence

| Check | Result |
|---|---|
| Root architecture suite | `19 passed` |
| Canonical compile check | PASS |
| Plan cycle rejection | PASS |
| Append-only trace sequence/hash enforcement | PASS |
| Missing human approval denial | PASS |
| Approved package bound to immutable plan hash | PASS |
| ToolInvoker disabled by default | PASS |
| SION rejects unapproved adapter | PASS |
| Terminal record reports `completed_unpersisted` when persistence is absent | PASS |
| Delivery discloses verified failure/residual risk | PASS |
| SRT-1 derives only from VerifiedExecutionResult | PASS |
| Regenerative Memory rejects denied AdmissionDecision | PASS |
| Unchanged `scia_isolated/tests` suite | `78 passed, 465 warnings` in 237.99 seconds |

## Post-A-03 state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,519 |
| Post-A-03 aggregate manifest SHA-256 | `6000526D634FD0E635A2377155285DAB261142688FBD15159F31BA03364DAC88` |
| Legacy runtime callers changed | 0 |
| Real adapters registered/activated | 0 |
| World actions performed | 0 |
| Imports rewired into canonical runtime | 0 |
| Files moved/renamed/archived/deleted | 0 |

## A-03 limitations

- Trace, Reflex Memory and Regenerative Memory implementations are in-memory boundary proofs, not production persistence.
- Governance uses explicit supplied ApprovalRecord contracts; no external human-approval service is connected.
- ToolInvoker can execute only if a future caller explicitly constructs it with `enabled=True` and registers an adapter. No canonical or legacy caller currently does so.
- Verification currently preserves failure truth but does not yet implement domain-specific verification criteria. That belongs to later conformance and adapter work.

## A-03 rollback and disposition

Rollback removes the A-03 additive files and reverts the additive SION export. No runtime caller, persisted production state, or external effect requires reversal.

`A-03 / MU-10 THROUGH MU-14 VERIFIED - BACK-HALF BOUNDARIES ADDED; EXECUTION REMAINS DISABLED AND UNWIRED`

Phase 11 remains incomplete. The next possible gate is A-04, authorizing MU-15 through MU-17: regeneration/admission, collaboration/extensions, and read-only MCO extraction. A-04 does not authorize canonical spine assembly, caller cutover, automatic admission, automatic evolution, or external provider/tool activation.

## Approval record A-04

The founder's subsequent `PROCEED` is recorded as approval for MU-15 through MU-17 only. Canonical spine assembly, entry selection, caller cutover, automatic mutation/admission/evolution, and external provider/tool activation remained excluded.

## MU-15 through MU-17 implementation ledger

| Unit | Canonical implementation added | Constitutional control | Result |
|---|---|---|---|
| MU-15 Regeneration/admission | ACES RM derived-copy refinement, DataCraft candidate construction, AdmissionValidator, Cognitive Reconstitution candidate generation, explicit RegenerationController | Originals retain identical before/after hash; candidates remain non-authoritative; admission requires passed checks and named approver; CSS and Regenerative Memory update only through explicit coordinated admission | VERIFIED |
| MU-16 Collaboration/extensions | SCM contribution, CIM ideation, Teams records, Provider Interface, Cross-Platform portability | Consent/licensing required; CIM marks output non-authoritative/not IntentLock; Teams requires participant consent parity; provider disabled without connector; portability refuses weakened security | VERIFIED |
| MU-17 MCO | SystemObservation and approval-required EvolutionProposal contracts plus read-only observer | Proposal is marked `proposal_only`; no code, policy, registry, memory, authorization or execution mutation port exists | VERIFIED |

The contract catalog now contains 37 named contract specifications after adding `SystemObservation` and `EvolutionProposal`, closing the Phase 7 MCO contract gap.

Twenty-one additive files were created across ACES RM, DataCraft, Validation, Regeneration Control, Cognitive Reconstitution, SCM, CIM, Teams Mode, Provider Interface, Cross-Platform, MCO, and their architecture tests. Existing additive CSS Registry and Execution/Continuity files were extended for explicit coordinated admission.

## Representative A-04 hashes

| Path | SHA-256 |
|---|---|
| `scia/modules/aces_rm/service.py` | `A77FE6FD2A27316AB3CAA9E17A6BDA898B4F367E55B4278017AD54F1E4DE4583` |
| `scia/modules/datacraft/service.py` | `E68E509D78F96641DE12A03D1443FF5DDC0159E11567A0EF6408F7EC72AB34F8` |
| `scia/validation/admission.py` | `B3BC8AA57399E405AA193F7912C4764A93CFE2E315B26F3D3A007E421D56A5E1` |
| `scia/harnesses/execution_continuity/regeneration.py` | `773455E6E1AAC72AEF1F3E595DB717C31D8158F22500831BD4342588379E9550` |
| `scia/modules/cognitive_reconstitution/service.py` | `BC4DAC8AD280801E0532B66FF1DE08CF11445D80122EC06F37463DC3A69E6610` |
| `scia/modules/scm/service.py` | `17D141B1FD907E08B971603F04BC0CB900C3F8889A93FD7DC6AAE476223F5295` |
| `scia/modules/cim/service.py` | `E285C17AAF8C0291ED90E6C766B3B35B9290422E0307656F149BC94F2362E988` |
| `scia/modules/teams_mode/service.py` | `33887BC345134D3DF58CA471921F5692068109195B37D7E74231E08C2889E95D` |
| `scia/modules/provider_interface/service.py` | `24120F5C6FF74BB709540B75C7BDC673980DF0385AE687ED489EC0EB73672EBB` |
| `scia/modules/cross_platform/service.py` | `ADAA6B2418DCAA65C17B6D4B060CF6C11DB3143D0B0CB45C10F0021175AB7D21` |
| `scia/modules/mco/service.py` | `019C798C237D0B32609DC085CEB5772F7D3CDAAC1595C99B619919A23650212B` |
| `tests/architecture/test_regeneration_extensions.py` | `6AE7DF9558596CD5F2761FDA2FCD8C9738EE9DE2B308EFDB64D5A65C1A55E5B1` |

## A-04 verification evidence

| Check | Result |
|---|---|
| Root architecture suite | `25 passed` |
| Canonical compile check from repository root | PASS |
| Derived-copy original hash unchanged | PASS |
| Candidate preparation performs no admission | PASS |
| Missing approver produces denied AdmissionDecision | PASS |
| Denied decision cannot write Regenerative Memory | PASS |
| Coordinated approved admission updates CSS and Regenerative Memory | PASS |
| CIM output remains non-authoritative and not IntentLock | PASS |
| SCM output routes to validation and requires consent/licensing | PASS |
| Provider call disabled without configured connector | PASS |
| Portability refuses failed security equivalence | PASS |
| MCO emits proposal-only, approval-required artifact | PASS |
| Unchanged `scia_isolated/tests` suite | `78 passed, 465 warnings` in 199.75 seconds |

The initial combined regression command attempted the canonical compile check from the `scia_isolated` working directory and reported `Can't list scia/...`; that was a command-location error, not a successful compile result. The compile check was rerun from the repository root and passed. The failed-location output is preserved here rather than hidden.

## Post-A-04 state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,540 |
| Post-A-04 aggregate manifest SHA-256 | `F2CFD0B4DDA174F2FE6E5CAA63B0AFF57C2248DAA9D1175CDB9EC8DCC29C52A0` |
| Automatic admission/evolution paths | 0 |
| External providers connected | 0 |
| Real tool adapters enabled | 0 |
| Legacy/canonical callers changed | 0 |
| Files moved/renamed/archived/deleted | 0 |

## A-04 limitations

- Coordinated CSS/Memory admission is an in-memory boundary proof. Production atomic storage/compensation remains unimplemented.
- Provider Interface proves authorization/disabled behavior but has no external connector.
- SCM/CIM/Teams are contract-level capabilities with no user interface or live workflow connection.
- MCO consumes supplied evidence references and metrics; no live observer is attached.
- None of these modules participates in a runtime until an approved Master spine activates it.

## A-04 rollback and disposition

Rollback removes the A-04 additive packages/tests and reverts the additive contract catalog, CSS Registry, Validation, and Execution/Continuity exports. No external effects or legacy callers require reversal.

`A-04 / MU-15 THROUGH MU-17 VERIFIED - POST-RUNTIME AND EXTENSION BOUNDARIES ADDED WITHOUT AUTOMATIC AUTHORITY`

Phase 11 remains incomplete. The next gate is A-05, authorizing MU-18 and MU-19: assembly of the eight subordinate harnesses behind a new Master spine. This is the first gate that requires founder ratification of the recommended runtime strategy. It still does not authorize switching MissionRunner, run_governed_mission, bootstrap, deployment, or any external caller.

## Approval record A-05

The founder's subsequent `PROCEED` is recorded as ratification of the recommended Master meta-harness strategy and approval for MU-18/MU-19 assembly only. No existing entry or caller was switched.

## MU-18 and MU-19 implementation ledger

| Unit | Canonical implementation added | Constitutional control | Result |
|---|---|---|---|
| MU-18 subordinate harness assembly | Expert Runtime now owns ExecutionGraph planning activation; Execution/Continuity owns boundary evaluation, SION directive construction, ToolChain invocation, trace append, verification and SRT-1 activation | Master does not call canonical modules; each subordinate harness activates its bounded capabilities | VERIFIED |
| MU-19 Master spine | `MasterHarness.run(MasterMissionRequest)` sequences Intake -> SeedFlow Cognitive -> Handoff -> CSS Registry -> SeedLink Assembly -> Expert Runtime -> Governance -> Execution/Continuity | Explicit confirmation, 43 receipts, admitted assets, immutable plan, approval, per-action boundary, fake-only tool path, verification, delivery, reflection and truthful terminal status | VERIFIED under injected test dependencies; no production composition/caller |

The Master returns a `MasterRunResult` containing outcome, TerminalMissionRecord, exact subordinate activation trace and all produced contracts. Intake and authorization refusals terminate without reaching later harnesses. Execution failure is verified and disclosed rather than promoted to success.

## A-05 defect and correction record

The first assembled Master passed 29 tests but directly imported and activated SRT-1 after execution. This violated Phase 9 even though behavior was correct. SRT-1 activation was moved into Execution/Continuity, the Master module imports were removed, and a static AST test was added proving `scia.harnesses.master` imports no `scia.modules` package. The corrected suite passes 30 tests.

## A-05 files and hashes

Four additive files were created: the Master package initializer/service, Execution/Continuity runtime coordinator, and Master-spine architecture tests. Expert Runtime and Execution/Continuity additive services were amended to contain their authorized module activations.

| Path | SHA-256 |
|---|---|
| `scia/harnesses/master/service.py` | `C082EEBBADD2AD6D761C5F47C4A6F7677E48DCD99A2C1F7BD0CD0C6A0B7FB426` |
| `scia/harnesses/execution_continuity/runtime.py` | `49CAFF69B59923094C0555D003C86F7CB7863B11B8B666D4F5DF03730FA53DDA` |
| `scia/harnesses/execution_continuity/service.py` | `88F6848FFEEBA51F698410971C4087136642FDBD34313B1147986E4594135932` |
| `scia/harnesses/expert_runtime/service.py` | `7299FB493159BE398C887FD7E802EA6C5409AC9AED8A36FB628FBCB13BDFF210` |
| `tests/architecture/test_master_spine.py` | `D6A8AB0B7EFB2240F8F9287005AD86B29FB12147C1B145801EB61BA1D742782B` |

## A-05 verification evidence

| Check | Result |
|---|---|
| Root architecture suite | `30 passed` |
| Canonical compile check | PASS |
| Master intake refusal stops before cognition | PASS |
| Missing approval stops before execution | PASS |
| All eight subordinate harnesses activate in canonical order | PASS |
| Fake authorized execution reaches verified delivery/reflection/terminal record | PASS |
| Fake execution failure remains `verified_failure` and is disclosed | PASS |
| Terminal commit status depends on injected acknowledgment | PASS |
| Master imports no canonical module implementation | PASS |
| Unchanged `scia_isolated/tests` suite | `78 passed, 465 warnings` in 204.34 seconds |

## Post-A-05 state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,544 |
| Post-A-05 aggregate manifest SHA-256 | `88F7E0BE6D264A7E4CCB821F1C51E23CE5C7263D402360C9233F727F0F5A3E10` |
| Existing runtime entries/callers switched | 0 |
| Production Master composition root | 0 |
| Real adapters/providers enabled | 0 |
| External/world actions performed | 0 |
| Files moved/renamed/archived/deleted | 0 |

## A-05 limitations

- The canonical Master spine is verified with injected deterministic methodology, expert, approval, persistence-acknowledgment and fake-tool test dependencies.
- Existing legacy SeedFlow/SeedLink/PersonaSwarm algorithms are not silently declared canonical merely because compatible ports exist.
- The Master has no production composition root, CLI, API, bootstrap integration or deployment caller.
- Execution requires an explicitly enabled ToolInvoker and registered adapter; only a fake test adapter has been used.
- Pre-execution capability exceptions beyond the tested refusal paths still require broader containment tests in Phase 12.

## A-05 rollback and disposition

Rollback removes the four additive files and reverts the two amended additive harness services. No current caller, persisted production state or external effect requires reversal.

`A-05 / MU-18 AND MU-19 VERIFIED - NEW MASTER SPINE ASSEMBLED WITHOUT CALLER CUTOVER`

## A-06 decision boundary

Neither current legacy entry can be safely switched without inventing missing authority:

- `MissionRunner.run(MissionInput)` does not carry explicit RawRequest consent plus separately confirmed IntentLock evidence.
- `run_governed_mission(raw_input, ...)` likewise accepts raw text and cannot lawfully infer that the same string is confirmed intent.

The recommended A-06 entry surface is therefore a new canonical API accepting a ready signed `RawRequest`, an explicit separately supplied `confirmed_intent`, and injected governed runtime dependencies. It would call `MasterHarness.run` and leave both legacy entries unchanged and classified as compatibility/legacy paths. This creates one authoritative new entry without fabricating confirmation.

Redirecting either existing legacy function instead would require a founder-approved compatibility policy defining how consent and confirmation are obtained; no such policy exists yet.

## Approval record A-06

The founder explicitly accepted the recommendation and then instructed `PROCEED`. This ratifies a new canonical entry requiring a ready signed RawRequest and separately supplied confirmed intent, while preserving both legacy entries unchanged as compatibility paths.

## MU-20 canonical entry implementation ledger

| Artifact | Responsibility | Result |
|---|---|---|
| `scia.runtime.CanonicalMissionEntry` | Only founder-ratified canonical mission entry; rejects raw strings, invalid contracts, empty confirmation and disabled execution | VERIFIED |
| `CanonicalMissionParameters` | Carries required capabilities/assets, plan nodes, requested scope, approvers, allowed tools, execution choice and node parameters | VERIFIED |
| `CanonicalRuntimeDependencies` | Explicit composition dependencies including methodology/expert capabilities, governed assets, approval provider, terminal acknowledgment, optional tool adapters and execution flag | VERIFIED |
| `build_canonical_runtime` | Single composition root wiring Master plus all eight subordinate harnesses and bounded modules | VERIFIED |

The composition root refuses adapter registration while execution is disabled. Execution is disabled by default. No default provider, tool adapter, approval service, persistence service, CLI, API or deployment binding is supplied.

## A-06 files and hashes

| Path | SHA-256 |
|---|---|
| `scia/runtime/__init__.py` | `9BB9B128F56CB157C39734DD33DF08F9CF075FC99DAC0326E3BBFAE1250B0BB6` |
| `scia/runtime/entry.py` | `FB6E937EB9D0DD8A5D73745083EA7B371F10D6D96D85ADFFC39D8628596BFD84` |
| `scia/runtime/composition.py` | `D05F5D1B611BE286A55F5B13C9464AE063034DB2C51A00CD7C15CEF008C0C3D3` |
| `tests/architecture/test_canonical_entry.py` | `C3E4C3FFD2609942CE723721F3F15952C394812C625BE9D879FCBAC432D99B87` |

## A-06 verification evidence

| Check | Result |
|---|---|
| Root architecture suite | `34 passed` |
| Canonical compile check | PASS |
| Raw string rejected | PASS |
| Missing separate confirmation rejected | PASS |
| Ready signed RawRequest enters full Master spine | PASS |
| Default composition reaches `authorized_awaiting_execution` without world action | PASS |
| Execution request rejected when disabled | PASS |
| Adapter registration rejected when execution disabled | PASS |
| MissionRunner source contains no canonical-entry redirection | PASS |
| StateMachineDriver source contains no canonical-entry redirection | PASS |
| Unchanged `scia_isolated/tests` suite | `78 passed, 465 warnings` in 199.67 seconds |

## Runtime entry authority after A-06

| Entry | Status |
|---|---|
| `scia.runtime.CanonicalMissionEntry.run` | **FOUNDER-RATIFIED CANONICAL ENTRY** |
| `scia_isolated.harness.mission_runner.MissionRunner.run` | Legacy compatibility/test path; unchanged; not canonical |
| `run_governed_mission` / StateMachineDriver | Legacy declared state-machine path; unchanged; not canonical |
| Bootstrap paths | Ignition/readiness paths; unchanged; not mission authority |
| Root self-entry orchestrators | Historical/unknown external-use candidates; unchanged |

## Post-A-06 state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,548 |
| Post-A-06 aggregate manifest SHA-256 | `0CCF971054FC9946B40A2B9D1B0545432364C2E5B3A91A47E08B664A6CC8D77B` |
| Canonical mission entry surfaces | 1 |
| Legacy entries modified/redirected | 0 |
| Production callers bound to canonical entry | 0 |
| Real adapters/providers enabled | 0 |
| Files moved/renamed/archived/deleted | 0 |

## A-06 rollback and disposition

Rollback removes the four additive files. No legacy caller, production deployment, external effect or persisted runtime state requires reversal.

`A-06 / MU-20 VERIFIED - ONE NEW CANONICAL ENTRY ESTABLISHED WITHOUT LEGACY REDIRECTION OR AUTHORITY FABRICATION`

Phase 11 remains incomplete pending A-07 observation. The recommended A-07 protocol is a test-only observation run covering: intake refusal; authorization refusal; authorized no-execution termination; fake success; fake failure; idempotent replay; trace integrity; truthful persistence failure; and regeneration candidate/no-admission behavior. Success requires zero invariant violations, zero canonical-to-legacy imports, zero real external effects, all architecture tests passing, and the legacy 78-test baseline remaining green.

## Approval record A-07

The founder's `APROVE` is recorded as authorization for the test-only A-07 observation protocol. It did not authorize production binding, real providers, real tool adapters, legacy redirection, deployment, archival, deletion, or external effects.

## MU-21 observation implementation ledger

| Artifact | Responsibility | Result |
|---|---|---|
| `scia.runtime.ObservationCase` | Immutable result for one named observation, including invariant violations, external effects, and evidence | VERIFIED |
| `scia.runtime.ObservationReport` | Requires the complete nine-case protocol and refuses a passing disposition when any case, invariant, or effect threshold fails | VERIFIED |
| `tests/architecture/test_observation_gate.py` | Executes the approved test-only observation matrix and scans canonical namespaces for forbidden legacy imports | VERIFIED |

The observation ledger performs no I/O. Runtime execution used deterministic in-memory capabilities, an injected fake adapter, and an injected terminal-commit acknowledgment. No production service, caller, provider, persistence target, or deployment entry was connected.

## A-07 observation matrix

| Required observation | Repository-observed result | Evidence status |
|---|---|---|
| Intake refusal | Empty separately confirmed intent raises `ValueError` before runtime activation | PASS - code and test |
| Authorization refusal | Missing required founder approval terminates as `blocked_authorization` | PASS - code and test |
| Authorized no-execution | Valid non-execution request terminates as `authorized_awaiting_execution` | PASS - code and test |
| Fake success | Explicitly enabled fake adapter reaches `verified_success` | PASS - test-only |
| Fake failure | Injected adapter failure reaches `verified_failure` | PASS - test-only |
| Idempotent replay | Repeated directive returns the same result and invokes the fake adapter once | PASS - code and test |
| Trace integrity | Duplicate append-only trace event raises `TraceAppendError` | PASS - code and test |
| Truthful persistence failure | Failed uncommitted mission reports `completed_unpersisted` | PASS - code and test |
| Candidate no-admission | Observation path produces no admission or durable-memory contract | PASS - code and test |

## A-07 verification evidence

| Check | Result |
|---|---|
| Required observation cases present | 9 of 9 |
| Invariant violations | 0 |
| Real external effects | 0 |
| Canonical-to-legacy imports | 0 |
| Root architecture suite | `36 passed` in 0.67 seconds |
| Canonical compile check | PASS |
| Unchanged `scia_isolated/tests` suite | `78 passed, 465 warnings` in 206.04 seconds |

The 465 legacy warnings are pre-existing compatibility-suite warnings, principally deprecated naive UTC calls and tests that return booleans instead of asserting. They do not change the green baseline, but they are not represented as resolved.

## A-07 files and hashes

| Path | SHA-256 |
|---|---|
| `scia/runtime/__init__.py` | `2337F44BD920764D0C71BB86A88BC928D9A3183B742C154A8609895CA6F3ED0F` |
| `scia/runtime/observation.py` | `626759C093879806E0B69B7CBC9DFFC28AE7CFFE29331A4F9DD9EC7A4EEC6045` |
| `tests/architecture/test_observation_gate.py` | `DEFB49D07E2DA7AC019C82B18854FE6518B7C2F15F365DF52639BE1CE8AACCF7` |

## Post-A-07 state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,550 |
| Post-A-07 aggregate manifest SHA-256 | `866CE31AD34BF18FB5941D99BEA6D7DD2C81DA64CB976C49FE3320F65655CA4E` |
| Canonical mission entries | 1 |
| Legacy entries modified/redirected | 0 |
| Production callers bound | 0 |
| Real adapters/providers enabled | 0 |
| External/world actions performed | 0 |
| Files moved/renamed/archived/deleted | 0 |

## Phase 11 exit-gate determination

| Exit requirement | Determination |
|---|---|
| One end-to-end canonical spine works | PASS under injected deterministic test dependencies |
| Alternate entries classified | PASS; both legacy mission entries, bootstrap paths, and historical orchestrators remain explicitly non-canonical and unchanged |
| Rollback retained | PASS; A-01 through A-07 are additive and no caller, deployment, external state, or production data was migrated |
| No authority fabricated | PASS; the canonical entry requires a signed ready RawRequest and separately supplied confirmed intent |
| Observation thresholds met | PASS; nine observations, zero invariant violations, zero forbidden imports, and zero real effects |

Phase 11 establishes repository-backed canonical runtime behavior only within the tested composition. It does not prove production readiness, live provider behavior, operational durability, deployment integration, or safe deletion of historical paths. Those claims remain unauthorized and unverified.

## A-07 rollback and Phase 11 disposition

Rollback removes the additive observation ledger/test and reverts the runtime export. The broader Phase 11 rollback remains unit-by-unit as recorded in A-01 through A-06. No production caller, persisted production state, external effect, or legacy redirection requires reversal.

`A-07 / MU-21 VERIFIED - TEST-ONLY OBSERVATION COMPLETE WITH ZERO INVARIANT VIOLATIONS OR REAL EFFECTS`

`PHASE 11 COMPLETE - CANONICAL CONTRACT-DRIVEN SPINE VERIFIED; LEGACY PATHS PRESERVED AND CLASSIFIED`

Phase 12 is next. Its authority is limited to architectural compliance specifications, automated boundary tests, and necessary conforming corrections. It does not authorize A-08/MU-22 archival or removal; any such disposition remains deferred to the separately approved Phase 13 ledger.

# Phase 12 - Enforce Architectural Compliance

## Phase objective and scope

Phase 12 converts the Phase 6 dependency policy and Phase 7-9 behavioral rules into executable controls over the Phase 11 canonical surface. Its static enforcement scope is deliberately limited to `scia.contracts`, `scia.interfaces`, `scia.persistence`, `scia.execution`, `scia.modules`, `scia.harnesses`, `scia.validation`, `scia.runtime`, and `scia.memory`.

Older `scia.core_architecture`, singular `scia.harness`, and domain-family packages remain classified compatibility/historical evidence. Their exclusion from the canonical compliance scope is not a conformance finding. They remain preserved for Phase 13 disposition analysis.

## Compliance Test Specification

| Control family | Enforced evidence | Failure condition |
|---|---|---|
| Authority drift | SHA-256 of the exact embedded Phase 6 YAML policy block | Any byte-level policy change without updating versioned authority and its frozen hash |
| Dependency graph drift | AST-derived canonical component edges compared exactly with retained graph artifact | Added, removed, or redirected component edge without reviewed graph update |
| Global isolation | Canonical AST imports scanned for archive, `scia_isolated`, and root legacy families | Any forbidden import |
| Default-deny layers | Contracts, interfaces, persistence, execution, modules, memory, validation, harness, and runtime edges resolved by component | Any unmatched or forbidden layer edge |
| Harness containment | Only Master may import another subordinate harness; modules may not import harnesses | Any subordinate bypass or module-to-harness edge |
| Public boundaries | Cross-component imports must target the component package surface | Import of another component's implementation file |
| Dependency cycles | Directed canonical component graph traversed for cycles | Any cycle |
| Contract preconditions and provenance | Existing negative tests for readiness, signature, confirmation, receipts, plan/approval binding, boundary decisions, and admission | Missing/invalid authority accepted |
| Ordering and ownership | Existing Master, front-half, back-half, and regeneration tests | Out-of-order activation or responsibility bypass |
| Failure truth | Existing refusal, fake failure, trace, terminal persistence, and candidate non-admission tests | Failure promoted to success or unacknowledged persistence/admission claimed |

## Phase 12 violations discovered and corrected

| Violation class | Observed evidence | Correction | Disposition |
|---|---|---|---|
| Private harness support boundary | Six subordinate harnesses imported `scia.harnesses._support`, creating cross-harness implementation edges | Imports now use public `scia.contracts`; compatibility re-export preserved | CORRECTED AND TESTED |
| Private contracts implementation boundary | Interfaces, persistence, SION intake, APC, and compatibility support imported `contracts.base` or `contracts.boundary` | Imports now use `scia.contracts`; `Signer` explicitly exported from the public package | CORRECTED AND TESTED |

No folder was moved, renamed, archived, or deleted. The corrections change import surfaces only; contract behavior and public runtime entry semantics remain unchanged.

## Static compliance artifacts

| Artifact | Purpose | SHA-256 |
|---|---|---|
| `scia/constitution/canonical_dependency_graph.json` | Retained 78-edge observed canonical graph, scope, authority version, and frozen policy hash | `F37A6CE0D691A7EA156B41D5776258CBA5451C993414E5A4E0BF725577A7F917` |
| `tests/architecture/test_compliance_enforcement.py` | Policy drift, graph drift, global deny, layer, public-boundary, harness-containment, and cycle enforcement | `1451EA9F0B429ACD09F2ECDF91CFF6C63E9B5A742472633BC5C655315D0B3F51` |
| `scia/contracts/__init__.py` | Canonical public contract boundary including explicit `Signer` export | `ED636A55DC06F2795A1070D5DFF507C23CD177E1FAEF7E2AFA7642F32ACCDA16` |

The exact Phase 6 YAML block is frozen by SHA-256 `3756591FA0F0E104684D6B204EA40434D932C4BC40C1A3AFB2038CB3D77C736E`. The graph artifact does not amend or reinterpret that authority; it records its application to the implemented Phase 11 package surface.

## Phase 12 verification evidence

| Exit-gate domain | Repository-backed evidence | Result |
|---|---|---|
| Ownership | Module-to-harness denial, Master-only harness composition, public component boundary | PASS |
| Allowed calls | Frozen observed graph plus default-deny/global-deny evaluation | PASS |
| Ordering | Master eight-harness trace; SeedFlow 13/17/13; authorization before fake execution | PASS |
| Provenance | Ready signed contract chain, 43 receipts, plan/approval/boundary binding | PASS |
| Failure behavior | Intake/authorization refusal, fake failure disclosure, trace rewrite rejection, truthful unpersisted terminal | PASS |
| Regeneration | Derived-copy preservation, candidate non-authority, explicit validated admission only | PASS |
| Root architecture suite | `41 passed` in 1.24 seconds | PASS |
| Canonical compile check | No compile errors | PASS |
| Unchanged legacy suite | `78 passed, 465 warnings` in 234.14 seconds | PASS WITH PRE-EXISTING WARNINGS |

## Post-Phase 12 state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,552 |
| Post-Phase 12 aggregate manifest SHA-256 | `670AFA4349385972AF47BCAF26CEC8DE2DFB1F6F5B325B55D54B96E1BFBF5B1A` |
| Observed canonical component edges | 78 |
| Static enforcement tests added | 5 |
| Compliance violations found and corrected | 2 classes |
| Canonical-to-legacy imports | 0 |
| Real external effects | 0 |
| Legacy entries redirected | 0 |
| Files moved/renamed/archived/deleted | 0 |

## Phase 12 limitations

- Static enforcement covers the founder-ratified Phase 11 canonical packages, not every historical package sharing the broader `scia` namespace.
- Runtime call behavior is proven through deterministic and fake-adapter tests, not production telemetry or live integrations.
- The retained graph freezes observed import edges; semantic dynamic calls through injected protocols require continued behavioral tests.
- The compatibility suite's 465 warnings remain unresolved and must not be represented as clean engineering debt.
- Passing compliance tests proves conformance to encoded controls, not production readiness or authority to remove alternate paths.

## Phase 12 exit-gate determination

The required ownership, calls, ordering, provenance, failure, and regeneration controls all pass. The policy and observed graph are retained as machine-checkable artifacts, corrections preserve rollback, and both test baselines remain green.

`PHASE 12 COMPLETE - ARCHITECTURAL COMPLIANCE ENFORCEMENT ACTIVE ON THE CANONICAL SURFACE`

Phase 13 is next. It must produce the final code compliance matrix and requirement-to-implementation/contract/test traceability, classify every remaining implementation and historical path, record archive/removal recommendations separately from authorization, and freeze only what the evidence supports. No archive, removal, or canonical cutover is authorized by Phase 12 completion.

# Phase 13 - Prove and Freeze Conformance

## Phase objective and evidence standard

Phase 13 maps each named canonical component to implementation, contracts, tests, and an explicit status; maps all 37 canonical contracts to the catalog; records disposition without converting recommendations into authority; and freezes the exact tested canonical surface. A gap remains a gap even when adjacent behavior exists elsewhere.

## Final Code Compliance Matrix summary

The machine-checkable matrix contains 33 component records: 20 constitutionally named modules, two memory components, two execution components, and nine harnesses. Each record carries implementation paths, contract dependencies, test evidence, and one controlled status.

| Status | Count | Meaning |
|---|---:|---|
| `IMPLEMENTED_TESTED` | 28 | Canonical implementation exists with direct or integrated behavioral evidence |
| `IMPLEMENTED_PARTIAL_TEST` | 3 | Canonical implementation exists, but evidence is boundary/integrated rather than complete responsibility-level behavior |
| `GAP_NO_CANONICAL_IMPLEMENTATION` | 2 | Constitution names a standalone component but no canonical package exists |

The two unresolved gaps are:

| Component | Conflicting/adjacent evidence | Final status |
|---|---|---|
| ACES | Approved-work lifecycle behavior is distributed across Governance, Master, and Execution/Continuity, but no `scia.modules.aces` implementation exists | `GAP_NO_CANONICAL_IMPLEMENTATION` |
| Seed Signature | Contract factory and signature-reference mechanics exist, but no `scia.modules.seed_signature` protocol implementation exists | `GAP_NO_CANONICAL_IMPLEMENTATION` |

Distributed behavior is not treated as proof that either standalone constitutional responsibility has been implemented.

## Requirement traceability coverage

| Requirement family | Implementation mapping | Contract mapping | Test/status mapping | Result |
|---|---|---|---|---|
| 20 canonical modules | 18 implementation paths; two explicit empty-path gaps | Relevant v1 contracts per component | Every module has controlled status | COMPLETE WITH 2 GAPS |
| Master plus eight harnesses | All nine canonical harness packages | Intake through terminal/post-runtime contracts | All nine mapped to architecture tests | COMPLETE |
| Memory separation | Reflex and Regenerative packages | WorkingContextSnapshot, AdmissionDecision, DurableMemoryRecord | Boundary and regeneration tests | COMPLETE WITH PARTIAL REFLEX EVIDENCE |
| Tool execution containment | ToolInvoker and ToolChain packages | ExecutionDirective and ToolResult | Disabled-default, idempotency, fake execution tests | COMPLETE |
| Contract system | Contract base, boundary, and catalog | All 37 Phase 7 contracts | Exact catalog reconciliation and structural validation | COMPLETE |
| Dependency authority | Policy, retained 78-edge graph, public-boundary enforcement | N/A | Drift/default-deny/cycle tests | COMPLETE |
| Runtime entry | `scia.runtime.CanonicalMissionEntry` | Signed RawRequest plus separate confirmed intent | Canonical entry and observation tests | COMPLETE IN TESTED COMPOSITION |

## Archive and removal disposition ledger

| Scope | Classification | Recorded action | Authority status |
|---|---|---|---|
| `scia.runtime.CanonicalMissionEntry` | Canonical frozen surface | RETAIN | Founder-ratified A-06 |
| `MissionRunner.run` | Legacy compatibility/test path | HOLD | No archive/removal authority |
| `run_governed_mission` / StateMachineDriver | Legacy declared state-machine path | HOLD | No archive/removal authority |
| `scia.core_architecture` and singular `scia.harness` | Historical or compatibility; equivalence unresolved | HOLD | Caller/equivalence audit required before proposal |
| Root orchestrators and bootstrap families | Historical or external-use unknown | HOLD | External invocation evidence unresolved |
| Audits, blueprints, doctrine, signatures, and provenance artifacts | Governance/supporting evidence | PRESERVE | Retention required |

No archive, removal, deletion, move, rename, or caller cutover was performed. A-08/MU-22 therefore remains unexecuted and unapproved; this is an intentional compliant disposition, not incomplete Phase 13 reporting.

## Canonical freeze

| Freeze control | Value |
|---|---|
| Freeze ID | `SCIA-CANONICAL-SURFACE-2026-07-19` |
| Status | `EVIDENCE_BOUNDED_WITH_RECORDED_GAPS` |
| Canonical files hashed | 88 |
| Canonical source aggregate SHA-256 | `693E584D3F79A3D31725A8C9447C628FD6F93721667A193754B46271BBCCD0F6` |
| Architecture test baseline | 45 passed |
| Legacy compatibility baseline | 78 passed, 465 warnings |
| Recorded gaps | `module:aces`, `module:seed_signature` |

The freeze covers the Phase 12 canonical scope and versioned policy/graph/matrix artifacts. It excludes historical/compatibility families, production deployment, live providers, real adapters, real external effects, and archive/removal authority.

## Phase 13 artifacts and hashes

| Artifact | SHA-256 |
|---|---|
| `scia/constitution/final_conformance_matrix.json` | `CA9043813A3237DD6D58721A300BEB43A47F8AA76E21DCFAE41B7A5CE3D690C6` |
| `scia/constitution/canonical_freeze.json` | `6EEC0A085AE6196E45AC444E156FD0734CA8440A2144047CA9F15FDC9BED5490` |
| `tests/architecture/test_final_conformance.py` | `E15FF3CEEEDEF720ABE79D9763C55D5C0AFCAFEFF23068970503BFD50167A9E0` |

## Phase 13 verification evidence

| Check | Result |
|---|---|
| Every canonical module named in final matrix | PASS |
| All nine harnesses named in final matrix | PASS |
| All 37 contracts exactly reconciled | PASS |
| Every non-gap implementation path resolves | PASS |
| Every recorded test path resolves | PASS |
| Disposition ledger contains no unapproved destructive action | PASS |
| Frozen artifact hashes match | PASS |
| Frozen 88-file canonical aggregate matches | PASS |
| Root architecture suite after freeze | `45 passed` in 1.38 seconds |
| Most recent unchanged legacy suite | `78 passed, 465 warnings` in 234.14 seconds |

## Repository state at thirteen-phase completion

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,555 |
| Completion aggregate manifest SHA-256 | `06F290DE335C3C435348ECF167079366B3B30AAB5BBFC0697BD99D69C2319D01` |
| Canonical mission entry surfaces | 1 |
| Canonical architecture tests | 45 passing |
| Legacy compatibility tests | 78 passing |
| Known legacy warnings | 465 unresolved |
| Canonical component gaps | 2 |
| Production callers bound | 0 |
| Real adapters/providers enabled | 0 |
| External/world actions | 0 |
| Files archived/removed/deleted | 0 |

## Phase 13 and program exit-gate determination

Every named canonical component and contract now maps to an implementation or explicit gap, contract set, test evidence, and controlled status. Alternate and historical paths have explicit non-destructive dispositions. The exact supported canonical surface is hashed and test-enforced. Unknowns and production limitations remain visible.

This satisfies the thirteen-phase reconstruction sequence without claiming full implementation completeness or production readiness. The next engineering decisions are separate founder decisions: whether to implement standalone ACES and Seed Signature modules, whether to integrate a production caller/provider, and whether any held legacy path should enter a separately approved observation-and-archive process.

`PHASE 13 COMPLETE - FINAL TRACEABILITY AND EVIDENCE-BOUNDED CANONICAL FREEZE VERIFIED`

`ALL 13 PHASES COMPLETE - SCIA CANONICAL SURFACE FROZEN WITH TWO EXPLICIT IMPLEMENTATION GAPS AND ZERO UNAPPROVED DESTRUCTIVE ACTIONS`

# Post-Freeze Amendment A01 - Standalone ACES

## Founder authority and boundary

Following clarification that Master is not ACES and the founder's instruction to proceed, this additive amendment resolves the standalone ACES gap. It does not reopen the thirteen-phase sequence or authorize production cutover, live adapters, legacy changes, archival, removal, or deletion.

ACES owns only the lifecycle and routing status of already-approved internal work. It cannot plan, perform cognition, grant authority, broaden scope, or dispatch an adapter. Master remains the meta-harness; Execution/Continuity remains ACES's containing harness.

## Contract catalog amendment

The Architecture Authority Document already names `ExecutionLifecycleRecord`, but the Phase 7 catalog omitted its field schema. The catalog now contains 38 contracts and defines the missing record with:

- approved package, immutable plan, and authorized node references;
- bounded worker identity and lifecycle status;
- prior lifecycle and result references;
- UTC occurrence time and signed contract lineage.

This is an additive schema completion for an already-authorized architectural artifact, not an invention of new ACES authority.

## ACES implementation and containment

| Control | Repository-backed behavior | Result |
|---|---|---|
| Authority inheritance | `begin` requires ready ApprovedExecutionPackage and ExecutionPlanGraph with matching ID/hash | PASS |
| Node containment | Requested node must exist in the approved immutable plan | PASS |
| Worker requirement | Empty worker identity is refused | PASS |
| Transition containment | Lifecycle begins at `running` and may complete only from that state | PASS |
| Directive binding | Directive must reference the same approved package and node | PASS |
| Result binding | ToolResult must reference the exact directive | PASS |
| Truthful outcome | Successful ToolResult becomes `succeeded`; all other results become `failed` | PASS |
| Harness boundary | Execution/Continuity activates ACES and passes lifecycle references into verification | PASS |
| Non-responsibilities | ACES imports contracts only; no governance, cognition, harness, or adapter imports | PASS |

## Amendment artifacts and hashes

| Artifact | SHA-256 |
|---|---|
| `scia/modules/aces/__init__.py` | `012BDAA959660C0A512D7D2FDBB72BDC1065DD837F56F8E0307F875EB934CD0C` |
| `scia/modules/aces/service.py` | `E6D627E9CB3AEB431183E95852989B06A27E179EC537911C44E6AA31C2DF2564` |
| `tests/architecture/test_aces.py` | `B77EF08AF543351759A2E2EC60142FCE167E2269CB966EED973E67691F0B87C0` |
| `scia/contracts/catalog.py` | `38976C5C57546EB9ABAC967CDF9DAE0DEA8D03D9480C9FE6CBB22BCED7B62771` |
| `scia/harnesses/execution_continuity/runtime.py` | `4166958C5080A2893DC9F4E3F0757FA40CD952318BE4FC9059C31CF811E62C52` |
| `scia/harnesses/execution_continuity/service.py` | `9AFDB62D2C72BA98D8B07D02DA2BC4E524C4D03505A7F3CA79607F959044FFD4` |

## Amended traceability and freeze

| Evidence | Amended value |
|---|---|
| ACES matrix status | `IMPLEMENTED_TESTED` |
| Canonical contract count | 38 |
| Observed dependency edges | 80 |
| Frozen canonical files | 90 |
| Frozen aggregate SHA-256 | `A6C9F6D8E6996B7E8E435DB9A9647922669A2159466B7773C5171542710E05DC` |
| Freeze ID | `SCIA-CANONICAL-SURFACE-2026-07-19-A01` |
| Remaining canonical gaps | 1: `module:seed_signature` |
| Final matrix SHA-256 | `454DE7C98433C6775BDBA69AC6083382DA56108BD158754DF3AE69AF0977A640` |
| Dependency graph SHA-256 | `367F31D1ED5DC47BAD6031939436AEAFED3C837037C8F0BD7FF2373F5D89A3B8` |
| Freeze manifest SHA-256 | `3A362591332E09579C3C317C5DD0BA487CDF959F5C84DC15F8981C48E23BA437` |

## Amendment verification

| Check | Result |
|---|---|
| ACES-focused plus integrated tests | 14 passed |
| Full canonical architecture suite | `47 passed` in 2.15 seconds |
| Canonical compile check | PASS |
| Unchanged legacy compatibility suite | `78 passed, 465 warnings` in 247.87 seconds |
| Canonical-to-legacy imports | 0 |
| Real external effects | 0 |
| Legacy entries redirected | 0 |
| Files moved/archived/deleted | 0 |

## Post-amendment repository state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,558 |
| Post-amendment aggregate manifest SHA-256 | `7AD69007B39F806CCBAB617ED8E2DAF05312D4BE61EDCCD8B5FF225C2D1DCC26` |
| Canonical implementation gaps | 1 |
| Production readiness claimed | No |

`POST-FREEZE AMENDMENT A01 VERIFIED - STANDALONE ACES IMPLEMENTED WITHOUT ABSORBING MASTER OR BROADENING EXECUTION AUTHORITY`

The remaining gap is standalone Seed Signature. Existing signature references and ReadyContractFactory mechanics provide adjacent signing behavior, but they do not yet constitute the constitutionally named provenance and chain-of-custody module.

# Post-Freeze Amendment A02 - Standalone Seed Signature

## Founder authority and boundary

The founder instructed continuation after A01. A02 resolves the final named canonical module gap through an additive Seed Signature public protocol. It does not configure production keys, select a trust authority, declare artifacts true, make readiness or permission decisions, alter legacy paths, or authorize archival/deletion.

Seed Signature owns signing, cryptographic verification, and lineage binding only. Callers and governing harnesses retain responsibility for truth, safety, readiness, authorization, admission, and workflow consequences.

## Verified protocol behavior

| Control | Repository-backed behavior | Result |
|---|---|---|
| Explicit key custody | Public `KeyProvider` port; no embedded/default production secret | PASS |
| Signing | HMAC-SHA256 over the exact artifact content hash | PASS |
| Constant-time verification | `hmac.compare_digest` verifies the signature value | PASS |
| Hash binding | Signature artifact hash must equal the contract content hash | PASS |
| Key trust | Unknown keys fail verification | PASS |
| Algorithm control | Unsupported algorithms fail verification | PASS |
| Lineage binding | Signed record preserves artifact, parent, source, signature, correlation, and run references | PASS |
| Verification evidence | Signed result reports checks and validity without making a policy decision | PASS |
| Public factory port | Protocol supplies `ReadyContractFactory` backed by its signer | PASS |
| Non-responsibilities | Module imports contracts only; no governance, cognition, execution, harness, or adapter dependency | PASS |

## Contract catalog amendment

The canonical catalog now contains 40 contracts. A02 adds the authority-described `SignatureRecord` plus `SignatureVerificationResult`. Generic contract validation also rejects a signature reference bound to a different content hash, even when a trusted cryptographic verifier is not available at that structural boundary.

Cryptographic trust verification remains explicit through `SeedSignatureProtocol`; structural validation does not pretend to possess key material.

## A02 artifacts and hashes

| Artifact | SHA-256 |
|---|---|
| `scia/modules/seed_signature/__init__.py` | `E55CDB8929461E7F0DAB87D69BB9E64CB4145B2DAAA2F5CB074C5734A08AF4A4` |
| `scia/modules/seed_signature/service.py` | `FCDB2F528A0036ADE5C3086A8D12BD1E26043C4837044AD5BEAEC27933816B43` |
| `tests/architecture/test_seed_signature.py` | `DA1909D4823D238A7582F89718B3A0E00B4301DABBB8B60FD661ADC18F6E8053` |
| `scia/contracts/catalog.py` | `AF00B112D6733D121AD1081BE01D2225D68CD857ABED92840C81191941C2FEE1` |

## Amended conformance and freeze

| Evidence | A02 value |
|---|---|
| Seed Signature matrix status | `IMPLEMENTED_TESTED` |
| Named canonical implementation gaps | 0 |
| Canonical contract count | 40 |
| Observed dependency edges | 81 |
| Frozen canonical files | 92 |
| Frozen aggregate SHA-256 | `FE4B021105457FD7A22767D00FE224C169F2B2E398746ACF12AFEB2ED0033D09` |
| Freeze ID | `SCIA-CANONICAL-SURFACE-2026-07-19-A02` |
| Final matrix SHA-256 | `232D87149E5538FF6EFCCB6D45B4068734FED918A99DEBBDDC6F51F61B8B72AF` |
| Dependency graph SHA-256 | `B968F8D20D995C20660AB83488D0C8789F6F5D29EDC0E597CE039F5EC3021C68` |
| Freeze manifest SHA-256 | `827DA6543AB8D8E74AF68614B8A1CDD79A1BC8DE560407CCA8B119628432298A` |

## A02 verification evidence

| Check | Result |
|---|---|
| Seed Signature/foundation/ACES focused suite | 11 passed |
| Full canonical architecture suite | `50 passed` in 1.22 seconds |
| Canonical compile check | PASS |
| Unchanged legacy compatibility suite | `78 passed, 465 warnings` in 244.85 seconds |
| Cryptographic tamper rejected | PASS |
| Unknown key rejected | PASS |
| Unsupported algorithm rejected | PASS |
| Cross-artifact signature binding rejected | PASS |
| Canonical-to-legacy imports | 0 |
| Real external effects | 0 |
| Legacy entries redirected | 0 |
| Files moved/archived/deleted | 0 |

## A02 limitations and remaining work categories

Zero named implementation gaps does not mean production readiness:

- No production key management system, rotation policy, revocation registry, or hardware-backed custody is configured.
- Canonical runtime composition remains dependency-injected; it is not silently rebound to a default trust store.
- Historical signature and lineage families remain preserved and have not been migrated, archived, or deleted.
- Three final-matrix components retain `IMPLEMENTED_PARTIAL_TEST` status from Phase 13 even though no component lacks an implementation package.
- Live providers, real tool adapters, durable production storage, deployment callers, and operational telemetry remain outside the verified freeze.

## Post-A02 repository state

| Evidence | Value |
|---|---|
| Files excluding caches and this report | 2,561 |
| Post-A02 aggregate manifest SHA-256 | `BEDC4C364F1C187B5D1220EEB208700BA4D37F626C3B5FF4A26948D54229DD63` |
| Named canonical implementation gaps | 0 |
| Production trust store configured | No |
| Production readiness claimed | No |

`POST-FREEZE AMENDMENT A02 VERIFIED - STANDALONE SEED SIGNATURE IMPLEMENTED WITH EXPLICIT KEY CUSTODY AND NO POLICY-AUTHORITY DRIFT`

`CANONICAL FREEZE A02 ACTIVE - ALL NAMED MODULES AND HARNESSES HAVE IMPLEMENTATION PACKAGES; PRODUCTION INTEGRATION REMAINS SEPARATELY GATED`

## A02 independent acceptance rerun

After the interrupted tool session, A02 was re-read from disk and independently verified rather than accepted from its existing ledger claim. The canonical architecture suite passed `50/50` in 1.73 seconds, the canonical compile check passed, and the unchanged legacy compatibility suite passed `78/78` with the same 465 warnings in 184.29 seconds. No source, graph, matrix, or freeze artifact changed during this acceptance rerun.

# Post-Freeze Amendment A03 - Completion of Three Partial Components

## Scope and authority boundary

A03 completes the previously partial-test implementations for Cognitive Reconstitution, Teams Mode, and Reflex Memory. The amendment strengthens validation, provenance, consent/attribution, scope, and revision behavior. It does not grant any of the three components mission, admission, execution, or durable-memory authority.

| Component | Completion evidence | Explicit boundary retained |
|---|---|---|
| Cognitive Reconstitution | Rejects missing source references, proposed content, or purpose; emits derived-copy, validation/governance, and no-direct-admission limitations | Produces a candidate only; cannot admit knowledge |
| Teams Mode | Requires a workflow, unique participants, matching consent records, and attribution for every participant | Records collaboration only; cannot become mission or execution authority |
| Reflex Memory | Validates scope, records scoped revisions rather than silently overwriting context, and exposes revision history in snapshots | Short-range context only; cannot perform durable admission |

The conformance matrix changes all three statuses from `IMPLEMENTED_PARTIAL_TEST` to `IMPLEMENTED_TESTED`. The dedicated completion test file adds one boundary-focused test per component.

## A03 artifacts and verification

| Artifact | SHA-256 |
|---|---|
| `scia/modules/cognitive_reconstitution/service.py` | `D554872E453CDE7D4B70CE7C057F99B3B86D32E4ABCDB9BF4DCCA0002BFC6429` |
| `scia/modules/teams_mode/service.py` | `A9BA5BE9CD362C9D301C85AA2EC98453AF0E7878A91E10BE93B348B9F2A8914A` |
| `scia/memory/reflex/service.py` | `586B7B2241AA68E43B06BC569E90B835590FBD4462A5BE6D98AEA55315B3F995` |
| `tests/architecture/test_partial_component_completion.py` | `BDE73B36180750E1564230589F9425ED927F59B6C8B024B2B94DB1B5753F24FB` |
| `scia/constitution/final_conformance_matrix.json` | `7AB4B85FE1BE02ED38455256DC43C17C3646B0479AC76F27F9EA07774F21F4D9` |

The full canonical suite passed `53/53` in 2.22 seconds. The full legacy suite then passed `78/78`; its warnings remained a separately recorded engineering-debt category at the A03 checkpoint.

`POST-FREEZE AMENDMENT A03 VERIFIED - ALL THREE FORMERLY PARTIAL COMPONENTS ARE DIRECTLY TESTED WITHOUT AUTHORITY EXPANSION`

# Post-Freeze Amendment A04 - Legacy Warning Root-Cause Remediation and CI Budget

## Root-cause inventory

The 465-warning baseline was not treated as 465 independent defects. Instrumented execution reduced it to two repository-owned root causes:

| Root cause | Observed warnings | Ownership | Disposition |
|---|---:|---|---|
| Naive `datetime.utcnow()` construction | 387 | Repository source | Replaced in active code with timezone-aware `datetime.now(timezone.utc)`; dormant active sites were also removed |
| Test functions returning non-`None` values | 78 | Repository tests | Removed redundant `return True` statements after confirming the tests already contain assertions |
| Third-party warning families | 0 observed | Third party | Kept conceptually separate; no third-party warning was relabeled as repository debt |

Sixteen remaining `utcnow()` text matches are confined to explicitly archived code under `scia_isolated/_archive`. They are outside the active compatibility suite and are recorded rather than silently modernized as if archive content were active runtime.

One additional repository `SyntaxWarning` was exposed by the static scan in `security/srt1_engine.py`; its regex example is now correctly escaped.

## Warning controls

| Control | Effect |
|---|---|
| `tests/architecture/test_warning_budget.py` | Fails if active legacy Python reintroduces an `utcnow()` call or a legacy pytest test returns a value |
| `scia_isolated/pytest.ini` | Converts the selected naive-UTC deprecation and `PytestReturnNotNoneWarning` categories into test failures; unrelated third-party deprecations are not indiscriminately promoted |
| `.github/workflows/main.yml` | Runs the complete canonical and legacy pytest suites in CI, thereby enforcing the zero budget on every push and pull request |

## A04 artifacts and verification

| Artifact | SHA-256 |
|---|---|
| `scia_isolated/pytest.ini` | `A0492AB23283021DD5D289BDF7CB11F7818DB1EA79CF4AB7051F5AF007CA5761` |
| `tests/architecture/test_warning_budget.py` | `9BD8300AA560ECBCDC63B3EE7302EEBFF61C4024CC90367DB1C3DFE963D6BEB4` |
| `.github/workflows/main.yml` | `F5407283028DEF05B68656A4E82FB8B7FD5D28ED7EEC1AB35A76F3017631A508` |
| `scia/constitution/canonical_freeze.json` | `AA88D09434E6EA3471CD027AA085DACB1E54D252EA470B58AF7D6D8C5B09C4C0` |

| Verification | Result |
|---|---|
| Static zero-budget tests | `2 passed` |
| Full canonical architecture suite | `55 passed` in 3.27 seconds |
| Full legacy compatibility suite under warning-as-error policy | `78 passed` in 160.35 seconds; zero warnings |
| Freeze ID | `SCIA-CANONICAL-SURFACE-2026-07-19-A04` |
| Named canonical implementation gaps | 0 |
| Production readiness claimed | No |

Historical 465-warning entries above remain unchanged because they are evidence of earlier checkpoints, not current-state assertions. The A04 freeze baseline is now 55 canonical tests, 78 legacy tests, and zero legacy warnings.

`POST-FREEZE AMENDMENT A04 VERIFIED - ACTIVE LEGACY WARNING BUDGET ZERO WITH SELECTED CATEGORIES ENFORCED IN CI`

`CANONICAL FREEZE A04 ACTIVE - COMPONENT COMPLETION AND WARNING CLEANUP PROVEN; PERSISTENCE, PRODUCTION KEY CUSTODY, CONTROLLED ADAPTERS, PRODUCTION ENTRY, AND TELEMETRY REMAIN SEPARATELY GATED`

# Post-Freeze Amendment A05 - Durable Canonical Persistence

## Scope and authority boundary

A05 implements durable persistence mechanics behind the previously protocol-only persistence boundary. It does not grant storage code semantic, admission, governance, mission, or execution authority. Admission decisions still originate with validation/governance, terminal meaning still originates with the Master/Execution Continuity path, and persistence only verifies structural preconditions and stores immutable records.

## Implemented mechanics

| Capability | A05 behavior |
|---|---|
| Canonical record storage | SQLite-backed immutable `(contract_id, contract_version)` records with serialized canonical envelopes and content-hash verification |
| Durability | WAL journal mode, full synchronous writes, transaction boundaries, restart/readback tests |
| Idempotency | Repeating the identical record or identical durable admission is a no-op |
| Conflict protection | Reuse of an immutable identity or admitted artifact version with different content is rejected rather than overwritten |
| Supersession | Replacement metadata is recorded separately; original immutable record content is retained |
| Durable memory admission | Approved `AdmissionDecision` and matching `DurableMemoryRecord` are stored atomically and indexed by artifact/version |
| Terminal mission commit | `commit_terminal()` accepts only a ready terminal that already declares `committed`; the Master returns that exact record only after storage succeeds |
| Persistence failure truth | Missing, false, or exception-raising commit paths produce `completed_unpersisted`; no committed state is fabricated |

The terminal flow was corrected so the record passed to persistence is the same immutable committed record returned to the caller. The prior callback sequence stored an unpersisted-form record and then constructed a different committed-form record afterward; A05 removes that inconsistency.

## A05 artifacts and hashes

| Artifact | SHA-256 |
|---|---|
| `scia/persistence/sqlite_store.py` | `90A0D1CAD923A949077AC682390977C9F65618D45CA1193E896E585B81EA1BB2` |
| `scia/persistence/__init__.py` | `07FDC59FD9F6D44F8A9E1DAE3EB27A5B319D0B9EA457301AE7851E548E0DF514` |
| `scia/harnesses/master/service.py` | `F0B2A08FA47E1E6CB0A90E13C3E9CA94C8DFB18962919E404DAFBFEDCFD65F48` |
| `tests/architecture/test_durable_persistence.py` | `6D9E0960173498E99E43371B3A01FC590607AEF31E4FA69353D9F12A2AC8548F` |
| `tests/architecture/test_master_spine.py` | `C3B157B785B03C0685149FFEF7AEFC5F79AB97C1CBEA2BFAB85CC9E65B38AB88` |
| `scia/constitution/canonical_freeze.json` | `97EBB480422F22157EFA4CF124599CFD35D3A62F930CF706E94BE8E7F05F013C` |

## A05 verification evidence

| Verification | Result |
|---|---|
| Targeted persistence and Master tests | `10 passed` before the final integrated restart assertion was added |
| Full canonical architecture suite | `61 passed` in 3.67 seconds |
| Full legacy compatibility suite under zero-warning policy | `78 passed` in 158.78 seconds; zero warnings |
| Canonical source count | 93 |
| Canonical source aggregate SHA-256 | `DAD354213325EA2E525812296224DC57611BB841D372B39784FAAEE59179AD18` |
| Freeze ID | `SCIA-CANONICAL-SURFACE-2026-07-19-A05` |

## Explicit production boundary

The implementation is durable for a controlled single-process or single-host deployment using a configured filesystem path. A05 does not claim multi-node replication, remote database operation, backup/restore operations, encryption-at-rest key management, or production database service readiness. Those operational choices remain deployment specifications rather than silent architecture changes.

`POST-FREEZE AMENDMENT A05 VERIFIED - CANONICAL TERMINAL AND ADMITTED-MEMORY RECORDS ARE DURABLE, RESTART-SAFE, ATOMIC, AND TRUTHFUL ABOUT COMMIT FAILURE`

`CANONICAL FREEZE A05 ACTIVE - PRODUCTION KEY CUSTODY IS THE NEXT DEPENDENCY; CONTROLLED ADAPTERS, PRODUCTION ENTRY, AND TELEMETRY REMAIN SEPARATELY GATED`

# Post-Freeze Amendment A06 - Seed Signature Custody and Original-Seed Attribution

## Founder ruling

On 2026-07-19 the founder approved the following authority:

1. the standalone Seed Signature private signing service is the production custody authority;
2. SION offers every person an optional Seed Signature connection or consented identity/wallet creation path before substantive cognition;
3. SCIA signs an admitted original-seed occurrence as system evidence;
4. a person's signature may be attached only after authenticated explicit authorization;
5. the system attestation and the person's signature remain distinguishable;
6. declining or being unable to reach Seed Signature cannot block native SCIA intelligence operation and cannot be represented as a user signature.

This explicit founder action amends the Level 1 Constitution and Level 2 Architecture Authority from version 1.0 to 1.1. The prior Level 1 hash remains preserved in the constitutional amendment lineage and the earlier freezes.

## Implemented custody and onboarding boundary

| Capability | A06 behavior |
|---|---|
| SION greeting | Produces a clear pre-cognition invitation with a public HTTPS signup link and an explicit statement that enrollment is optional |
| Enrollment decision | Supports `connect`, `create`, or `decline`; connect/create require a nonempty consent reference |
| Conversation continuity | Decline is non-blocking and cannot authorize user-attributed signing |
| Production custody interface | SCIA sends artifact hash, signer ID, key ID, and authorization reference to the standalone custodian; the interface has no private-key retrieval operation |
| Custody response validation | Rejects substituted artifact hashes, signer identities, key IDs, incomplete responses, and invalid/future timestamps |
| Dual attribution | `SeedOriginRecord` binds the immutable RawRequest hash, SCIA system signature references, optional user signature reference, attribution status, and consent reference |
| Truthful unsigned path | `declined` and `not_connected` records carry no user signature and remain admissible for native SCIA operation |
| User-signed path | Requires consent, exact RawRequest hash binding, and successful verification before a user signature reference is recorded |

The private signer remains an external integration. A06 establishes custody authority and a key-free SCIA boundary; it does not place creator keys, wallet authority, or platform credentials inside SCIA.

## Authority and implementation artifacts

| Artifact | SHA-256 |
|---|---|
| `SCIA_CONSTITUTION_TARGET_AUTHORITY.md` v1.1 | `6C63F0BB70526DD8B07B177B43B16CB03934069805D839D57809E1FA1CAEF526` |
| `SCIA_ARCHITECTURE_AUTHORITY_DOCUMENT.md` v1.1 | `49F7023C599F36B1063574B349600BBEFC3A4635CDA6BBC92A6F72DB508829E6` |
| `SEED_SIGNATURE_ECOSYSTEM_INTEGRATION_CONTRACT.md` | `1BFB1A29CE62F528E453650821A4999DC16147565B1FBA25A5759A556DFD8A76` |
| `scia/modules/seed_signature/custody.py` | `3D1413873AA639B72B050F4CE7659860277B80622F265B388DB71C4BAF689132` |
| `scia/modules/seed_signature/origin.py` | `721D64A5A6B89D5D9CF2494E69A4E30F86610383812465EBB0A38B446E0E64D5` |
| `scia/modules/sion/onboarding.py` | `61CB16339BAA4059D0941EFAA218C1F3735B9D4E122C0DCBCE770DEDA8E44211` |
| `tests/architecture/test_seed_signature_custody.py` | `385459E9F5609D545A82F1385B8A9AC9D6EF46D2D9E3765E5A35849C80404FAE` |
| `scia/constitution/final_conformance_matrix.json` | `69F040BA074D8CDDAC01131263A46C8A88FB779D8E089569270EEA33EC1AE245` |
| `scia/constitution/canonical_freeze.json` | `683ADED01E0BE7091CE40F9A4B0ED1A8B77B18578C55F5AD120634E3F50932A8` |

## A06 verification evidence

| Verification | Result |
|---|---|
| Custody, onboarding, signature, catalog, and dependency tests | `20 passed` |
| Full canonical architecture suite | `67 passed` in 3.77 seconds |
| Legacy compatibility tests excluding known interacting SeedLink selection file | `72 passed` in 101.94 seconds; zero warnings |
| Complete SeedLink module-selection file | `6 passed` in 43.77 seconds; zero warnings |
| Legacy tests accounted for | `78/78` passed across the established split |
| Canonical source count | 96 |
| Canonical source aggregate SHA-256 | `B286712D3C6BF5FDF4B03DCC5069A049E6962A4C73E428A3B61FABCE161EC547` |
| Freeze ID | `SCIA-CANONICAL-SURFACE-2026-07-19-A06` |

Two attempted monolithic legacy runs reached the SeedLink module-selection boundary without a test failure but timed out after the first test in that file. The file then passed completely in isolation. A06 therefore records the exact split evidence rather than falsely reporting either timeout as a monolithic pass.

## Remaining production boundary

The founder has selected the custody authority and the SCIA-side contract is enforced. Deployment still requires the next engineering unit: a controlled authenticated adapter to the standalone Seed Signature signing and verification endpoints, concrete endpoint configuration, scoped service credentials, retry/idempotency behavior, and unavailable-service tests. That adapter must not broaden the ratified custody boundary.

`POST-FREEZE AMENDMENT A06 VERIFIED - ORIGINAL SEEDS PRESERVE DISTINCT SYSTEM AND USER ATTRIBUTION; USER SIGNING IS CONSENTED; PRIVATE KEYS REMAIN WITH STANDALONE SEED SIGNATURE`

`CANONICAL FREEZE A06 ACTIVE - CONTROLLED REAL ADAPTERS ARE THE NEXT DEPENDENCY; PRODUCTION ENTRY AND TELEMETRY REMAIN SEPARATELY GATED`

# Post-Freeze Amendment A07 - Controlled Standalone Seed Signature Adapter

## Repository-observed protocol basis

A07 derives its transport contract from the standalone Seed Signature private authority implementation rather than inventing an endpoint:

- `POST /sign` accepts an artifact, signature type, and phase;
- `POST /verify` verifies the original artifact plus the sealed signature envelope;
- the authority returns `seed_signature.signature_id`, `seed_signature.issued_at`, and an opaque `verification_digest`;
- authentication uses a bearer API key;
- the creator platform's own `SigningClient` treats the private authority as the only signing location.

## Implemented controls

| Control | A07 behavior |
|---|---|
| Private-key isolation | Adapter exposes only sign/verify operations; no key retrieval method exists |
| Credential custody | Credentials are injected through a callable at request time; no token, password, or environment default is committed to SCIA source |
| Transport security | Remote endpoints require HTTPS; plain HTTP is permitted only for explicitly enabled loopback development |
| Endpoint hygiene | Rejects embedded username/password, query strings, fragments, missing host, and out-of-bounds timeout |
| Request binding | Sends artifact hash, signer ID, key ID, and authorization reference as the signed artifact |
| Proof durability | Adds optional `verification_proof` to `SignatureReference` so the authority's opaque digest survives persistence and restart |
| Immediate verification | Every successful `/sign` response is submitted to `/verify`; non-`valid` results are rejected |
| Response validation | Rejects missing signature envelope, ID, timestamp, proof, invalid JSON, non-object or oversized responses |
| Authentication failure | Missing local credential or remote 401/403 becomes an explicit custody authentication error |
| Availability failure | Network, timeout, OS, and non-auth HTTP failures become explicit custody-unavailable errors |
| Retry control | Signing is never automatically retried, preventing the adapter from silently generating duplicate chain entries |
| Request correlation | A deterministic idempotency key is included in the sign request for service-side adoption |

## A07 artifacts and hashes

| Artifact | SHA-256 |
|---|---|
| `scia/contracts/base.py` | `0BF0FD6E8C4661D2A47CC7E7C8407734C0A69140569F73045707B37C0AE444BE` |
| `scia/modules/seed_signature/custody.py` | `2B1AA67676FDEE028B96079614CC5945FC08AFD0E71377DEA4D9B42D56B04BF3` |
| `scia/modules/seed_signature/standalone_adapter.py` | `20D9C079AB9707A9FB6B5603142878F880C68779ACF9A14DFDF0FFFDEE82CDA9` |
| `scia/modules/seed_signature/__init__.py` | `5DDFAEBAA3740F0C6E3739CFDEA62EBEA58A769A4FBFB15CADD0EA573DDF2834` |
| `tests/architecture/test_seed_signature_custody.py` | `016E44604074F04FB75BF673AC23898A2E61D3E0EDAFF8535A3E02CC546B28DB` |
| `scia/constitution/canonical_freeze.json` | `A7C68241E765435B1A8B060350E56F201F01AEE0A2B93704F7AA21159A36150A` |

## A07 verification evidence

| Verification | Result |
|---|---|
| Targeted custody, signature, and persistence tests | `17 passed` in 0.63 seconds |
| Full canonical architecture suite | `71 passed` in 8.14 seconds |
| Legacy compatibility tests excluding established SeedLink split | `72 passed` in 120.30 seconds; zero warnings |
| Complete SeedLink module-selection file | `6 passed` in 47.25 seconds; zero warnings |
| Legacy tests accounted for | `78/78` passed |
| Canonical source count | 97 |
| Canonical source aggregate SHA-256 | `15C728E3D6084A3456213D1508CC6A5EB219AE253ED8459419B90D47A3910C4C` |
| Freeze ID | `SCIA-CANONICAL-SURFACE-2026-07-19-A07` |

## Activation boundary and known service-side requirement

The adapter is implementation-complete against mocked protocol responses but has not been activated against a live private signer because no production endpoint or scoped credential was supplied to this workspace. The observed private service currently ignores the submitted idempotency key. A07 therefore prevents automatic client retries, but end-to-end idempotent replay requires the standalone service to persist and honor that key before repeated caller requests can be considered duplicate-safe.

No live signature, account, wallet, credential, or external record was created during A07.

`POST-FREEZE AMENDMENT A07 VERIFIED - CONTROLLED PRIVATE-KEY-FREE SEED SIGNATURE SIGN/VERIFY ADAPTER IMPLEMENTED WITH FAIL-CLOSED AUTHORITY VERIFICATION`

`CANONICAL FREEZE A07 ACTIVE - LIVE ADAPTER ACTIVATION REQUIRES A SCOPED ENDPOINT/CREDENTIAL; PRODUCTION ENTRY SURFACE IS THE NEXT REPOSITORY IMPLEMENTATION UNIT`

# Post-Freeze Amendment A08 - Production Entry Surface

A08 adds `scia/runtime/production.py`, a fail-closed production composition surface. It requires an absolute durable database path, standalone Seed Signature endpoint and scoped credential provider, HTTPS SION enrollment URL, explicit system signer identity, and deliberate execution enablement. Execution cannot be enabled without registered tool adapters and an approval provider.

The surface constructs the custodied contract factory, durable SQLite store, canonical runtime, SION onboarding, and terminal commit path. Original-seed preparation produces and atomically persists the system-signed `RawRequest` and its distinct `SeedOriginRecord`; opt-in cannot be represented as user-signed until a verifiable user signature is returned. Restart tests prove recovery of raw, origin, and terminal records.

| Verification | Result |
|---|---|
| Production-entry targeted suite | `17 passed` |
| Atomic persistence/production targeted suite | `8 passed` |
| Full canonical architecture suite | `75 passed` in 9.69 seconds |
| Canonical source count | 98 |
| Canonical source aggregate SHA-256 | `E2AB4D64F9440E87F475A097FDEE3B579DCDBF7A2A51770DA301A9BB573BEAE6` |
| Freeze ID | `SCIA-CANONICAL-SURFACE-2026-07-19-A08` |

Legacy evidence after the main A08 implementation accounted for `78/78` across controlled partitions. After the final atomicity correction, a new monolithic rerun timed out after 46 passing tests; a 27-test remainder partition then passed, while the final SeedLink command was interrupted by the user. No legacy failure was observed, but A08 does not claim a final post-atomic monolithic legacy pass.

No live signer, credential, wallet, account, external signature, or production deployment was activated.

`A08 IMPLEMENTED - CANONICAL VERIFICATION COMPLETE - LIVE CONFIGURATION AND FINAL BOUNDED LEGACY CONFIRMATION REMAIN OPEN`
