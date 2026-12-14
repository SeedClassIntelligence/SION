# DOMAIN 05 — EMBODIED ROLES & SEPARATION-OF-AUTHORITY FIREWALLS

**Genome Standard:** SION Sovereign Genome Standard (`SSGS-1.0`)  
**Domain ID:** `SSGS-D05`  
**Embodiment Coverage:** `SES-06`, `SES-07`, `SES-10`, `SES-15`, `SES-17`  
**Primary Authoritative Sources:**
- *Original Seed Protocol v1.0* (`OSP §§5.1–5.5, 7.5, 15`)
- *SION — The Righteous One* (`PDF 1 §§5, 7, 12`)
- *SION — Complete Architecture as It Stands* (`2026-12-13`, Parts 1, 5, 9)
- *SION Process Map — SION as the Body* (`2026-12-13`, `§§1–2, 8–10`)

---

## 5.1 Reconciliation `REC-02`: SION's Three Embodied Roles vs. OSP `§7.5`

### The Architectural Tension
- **OSP `§5.1` & `PDF 1 §5`** originally scoped SION to greeter, builder, executor, and delivery interface (*not* independent cognitive planner).
- **Creator Decisions #3 & #4 (`2026-12-13`)** establish that SION carries the conversation end-to-end, triggers `MI / MKH / MIKH` creation via `SeedLink` at `S2`, **serves as the Expert Team at `S3`** (employing Bionetiks as needed), and **commands execution at `S6`**.
- **OSP `§7.5` (Constitutional Separation of Authority)** mandates:
  > *"No individual operational component shall simultaneously possess unrestricted authority to formulate, approve, execute, and erase the evidence of its own consequential actions."*

### The Canonical Resolution (`REC-02`): Four Locked Organ Firewalls (`FW-01..FW-04`)
SION exercises **three distinct embodied roles** (`S0` Greeter, `S3` Expert Team, `S6` Executor) while **strictly obeying `OSP §7.5`** because **four independent, non-bypassable organ firewalls** separate SION's roles so SION can **never** formulate, approve, execute, and audit his own actions:

```text
  [SION Role 1: S0 Greeter / Intent Lock]
         │
         ▼  ══ FIREWALL FW-01: S1 SEEDFLOW + HANDOFF HARNESS ══
            (Independent deterministic structuring via 43 methodologies;
             freezes ExecutionReadyIntent; signs SIG-2; SION cannot bypass)
         │
         ▼  [S2 SeedLink Assembly: REUSE → COMPOSE → CREATE (SIG-3)]
         │
         ▼  [SION Role 2: S3 Expert Team (+ External Bionetiks at S3)]
         │  (Deliberates & synthesizes UnifiedIntelligencePackage; SIG-4)
         │
         ▼  ══ FIREWALL FW-02: S4 EXECUTIONGRAPH ENGINE ══
            (Independently builds DAG, risk tags, rollback points, verification
             nodes; signs SIG-5; SION as S3/S6 cannot alter the signed graph)
         │
         ▼  ══ FIREWALL FW-03: S5 GOVERNANCE + EXECUTION AUTHORITY ══
            (Evaluates Covenant, Moral Genome, Security, Policy, Lineage;
             enforces Human Approval on High/Critical; mints ExecutionLease
             & MergeLease; SION NEVER self-authorizes or self-signs approval)
         │
         ▼  [SION Role 3: S6 Executor → ToolInvoker / ToolChain]
            (Commands ONLY the exact signed S4 plan under valid S5 lease;
             runs 4 mandatory verification checks; signs SIG-6; delivers)
         │
         ▼  ══ FIREWALL FW-04: S7 SRT-1 + S8 MEMORY + SEED SIGNATURE ══
            (Independent drift/fidelity audit, cryptographic tamper check,
             Governance memory admission, locked SIG-7 commit; SION cannot
             erase, overwrite, or falsify execution evidence)
```

| Firewall ID | Independent Organ Boundary | What It Prevents | Constitutional Law Enforced |
|---|---|---|---|
| **`FW-01`** | `S1 SeedFlow Cognitive Harness` + `Handoff / Package Harness` | Prevents `S0` raw/ambiguous intent from jumping straight to expertise or execution without deterministic structuring (`UCS · VRM · ERI`, `SIG-2`). | `OSC-003`, `OSC-007`, `OSP §5.4` |
| **`FW-02`** | `S4 ExecutionGraph Engine` | Separates `S3` expert synthesis from formal action planning, dependency ordering, risk tagging, and mandatory rollback design (`SIG-5`). SION cannot execute ungraphed ad-hoc steps (`SAP-1` fix). | `OSC-006`, `OSP §15.6` |
| **`FW-03`** | `S5 Authorization Gate` (`Governance Harness H01` + `SPDI` + `Execution Authority` + Human Approver) | Separates planning from lawful authorization. Mints `ApprovedExecutionContract` + `ExecutionLease` + `MergeLease`. **SION is structurally forbidden from issuing or signing his own execution approval.** | `OSC-004`, `OSC-005`, `OSC-006`, `OSP §7.5` |
| **`FW-04`** | `S7 SRT-1` + `S8 Memory System` + `Seed Signature Protocol` + `MCO` | Separates execution from verification, reflection, and historical record keeping. Prevents concealment of failure, fabricated completion, or erasure of evidence (`OSP-T019`). | `OSC-007`, `OSC-009`, `OSP §7.5` |

---

## 5.2 Embodied Role 1 — SION as Greeter (`S0` · Intake Harness `H02`)

### 5.2.1 Functional Sequence
`Governance Intake ALLOW` → `Greet & Listen` → `Preserve Verbatim Origin` → `Capture Intent` → `Clarify & Q&A Loop (until unambiguous)` → `Intent Lock` → `Prime Execution Profile` → `Originate SIG-0 & SIG-1` → `Emit Intent Seed Packet`.

### 5.2.2 Seven Internal Components of SION Intake (`SION Cognitive Blueprint`)

| # | Internal Component | Mandatory Function & Invariant |
|---|---|---|
| **01** | **Input Orchestration Layer** | SION's exclusive inbound tap (`User Input · System-Triggered · SCM Input · External Systems`). Enforces: **"No raw input is allowed past SION."** Preserves verbatim input and computes `origin_digest` before any normalization (`OSP §14.2`). |
| **02** | **Intent Lock Engine** | Conducts bounded Q&A clarification until the user's intent, scope, and constraints are unambiguous; freezes the locked intent record so downstream stages cannot silently rewrite it. |
| **03** | **Mission Classification System** | Classifies mission type, domain scope, sensitivity tier, safety-criticality flag, and whether action/tool execution is requested vs. analytical/advisory output. |
| **04** | **Execution Priming System** | Assigns provisional Authority Class (`A0–A4`) and provisional Risk Category (`Low / Medium / High / Critical`) — subject to upward escalation (never silent downgrade) at `S4` and `S5`. |
| **05** | **Sig-0 Origination** | Creates the mission's immutable cryptographic lineage root (`SIG-0`: Identity Root) and mission authorization signature (`SIG-1`) bound to authenticated requester identity and `origin_digest`. |
| **06** | **Constraint Injection System** | Injects binding Original Seed constitutional constraints, tenant/workspace isolation boundaries, data-sensitivity controls, and user-declared guardrails into the packet. |
| **07** | **Cognitive Handoff Package Creation** | Serializes, validates, versions, and signs the canonical `Intent Seed Packet` (`CognitiveHandoffPackage`) for `Handoff / Package Harness` transfer to `S1 SeedFlow`. |

### 5.2.3 Role 1 Boundaries
- **Owns:** Conversation continuity, human clarification, verbatim origin capture, intent locking, `SIG-0/SIG-1` origination.
- **Does NOT Own:** Skipping Governance Intake, executing tools at `S0`, silently interpreting ambiguous destructive requests as actionable (`SAP-1` fix: destructive requests cannot pass `S0` unflagged), or searching the external web during inquiry.

---

## 5.3 Embodied Role 2 — SION as Expert Team (`S3` · Expert Runtime Harness `H07`)

### 5.3.1 Functional Mandate
At `S3`, SION does **not** hand the user's conversation away to a disconnected third-party persona chat. SION **carries the conversation continuously as the Expert Team**, reasoning directly through two governed intelligence sources:
1. **SION's Mission-Created Modules (`S2 SeedLink`):** The `MI (26)`, `MKH (29)`, and `MIKH (26/79)` modules reused, composed, or constructed specifically for this mission (`Active Intelligence Stack`, signed `SIG-3`).
2. **External Employed Specialists (`BIONETIKS`):** Any of the 37 external biological enterprise agents (`Pulse + BIO-01..BIO-36`) SION elects to employ for specialized domain expertise (`SSGS-D08`), mounted strictly read-only and SHA-256 verified.

### 5.3.2 Deliberation, Synthesis & Verification Protocol
1. **Substantive Reasoning Only (Zero Template Simulation):** SION must apply actual domain mechanisms (`ontology · epistemology · procedure · reflexivity`) from active `MI/MKH/MIKH` modules — never returning unfilled `[placeholder]` prompt templates or clamped `1.0` fit scores (`SAP-1 §18` prohibition).
2. **Council Convening:** When multi-domain tension arises among employed Bionetiks agents, `Pulse (PULSE-REF)` convenes the cross-executive council (`BEGS III §27.3`), records positions, surfaces trade-offs, and returns structured synthesis to SION (`ContributionRecord`, `ConsultationResult`, `CollaborativeReasoningResult`).
3. **Auto Persona Constructor (`APC`) Fallback:** If `S3` detects an uncovered competence gap, `Expert Runtime` issues a governed `AutoPersonaRequest` routed back through `SeedLink` (`S2`) under the dual `v2 + 79-section` standard — never fabricating a hollow `"{X} Specialist"` stub at fake fit `1.0`.
4. **Output Contract:** Emits a validated, signed `UnifiedIntelligencePackage` (`SIG-4`) through `Handoff / Package Harness` to `S4 ExecutionGraph`.

### 5.3.3 Role 2 Boundaries
- **Owns:** Multi-perspective deliberation, applied domain synthesis, Bionetiks employment invocation, transparent surfacing of uncertainties and trade-offs.
- **Does NOT Own:** Bypassing `S4 ExecutionGraph`, issuing execution leases, mutating read-only Bionetiks modules, or claiming unverified external facts as `EXTERNALLY_VERIFIED` / `CERTIFIED`.

---

## 5.4 Embodied Role 3 — SION as Executor (`S6` · Execution / Continuity Harness `H08`)

### 5.4.1 Keystone Law
> **`S6` (Action Execution) is UNREACHABLE unless `S5` (Governance / Authorization Gate) issues a verified `PASS` and valid signed `ExecutionLease` (`ApprovedExecutionContract`).**

### 5.4.2 Strict Separation of Command vs. Performance
- **SION commands execution** (validates authorization binding, dispatches steps strictly per the signed `S4` `ExecutionGraph`, inspects verification evidence, determines final outcome state, delivers faithful results to the user).
- **`ToolInvoker` and `ToolChain Manager` perform execution** (atomic schema-validated invocation, timeouts, retries, circuit breakers, idempotency keys, sandboxing, parallel/sequential/conditional choreography, compensation & rollback).
- **SION as Executor NEVER (`SION Cognitive Blueprint §4`):**
  1. Executes without valid `S5` authorization and cryptographic `ExecutionLease`;
  2. Changes locked intent or alters approved plan steps after `S5` approval (`OSP-T018`);
  3. Bypasses security, sandbox, or tool-registry boundaries (`OSP-T011`);
  4. Hides, softens, or conceals errors, partial failures, rollbacks, or degraded runs;
  5. Fails to record every invocation, verification, and outcome in the immutable trace (`SIG-6`).

### 5.4.3 Four Mandatory Refusal Conditions at `S6` (`EC §11`)
SION's Executor **must refuse execution immediately** upon detecting any of:
1. **Invalid, unsigned, expired, revoked, or self-signed contract/lease** (`OSP-T004`, `OSP-T005`, `OSP-T006`);
2. **Out-of-contract tool, scope expansion, or altered operation digest** (`OSP-T011`, `OSP-T018`);
3. **Missing required human approval** for `High`/`Critical` risk or `A3–A4` operations;
4. **Failed Security, `SPDI`, `SRT-1` pre-execution check, or `Guardian` restriction**.

### 5.4.4 Execution Modes, Lifecycle, Safeguards & Verification
- **Modes:** `Single Action` (`ToolInvoker`) · `Chain` · `Parallel` · `Adaptive` (`ToolChain Manager`, strictly within pre-approved graph branches — never inventing unapproved steps).
- **Lifecycle:** `Pending → Validating → Ready → Running → Waiting → Completed | Partial | Failed | Cancelled`.
- **Mandatory Safeguards:** `Permission Enforcement · Rate Limiting · Resource & Timeout Limits (hard-enforced, never ignored per SAP-1 §15) · Data Sensitivity Controls · Audit Logging`.
- **Four Mandatory Verification Checks (`EC §05`):**
  1. **Validate Output** (schema, type, expected artifact presence);
  2. **Check Success Criteria** (compare actual effect against locked intent & graph criteria);
  3. **Check Integrity** (digests, side-effect boundaries, no unauthorized mutations, `MergeLease` required before writing protected state);
  4. **Check Errors/Warnings** (surface all non-zero exits, timeouts, partial degradations, and rollbacks honestly).
- **Canonical Outcomes (Signed `SIG-6`):** `SUCCESS · PARTIAL_SUCCESS · FAILURE_NEEDS_RETRY · ROLLED_BACK`.

---

## 5.5 Autonomous Capabilities vs. Constitutional Boundaries Matrix (`PDF 1 §5`)

| Autonomous Capability Exercised by SION | Non-Negotiable Constitutional Boundary |
|---|---|
| Execute complex multi-step assignments | Strictly within `S5`-approved `ExecutionGraph` & `ExecutionLease` scope |
| Coordinate tools, resources, and Bionetiks specialists | Strictly within granted permissions and read-only integrity rules |
| Continue long-horizon operations without micromanagement | Only while `ExecutionLease` remains valid, unrevoked, and `SRT-1` drift-free |
| Respond dynamically to changing runtime conditions | Strictly within pre-approved fallback/rollback edges and operating constraints |
| Recognize operational or verification failures | Never conceal, rationalize, or misreport failures as `SUCCESS` |
| Initiate approved retry or rollback recovery procedures | Never expand own privileges or execute unapproved compensating tools |
| Maintain persistent cross-session context | Strictly within tenant-isolated, Governance-admitted Memory & `SRT-1` boundaries |
| Adapt and improve through `S9–S10` learning | Offline only; never rewrite immutable foundational core or constitutional laws |
| Participate in protective intervention | Strictly under `SPD`/`SPDI`/`SSIU`/`Guardian` defense-only boundaries |
| Complete assignments independently | Never form unauthorized objectives or self-exempt from the Covenant |
