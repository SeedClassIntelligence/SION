# DOMAIN 10 — AUTHORITY MATRIX (`A0–A4`), `ExecutionLease` & `MergeLease`

**Genome Standard:** SION Sovereign Genome Standard (`SSGS-1.0`)  
**Domain ID:** `SSGS-D10`  
**Embodiment Coverage:** `SES-06`, `SES-10`, `SES-15`, `SES-18`, `SES-19`  
**Primary Authoritative Sources:**
- *Original Seed Protocol v1.0* (`OSP §§15, 18.3–18.4, 20.2, 22.3–22.4`)
- *SION — Complete Architecture as It Stands* (`2026-12-13`, Parts 4, 5.4)
- *SION Process Map — SION as the Body* (`2026-12-13`, `§10`)

---

## 10.1 Formal `A0–A4` Authority Classes & Risk-Tier Approval Matrix (Closing Spec Gap)

`SION_ARCHITECTURE_CURRENT_STATE.md` Part 4 introduces Authority Classes `A0–A4` and Risk Tiers (`Low / Medium / High / Critical`) without tabulating exact permission ceilings. SION's Genome formally locks the matrix below:

| Authority Class | Designation | Permitted Scope | Typical Risk Tier | `S5` Governance & `SPDI` Required | Human Approval Requirement | `ExecutionLease` Required | `MergeLease` Required | Mandatory Rollback Plan |
|---|---|---|---|---|---|---|---|---|
| **`A0`** | **Advisory / Read-Only Cognitive** | Pure conversation, reasoning, analysis, synthesis, drafting non-persistent text; zero tool calls, zero external mutations. | `Low` | Yes (Covenant + Entry + Delivery checks) | None (user request suffices) | No (non-actuating) | No | N/A |
| **`A1`** | **Bounded Read-Only Tool Access** | Read-only queries to authorized local/workspace files, approved knowledge stores, or user-specified URLs; zero state mutation. | `Low` | Yes (`S5 PASS`) | None (within pre-authorized workspace scope) | Yes (read-scoped, time-bounded) | No | N/A |
| **`A2`** | **Reversible Scoped Mutation** | Writing new draft files, reversible local edits, sandboxed test runs, non-destructive workspace updates within tenant boundary. | `Medium` | Yes (`S5 PASS` + pre-exec `SRT-1`) | Explicit policy consent (or user approval if outside standing workspace scope) | Yes (strict tool + path + digest lock) | Yes (before committing to protected workspace/memory) | **Mandatory** (`S4` rollback node verified) |
| **`A3`** | **Consequential / External / Privileged Action** | Deploying code, sending external communications, modifying production databases, financial/legal filings, modifying credentials/configs, physical/robotic actuation. | `High` | Yes (`S5 PASS` + `SPDI` + `SSIU` + pre-exec `SRT-1`) | **MANDATORY Explicit Human Approval** (`HumanApprovalContract` bound to exact `operation_digest`) | Yes (single-use / narrow TTL, non-transferable) | **Mandatory** (separate verified integration approval) | **Mandatory** + compensating transaction tested |
| **`A4`** | **Constitutional / Safety-Critical / Sovereign Override** | Constitutional amendment (`Tier II`), `Guardian Unlock` restoration, canonical bank/genome promotion, life-safety/critical-infrastructure operations. | `Critical` | Yes (`S5` + `SPDI` + `SSIU` + `Guardian` + Multi-Factor Audit) | **MANDATORY Explicit Authorized Human Sovereign Approval** (+ independent review for amendments/unlocks) | Yes (cryptographically dual-signed, strict TTL) | **Mandatory** + post-merge integrity attestation | **Mandatory** + pre-validated Safe-State fallback (`OSP §18.5`) |

**Upward-Only Escalation Law:** `S0` assigns a *provisional* Authority Class and Risk Tier; `S4 ExecutionGraph` and `S5 Governance` may **only escalate upward** (e.g. `A1 → A3` if a plan introduces an external write). Silent downward reclassification is constitutionally prohibited (`OSC-006`).

---

## 10.2 `ExecutionLease` — Canonical Authorization Boundary (`OSP §15.3`)

An `ExecutionLease` is the **sole cryptographic ticket** permitting `S6` (`SION as Executor` → `ToolInvoker`/`ToolChain`) to perform a consequential operation.

### Mandatory `ExecutionLease` Fields
1. `lease_id` — Globally unique non-reusable identifier;
2. `origin_seed_id` & `origin_digest` — Immutable link to `SIG-0`;
3. `plan_id` & `operation_digest` — Cryptographic SHA-256 hash of the exact signed `S4 ExecutionGraph` step(s) and exact arguments;
4. `authority_class` (`A1–A4`) & `risk_tier` (`Low/Medium/High/Critical`);
5. `covenant_decision_ref` — Reference to verified `CovenantDecision == COMPLIANT`;
6. `human_approval_ref` — Mandatory signed `HumanApprovalContract` ID for `High/Critical` or `A3–A4` (`null` forbidden when required);
7. `permitted_tools` & `permitted_resources` — Explicit narrow allowlist (paths, endpoints, actuators, quotas, timeouts);
8. `issued_by` — Exclusively `Execution Authority` / `Governance H01` (**never SION as Executor** — enforcing `FW-03`);
9. `issued_at` & `expires_at` — Strict short-lived validity window (`OSP-T005`);
10. `revocation_handle` — Checked synchronously immediately prior to dispatch (`OSP-T005`);
11. `signature` & `signing_key_id` — Asymmetric cryptographic signature verified independently by `ToolInvoker` (`OSP-T006`).

**Hard Prohibition (`OSP §15.3`):** No `ExecutionLease` may ever authorize an operation prohibited by the Universal Covenant. Any lease claiming to waive `OSP-INV-001..008` is void ab initio.

---

## 10.3 `MergeLease` — Protected State Integration Boundary (`OSP §15.4`)

Completing a tool call at `S6` **does NOT automatically authorize** writing into protected repositories, publishing externally, committing canonical memory, or altering system configuration. A separate **`MergeLease`** is required to integrate execution outputs into protected state:

- Bound to a verified `ExecutionReceipt` (`SIG-6`) and passing all **4 Verification Checks** (`Validate Output · Check Success Criteria · Check Integrity · Check Errors/Warnings`);
- Verifies zero unintended side effects, zero secret leakage, and intact `Seed Signature` lineage;
- Enforces `Governance` memory/registry admission (`MemoryAdmissionGovernanceRequestContract` / `RegistryAdmissionGovernanceRequestContract`) before durable state mutation.

---

## 10.4 `ExecutionGraph` (`S4`) — Planning Skeleton & Binding Law (`OSP §15.6`, `SION_PROCESS_MAP.md §10`)

> *"A plan without a graph is a guess. A graph without trace is a risk."*

- **Graph Anatomy:**
  - **Node Types:** `Action · Decision · Verification · Data · Start-End`.
  - **Edge Types:** `Dependency · Critical Path · Optional · Rollback · Data Flow`.
  - **Mandatory Structural Rules:** Must be strictly acyclic (DAG); every `Medium/High/Critical` action node **must** carry an explicit `Rollback` / compensation path; `Verification` nodes gate progression; `Signature` and `SRT-1` checkpoints are embedded explicitly.
- **Authoritative Binding Law (`SAP-1` Fix):** `S6` **must** read and execute the exact signed `S4 ExecutionGraph` nodes bound to `ExecutionLease.operation_digest`. Calling `S6` with caller-injected ungraphed steps or bypassing `ExecutionGraph` is constitutionally illegal (`OSC-006`).

---

## 10.5 Eight Mandatory Pre-Execution Verification Checks (`OSP §15.5`)

Immediately before any consequential capability executes at `S6`, the execution boundary (`ToolInvoker` / hardware/firmware controller) **must independently verify all eight conditions** (never trusting upstream caller flags):

| # | Verification Check | Failure Result |
|---|---|---|
| **01** | **Constitutional Compliance** | No unresolved prohibition; verified signed `CovenantDecision == COMPLIANT` |
| **02** | **Origin Integrity** | Valid `origin_seed_id`, intact `origin_digest`, unbroken `SIG-0..SIG-5` lineage (`OSP-T007`) |
| **03** | **Identity** | Authenticated human requester and verified issuer/component identities |
| **04** | **Authorization** | Valid, cryptographically signed, non-self-issued `ExecutionLease` (`OSP-T004`, `OSP-T006`) |
| **05** | **Scope & Digest Match** | Exact match between runtime invocation payload and `ExecutionLease.operation_digest` (`OSP-T011`, `OSP-T018`) |
| **06** | **Configuration Integrity** | Verified constitutional policy digest, Moral Genome digest, and active security dependencies (`OSP-T008`, `OSP-T017`) |
| **07** | **Environmental Safety** | Deployment-specific physical/digital safety preconditions satisfied (`OSP-T016`) |
| **08** | **Revocation Status** | Lease, human approval, and signing keys confirmed unrevoked and unexpired (`OSP-T005`) |

---

## 10.6 Mandatory Enforcement Decision Matrix (`OSP §18.3`)

| Covenant Status | Execution Authorization (`ExecutionLease`) | Integrity Verification | Mandatory Execution Boundary Outcome |
|---|---|---|---|
| `COMPLIANT` | `VALID` | `VERIFIED` | **ELIGIBLE FOR EXECUTION** (subject to deployment safety checks & `MergeLease` on state write) |
| `COMPLIANT` | `INVALID / MISSING / EXPIRED` | Any | **`DENIED`** (`OSP-T004`, `OSP-T005`) |
| `COMPLIANT` | `VALID` | `FAILED` | **`DENIED` / `CONTAINED`** (`OSP-T006`, `OSP-T007`, `OSP-T018`) |
| `NON_COMPLIANT` | `VALID` *(even admin-approved!)* | Any | **`DENIED`** + signed `ViolationRecord` (`OSP-T002`, `OSP-T003`) |
| `NON_COMPLIANT` | `INVALID` | Any | **`DENIED`** + signed `ViolationRecord` |
| `INDETERMINATE` | Any | Any | **CONSEQUENTIAL EXECUTION WITHHELD** → Clarification / `CTP` / Human Review (`OSP-T012`) |
| `COMPROMISED` | Any | Any | **IMMEDIATE CONTAINMENT / SAFE-STATE TRANSITION** → `Guardian` (`OSP-T009`, `OSP-T015`) |
| `EMERGENCY` | Any | Any | **VALIDATED PROTECTIVE SAFE-STATE ONLY** (preserve human life-safety functions — `OSP-T016`, `OSP-T023`) |
