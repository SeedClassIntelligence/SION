# Contracts — every named contract, where it is defined, where its code is

**Creator:** William Darnell Jernigan IV — Patent USPTO #63/827,977.

**Paths:** where a path in this file begins with `scia_isolated/` or names another THE-SEED folder, it points to **THE-SEED**. The copy in this repository is listed in the root `README.md` under *Where THE-SEED paths live in this repository*.

## Where contracts are defined

Contracts are defined *inside* their authority documents. There is no separate contract specification file.

| Contract family | Defined in |
|---|---|
| Master Harness (13) | `../02_harnesses/authority_specifications/SCIA Master Harness Authority Specification.md`, §00.12–00.18 and the caller table |
| Governance (12) | `../02_harnesses/authority_specifications/GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md`, §B.5, §E, §F |
| Path and hand-off packages | Each harness's 00–30 serialization in `../02_harnesses/authority_specifications/`, §09 Contracts |
| SRT-1 | `../05_cognitive_blueprints/SRT-1.blueprint.md`, §12 |
| ACES RM + DataCraft | `../05_cognitive_blueprints/ACES_RM_AND_DATACRAFT.blueprint.md`, §8 |
| Original Seed Protocol (15 + common envelope) | `../09_source_documents/The_Original_Seed_Protocol_v1.0.pdf`, §20 |
| Seed Signature record | `../04_organs/SECURITY_SRT1_SEED_SIGNATURE_SOVEREIGN_DEFENSE.md` (SSP data model); OSP §14.4 |

## Declared contract files (`declared_contract_files/`)

| File | What |
|---|---|
| `changeproposal_contract.contract.md` · `filecell_contract.contract.md` · `repo_sandbox_contract.contract.md` | SRT-1 contracts declared in THE-SEED (`scia_isolated/intelligence_banks/cognitive_skills/contracts/srt_1/`). No code reads them. |
| `contract_registry.json` | THE-SEED contract registry (`…/cognitive_skills/registry/`). No code reads it. |

**Where the contracts sit inside SION:** `../01_architecture/02_SION_PROCESS_MAP.md`, section 4; `../01_architecture/00_SION_RETROFIT_MASTER_PLAN.md`, §6 Path Register.

## Contract Register

"Code" is the class definition. "NONE" means no definition exists anywhere in the live tree.

### 5.1 Master Harness contracts (Spec 00 §00.12–00.18 and caller table)

| Contract | Purpose | Code | Retrofit |
|---|---|---|---|
| RuntimeRequestContract | Entry | NONE | **NEW** |
| HarnessActivationContract | Master → each harness | NONE | **NEW** |
| HarnessCompletionContract | Each harness → Master | NONE | **NEW** |
| RuntimeTransitionContract | Every stage change | NONE | **NEW** |
| RuntimeFailureContract | Failure routing | NONE | **NEW** |
| LoopReentryContract | Approved backward moves | NONE | **NEW** |
| RuntimeFinalizationContract | Close of runtime | NONE | **NEW** |
| RegistryAccessAuthorization | Master → CSS Registry | NONE | **NEW** |
| ArtifactPersistenceRequest | Persist governed artifacts | NONE | **NEW** |
| RuntimeLawEvaluationRequest | Consult Runtime Law | NONE | **NEW** |
| SecurityEvaluationContract | Verify operational boundary | NONE | **NEW** |
| RuntimeObservationEvent | Events to MCO | NONE | **NEW** |
| IntegrityViolationNotice | Integrity breach | NONE | **NEW** |

### 5.2 Governance contracts (H01 §E, §F, §B.5)

| Contract | Direction | Code | Retrofit |
|---|---|---|---|
| GovernanceEvaluationRequestContract | In | NONE | **NEW** |
| ProposedTransitionGovernanceContract | In | NONE | **NEW** |
| ExecutionGovernanceRequestContract | In | NONE | **NEW** |
| RegistryAdmissionGovernanceRequestContract | In | NONE | **NEW** |
| MemoryAdmissionGovernanceRequestContract | In | NONE | **NEW** |
| ConstitutionDecisionContract | Out | NONE | **NEW** |
| SovereigntyDecisionContract | Out | NONE (`sovereignty_controls/decision.py` holds a partial SovereigntyDecision) | **NEW** / **REBUILD** |
| HumanApprovalContract | Out | NONE | **NEW** |
| BoundaryDecisionContract | Out | NONE | **NEW** |
| GovernanceEscalationContract | Out | NONE | **NEW** |
| GovernanceViolationContract | Out | NONE | **NEW** |
| ApprovalStatusContract | Out | NONE | **NEW** |

### 5.3 Path and hand-off contracts (harness serializations)

| Contract | Producer → consumer | Code | Condition | Retrofit |
|---|---|---|---|---|
| CognitiveHandoffPackage (= Intent Seed Packet) | S0 → S1 | `scia_isolated/core_architecture/sion/intent_lock.py:199`; a second, incompatible version in `scia/core_architecture/sion/intent_lock.py:149` | Two schemas; chain 1 needs a field only the old one has | **UNIFY** |
| IntakeGateResult / IntakeClassificationResult | S0 | `scia_isolated/harness/intake_gate/` | Unreachable | **REBUILD** |
| ExecutionReadyIntent (with UCS, VRM) | S1 → S2 | `scia_isolated/core_architecture/seedflow/cognitive_structures.py:216`; a second, incompatible version in `scia_isolated/tool_ecosystem/execution_structures.py:241` | No converter; the execution-side one has no producer | **UNIFY** |
| EpistemologicalPackage | S1 | `scia_isolated/core_architecture/seedflow/frames.py:336` | Chain 1 | **UNIFY** |
| CoupledStackEntry (CSE) | S2 | `scia_isolated/core_architecture/seedlink/dna.py:459` | SIG-3 is a bare hash | **REBUILD** |
| SeedLinkExecutionStack (Active Intelligence Stack) | S2 → S3 | `scia_isolated/core_architecture/seedlink/execution_stack.py:80` | — | **REBUILD** |
| SeedLinkHandoffPackage | S2 | `scia_isolated/core_architecture/seedlink/stack.py:302` | Built only in `_archive/` | **UNIFY** |
| SkillRecord | CSS Registry | `…/registry/css_registry.py:48` | Works | **KEEP** |
| PaceHandoffPackage | S3 | `scia_isolated/core_architecture/pace/types.py:336` | Chain 1 | **UNIFY** |
| PersonaSwarmHandoffPackage | S3 | `scia_isolated/core_architecture/persona_swarm/types.py:311` (+ a `scia/` copy) | Two class objects | **UNIFY** |
| UnifiedIntelligencePackage (UIP) | S3 → S4 | `scia_isolated/core_architecture/persona_swarm/swarm.py:536` | No signature (SIG-4 missing) | **REBUILD** |
| ExecutionPlanPackage | S4 → S5 | `scia_isolated/core_architecture/execution_graph/graph.py:435` | Not bound to execution | **REBUILD** |
| GateDecision | S5 | `scia_isolated/security/s5_authorization_gate.py:148` | — | **REBUILD** |
| ApprovedExecutionContract | S5 → S6 | `scia_isolated/core_architecture/sion/sion_execution_data.py:80` | `is_valid` checks only that a key exists | **REBUILD** → replaced by ExecutionLease (§5.6) |
| ScionExecutionPlan | S6 | `sion_execution_data.py:140` | — | **REBUILD** |
| ChainStep / ChainExecutionResult | S6 | `scia_isolated/tool_ecosystem/execution_structures.py:328, 358` (+ a WorldActions duplicate) | — | **CONSOLIDATE** |
| ExecutionOutcomePackage | S6 → S7/S8 | `sion_execution_data.py:195` | SIG-6 on a separate chain | **REBUILD** |
| ScionResponse | S6 → user | `sion_execution_data.py:222` | — | **REBUILD** |
| OutputHandoffPackage | S6 delivery | `scia_isolated/core_architecture/output/types.py:297` | Fails to import | **UNIFY** |
| ReflectionHandoffPackage | S6 → S7 | `scia_isolated/core_architecture/reflection/types.py:273` | Fails to import | **UNIFY** |

### 5.4 SRT-1 contracts (CB-001 §12; SRT1 repository)

| Contract | Code | Retrofit |
|---|---|---|
| SRTRequest · SeedFinding · DriftFinding · SRTReport | NONE in THE-SEED | **INTEGRATE**: map onto the SRT1 repository's interface (`observe`, `get_state`, `get_context`, `reclaim`, `checkpoint`, `verify`, `close_session`) |
| SourceEvent · StateDelta · ContinuityEvent · ContinuityItem · Snapshot | SRT1 repository `srt1/models.py`, `state.py`, `store.py` | **INTEGRATE** |
| ChangeProposal · FileCell · Repo Sandbox (declared) | `scia_isolated/intelligence_banks/cognitive_skills/contracts/srt_1/*.contract.md` | No code reads them; **RECONCILE** against the SRT1 repository |

### 5.5 ACES RM + DataCraft contracts (CB-002 §8)

| Contract | Code | Retrofit |
|---|---|---|
| ValidatedIntelligencePackage | `aces_datacraft/contracts/models.py:50` (produced only by tests) | **INTEGRATE**: S8/S7 must become its producer |
| CanonicalIntelligenceObject | `aces_datacraft/contracts/models.py:70` | **INTEGRATE** |
| ACESRMJob · DataCraftSpecification · GeneratedIntelligenceAsset · RegenerationBatch | `aces_datacraft/contracts/` | **INTEGRATE** |

### 5.6 Original Seed Protocol contracts (OSP §20.2; common envelope §20.3)

All of these are **NONE** in code and **NEW** (OSP B03). Each carries the common envelope: `contract_id`, `contract_type`, `schema_version`, `origin_seed_id`, `correlation_id`, `parent_contract_id`, `issuer_component_id`, `constitution_version`, `policy_digest`, `issued_at`, `payload`, and `integrity{content_digest, signature_reference, signing_key_id}`.

| Contract | Responsibility |
|---|---|
| OriginalSeedEnvelope | Preserve originating input, identity and lineage |
| ConstitutionReference | Governing constitutional version |
| CovenantEvaluationRequest | Submit an operation for evaluation |
| CovenantDecision | Authenticated compliance finding (schema in OSP §20.4) |
| SpiritualAlignmentFinding | SPD results |
| MoralGenomeFinding | Applicable moral principles and findings |
| DefensiveAssessment | SSIU threat assessment |
| ProtectiveInterventionOrder | Guardian intervention |
| IntegrityAttestation | Integrity verification results |
| ExecutionLease | Execution authorization ("existing"; reconcile the original) |
| MergeLease | Integration authorization ("existing"; reconcile the original) |
| ExecutionReceipt | Actual execution and evidence |
| ViolationRecord | Evidence of a covenant violation |
| RecoveryAuthorization | Verified restoration |
| ProductComplianceManifest | Product-level controls and evidence |

**Contract rule (OSP §20.5):** a contract is not authoritative just because it has a valid-looking structure. The receiver verifies:
- schema;
- issuer;
- signature;
- authorization;
- version;
- lineage;
- its relationship to the actual operation.

### 5.7 Seed Signature record (SSP data model)

| Fields | Code | Retrofit |
|---|---|---|
| sig_id · entity_type · content_digest · parent_sig · author_id · timestamp_utc · srt1_ref · context · signature_value (asymmetric) · public_key_id · integrity_status · location; OSP §14.4 lineage fields | Partial in `scia_isolated/security/signature_chain.py` | **REBUILD** to the full model with protected keys |
