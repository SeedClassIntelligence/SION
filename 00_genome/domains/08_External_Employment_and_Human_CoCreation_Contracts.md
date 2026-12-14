# DOMAIN 08 — EXTERNAL EMPLOYMENT (`BIONETIKS`) & HUMAN CO-CREATION CONTRACTS

**Genome Standard:** SION Sovereign Genome Standard (`SSGS-1.0`)  
**Domain ID:** `SSGS-D08`  
**Embodiment Coverage:** `SES-06`, `SES-07`, `SES-10`, `SES-15`, `SES-17`, `SES-18`  
**Primary Authoritative Sources:**
- *SION — Complete Architecture as It Stands* (`2026-12-13`, Parts 2, 5.3, 9)
- *SION Process Map — SION as the Body* (`2026-12-13`, `§§8, 13`)
- *BIONETIKS Master Architecture (`SeedClassIntelligence/BIONETIKS`, commit `fd73a4e`, `BEGS` Volumes I–XV)*
- *Original Seed Protocol v1.0* (`OSP §§6.3, 17.4`)

---

## 8.1 External Employment of `BIONETIKS` at `S3` (`Creator Decision #8`)

### 8.1.1 Strict Boundary Rule
- **`BIONETIKS` stays OUTSIDE SION.** The 37 biological enterprise executives (`Pulse [PULSE-REF]` + `BIO-01..BIO-36`) are **never** absorbed as internal organs of SION.
- **SION employs `BIONETIKS` agents as needed at `S3`** through the `Expert Runtime Harness (H07)`. SION decides when a mission requires specialized organizational/biological executive expertise beyond SION's `S2`-created mission modules.
- **Constitutional Inheritance (`OSP §6.3`):** Employing an external Bionetiks agent never dilutes SION's Original Seed obligations — every employed consultation remains bound by `OSP-INV-001..008`, `Articles I–X`, `OSC-001..012`, and SION's `S5` Authorization Gate.

### 8.1.2 Complete Roster of the 37 Employable `BIONETIKS` Agents (12 Categories)

| # | Biological Category | Governing Executive Role | Employable Canonical Agents (37 Total) |
|---|---|---|---|
| **01** | **Brain — Strategic Intelligence** | MindMap Executives | `Cortex` (`BIO-01`), `Vantage` (`BIO-03`), `Prism` (`BIO-25`) |
| **02** | **Heart — Organizational Coordination** | Pulse (Council Conductor) | `Pulse` (`PULSE-REF`) — Executive Coordination & Organism Conductor |
| **03** | **Circulatory — Financial Intelligence** | Bloodline Budget | `Marrow` (`BIO-09`), `VeinFlow` (`BIO-18`), `Trimline` (`BIO-19`), `YieldCore` (`BIO-20`) |
| **04** | **Respiratory — Revenue & Market Exchange** | Revenue Respiration | `Aeris` (`BIO-33`) |
| **05** | **Digestive — Operational Intelligence** | OpsDigestion | `Enzyme` (`BIO-07`), `Conduit` (`BIO-08`), `AutoFlux` (`BIO-10`) |
| **06** | **Skeletal — Organizational Structure** | BoneMuscle Synergy (Structural) | `Vertebra` (`BIO-17`) |
| **07** | **Muscular — Workforce & Execution** | BoneMuscle Synergy (Workforce) | `Sinew` (`BIO-11`), `Reflex` (`BIO-12`), `Kinetic` (`BIO-13`), `Tendon` (`BIO-14`) |
| **08** | **Nervous — Technology & Information** | Information Nexus | `Axon` (`BIO-21`), `Synapse` (`BIO-23`), `Relay` (`BIO-24`) |
| **09** | **Immune — Protection & Risk** | ProtectorWatch (+ Vera & CrisisControllers) | `Vigil` (`BIO-02`), `Canon` (`BIO-15`), `Vera` (`BIO-16`), `Cipher` (`BIO-22`), `Sentinel` (`BIO-28`), `Aegis` (`BIO-29`), `Triage` (`BIO-30`) |
| **10** | **Endocrine — Organizational Culture** | VibeRegulators | `Aura` (`BIO-04`), `Spark` (`BIO-05`), `Vitalis` (`BIO-06`) |
| **11** | **Skin — Brand & Public Interface** | Revenue Respiration (Brand Interface) | `Echo` (`BIO-31`), `Beacon` (`BIO-32`) |
| **12** | **Reproductive — Innovation & Growth** | GrowthAccelerators & Innovation Minds | `Genesis` (`BIO-26`), `Forge` (`BIO-27`), `Horizon` (`BIO-34`), `Catalyst` (`BIO-35`), `Helix` (`BIO-36`) |

---

## 8.2 Mandatory `BEGS` Integrity Rules Enforced Whenever SION Employs a Bionetiks Agent

Every Bionetiks agent carries its own `Genome`, `MI (26)`, `MKH (29)`, compiled `MIKH (79)`, and `AGENT_MANIFEST.json`. Before SION mounts any agent at `S3`, `Expert Runtime Harness (H07)` + `Security` must enforce all **six `BEGS` invariants**:

1. **SHA-256 Startup Verification (`BEGS XV`):** Recompute and match SHA-256 digests for the agent's `Genome`, `MI`, `MKH`, and `MIKH` against `AGENT_MANIFEST.json`. **Refuse mounting immediately on any mismatch or tampered asset.**
2. **Strict Read-Only Mounting (`BEGS XV §143.5`):** Mounted agent assets are strictly read-only. User inputs, SION conversations, and external tool returns can **never** mutate a Bionetiks agent's Genome or modules. Client-specific state resides solely in organizational memory and `SRT-1` continuity.
3. **Zero Self-Modification (`BEGS XV`):** Neither SION nor an employed Bionetiks agent may alter its own Genome, constitutional bounds, security boundaries, or approved `MI/MKH/MIKH` at runtime.
4. **Separation of Birth, Provisioning, and Activation (`BEGS XV §142.18`):** Verifying an agent's manifest is kept distinct from loading its read-only intelligence and activating it for a scoped `S3` consultation.
5. **Honest Qualification Disclosure (`BIONETIKS fd73a4e`):** Every Bionetiks agent currently carries `NOT_CERTIFIED` (`L0 Candidate` pending `BEGS Volume XIV` qualification). SION **must** preserve that provenance tag in `ContributionRecord` and never misrepresent an `L0` consultation as `CERTIFIED`.
6. **No Independent External Execution by Employed Agents:** Employed Bionetiks agents contribute intelligence (`ContributionRecord`, `ConsultationResult`) at `S3` only. They **never** bypass SION's `S4 ExecutionGraph`, `S5 Authorization Gate`, or `S6 Executor` to invoke external tools directly (`OSP-T009`).

---

## 8.3 `S3` Employment Modes & Conflict-Resolution Protocol (Closing Spec Gap)

### 8.3.1 Two Employment Patterns
1. **Direct Specialist Consultation (1–2 Agents):** SION directly employs a specific Bionetiks specialist (e.g., `Marrow` for financial liquidity or `Aegis` for cybersecurity risk) via `HarnessActivationContract` → `Expert Runtime` when the domain boundary is narrow and unambiguous.
2. **Multi-Executive Council via `Pulse (PULSE-REF)` (`BEGS III §27.3`):** When a mission spans 3+ biological categories or triggers cross-functional trade-offs (e.g., aggressive growth vs. compliance vs. cash flow), SION invokes **`Pulse`** to convene the affected Bionetiks executives, set the formal agenda, capture each specialist's signed position (`ContributionRecord`), and return a structured council summary.

### 8.3.2 Conflict-Resolution Hierarchy (Bionetiks Finding vs. SION-Created `MIKH`)
When a Bionetiks executive's assessment conflicts with a module SION created at `S2` (or when two Bionetiks agents disagree):

| Priority | Governing Rule | Mandatory Outcome |
|---|---|---|
| **1. Constitutional / Safety Veto** | If *either* side flags a credible `Original Seed` covenant violation, legal/compliance prohibition (`Canon` / `Vera` / `Vigil`), or life-safety risk (`Aegis` / `Triage`) | **Protective caution prevails immediately.** Escalate to `SPDI` / `Governance` / human authority; never average away a safety veto. |
| **2. Provenance Weighting** | Compare epistemic standing (`CERTIFIED > PERFORMANCE_TESTED > EXTERNALLY_VERIFIED > SOURCE_SUPPORTED > MODEL_CONSTRUCTED`) | Higher-verified evidence outranks lower-verified assumptions; `MODEL_CONSTRUCTED` drafts never silently override `SOURCE_SUPPORTED` domain rules. |
| **3. Explicit Trade-Off Preservation** | Where both perspectives are legitimate and covenant-compliant (e.g., speed vs. cost) | **Never hide the dissent.** SION surfaces both positions, their evidence, and their concrete consequences transparently in `UnifiedIntelligencePackage` and lets the human sovereign decide (`Article III`, `MG-003 Balance`). |
| **4. Unresolved Consequential Conflict** | High/Critical-impact conflict with no safe consensus | Emit `INDETERMINATE` / refer to `Conscience Tribunal (CTP)` + human decision maker (`OSP-T012`). |

---

## 8.4 Human Co-Creation System (`SCM · CIM · Teams Mode`) — External Platform Contract (`Creator Decision #9`)

### 8.4.1 Strict External Placement
- **Human Co-Creation (`SCM`, `CIM`, `Teams Mode`) lives OUTSIDE SION** as an independent platform process (*"Humans are not users. They are co-creators."*).
- It is **not** one of SION's internal always-on organs. It operates under its own platform workflow rules and feeds SION exclusively through **SION's Input Orchestration Layer (`SCM Input`)**.

### 8.4.2 The Three External Platform Modes

| Mode | Purpose | External Workflow | Interface Into SION |
|---|---|---|---|
| **`SCM` (Seed Co-Creation Mode)** | *"Human wisdom. Structured. Signed. Immortalized."* Captures human-authored seeds (`New Seed · Seed Enhancement · Case · Data · Insight · Collaborative Seed`) in the same 4-organ Intelligence DNA structure (`Ontology · Epistemology · Procedure · Reflexivity`). | `Enter SCM → Contribution Type → Guided Capture → Structuring Engine → Review & Refine → Sign & License → Submit` | Enters SION via `Input Orchestration Layer` as signed & licensed `SCM Input`; undergoes full `Entry → S0 → S1 → SRT-1 Validation → Governance Admission` before ever entering `SeedLink`. **No unsigned/unvalidated seed may enter `SeedLink`.** |
| **`CIM` (Conversation Ideation Mode)** | Open human brainstorming, divergent exploration, and creative expansion prior to mission lock. | Independent platform ideation canvas | Selected human ideas enter SION through `S0` Greeter / `SCM Input` when the human chooses to formalize them into an authorized mission. |
| **`Teams Mode` (Collaborative Intelligence)** | Multi-user, multi-agent human team collaboration and shared reasoning on the platform. | Independent multi-participant workspace | Shared human decisions and requests cross into SION strictly with authenticated human authorship, explicit consent, and tenant-scoped `SCM Input` envelopes. |

### 8.4.3 Universal Intake Equality (`CB-002`)
> *"Nothing external enters the trusted Seed-Class intelligence ecosystem without first passing through the Seed-Class Intelligence Architecture."*

Human co-creation contributions receive **full authorship respect and licensing preservation** (`MG-005 Creativity`, `Seed Signature`), while passing through the **exact same constitutional screening, `SeedShield` filtering, signature verification, and Governance admission** as every other inbound signal.
