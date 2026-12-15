# SCIA Architecture Authority Document

**Authority level:** Level 2 — single source of truth for target architecture  
**Founder authorization:** 2026-07-19  
**Version:** 1.1  
**Status:** `AUTHORITATIVE · PHASE-1 FROZEN`  
**Governing document:** `SCIA_CONSTITUTION_TARGET_AUTHORITY.md`  
**Compliance standard:** `SCIA_ARCHITECTURAL_COMPLIANCE_STANDARD.md`  
**Implementation effect:** Existing blueprints, specifications, harnesses, contracts, and code must be assessed against this target. Current execution does not amend it.

## 1. Architectural identity

SCIA is organized through one Master meta-harness and eight subordinate harnesses coordinating constitutionally bounded modules through signed, versioned contracts. Harnesses coordinate lifecycle and transfer; modules own intelligence responsibilities; contracts prevent responsibility bleed; governance controls permission; memory preserves immutable truth; regeneration creates only validated reusable intelligence.

The target architecture contains three connected but authority-separated flows:

1. user and cognition;
2. authorization and execution;
3. regenerative intelligence.

## 2. Canonical module register

The register contains the 22 historically recognized module identities, clarified by the founder-authorized target. `Security and Runtime Law`, `CSS Registry`, and `MCO` are also explicit target components even where older numbering omitted or conflated them.

### 2.1 Identity and sovereignty

| ID | Canonical name | Purpose | Single authoritative responsibility | Explicit non-responsibilities |
|---|---|---|---|---|
| M00 | SION | Bookend human mission communication and authorized delivery | Greet; offer optional Seed Signature enrollment/connection before substantive cognition; carry confirmed intent; later coordinate execution of the approved plan and deliver verified results | Does not silently enroll or sign as a person, block native SCIA operation when Seed Signature is declined, think, cognitively decompose, select methodologies/personas, invent/modify plans, self-authorize, or implement tool adapters |
| M01 | ACES Execution Engine | Maintain operational movement of approved internal work | Execution/job lifecycle state and internal routing after authority is established | Does not govern, perform mission cognition, grant permission, or dispatch unapproved external actions |
| M02 | SeedFlow | Transform confirmed intent into structured, execution-relevant understanding | Mandatory deterministic cognition through Phases 1–3 and 43 required methodologies | Does not select the downstream active stack, activate personas, plan tool actions, authorize, or execute |
| M03 | SeedLink | Assemble the intelligence required for the mission | Post-SeedFlow intelligence extraction, eligibility evaluation, selection, correlation, and composition of the active intelligence stack | Does not replace/bypass SeedFlow cognition, perform final expert synthesis, authorize, or execute actions |
| M04 | PersonaSwarm | Operate the qualified expert intelligence collectively | Bounded expert realization, consultation, reasoning, conflict resolution, and synthesis | Does not select itself from raw assets, grant execution permission, or invoke real-world tools |
| M05 | ExecutionGraph | Make execution plans and history explicit | Produce immutable plan graphs and append-only execution trace graphs | Does not grant permission, execute tools, rewrite history, or perform mission cognition |
| M06 | ToolInvoker | Invoke one registered bounded capability | Validate and dispatch a single authorized tool adapter call | Does not invent plans, initiate actions independently, expand authority, or coordinate unrelated chains |
| M07 | ToolChain Manager | Coordinate multiple authorized tool calls | Sequence, dependency, retry, rollback, and result aggregation for an approved chain | Does not authorize, invent the plan, register unapproved tools, or rewrite trace history |
| M08 | Seed Signature Protocol | Make provenance and integrity verifiable | Sign system artifacts, bind lineage, verify chain-of-custody, and integrate with the standalone Seed Signature custodian without importing private keys into SCIA | Does not silently sign for a person, custody creator private keys inside SCIA, decide truth, permission, cognition, or execution |
| M09 | Security and Runtime Law | Protect constitutional and operational boundaries | Policy, permission, risk, sovereignty, integrity, isolation, escalation, and enforcement decisions | Does not perform cognition, select assets, invent plans, or execute mission actions |
| M10 | SRT-1 | Preserve continuity and interpret completed mission evidence | User/thread/platform continuity plus post-execution reflection findings over immutable artifacts | Does not rewrite history, authorize execution, replace MCO/security, or admit candidate knowledge directly |
| M11 | Reflex Memory | Support the active mission with immediate recall | Short-range working context and active-seed recall | Does not establish durable truth, alter signed history, or authorize action |
| M12 | Regenerative Memory | Preserve validated durable intelligence | Store approved long-range patterns, reusable intelligence, and continuity records | Does not admit unvalidated candidates, overwrite history, authorize, or reason |
| M13 | ACES RM | Refine derived copies of completed intelligence | Post-runtime normalization, analysis, refinement, expansion, and reusable-asset preparation | Does not mutate originals, perform active mission execution, or admit its own output as truth |
| M14 | DataCraft | Construct candidate reusable knowledge | Generate candidate datasets, scenarios, benchmarks, knowledge assets, and synthetic expansions from approved refinement input | Does not modify originals, self-validate, or inject candidates directly into registries/memory |
| M15 | MCO | Observe the complete system across time | Metacognitive and autopoietic whole-system oversight, drift/evolution proposals, and architecture-impact observation | Does not replace SRT-1 continuity, silently mutate architecture/code, authorize mission execution, or admit evolution automatically |
| M16 | CSS Registry | Expose governed cognitive assets | Discover, index, version, and expose eligible methodologies, personas, skills, modules, and capabilities | Does not choose mission assets, execute them, or admit unvalidated candidates |
| M17 | SCM | Govern seed co-creation with human contributors | Structured contribution, co-creation, attribution, consent, licensing, and seed-publication pathways | Does not own conversation ideation, mission execution, security policy, or automatic registry admission |
| M18 | CIM | Support bounded conversation ideation | Ideation, brainstorming, divergent exploration, creative branching, and occurrence packaging | Does not absorb SCM, lock mission intent, replace SeedFlow cognition, authorize, or execute |
| M19 | Cognitive Reconstitution | Evolve approved cognition structures safely | Reassemble, repair, mature, deprecate, or evolve approved cognitive capabilities after validation | Does not alter active missions, bypass admission, rewrite history, or self-authorize architecture changes |
| M20 | Auto Persona Constructor | Fill a verified expert-capability gap | Construct and validate a candidate persona when governed assets cannot satisfy an approved requirement | Does not select the whole team, bypass fit/readiness, self-register, or authorize action |
| M21 | Teams Mode | Present governed multi-participant collaboration | Coordinate group participation and shared workflows around an already governed mission | Does not own module authority, persona selection, execution permission, or security policy |
| M22 | Provider Interface | Attach optional external model/provider capabilities | Bounded input/output transmission and explicitly authorized provider calls | Does not own reasoning authority, architecture, selection, planning, or execution authority |
| M23 | Cross-Platform Deployment | Preserve governed portability | Protocol translation, package portability, state carryover, and target-platform adaptation | Does not redefine architecture, weaken controls, or gain execution authority |

### 2.2 Interaction and contract profile

| Module | Permitted inputs | Required outputs | Allowed callers | Allowed downstream calls | Governing harness |
|---|---|---|---|---|---|
| SION | Pre-cognition session, admitted request, clarification response, IntentLock, ApprovedExecutionPackage, VerifiedExecutionResult | Optional Seed Signature invitation/decision; CognitiveHandoffPackage; ExecutionDirective; DeliveryArtifact | Human interface; Intake Harness; Master Harness; Execution/Continuity Harness | Seed Signature public enrollment link; Intake Gate; SeedFlow entry; BoundaryGate; ToolInvoker/ToolChain; delivery channel | Intake; Execution/Continuity |
| ACES | Approved internal job, authorized plan node, runtime status | ExecutionLifecycleRecord | Master; Expert Runtime; Execution/Continuity | Approved internal workers; trace/event interfaces | Master / Execution/Continuity |
| SeedFlow | Signed CognitiveHandoffPackage, allowed memory context | EpistemologicalPackage plus 43 methodology receipts | SeedFlow Cognitive Harness | Handoff Harness; Seed Signature; Reflex Memory | SeedFlow Cognitive |
| SeedLink | Valid EpistemologicalPackage, CSS exposure, eligible knowledge sources | SeedLinkHandoffPackage; ActiveIntelligenceStack candidate | SeedLink Assembly Harness | CSS Registry query; APC request; package validator | SeedLink Assembly |
| PersonaSwarm | Approved ActiveIntelligenceStack, mission context, allowed memory | ExpertRuntimeResult; execution-ready recommendation candidate | Expert Runtime Harness | APC for verified gap; Reflex Memory; ExecutionGraph handoff | Expert Runtime |
| ExecutionGraph | ExpertRuntimeResult, tool/resource exposure, policies, prior trace | ExecutionPlanGraph; ExecutionTraceGraph | Expert Runtime; Execution/Continuity | Security/Runtime Law for authorization; Seed Signature; Lineage Index | Expert Runtime / Execution-Continuity |
| ToolInvoker | ExecutionDirective, authorized plan node, registered adapter | ToolResult | SION execution; ToolChain | Registered adapter; trace interface | Execution/Continuity |
| ToolChain | ExecutionDirective, authorized plan graph/nodes | Aggregated ToolResult and chain trace | SION execution | ToolInvoker; trace; rollback adapter | Execution/Continuity |
| Seed Signature | Any signable authoritative artifact; authenticated user signing authorization | SignatureRecord; verification result; SeedOriginRecord | All harnesses and artifact producers | Standalone Seed Signature custodian; Lineage Index; public verification material | Cross-cutting governance |
| Security/Runtime Law | Plan, requested authority, identity, risk, policy, signatures, resolved parameters | PlanAuthorization; ActionBoundaryDecision; enforcement event | Governance Harness; Master; Execution/Continuity | Human approval channel; quarantine/escalation; trace | Governance |
| SRT-1 | Completed output, immutable plan/trace, continuity context | ReflectionArtifact; continuity finding | Execution/Continuity; regenerative flow | ACES RM handoff; Reflex/Regenerative Memory read; escalation | Execution/Continuity |
| Reflex Memory | Active mission events and approved context | WorkingContextSnapshot | Runtime harnesses under least privilege | No cognitive owner; read service only | Cross-cutting memory |
| Regenerative Memory | Validated AdmissionDecision and durable artifact | DurableMemoryRecord | Regeneration admission process | CSS discovery/index notification | Execution/Continuity post-runtime |
| ACES RM | Copies of completed signed artifacts plus ReflectionArtifact | RefinementArtifact | Regenerative flow controller | DataCraft; validation | Execution/Continuity post-runtime |
| DataCraft | Approved RefinementArtifact | CandidateKnowledgeAsset | Regenerative flow controller | Validation/governance only | Execution/Continuity post-runtime |
| MCO | System telemetry, signed lifecycle records, architecture versions | OversightFinding; EvolutionProposal | Governance/Master; founder-authorized oversight process | Governance escalation; Cognitive Reconstitution proposal | Governance cross-cutting |
| CSS Registry | Governed asset query; validated admission | AssetExposure; RegistryAdmissionRecord | SeedLink Assembly; Expert Runtime; regeneration admission | Versioned asset stores only | CSS Registry Harness |
| SCM | Contributor input, consent, attribution, contribution policy | CandidateSeedContribution | Human/co-creation entry | Validation, signature, licensing, SCM memory | Separate co-creation path governed by Master/Governance |
| CIM | Authorized conversation/ideation request and context | IdeationOccurrencePackage | Human interface; SCM only through explicit contract; Master | No direct runtime organ; may return to caller/SCM/intake | Separate bounded ideation path |
| Cognitive Reconstitution | Validated EvolutionProposal and admitted evidence | VersionedCognitiveCandidate | Governance-approved post-runtime process | Validation; registry admission; founder review where architectural | Post-runtime governance |
| APC | Verified CapabilityGapRequest | CandidatePersonaPackage or refusal | SeedLink Assembly; PersonaSwarm | Validation; no direct registry write | SeedLink Assembly / Expert Runtime |
| Teams Mode | Governed collaboration package | TeamInteractionRecord | Master/SCM/human collaboration surface | Approved participant channels only | Master / SCM path |
| Provider Interface | Explicit CallerAuthorization plus bounded payload | ProviderResult | Approved modules/harnesses | Named provider connector only | Infrastructure under Governance |
| Cross-Platform Deployment | Signed portable package and target policy | AdaptedDeploymentPackage | Founder/authorized deployment process | Target adapter; validation | Infrastructure under Governance |

### 2.3 State, failure, security, regeneration, and acceptance profile

All modules may modify only their declared internal state and produced artifacts. They may not mutate upstream signed artifacts.

| Module group | External state rights | Mandatory failure behavior | Human/security rule | Regeneration role | Minimum acceptance proof |
|---|---|---|---|---|---|
| SION | Read mission custody, authorization, plan, trace; append delivery/execution records | Clarify or block unclear intent; refuse absent/expired authority; halt on boundary denial | Human approval inherited from authorization; no authority expansion | Source artifacts only | Prove no cognition/plan mutation; execute only authorized node; deliver verified result |
| SeedFlow | Read allowed context/bank; write phase receipts/package | Refuse incomplete phases, missing receipts, invalid handoff; no normal-completion fallback | Mandatory 43; signed provenance | Source to later learning | 13/17/13 all executed; package valid; no stack/tool calls |
| SeedLink/APC/PersonaSwarm | Read CSS exposure and allowed context; write candidate stack/persona/result | Refuse below-fit, missing capability, unresolved readiness, or invalid source | No activation without readiness; no execution authority | Candidate feedback only | Demonstrate post-SeedFlow timing, governed selection, bounded expert synthesis |
| ExecutionGraph/ACES | Read approved expert result/tools/policy; write immutable plan and append-only lifecycle/trace | Replan via new version; stop on invalid dependency/resource/risk | Plan needs S5/approval; trace cannot grant permission | Immutable source record | Plan immutability, node identity, rollback/verification completeness |
| Security/Signature/Lineage | Read required evidence; append decisions/signatures/lineage | Fail closed; hard stop, replan, escalate, quarantine, or request approval | Least privilege; tamper evidence; separation of keys | Validate admission and evolution authority | No bypass; invalid signature caught; decisions auditable |
| ToolInvoker/ToolChain | Access only authorized adapters/resources; append result/trace | Refuse unregistered tool, invalid params/scope; bounded retry/rollback | Sandbox, allowlist, secrets isolation, per-action BoundaryGate | None | No independent initiation; parameter and scope enforcement; exact trace |
| SRT-1/Reflex Memory | Read immutable history and allowed context; append findings/snapshots | Report uncertainty/drift; never rewrite originals | Continuity privacy and retention controls | SRT-1 starts reflection handoff; Reflex is source context only | Trace-to-finding provenance; continuity works without history mutation |
| ACES RM/DataCraft | Read copies; write derived/candidate artifacts only | Refuse insufficient provenance/quality; quarantine unsafe output | Post-runtime authorization; no automatic admission | Refiner and candidate generator | Original hashes unchanged; candidates remain non-authoritative until admission |
| Regenerative Memory/CSS Registry | Write only after validated signed admission | Reject unvalidated, conflicting, unsigned, or duplicate candidates | Admission decision and version required | Durable store and future discovery | Unvalidated candidate cannot appear as eligible asset or durable truth |
| MCO/Cognitive Reconstitution | Read system evidence; write proposals/candidates | Escalate architecture-impact changes; no silent mutation | Founder approval for constitutional/architectural changes | Oversight and governed evolution | Proposal-only behavior; versioning; downward conformance triggered |
| SCM/CIM/Teams | Access consented collaboration/ideation state only | Refuse missing consent, attribution, scope, or boundary | Human ownership, privacy, licensing, content safety | SCM candidate seeds only after validation; CIM/Teams none by default | SCM/CIM separation; consent and occurrence records; no direct execution |
| Provider/Deployment | Access only authorized payload/target | Fail closed on unavailable/unsafe connector; disclose degradation | Provider cannot acquire architecture/decision authority | None | System remains sovereign without provider; target preserves controls |

## 3. Eight-harness authority

| Harness | Single responsibility | Owns | Does not own | Required input/output | Failure and acceptance rule |
|---|---|---|---|---|---|
| Master Harness | Whole-runtime coordination | Lifecycle activation, state transfer, contract enforcement, containment, terminal routing | Module cognition, selection, planning, authorization policy, tool logic | Raw lifecycle events → governed state transitions and terminal record | Must not skip required harness; every terminal outcome reaches memory commit |
| Governance Harness | Lawful authority | Law, permission, sovereignty, boundaries, escalation, runtime enforcement | Cognition, selection, planning, execution | Requested authority/evidence → signed decision | Fail closed; no execution without valid plan and action authority |
| Intake Harness | Valid locked intake | Raw-request admission, clarification routing, IntentLock completeness | SeedFlow cognition, stack selection, execution | RawRequest → IntakeGateResult → IntentLock → CognitiveHandoffPackage | Ambiguity clarifies/blocks; no cognition before readiness |
| SeedFlow Cognitive Harness | Mandatory cognition | Three-phase/43-method execution, receipts, execution requirements | Downstream asset selection, persona activation, authorization | CognitiveHandoffPackage → EpistemologicalPackage | Zero missing receipts; no silent heuristic completion |
| Handoff / Package Harness | Valid transfer into assembly | Completeness, readiness, provenance continuity, immutability, signature validation | Cognition or selection | EpistemologicalPackage → validated SeedLinkHandoffPackage | Reject malformed/unready/unsigned packages |
| CSS Registry Harness | Governed asset exposure | Discovery, eligibility exposure, version metadata | Mission selection or asset execution | AssetQuery → AssetExposure | Results complete, versioned, policy-filtered; no selection side effects |
| SeedLink Assembly Harness | Active stack composition | Extraction, fit, selection, correlation, persona/methodology/module composition | SeedFlow cognition, expert consultation, action execution | Valid handoff + exposure → ActiveIntelligenceStack | Refuse inadequate fit/gaps; never activate before SeedFlow completion |
| Expert Runtime Harness | Bounded selected cognition | Methodologies, experts, councils, planning/verification skills, synthesis | Self-authorization or real-world action | ActiveIntelligenceStack → ExpertRuntimeResult / action candidate | Result must be attributable, bounded, and explicitly non-authorizing |
| Execution / Continuity Harness | Approved execution through durable completion | Authorization intake, SION execution, action recording, verification, delivery, reflection/memory handoffs | Plan invention, regeneration admission decision | ApprovedExecutionPackage → VerifiedExecutionResult → Delivery/Reflection/Memory handoffs | Per-action boundary, exact trace, verified delivery, immutable S8-equivalent commit |

The founder directive names “each of the eight harnesses” but enumerates Master plus eight specialized harnesses (nine labels total). To preserve every supplied responsibility without silently deleting one, this document treats **Master Harness as the governing meta-harness** and the remaining eight as its required subordinate harnesses. This counting interpretation is explicit and may be amended by founder ruling.

## 4. Authoritative transfer chain

| Transfer | Producer → consumer | Minimum required fields | Readiness / validation | Immutability and signature | Rejection behavior |
|---|---|---|---|---|---|
| RawRequest | Human/interface → Intake Harness | request, source, timestamp, conversation/session key | Present, admissible, consented | Append-only occurrence ID | Reject transport/policy violation |
| SeedOriginRecord | Seed Signature → Intake Harness | occurrence ID, exact RawRequest ref/hash, system signature refs, optional user signature ref, attribution status, consent ref | System attestation required; user signature requires authenticated explicit consent; decline remains admissible | Immutable dual-attribution record; signatures remain distinguishable | Reject mismatched hash, substituted identity/key, invalid user signature, or false consent claim |
| IntakeGateResult | Admission Gate → SION/intake | admission status, reason, source facts, clarification need | Passed or clarification required | Signed gate record | Clarify, refuse, or quarantine |
| IntentLock | SION/intake → SeedFlow entry | confirmed intent, user language, scope, constraints, outcomes, approval context | User-confirmed and unambiguous enough | Versioned; new clarification creates new version | Block cognition |
| CognitiveHandoffPackage | SION/intake → SeedFlow | mission/session IDs, IntentLock ref, context, SIG-0, lineage | Complete and signature-valid | Immutable signed package | Return to intake or halt |
| EpistemologicalPackage | SeedFlow → Handoff Harness | phase outputs, 43 receipts, requirements, assumptions, risks, lineage | All 13/17/13 receipts verified | Immutable and signed | Rework SeedFlow; never false-complete |
| SeedLinkHandoffPackage | Handoff Harness → SeedLink | validated epistemological ref, need profile, constraints, eligible-query scope | Complete, ready, provenance-valid | Immutable signed transfer | Reject or return to SeedFlow/intake |
| ActiveIntelligenceStack | SeedLink → Expert Runtime | extracted structures, selected assets/versions, personas, fit, gaps, constraints | Fit/readiness thresholds and gap policy passed | Versioned and signed | Re-select, request APC, escalate, or refuse |
| ExpertRuntimeResult | Expert Runtime → ExecutionGraph | attributable contributions, synthesis, recommendation, evidence, unresolved conflicts | Quality/verification gate passed | Immutable signed result | Re-consult, reassemble, or refuse plan |
| ExecutionPlanGraph | ExecutionGraph → Governance/S5 | nodes, dependencies, resources, risk, rollback, verification, tool requirements, version | Internally valid and complete | Immutable once submitted; signed | Replan with new version |
| ApprovedExecutionPackage | Governance/S5/human → SION execution | plan ref/version, authority scope, constraints, expiry, approvals, signatures | All law/security/provenance/human checks passed | Immutable signed authority envelope | Hard stop, replan, escalate |
| ExecutionDirective | SION → ToolInvoker/ToolChain | approved plan/node ref, resolved parameters, boundary decision, expected verification | Current, in-scope, per-action gate passed | Signed; single-use/idempotency rule | Deny or return for reauthorization |
| ToolResult | ToolInvoker/Chain → verification/trace | node ref, adapter, inputs hash, output/effects, status, timing, errors | Adapter result structurally valid | Append-only signed result | Retry/rollback/escalate per plan |
| VerifiedExecutionResult | Verification → SION/delivery | tool result refs, criteria results, effects, failures, residual risk | All required checks resolved | Immutable signed result | Disclose partial/failure; rollback/halt if required |
| DeliveryArtifact | SION → human/output channel | intent ref, verified result, actions, evidence, failures, next requirements | Matches verified result and disclosure rules | Signed delivery record | Block misleading delivery |
| ReflectionArtifact | SRT-1 → ACES RM/continuity | plan/trace/result refs, findings, drift, continuity, uncertainty | Source hashes/signatures valid | Append-only derived artifact | Mark inconclusive/escalate; never alter source |
| RefinementArtifact | ACES RM → DataCraft/validation | source refs, normalized/refined intelligence, provenance, quality | Refinement gates passed | Derived, versioned, signed | Reject/quarantine |
| CandidateKnowledgeAsset | DataCraft → validation | purpose, candidate type/content, source/refinement refs, limitations | Candidate schema and safety gates passed | Non-authoritative, signed candidate | Reject/quarantine/rework |
| AdmissionDecision | Validation/Governance → CSS/Regenerative Memory | candidate ref, decision, evidence, version, restrictions, approver | All truth, safety, provenance, quality, policy checks passed | Immutable signed decision | Candidate remains excluded |
| RegistryAndMemoryAdmission | CSS/Memory → future discovery | admitted asset/version, lineage, eligibility, retention, supersession | AdmissionDecision verified | Append-only/versioned; originals preserved | Refuse write and alert governance |

## 5. Call authority matrix

`ALLOW` means direct invocation is architecturally permitted when required contracts are present. Anything not allowed is denied by default.

| Caller | Allowed direct calls | Explicitly prohibited direct calls |
|---|---|---|
| SION intake | Admission/Intake Gate; SeedFlow entry; Signature | SeedLink selection; PersonaSwarm; ExecutionGraph planning; tools |
| SeedFlow | Handoff/Package Harness; Signature; permitted memory read | SeedLink internals; personas; planning; authorization; tools |
| Handoff Harness | Signature/Lineage validation; SeedLink entry | Cognition, expert runtime, tools |
| CSS Registry Harness | Governed registry stores | Selection, execution, provider reasoning |
| SeedLink | CSS query; APC request; package validation | SeedFlow methodology execution; real-world tools; authorization |
| PersonaSwarm/Expert Runtime | APC gap request; allowed memory; ExecutionGraph entry | S5 approval; SION execute; ToolInvoker |
| ExecutionGraph | Signature/Lineage; Governance authorization; trace append | Permission grant; tool dispatch; plan-external cognition |
| Governance/S5 | Policy/risk/signature/human-approval services; quarantine/escalation | Mission cognition; tool invocation |
| SION execution | BoundaryGate; ToolInvoker; ToolChain; delivery | Plan mutation; unapproved tool; registry admission |
| BoundaryGate | Current policy/risk/context/signature checks | Authority expansion; plan mutation |
| ToolChain | ToolInvoker; trace/rollback services | Plan invention; S5; asset selection |
| ToolInvoker | One registered adapter; trace | Independent action; unregistered adapter; planning |
| SRT-1 | Immutable artifact reads; continuity memory reads; ACES RM handoff; escalation | History mutation; execution permission; registry write |
| ACES RM | Derived-copy store; DataCraft; validation | Original mutation; active mission tools; direct admission |
| DataCraft | Candidate store; validation | Active registries; Regenerative Memory direct write |
| Validation/Governance | Signature/Lineage; admission endpoints | Candidate content mutation; historical rewrite |
| Regenerative Memory | Versioned durable store; CSS notification | Unvalidated candidate source; active mission mutation |
| MCO | Telemetry/evidence reads; governance escalation; reconstitution proposal | Direct architecture/code mutation; mission execution |
| SCM | Consent/attribution/licensing; validation; signature | CIM ownership; mission execution; direct admission |
| CIM | Bounded ideation services; return to caller through contract | SCM mutation; intent lock; SeedFlow bypass; tools |
| Provider Interface | Named authorized connector | Selection, planning, authorization, architecture mutation |

## 6. State and artifact ownership

| State/artifact | Sole owner | Other access |
|---|---|---|
| Raw communication occurrence | Intake Harness | SION/CIM/SCM only through consented contract |
| IntentLock and mission custody | Intake Harness/SION intake role | Downstream read-only by signed reference |
| SeedFlow phase state and receipts | SeedFlow | Handoff validation read-only |
| CSS inventory and eligibility metadata | CSS Registry | SeedLink/Expert Runtime query only |
| Active Intelligence Stack | SeedLink Assembly Harness | Expert Runtime read-only; versioned replacement only by SeedLink |
| ExpertRuntimeResult | Expert Runtime Harness | ExecutionGraph and validation read-only |
| ExecutionPlanGraph | ExecutionGraph | Governance/SION/tools read authorized slice; no mutation after submission |
| Plan authorization | Governance Harness | SION/BoundaryGate/tools read-only |
| ExecutionTraceGraph | ExecutionGraph | Authorized append events; no deletion/rewrite |
| Tool adapter registry | ToolInvoker/Tool governance | Callers receive exposure, not write access |
| Working context | Reflex Memory | Least-privilege runtime reads/writes by contract |
| Reflection findings | SRT-1 | Regeneration/governance read-only |
| Candidate knowledge | DataCraft/candidate store | Validation only; excluded from active truth |
| Durable admitted intelligence | Regenerative Memory | CSS indexing and governed reads |
| Lineage/signatures | Lineage Index / Seed Signature | Append/verify through contract; no arbitrary edits |
| Architecture authority | Founder-governed Constitution/Authority documents | All components read-only; amendments by explicit founder action |

## 7. Canonical runtime sequences

### A. User and cognition flow

```text
Human intent
  → SION as greeter
  → optional Seed Signature invitation (connect, create, or decline)
  → explicit consent before any user-attributed signing
  → immutable RawRequest system attestation
  → optional user signature over the exact same RawRequest hash
  → SeedOriginRecord preserving both attribution states
  → Intake Gate and clarification
  → IntentLock
  → SeedFlow Phases 1, 2, and 3 (43 required methodologies)
  → Handoff readiness validation
  → CSS Registry exposure
  → SeedLink intelligence extraction, selection, and assembly
  → Expert Runtime cognition
  → Execution-ready recommendation
  → ExecutionPlanGraph
```

### B. Authorization and execution flow

```text
ExecutionPlanGraph
  → Runtime Law, security, contracts, provenance, risk, and signature checks
  → Human approval where required
  → ApprovedExecutionPackage
  → SION as executor
  → per-action BoundaryGate
  → ToolInvoker and/or ToolChain Manager
  → bounded external action
  → result verification
  → ExecutionTraceGraph final record
  → SION delivery
  → mandatory terminal memory commit
```

SION does not think or plan in this sequence. It carries intent, executes the already-prepared and approved plan, and delivers the verified result.

SION's Seed Signature invitation is communication, not cognition or a mandatory dependency. The standalone Seed Signature platform is the production private-key custodian. SCIA receives signature results, key identifiers, and public verification material only. Declining or temporary platform unavailability preserves truthful system attestation and native SCIA operation but can never be represented as a user signature.

### C. Regenerative intelligence flow

```text
Completed delivery + immutable plan/trace/result
  → SRT-1 reflection and continuity interpretation
  → ACES RM refinement of derived copies
  → DataCraft candidate knowledge construction
  → validation and governance review
  → AdmissionDecision
  → approved CSS Registry admission
  → Regenerative Memory preservation
  → future CSS discovery and SeedLink selection
```

Regeneration never overwrites history. ExecutionGraph preserves what happened; SRT-1 interprets it; ACES RM refines copies; DataCraft creates candidates; validation determines admission; registries and memory expose only approved intelligence.

## 8. Lifecycle invariants

1. Raw input cannot reach SeedFlow without admitted, confirmed, signed intent.
2. SeedLink cannot activate a downstream stack before all SeedFlow receipts pass.
3. CSS exposes; SeedLink selects.
4. Expert Runtime recommends; ExecutionGraph plans; Governance authorizes; SION executes.
5. Every external action references exactly one authorized plan node.
6. BoundaryGate may narrow or deny authority but never broaden it.
7. Material plan change requires a new plan version and reauthorization.
8. Every trace node references one plan node or an authorized runtime-control event.
9. SION delivers only verified results and discloses failures/residual risk.
10. Every mission outcome—success, refusal, denial, halt, rollback, partial failure—ends in an immutable memory/lineage record.
11. Post-runtime artifacts remain derived candidates until signed admission.
12. No provider, tool, module, or harness may silently expand its responsibility.

## 9. Blueprint and engineering requirements

Every Level 3 blueprint must adopt the full profile in the Compliance Standard and cite its governing module row, harness placement, transfers, calls, state, artifacts, and invariants. Every Level 4 specification must translate—not reinterpret—those requirements into APIs, schemas, events, packages, persistence, and deployment controls.

## 10. Code reconciliation sequence

```text
Architecture Authority
  → Code Compliance Matrix
  → Canonical Runtime Map
  → Migration Plan
  → Implementation Sequence
  → Validation Tests
```

Every existing file will receive one compliance disposition from the Compliance Standard. No file is moved, merged, archived, removed, or promoted solely because it is executable or documented.

`ONE AUTHORITY · BOUNDED OWNERSHIP · CONTRACTED TRANSFERS · GOVERNED EXECUTION · IMMUTABLE LEARNING`
