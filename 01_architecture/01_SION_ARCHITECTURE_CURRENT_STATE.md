# SION — Complete Architecture as It Stands (2026-12-13)

**Purpose of this document:** the full current architecture of SION, in one place, so the creator can author **SION's Genome** from it. It describes the architecture and builds nothing; the Genome itself is the creator's to write.
**Status:** DRAFT. Every creator decision is from 2026-12-13. The whole document is pending the creator's ratification.
**Creator:** William Darnell Jernigan IV — Patent USPTO #63/827,977. The architecture, the doctrine and this reframing are the creator's.
**Detail and sources:** `02_02_SION_PROCESS_MAP.md` (sections 0–14) holds every diagram and table. Each item there cites the creator's blueprint or specification it comes from. This document consolidates it.

---

## PART 1 — WHAT SION IS

### 1.1 Identity
- **SION is the system: the body.** It is no longer one organ inside SCIA.
- **SCIA is the indwelling intelligence within SION.**
- **SION carries the conversation** with the user from the first greeting to the delivered result.
- **SION has three roles of its own on the path:**
  - **Greeter** at S0: Q&A and intent lock.
  - **Expert team** at S3: works with the modules it created, employs Bionetiks as needed.
  - **Executor** at S6: commands execution of approved plans.

### 1.2 The rule of the body
1. **Inside one body.** Every organ of SION lives inside SION. None operates outside it.
2. **Own abilities.** Each organ has its own abilities, characteristics, functions, rules and authority. Nothing else can change them: not another organ, and not SION. ("You can't change how the heart works.")
3. **One cohesive whole.** All organs operate together as one cohesive whole.
4. **Harnesses are boundaries.** Each organ's harness is its locked boundary.
5. **Contracts are the only crossings.** No contract, no crossing. That applies to SION's own coordinating layer too.
6. **Coordination is not ownership.** The Master Harness coordinates ownership; it never absorbs it.

### 1.3 SION's doctrine and invariants (SION Cognitive Blueprint)
- **Doctrine:** Intent First · Permission Always · Signed Always · Trace Everything · Return Always.
- **Invariants:** Deterministic · Traceable · Verifiable · Adaptive (after execution) · Sovereign.
- **As executor, SION never:**
  - executes without authorization;
  - changes intent without approval;
  - bypasses security or boundaries;
  - hides results or failures;
  - forgets to record actions.
- **"SION is not self-authorized."** SION *commands* execution; ToolInvoker and ToolChain *perform* it.

---

## PART 2 — INSIDE AND OUTSIDE

| Inside SION (organs and systems of the body) | Outside SION |
|---|---|
| Master Harness and its nine runtime components | **Human Co-Creation System** (SCM · CIM · Teams Mode): an independent platform process that feeds SION from a real human perspective |
| The eight sub-harnesses | **BIONETIKS**: the team SION employs as needed (Pulse + BIO-01..BIO-36) |
| SION as greeter, expert team and executor | **External sources**: LLM organisms (any provider), tools and services, data and external systems |
| SeedFlow · SeedLink (+ CSS Registry) · ExecutionGraph · ToolInvoker / ToolChain / Tool Registry | |
| Governance · Security / Sovereign Defense · Seed Signature · SRT-1 · Memory · MCO · Runtime Law · State Machine | |
| ACES RM · DataCraft · Evolution System | |
| **Taps:** Input Orchestration Layer · LLM Interface gate · ToolInvoker / ToolChain + Tool Registry | |
| SION's Genome (to be created) | |

**How things cross the boundary:**
- **In:** everything enters through SION's Input Orchestration Layer: User · System-Triggered · SCM Input · External Systems. "No raw input is allowed past SION."
- **Out:** SION reaches external sources only through its taps. Every tap is governed: Security checks the boundary, Governance decides access, and returns are filtered and signed.
- "Nothing external enters the trusted Seed-Class intelligence ecosystem without first passing through the Seed-Class Intelligence Architecture." (CB-002)

---

## PART 3 — THE COMPLETE VIEW

```
  OUTSIDE SION
  ┌─ THE PLATFORM ─────────────┐ ┌─ BIONETIKS ───────────────┐ ┌─ EXTERNAL SOURCES ─────────────────┐
  │ HUMAN CO-CREATION          │ │ the team SION employs     │ │ LLM organisms (any provider)       │
  │ SCM · CIM · Teams Mode     │ │ as needed                 │ │ tools & services: files · code ·   │
  │ "Humans are not users.     │ │ Pulse + BIO-01..BIO-36    │ │   web · APIs · databases · email   │
  │  They are co-creators."    │ │ Genome · MI · MKH · MIKH  │ │ data & external systems            │
  └─────────────┬──────────────┘ └────────────┬──────────────┘ └──────────────────┬─────────────────┘
                │ SCM Input                    │ employed at S3                       │ tapped
╔═══════════════╪══════════════════════════════╪══════════════════════════════════════╪═══════════════╗
║ S I O N: the body; SCIA is the indwelling intelligence                                              ║
║ [ SION GENOME: to be created by the creator ]                                                       ║
║                                                                                                     ║
║ SOVEREIGN DEFENSE: "No intelligence born from the Seed shall rise against the Seed."                ║
║ MASTER HARNESS: coordinates order and hand-offs, never absorbs ownership                            ║
║ TAPS: Input Orchestration · LLM Interface gate · ToolInvoker / ToolChain + Tool Registry            ║
║                                                                                                     ║
║  ◆ Governance: may this enter?                                                                      ║
║  S0  GREETER · Q&A · INTENT LOCK ─► Intent Seed Packet                         SIG-0, SIG-1         ║
║  S1  SEEDFLOW  Understand → Reason → Prepare                                   SIG-2                ║
║      HANDOFF / PACKAGE: validate + freeze every package at every seam                               ║
║  S2  SEEDLINK  REUSE → COMPOSE → CREATE  MI · MKH · MIKH  ◆ registry           SIG-3                ║
║  S3  SION AS THE EXPERT TEAM (employs Bionetiks as needed)                     SIG-4                ║
║  S4  EXECUTION GRAPH: plan · risk · rollback                                   SIG-5                ║
║  S5  AUTHORIZATION GATE ◆ risk · policy · signature + human approval                                ║
║  S6  SION AS EXECUTOR → ToolInvoker / ToolChain → result to the user           SIG-6                ║
║  S7  SRT-1 MISSION REFLECTION                                                                       ║
║  S8  MEMORY COMMIT ◆                                                           SIG-7                ║
║  S9  ACES RM (structures) → DATACRAFT (regenerates) → review → memory → SeedLink                     ║
║  S10 EVOLUTION: offline growth governor · architectural evolution · reinjection                     ║
║                                                                                                     ║
║ ALWAYS ON: Governance · Security · Seed Signature · SRT-1 · Memory · MCO · Runtime Law ·            ║
║            State Machine                                                                            ║
╚═════════════════════════════════════════════════════════════════════════════════════════════════════╝
   ◆ = Governance checkpoint
```

---

## PART 4 — THE PATH, STAGE BY STAGE

| State | Organ (inside SION) | Its own job | Boundary (harness) | Contract out | Signature | If it fails |
|---|---|---|---|---|---|---|
| Entry | Governance | May this request enter? | Governance Harness | Governance decision | — | Denied, blocked or escalated |
| **S0** | **SION: greeter · Q&A · intent lock** | Greets the user and asks until intent is clear. Locks intent, classifies, primes execution (authority class A0–A4, risk category), originates Sig-0, injects constraints. | Intake | **Intent Seed Packet**: locked intent, classification, execution profile, constraints, Sig-0, initial context | SIG-0 identity root, SIG-1 mission authorized | Clarification loop |
| **S1** | SeedFlow | Understand → Reason → Prepare with the 43 deterministic methodologies | SeedFlow Cognitive | ExecutionReadyIntent (UCS · VRM · ERI) | SIG-2 blueprint created | Reprocess S1 |
| S1→S2 | Handoff / Package | Validates and freezes every package at every seam | Handoff / Package | Selection-ready package | — | Return to the producer |
| **S2** | **SeedLink** (+ CSS Registry) | **REUSE** a persisted module that fits → **COMPOSE** persisted MIKH + MI + MKH → **CREATE** new MI · MKH · MIKH from the user's intent and needs, built to both standards | SeedLink Assembly; CSS Registry | The mission's modules (Active Intelligence Stack) | SIG-3 DNA extracted | Back to S1, or escalate to S3 |
| **S3** | **SION as the expert team** | Works with the created modules. Employs Bionetiks agents as needed. Deliberates, synthesizes, verifies. | Expert Runtime | UnifiedIntelligencePackage | SIG-4 intelligence realized | Construct or employ more expertise |
| **S4** | ExecutionGraph | Plan: steps, dependencies, risk tags, rollback points, verification nodes | Execution / Continuity (shared system) | ExecutionPlanPackage | SIG-5 plan designed | Back to S2 or S4 |
| **S5** | Authorization Gate + Governance execution checkpoint | Risk · policy · signature. Human approval when risk is High or Critical. | Governance decision applied | GateDecision → Approved Execution Contract | — | Halt; review or realign |
| **S6** | **SION as executor** → ToolInvoker / ToolChain | Carries out only the approved plan. Verifies (4 checks), determines the outcome, delivers to the user. **"S6 is UNREACHABLE unless S5 authorizes."** | Execution / Continuity | ExecutionOutcomePackage → result to the user | SIG-6 execution completed | Retry, replan, or roll back to S4 |
| **S7** | SRT-1 | Mission reflection: fidelity to intent, what worked, failure points, reusable patterns | SRT-1's own authority | Mission Reflection Record · Drift Report | Signed | Correct, then resume from S4 or S6 |
| **S8** | Memory | Post-run commit: Gatekeeper → Validate → Sanitize → Structure → Sign → Lock. Governance admits. | Memory's own authority | Memory record (Regenerative · Lineage · Signature Anchor) | SIG-7 active memory | Resolve, then re-commit |
| **S9** | ACES RM → DataCraft | ACES RM structures; DataCraft regenerates and expands; then review → Regenerative Memory → SeedLink availability | Their own authority | Canonical objects → candidate assets | Signed | Rejected assets archived or discarded |
| **S10** | Evolution System | Offline growth governor: methodology growth, architectural evolution, reinjection | Its own authority | Embodied or deprecated methodologies; evolution proposals | Signed | — |

**Transition rules:**
- Follow the defined order, and never skip forward.
- No action happens without passing S5.
- SRT-1 can interrupt and redirect any state.
- Every cycle ends in an S8 memory commit.
- S10 is continuous.

---

## PART 5 — SION'S OWN ROLES IN DETAIL

### 5.1 Greeter (S0)
- **Sequence:** greet and listen → capture intent → clarify and ask if needed → intent lock → Intent Seed Packet.
- **Seven internal components (SION blueprint):**
  1. Intent Lock Engine
  2. Mission Classification System
  3. Execution Priming System
  4. Sig-0 Origination (lineage root)
  5. Constraint Injection System
  6. Cognitive Handoff Package Creation
  7. Input Orchestration Layer (the only part that accepts raw input)

### 5.2 Module creator (S2, through SeedLink)
- **No searching.** During the inquiry, SION does not search the internet, data sets or expert personas. It creates intelligence.
- **Order:**
  1. **REUSE** a persisted module that fits.
  2. **COMPOSE** persisted MIKH + MI + MKH.
  3. **CREATE** new MI · MKH · MIKH from the user's intent and needs.

  This is the creator's framework doctrine REUSE → COMPOSE → CONSTRUCT (Modular Intelligence Construction Framework §XXI–XXII).
- **New modules are built to both standards:**
  - **SCIA Master MIKH Complete Construction Framework v2** (with Revision v1). Construction law:
    - competence first;
    - the banks are optional enrichment;
    - preservation before enrichment;
    - four-organ methodology realization (ontology · epistemology · procedure · reflexivity);
    - persona fidelity across all 24 components;
    - MI controls MKH, and MKH feeds MI;
    - evidence honesty;
    - conditional execution;
    - competence is tested;
    - no forced filler;
    - no ungoverned evolution.

    Baseline: 26 MIKH sections; MI 26 and MKH 29.
  - **SCIA Canonical 79-Section standard:**
    - 79 sections: ID-01, 25 MI (I-02..I-26), 28 MKH (K-02..K-29) and 25 MIKH integration sections (C-02..C-26).
    - Honesty and provenance states: MODEL_CONSTRUCTED · SOURCE_SUPPORTED · EXTERNALLY_VERIFIED · PERFORMANCE_TESTED · CERTIFIED.
    - Mandatory 13-gate verification.
- **Persistence.** Created modules persist for later missions:
  - signed SIG-3 with lineage;
  - committed at S8 into Regenerative Memory;
  - made available through the governed path GENERATED → VALIDATING → REVIEW_REQUIRED → APPROVED → INDEXED → ACTIVE, into SeedLink and the CSS Registry.

### 5.3 Expert team (S3)
- **Conversation continues.** SION carries the conversation as the expert team, working with the modules it created.
- **Employs Bionetiks as needed.** SION decides when to bring in agents. Bionetiks stays outside SION.
- **Each Bionetiks agent:**
  - keeps its own Genome, MI (26), MKH (29) and compiled MIKH (79);
  - has its modules mounted read-only and SHA-256 verified at startup;
  - cannot modify its own Genome or modules.
- **Councils.** Pulse convenes councils.
- **Bionetiks categories (12):**
  - Brain (Cortex, Vantage, Prism)
  - Heart (Pulse)
  - Circulatory (Marrow, VeinFlow, Trimline, YieldCore)
  - Respiratory (Aeris)
  - Digestive (Enzyme, Conduit, AutoFlux)
  - Skeletal (Vertebra)
  - Muscular (Sinew, Reflex, Kinetic, Tendon)
  - Nervous (Axon, Synapse, Relay)
  - Immune (Vigil, Canon, Vera, Cipher, Sentinel, Aegis, Triage)
  - Endocrine (Aura, Spark, Vitalis)
  - Skin (Echo, Beacon)
  - Reproductive (Genesis, Forge, Horizon, Catalyst, Helix)

### 5.4 Executor (S6)
- **Inputs:** the signed ExecutionGraph plan and the Approved Execution Contract.
- **Refuses** an invalid, unsigned or unapproved contract, an out-of-contract tool, missing human approval, or a failed security check.
- **Dispatch:** a single step goes to ToolInvoker (Input → Validate → Execute → Verify → Output). Multiple steps go to ToolChain Manager (sequence, parallel, conditional, with compensation, rollback and recovery).
- **Execution modes:** Single Action · Chain · Parallel · Adaptive.
- **Lifecycle:** Pending → Validating → Ready → Running → Waiting → Completed, Partial, Failed or Cancelled.
- **Safeguards:** Permission Enforcement · Rate Limiting · Resource Limits · Data Sensitivity Controls · Audit Logging.
- **Verification (4 checks):** Validate Output · Check Success Criteria · Check Integrity · Check Errors/Warnings.
- **Outcomes:** SUCCESS · PARTIAL_SUCCESS · FAILURE_NEEDS_RETRY · ROLLED_BACK. All are signed SIG-6, and all failures are disclosed.
- **Continuity:** an always-on trace, then hand-off to SRT-1 and Memory, then archive.

---

## PART 6 — HARNESSES AND CONTRACTS

### 6.1 Master Harness (SION's coordinating layer)
- **Components:**
  - Session Engine
  - State Manager
  - Lifecycle Controller
  - Harness Router
  - Dependency Container
  - Artifact Persistence Coordinator
  - Failure Containment Controller
  - Loop Re-entry Controller
  - Runtime Finalizer
- **Contracts:**
  - RuntimeRequestContract (entry)
  - HarnessActivationContract
  - HarnessCompletionContract
  - RuntimeTransitionContract
  - RuntimeFailureContract
  - LoopReentryContract
  - RuntimeFinalizationContract
- **Service contracts:**
  - RegistryAccessAuthorization
  - ArtifactPersistenceRequest
  - RuntimeLawEvaluationRequest
  - SecurityEvaluationContract
  - RuntimeObservationEvent
  - IntegrityViolationNotice
- **Runtime stages:** INITIALIZED → GOVERNANCE_INTAKE → INTAKE → SEEDFLOW_COGNITION → HANDOFF_VALIDATION → INTELLIGENCE_ASSEMBLY → EXPERT_RUNTIME → GOVERNANCE_EXECUTION → EXECUTION_CONTINUITY → FINALIZATION → COMPLETED.
- **Exceptional stages:** WAITING_FOR_USER · WAITING_FOR_APPROVAL · SUSPENDED · ESCALATED · FAILED · CANCELLED.

### 6.2 The eight sub-harnesses and their boundary contracts

| Harness | Contracts in | Contracts out |
|---|---|---|
| Governance | GovernanceEvaluationRequest · ProposedTransitionGovernance · ExecutionGovernanceRequest · RegistryAdmissionGovernanceRequest · MemoryAdmissionGovernanceRequest | ConstitutionDecision · SovereigntyDecision · HumanApproval · BoundaryDecision · GovernanceEscalation · GovernanceViolation · ApprovalStatus |
| Intake | RuntimeRequest via HarnessActivation | CognitiveHandoffPackage (Intent Seed Packet) · IntakeGateResult · IntakeClassificationResult |
| SeedFlow Cognitive | CognitiveHandoffPackage | ExecutionReadyIntent · CognitiveStepRecord · TruthValidationResult |
| Handoff / Package | Each organ's outgoing package | Validated, frozen packages |
| CSS Registry | RegistryAccessAuthorization | SkillRecord |
| SeedLink Assembly | Selection-ready package · SkillRecord | CoupledStackEntry · SeedLinkExecutionStack · AutoPersonaRequest |
| Expert Runtime | SeedLinkExecutionStack · CoupledStackEntry | UnifiedIntelligencePackage · ContributionRecord · ConsultationResult · CollaborativeReasoningResult |
| Execution / Continuity | UnifiedIntelligencePackage · governance approval | ExecutionPlanPackage · GateDecision · ApprovedExecutionContract · ActionRequest / ActionResult · ExecutionOutcomePackage · ReflectionHandoffPackage |

**Other organ contracts:**
- **SRT-1:** SRTRequest · SeedFinding · DriftFinding · SRTReport.
- **ACES RM and DataCraft:** ValidatedIntelligencePackage · CanonicalIntelligenceObject · ACESRMJob · DataCraftSpecification · GeneratedIntelligenceAsset · RegenerationBatch.

---

## PART 7 — THE ALWAYS-ON ORGANS (each under its own authority)

| Organ | Its own job | Owns | Does not own |
|---|---|---|---|
| **Governance** | "Should this activity be allowed?" Verdicts: ALLOW · DENY · REQUIRES_APPROVAL · BLOCKED_BOUNDARY. Called at entry, registry access, execution and memory admission. | Constitutional, sovereignty, permission, approval and boundary evaluation; governance verdicts; signing and persisting decisions | Intent, cognition, selection, planning, execution, memory writing, generation. It never executes what it authorizes and never infers approval. |
| **Security / Sovereign Defense** | "No intelligence born from the Seed shall rise against the Seed." 7-stage pipeline: Origin Authority → Law Engine → SeedShield → Drift Detection → Guardian → SSIU Defense Engine → Signature & Lineage. Six laws; Guardian has final authority. Response tiers: Monitoring → Filtering → Enforcement → Intervention → Containment. | Protection of the body; access, provider, tool, data, credential and session security | Governance's decision authority (security findings inform Governance) |
| **Seed Signature** | "Truth. Authorship. Integrity. Lineage." One chain per mission, SIG-0 → SIG-N. Signs transitions, decisions, reflections, memory records and results. 8 enforcement rules. | Signing, traceability, integrity validation, provenance, lineage tree, revocation | Factual truth, permission, artifact meaning |
| **SRT-1** | Continuity of intent. Living Continuity State. Pull continuity, push continuity, micro-reinjection. Drift detection, reflection, reclamation, false-completion detection. User sovereignty. | Reflection, reclamation, continuity recovery, drift analysis, identifying reusable intelligence | Live cognition, selection, memory storage, generation, execution, governance. It may recommend but never silently legislates architecture. |
| **Memory** | Reflex (session, pre-run and mid-run injection) · Regenerative (durable, post-run) · Lineage Index · Signature Anchor | Validated, structured, signed persistence | Nothing written without validation; failed or unverified execution is not memory |
| **MCO** | Live oversight during cognition; sends correction markers to SRT-1 | Observation and escalation | It may not alter state |
| **Runtime Law · State Machine** | Runtime Law is consulted before activation and transition. The State Machine signs and tracks every transition. | — | — |

---

## PART 8 — AFTER THE MISSION

- **ACES RM + DataCraft (S9).** Together they are an alternative to fine-tuning.
  - ACES RM structures intelligence: formatting, normalization, decomposition, relationship mapping, provenance, LLM-agnostic packaging.
  - DataCraft regenerates and expands it: datasets, expansion, knowledge, methodology, persona, skill and ExecutionGraph regeneration, cross-domain synthesis.
  - Assets follow GENERATED → … → ACTIVE, with human or governance approval before they change canonical intelligence.
- **Evolution System (S10).** "NOT A DECISION MAKER. A GROWTH GOVERNOR." Offline; it does not influence runtime decisions.
  - **Methodology growth:** Genome Distillation → Recombination → Seedlings → Trial → Maturation Gate (Embodiment or Deprecation).
  - **Growth paths:** Reinforce · Refine · Merge · Replace · Retire · Create New.
  - **Architectural evolution:** it may propose new organs or connections.
  - **Reinjection:** it reinjects into SeedFlow, SeedLink, personas, ExecutionGraph, ToolChain and SRT-1.
  - **History is never erased.**

---

## PART 9 — CREATOR DECISIONS (2026-12-13)

1. SION is the system, the body. SCIA is the indwelling intelligence within SION.
2. Every organ lives inside SION with its own independent abilities and authority. Nothing changes another organ.
3. SION carries the conversation and is the expert team.
4. SION creates MI · MKH · MIKH during the inquiry (through SeedLink) instead of searching. It executes with them.
5. SeedLink order: REUSE → COMPOSE → CREATE.
6. New modules are built to both standards: v2 and the 79-section standard.
7. Created modules persist for later missions.
8. Bionetiks is the team SION employs as needed. It stays outside SION.
9. Human Co-Creation (SCM · CIM · Teams Mode) stays outside SION as an independent platform process.
10. LLMs and all external sources stay outside SION. SION taps into them.
11. The LLM Interface gate stays inside SION as the tap.
12. SION will have its own Genome, created by the creator.

---

## PART 10 — FOR AUTHORING SION'S GENOME

**Open:**
- What SION's Genome contains. This is the creator's to write.
- How one module meets both the 26-section (v2) and 79-section layouts. To be decided when building.

**Reference only: how a Genome is organized elsewhere in the creator's architecture.** This is not a proposal for SION's Genome. Each Bionetiks agent's Genome (for example `PULSE-REF` in BIONETIKS) is organized by the BEGS volumes:

1. Executive Identity & Biological Philosophy (BEGS I–II)
2. BIAS Mapping & Organizational Physiology (III)
3. ACES 5-Phase Execution & Three-Pass Cognitive Blueprint (IV, VIII)
4. Governance, Authority Bounds & Original 24 Principles (V)
5. Independent MI / MKH → Compiled MIKH Mounting Slots (VI, VII, XV)
6. Communication Contracts & Cadences (IX)
7. Tools, Memory (SRT1), Health, Security & Certification (X–XIV)
8. Lifecycle & Machine-Readable Genome Manifest (XV)

BEGS Volume I alone covers:
- introduction
- identity
- mission
- vision
- philosophy
- core values
- principles
- personality
- communication profile
- leadership model

---

## Sources (all the creator's)

| Area | Where |
|---|---|
| Constitution and State Machine | `scia_isolated/constitution/SCIA_CONSTITUTION.md` |
| SION, SRT-1 and ACES RM + DataCraft blueprints | `scia_isolated/constitution/cognitive_blueprints/` (`SION.blueprint.md`, `SRT-1.blueprint.md` CB-001, `ACES_RM_AND_DATACRAFT.blueprint.md` CB-002) |
| Master Harness Spec 00 and Governance H01 | `scia_isolated/constitution/harness_authority_specifications/` |
| The seven harness serializations | same folder |
| Seed Signature Protocol | `scia_isolated/security/CLAUDE.md` |
| Evolution System | `scia_isolated/cognitive_reconstitution/CLAUDE.md` |
| Human Co-Creation | `scia_isolated/scm/CLAUDE.md` |
| SRT1 Master Build Specification V1.0 | the SRT1 repository |
| Bionetiks, BEGS and the 79-section standard | the BIONETIKS repository |
| Modular Intelligence Construction Framework, Master MIKH v2, Revision v1 | `modular_intelligence/LAW/` |
| Full maps and tables | `02_02_SION_PROCESS_MAP.md` |
