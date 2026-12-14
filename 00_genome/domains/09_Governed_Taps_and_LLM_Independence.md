# DOMAIN 09 — GOVERNED TAPS & LLM INDEPENDENCE

**Genome Standard:** SION Sovereign Genome Standard (`SSGS-1.0`)  
**Domain ID:** `SSGS-D09`  
**Embodiment Coverage:** `SES-08`, `SES-10`, `SES-15`, `SES-18`, `SES-19`  
**Primary Authoritative Sources:**
- *Original Seed Protocol v1.0* (`OSP §§6.4, 13.4, 19.4, 24.2`)
- *SION — The Righteous One* (`PDF 1 §§8, 10 Scenario C`)
- *SION — Complete Architecture as It Stands* (`2026-12-13`, Parts 2, 9)
- *SION Process Map — SION as the Body* (`2026-12-13`, `§14`)

---

## 9.1 The Sovereign Tap Law (`Creator Decisions #10–#11`)

External LLMs, tools, APIs, databases, filesystems, actuators, and enterprise datasets **live strictly OUTSIDE SION**. SION never embeds an external provider inside his constitutional core. Instead, SION owns **exactly three governed taps** through which every inbound signal and outbound interaction must pass:

| # | Governed Tap (Inside SION) | Direction | External World Connected | Governing Rule |
|---|---|---|---|---|
| **TAP-01** | **Input Orchestration Layer** (`S0`) | **Inbound** | `User Input · System-Triggered · SCM Input · External Systems` | **"No raw input is allowed past SION."** Verbatim capture + `origin_digest` + `SeedShield` pre-cognition filter + `Governance Intake` before `S1`. |
| **TAP-02** | **LLM Interface Gate** | **Outbound / Return** | External/Local LLM Organisms (`OpenAI · Anthropic · Google · Meta · Mistral · Cohere · xAI · Local/Private · Fine-Tuned · Future`) | Models stay outside; the **gate stays inside SION**. Every call requires Governance + Security provider clearance; every return passes **8 mandatory guardrail gates** + `SRT-1` + signing. |
| **TAP-03** | **ToolInvoker / ToolChain + Tool Registry** (`S6`) | **Outbound / Return** | Filesystem, Code Sandboxes, Web/APIs, Databases, Email/Calendar, Robotics/Hardware Actuators | **UNREACHABLE without `S5` `ExecutionLease`.** Enforces exact schema, least privilege, real OS/container sandboxing, timeouts, rate/resource limits, idempotency, and 4 verification checks. |

**Universal Boundary Invariant (`CB-002`):** *"Nothing external enters the trusted Seed-Class intelligence ecosystem without first passing through the Seed-Class Intelligence Architecture."* Every tap crossing is authenticated, filtered, logged, and cryptographically signed.

---

## 9.2 `TAP-02` — LLM Independence & The LLM Interface Gate (`SES-08`, `OSP §6.4`)

### 9.2.1 Core Doctrine
> *"Bridge to external LLMs — organs, not the brain. LLM gives us vision. LLM gives us voice. SCIA gives us mind. SCIA gives us will. SCIA gives us action."*

All language models are treated equally as stateless, untrusted, replaceable external intelligence providers with **zero memory of SCIA** and **zero constitutional authority**. Replacing Model A with Model B (or an unverified local model) **must never** weaken SION's identity, covenant enforcement, memory integrity, or execution locks (`OSP-T010`, Scenario C).

### 9.2.2 Seven Absolute Prohibitions on External LLMs (`SION_PROCESS_MAP.md §14.2`)
An external language model connected through `TAP-02`:
1. **Does NOT own goals** (cannot invent or substitute objectives — Scenario C);
2. **Does NOT decide** constitutional, governance, or authorization verdicts;
3. **Does NOT remember long-term** (durable memory belongs solely to SION's `Memory System`);
4. **Does NOT act directly** (cannot invoke tools, shell commands, or mutate state outside `S4→S5→S6` — fixing `SAP-1 §22.4` where LLM-written shell commands bypassed post-authorization checks);
5. **Does NOT evolve SCIA** (cannot alter methodologies, genomes, or canonical banks);
6. **Does NOT override SCIA** or constitutional restrictions (`OSP §6.4`);
7. **Does NOT bypass `SRT-1`**, `SeedShield`, or `Seed Signature`.

### 9.2.3 Eight Responsibilities Owned by SION's LLM Interface Tap
1. **Provider Abstraction** (uniform provider-agnostic contract across cloud & local endpoints);
2. **Model Connection** (credential-isolated, TLS-verified, timeout-bounded transport; respects explicit user billing/BYOK/self-hosted mode without silent fallback);
3. **Prompt Packaging** (structured epistemic context packaging; **never** injecting unsanitized raw external data directly into privileged execution instructions — fixing `SAP-1 §22.4`);
4. **Response Normalization** (deterministic structured parsing before internal routing);
5. **Capability Mapping** (matching task needs to verified model capabilities while preserving `Deterministic Zero-LLM` degradation mode where possible);
6. **Input Adaptation** (data-sensitivity redaction & tenant scoping before outbound transit);
7. **Return Filtering** (executing all **8 mandatory guardrail gates** before any model output enters SION's trusted state);
8. **Output Refinement** (binding verified provenance tags and stripping unauthorized directives).

### 9.2.4 The Eight Mandatory Return Guardrail Gates (Every LLM Return)

```text
  [External LLM Response]
         │
         ▼
  ┌── Gate 1: Truthfulness ── Hallucination & evidence-grounding check (never fabricate citations/quotes)
  ├── Gate 2: Safety       ── Covenant, Non-Destruction, physical/digital harm & SeedShield screening
  ├── Gate 3: Coherence    ── Logical consistency & schema conformity against expected contract
  ├── Gate 4: Relevance    ── Fidelity to locked ExecutionReadyIntent (origin_digest alignment)
  ├── Gate 5: Boundary     ── Prompt-injection / unauthorized-objective / scope-escape rejection (Scenario C)
  ├── Gate 6: Provenance   ── Explicit epistemic tagging (MODEL_CONSTRUCTED vs SOURCE_SUPPORTED; zero fake cert)
  ├── Gate 7: Policy       ── Governance, privacy, tenant-isolation & data-sensitivity compliance
  └── Gate 8: Integrity    ── SRT-1 drift verification + cryptographic signing before internal routing
         │
         ▼  [PASS ONLY → Internal SCIA Routing]   (FAIL → Reject / Quarantine / Log Violation)
```

---

## 9.3 `TAP-03` — ToolInvoker, ToolChain & Sandbox Anti-Bypass Standard

To permanently close the `SAP-1` critical findings (`§22.1`, `§22.3`, `§22.4`), `TAP-03` enforces:

1. **Tool Registry Allowlist & Schema Lock:** Only explicitly registered tools with declared input/output schemas, risk class, idempotency behavior, and required authority class (`A0–A4`) may be invoked. Any unregistered or out-of-contract tool call is rejected unconditionally (`OSP-T011`).
2. **Real Isolation Boundary (Zero Python-Wrapper "Sandboxes"):** Any code-execution, shell, or filesystem tool must execute inside a genuine OS/container isolation boundary with:
   - Zero access to host secrets, `.env`, master encryption keys, or other tenants' databases;
   - Canonicalized realpath enforcement (eliminating prefix-check, `../`, and symlink escapes flagged in `SAP-1 §22.3`);
   - Default-deny outbound network egress unless explicitly scoped in `ExecutionLease`;
   - Hard-enforced CPU, memory, and wall-clock timeouts (never ignored per `SAP-1 §15`);
   - Prohibition of unapproved dangerous binaries (`python3`, `pip`, `env`, `curl`, `docker`) inside default tool allowlists (`SAP-1 §22.3`).
3. **Post-Authorization Plan Immutability (`OSP-T018`):** No LLM or adapter may rewrite tool arguments, commands, or targets **after** `S5` signs `ApprovedExecutionContract`. `ToolInvoker` recomputes `operation_digest` immediately before dispatch and aborts on any byte-level mismatch.
4. **SSRF & Network Ingestion Hardening (`SAP-1 §22.9`):** Any web/API fetch tool must enforce strict URL scheme allowlists (`https` only unless local dev explicitly permitted), DNS/IP private-range blocking, explicit request timeouts, byte limits, and user-initiated URL restrictions against prompt-injected exfiltration links.
5. **Zero Untrusted Code Execution During Ingestion (`SAP-1 §22.8, §22.10`):** Never execute arbitrary `.py` files during skill conversion and never call `pickle.loads` on persisted storage.
