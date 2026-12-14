# DOMAIN 12 — `SEED SIGNATURE`, CRYPTOGRAPHIC LINEAGE & `SRT-1` CONTINUITY

**Genome Standard:** SION Sovereign Genome Standard (`SSGS-1.0`)  
**Domain ID:** `SSGS-D12`  
**Embodiment Coverage:** `SES-09`, `SES-10`, `SES-16`, `SES-20`  
**Primary Authoritative Sources:**
- *Original Seed Protocol v1.0* (`OSP §§3.6, 14, 19`)
- *SION — Complete Architecture as It Stands* (`2026-12-13`, Parts 4, 7)
- *SION Process Map — SION as the Body* (`2026-12-13`, `§§5, 7`)
- *SRT-1 Cognitive Blueprint (`CB-001`, ratified `2026-07-10`)* & *SRT1 Master Build Specification Canonical V1.0*
- *SAP-1 Master Architecture Audit* (`2026-12-06`, `§§1, 6, 12, 22, 27`)

---

## 12.1 `Seed Signature Protocol` (`SSP`) — Cryptographic Provenance & Lineage (`OSP §14`, `SES-10`)

> *"We do not trust. We verify. We do not assume. We prove. We do not guess. We trace. We do not forget. We preserve. Truth is signed. Lineage is life. Integrity is law."*

### 12.1.1 Mandatory Cryptographic Standard (Closing `SAP-1` Critical Defect #2)
`SAP-1` found 9 competing unkeyed SHA-256 Seed Signature implementations where forged signatures verified and one mission spawned 3–4 disconnected roots. SION's Genome permanently enforces:
1. **Single Authoritative Cryptographic Implementation:** Asymmetric digital signatures (e.g., `Ed25519` or hardware-backed asymmetric keys) paired with canonical `SHA-256` content digests — **unkeyed SHA-256 hashes alone are strictly rejected as non-compliant (`SSP`: *"not a hash alone, not a timestamp alone, not optional"*)**.
2. **One Continuous Mission Chain (`SIG-0 → SIG-N`):** Every mission creates **exactly one** `SIG-0` identity root at `S0`, and every downstream artifact cryptographically chains to its verified `parent_sig`. Rewriting any parent immediately invalidates every child signature (`OSP-T006`, `OSP-T007`).
3. **Key Custody Under `SRT-1` Authority:** Private signing keys are isolated in protected secret storage / KMS / HSM (zero hardcoded KDF passwords or static salts per `SAP-1 §22.5`), with formal rotation and revocation lists.
4. **Honest Scope of Cryptography (`OSP §14.5`, `GOV §C.9`):** Seed Signature proves **authenticity, authorship, unbroken lineage, and tamper evidence**. It **never** proves factual truth or grants operational permission, and it **never** alters artifact meaning.

### 12.1.2 Canonical Mission Signature Chain (`SIG-0..SIG-N`)

| Chain Stage | OSP `§14.3` Layer | Responsible Organ | Signed Artifact / Event |
|---|---|---|---|
| **`SIG-0`** | `ORIGIN` + `IDENTITY` | `SION Intake (S0)` | Verbatim originating human input (`origin_digest`), authenticated requester & session context |
| **`SIG-1`** | `IDENTITY` / Mission Lock | `SION Intake (S0)` + `Governance` | Locked `Intent Seed Packet` & Governance Intake `ALLOW` |
| **`SIG-2`** | `TRANSFORMATION` | `SeedFlow (S1)` | Structured cognitive blueprint (`ExecutionReadyIntent`: `UCS · VRM · ERI`) |
| **`SIG-3`** | `TRANSFORMATION` | `SeedLink (S2)` | Extracted DNA / Active Intelligence Stack (`MI · MKH · MIKH` created/composed/reused) |
| **`SIG-4`** | `TRANSFORMATION` | `SION Expert Team (S3)` | Realized intelligence (`UnifiedIntelligencePackage` + Bionetiks `ContributionRecords`) |
| **`SIG-5`** | `GOVERNANCE` / Plan | `ExecutionGraph (S4)` | Signed DAG plan, risk tags, rollback nodes, `operation_digest` |
| *Gate Sig* | `GOVERNANCE` + `AUTHORIZATION` | `Governance (H01)` + `Execution Authority (S5)` | Signed `CovenantDecision`, `HumanApprovalContract`, `ExecutionLease`, `MergeLease` |
| **`SIG-6`** | `EXECUTION` + `DELIVERY` | `SION Executor (S6)` | `ExecutionOutcomePackage`, `ExecutionReceipt`, 4-check verification & verified delivery |
| **`SIG-7`** | `DELIVERY` / Active Memory | `Memory System (S8)` + `SRT-1 (S7)` | Signed `Mission Reflection Record`, locked `Regenerative Memory`, `Lineage Index`, `Signature Anchor` |
| **`SIG-N`** | Post-Mission Continuity | `ACES RM` / `DataCraft` (`S9`) · `Evolution` (`S10`) · `State Machine` | Every state transition, governance verdict, `SCM` contribution, `ACES RM` object, `DataCraft` asset, and `S10` proposal |

### 12.1.3 Twelve Mandatory Lineage Fields (`OSP §14.4` + `SSP` Data Model)
Every signed envelope must carry: `1. seed_id (sig_id)` · `2. origin_digest` · `3. parent_artifact_id (parent_sig)` · `4. component_id (author_id)` · `5. operation_id (entity_type)` · `6. constitution_version` · `7. authorization_reference` · `8. transformation_digest (content_digest)` · `9. timestamp_utc` · `10. signature_reference (signature_value + public_key_id)` · `11. evidence_reference (srt1_ref + context + location)` · `12. integrity_status (VALID | INVALID | REVOKED)`.

### 12.1.4 Six-Step Verification Flow & Eight Enforcement Rules (`SSP`)
- **Verification Flow:** `1. Retrieve Artifact → 2. Recompute Canonical Digest → 3. Verify Asymmetric Signature → 4. Walk & Verify Parent Chain to SIG-0 → 5. Validate SRT-1 Reference Authenticity (never trusting arbitrary non-empty strings per SAP-1 §22.2!) → 6. Emit IntegrityAttestation`.
- **Eight Enforcement Rules:** (1) No artifact exists without a valid signature; (2) No artifact accepted without valid lineage; (3) No state transition without signature verification; (4) No execution without a signed plan; (5) No system state stored without a signature; (6) No external return trusted without signature wrapping; (7) No signature forgeable without key compromise; (8) All keys managed under `SRT-1` authority.
- **Storage Topology:** Primary Store (`Memory System` source of truth) + Append-Only Tamper-Evident Mirror + Permanent `Signature Anchor` backup (`OSP-T019` detects & blocks evidence deletion).

---

## 12.2 `SRT-1` — Living Continuity, Reflection & User Sovereignty (`CB-001` & `SRT1 V1.0`, `SES-09`)

`SRT-1` runs continuously across all states **under its own independent constitutional authority** (`FW-04`). It preserves intent continuity across turns, threads, model swaps, and sessions — **and tracks both conversational continuity AND the agent's verified reasoning/decision trajectory** without forcing token-wasteful full-history re-reads.

### 12.2.1 Living Continuity State & Seven Interface Operations (`SRT-S §13`)
- **Living Continuity State holds:** Originating Intent (`origin_digest`), Active Intent (including authorized user pivots with prior stopping state preserved), Ratified Decisions, User Corrections, Active Constraints, Unresolved Items, Active Seeds, Branch History, Current Trajectory & Thought-Process Continuity Markers, and Exact Continuation Point.
- **Canonical Interface:** `observe · get_state · get_context · reclaim · checkpoint · verify · close_session`.
- **Atomic State Mutation Rule (`SRT-S §8`):** Every change to `SRT-1` state follows `Proposed Change → Deterministic Validation → Atomic Signed Commit`. **No non-user source (LLM, tool, external data) may ever alter locked user intent.**
- **User Sovereignty (`SRT-S §13.4`):** An explicit, intentional pivot by the human sovereign outranks the previous trajectory, while `SRT-1` preserves the prior stopping state cleanly in lineage so nothing is ever lost.

### 12.2.2 Three Live Continuity Mechanisms
1. **Pull Continuity (Pre-`S1` Injection):** Injects only the compact, continuity-complete `Living Continuity State` + relevant durable memory prior to `S1`, replacing wasteful raw transcript dumps.
2. **Push Continuity & Micro-Reinjection (`S0–S6` Mode A Live Integrity):** Detects subtle drift from locked intent or governing corrections during live work (including live `MCO` correction markers) and pushes a single minimal corrective packet (`active intent · current focus · governing correction/constraint · continuation point`) — **including pre-execution checks BEFORE `S6` runs (`SAP-1` fix: `SRT-1` must check before effects, not solely after!)**.
3. **False-Completion & Drift Detection:** Audits `ExecutionGraph` traces (`"ExecutionGraph = record; SRT-1 = reflective analyst of the record"`) to catch incomplete deliverables, unfulfilled user intent, or hidden tool errors before allowing `SUCCESS` or `validated=True`.

### 12.2.3 Six Operational Modes (`SRT-B §5`)
- **Mode A — Live Integrity (`S0–S6`):** Real-time drift detection, pre-execution safety/intent check, `MCO` marker intake, Reflex Memory temporary markers.
- **Mode B — Full Thread Reflection:** Deep cross-turn continuity and seed extraction across long conversations.
- **Mode C — Mission Reflection (`S7`):** Mandatory post-execution audit comparing actual outcomes to `origin_digest`, evaluating methodology/persona/execution fidelity, emitting signed `Mission Reflection Record`, `Drift Report`, and `Intelligence Candidates`.
- **Mode D — Architecture Reclamation:** Auditing specifications and codebases for drift, orphaned decisions, and forgotten constraints.
- **Mode E — Cross-Thread Reclamation:** Reconciling evolved ideas across separate sessions and platforms while preserving provenance.
- **Mode F — Failure & Incident Reflection:** Root-cause classification (local vs. systemic) on any stage exception or `Guardian` intervention, preserving honest lessons without poisoning trusted memory.

### 12.2.4 The Nineteen-Step `SRT-1` Internal Pipeline (`SRT-B §9`)
1. `Collect Evidence` → 2. `Normalize Sources` → 3. `Resolve Identity & Lineage` → 4. `Extract Candidate Seeds` → 5. `Merge Duplicates` → 6. `Classify Seed Status` → 7. `Detect Drift` → 8. `Compare Intent to Outcome` → 9. `Evaluate Methodology Performance` → 10. `Evaluate Persona Performance` → 11. `Evaluate Execution Fidelity` → 12. `Identify Reusable Intelligence` → 13. `Generate Recovery Actions` → 14. `Apply Confidence Scores` *(real non-clamped)* → 15. `Submit High-Risk Findings for Human Review` → 16. `Sign Reflection Artifact` → 17. `Store Temporary Markers in Reflex Memory` → 18. `Store Approved Lessons in Regenerative Memory` → 19. `Forward Structured Candidates to ACES RM` (through Governance).

**Nine Canonical Finding Outcomes (`SRT-B §8`):** `Preserve · Continue · Complete · Recover · Reframe · Correct · Escalate · Archive · Reject`.  
**Four Canonical Contracts (`SRT-B §12`):** `SRTRequest · SeedFinding · DriftFinding · SRTReport`.

### 12.2.5 Ten Mandatory Human-in-the-Loop Architectural Locks (`SRT-B §11`)
`SRT-1` discovers and recommends; **it never silently legislates architecture**. Explicit human approval is mandatory before acting on any recommendation involving:
1. Changing organ ownership;
2. Altering `SeedFlow` phases;
3. Modifying the 43-methodology core structure;
4. Redefining `SION`;
5. Promoting a methodology to the canonical bank;
6. Creating a new permanent persona category;
7. Retiring a core module;
8. Modifying ethical, moral, or spiritual alignment *(subject also to `Tier I/II` Constitutional limits)*;
9. Changing execution authority;
10. Treating generated assets as authoritative.
