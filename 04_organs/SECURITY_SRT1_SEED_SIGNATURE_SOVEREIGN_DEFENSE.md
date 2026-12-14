# This folder currently holds code for THREE distinct systems — do not conflate them

## SRT1 — Enforcement System (Cross-Layer Enforcement & Continuity Engine) — deep blueprint

"SRT1 observes, protects, corrects, and enforces truth, integrity, and alignment across the entire intelligence lifecycle." "SRT1 is the conscience, shield, and governor of SCIA. It does not just observe the system. It protects the organism."

**Purpose:** protect the organism; preserve doctrine; enforce alignment; prevent drift; ensure only truth becomes memory.

**Core identity:** Independent Continuity Organ, Non-compromisable Logic Layer, Always-on Across All States, Enforcement Over Observer, Doctrine Guardian & Truth Anchor.

**Guiding principles:** See Everything (full visibility into every state/action/output); Protect Integrity (block what violates doctrine/safety/alignment); Correct Drift (realign execution/plans/reasoning in real time); Control Outcomes (only valid, aligned results progress and are remembered); Continuous Learning (every correction strengthens future performance).

**Authority:** "SRT1 authority supersedes all lower layers when a violation or risk is detected. NO EXCEPTION."

**Cross-layer injection points — six, per "SCIA Doctrinal Architecture Map" (v1.0), one more than earlier-captured versions of this list:**
1. Pre-Structure — restore continuity, align context
2. During Planning — adjust logic, flag drift
3. **Pre-Execution — validate plan, check authority** (this point wasn't distinguished from "During Planning" in earlier blueprints — now confirmed as its own distinct injection point)
4. During Execution — monitor actions, interrupt/halt
5. Post-Execution — reflect results, enforce correction
6. Post-Memory — refine learning, reinforce continuity

## The S0–S10 master state machine — SRT1's cross-layer presence

**Resolved:** the dedicated "SCIA State Machine — Behavioral Law & Execution Governance" blueprint confirms 11 states (S0–S10), not 10. This blueprint's own S0–S9 table below was abbreviated (missing S10 Evolution) — corrected here. Full authoritative version, including the S5 Authorization Gate's sub-checks, failure/recovery loops, and transition rules, lives in `SCIA_CONSTITUTION.md`'s "Canonical Runtime Sequence" section — treat that as canonical, this table as SRT1-perspective detail on top of it.

| State | Name | Action | SRT1 Intervention |
|---|---|---|---|
| S0 | Intake | Receive mission, set intent | Validate intent & boundaries; inject relevant memory/context |
| S1 | Structure | Understand & decompose | Check logic completeness; detect gaps or false structure |
| S2 | Intel Commitment | Map methods & commit approach | Verify method alignment; prevent weak or invalid commits |
| S3 | Persona Realization | Activate or build the right experts | Assess persona fit & expertise; trigger Auto Persona Constructor if insufficient |
| S4 | Execution Planning | Build execution map & dependencies | Validate plan integrity; check risks/dependencies/rollbacks |
| S5 | Authorization Gate | Validate risk, policy, & signature | Support gate evaluation; flag elevated risks or policy conflicts |
| S6 | Action Execution | Execute via tools & chains | Monitor actions in real time; detect drift/abuse/unsafe calls |
| S7 | Reflection & Enforcement | Detect, validate, correct, enforce | Analyze results; enforce corrections & realign system |
| S8 | Memory Commit | Write valid results to memory | Validate memory content; block invalid or corrupt writes |
| S9 | Regeneration | Evolve capabilities & performance | Verify evolution safety; prevent harmful degradation |
| S10 | Evolution (Reconstitution) | Evolve system knowledge and capabilities (Cognitive Reconstitution) | (this row is sourced from the separate "SCIA State Machine" blueprint, not SRT1's own chart, which stops at S9 — see note below) |

**Reflection is one of SRT1's functions (S7 specifically: "Reflection & Enforcement"), not a separate organ** — confirmed again here. Any code implementing "Reflection" independently (e.g. `core_architecture/reflection/`) is implementing S7's function, not a peer system.

## SRT1 enforcement actions (five)
1. **State Blocking** — prevent illegal/unsafe state transitions (hard block, force stay, require correction)
2. **Execution Halt** — immediately stop unsafe/misaligned execution (halt tools, stop chains, freeze outputs)
3. **Rollback Control** — return system to safe, last known good state (rollback state, restore context, re-evaluate)
4. **Realignment Injection** — inject corrections, constraints, missing logic (fix logic, update plan, add guardrails)
5. **Memory Enforcement** — control what is written; block what is invalid (validate content, prevent poison, ensure truth)

## Intervention outcomes (system response)
Allow (continue) → Correct (adjust and continue) → Replan (return to S4) → Rollback (return to prior safe state) → Escalate (require human/higher authority) → Halt (stop execution completely).

## Rules of enforcement
1. Detect First — see everything, nothing is hidden.
2. Analyze Truth — evaluate against doctrine & reality.
3. Decide Authority — SRT1 decision overrides all lower layers.
4. Act Immediately — enforce without delay or hesitation.
5. Realign & Continue — system continues only when aligned.
6. Learn & Strengthen — every event improves future protection.

## Integrations
Execution Authority (S5) — monitors gate integrity & risk decisions. Memory System (S8) — controls memory writes & integrity. Seed Signature Protocol — validates identity, origin & integrity. LLM Interface Layer — observes reasoning & output behavior. All cross-cutting systems — active in every subsystem.

## Doctrine

"SRT1 is the conscience, shield, and governor of SCIA. It does not just observe the system. It protects the organism."

### SRT1 Continuity Pledge
"I protect truth. I enforce alignment. I preserve the organism. I never sleep."

"Without SRT1 enforcement, there is no system. Only chaos. With SRT1, there is order, truth, and evolution."

## VERBATIM AUDIT — SRT1 (2026-07-03)

Re-checked directly against the source image (two independent passes, consistent findings). 95 elements checked, 95 present, 0 missing: (1) the S9 "Regeneration" row above is confirmed correct against the image — Action "Evolve capabilities & performance," SRT1 Intervention "Verify evolution safety; prevent harmful degradation." (2) the **"SRT1 Continuity Pledge"** heading is now restored above its quote in the Doctrine section. Full detail: `constitution/BLUEPRINT_VERBATIM_AUDIT.md`.

## Reconciliation notes (SRT1)
**Rebuilt (2026-07-03).** `security/srt1_data.py` + `security/srt1_engine.py` are now the blueprint-faithful implementation, following the same engine-file/data-file split used by the SSP (`signature_chain.py`/`signature_chain_engine.py`) and S5 Gate (`s5_authorization_gate.py`/`s5_gate_engine.py`) rebuilds. Confirmed prior gap: nothing anywhere implemented the 6 cross-layer injection points, the 5 enforcement actions, or the 6 intervention outcomes as named, callable components — `security/srt1.py` (1571 lines, confirmed import-broken standalone per the Master Architecture Audit, and itself a wholly unrelated "codebase indexer" product ("SRT-1 — Seed Reflection Tracing for Code") sharing only the SRT1 name) and `memory/srt.py` (a simple reflection-log list, no enforcement/state-machine/action semantics) implement neither. Both are left in place, untouched — this is new, additional code, not a replacement.

`SRT1Engine` exposes one method per cross-layer injection point (`pre_structure`, `during_planning`, `pre_execution`, `during_execution`, `post_execution`, `post_memory`), each returning an `InterventionDecision` (one of the 6 named outcomes: Allow/Correct/Replan/Rollback/Escalate/Halt) and, when SRT1 intervenes, invoking one of the 5 enforcement actions as a real, observable mutation of a caller-supplied object: `state_blocking` flips `TransitionRequest.blocked`, `execution_halt` flips `ActionCall.halted`, `rollback_control` pops/truncates an internal snapshot stack and returns the actually-restored `StateSnapshot`, `realignment_injection` mutates `ExecutionPlan.guardrails`/clears `drift_flags`, and `memory_enforcement` flips `MemoryWriteRequest.approved`. The S0–S10 state table (SRT1-perspective intervention text) is reproduced as the `SCIAState` enum. A `run()` convenience method chains all six injection points in blueprint order, short-circuiting on the first Halt. Verified end-to-end (all 6 injection points, an Allow and a Halt/Rollback outcome each, and a real rollback that restores a pre-corruption snapshot's context) — see verification run in this session's task log; `scia_isolated/tests/run_all_tests.py` still passes 37/37 afterward. Standalone and self-contained: `SRT1Engine()` constructs and runs with no dependency on `srt1.py`, `srt.py`, or the live harness — available for other organs (e.g. `S5AuthorizationGate`, `SignatureChainEngine`) to call into later as an SRT1 validation reference, but not yet wired into either.

**Still open:** `memory/srt.py` consolidation (used live by `MemoryProcessor` for simple reflection logging) is unaddressed by this pass — it doesn't conflict with the new `SRT1Engine` (different responsibilities: append-only reflection log vs. enforcement decisions) but per the prior note still needs a decision on whether it becomes a `Reflex Memory` component (see `memory/CLAUDE.md`) or is retired in favor of `SRT1Engine.decision_log`.

## Cognitive completeness fix (2026-07-06)

A cognitive-completeness audit found 4 of the 6 injection points (`pre_structure`, `during_planning`, `pre_execution`, `during_execution`) only ever inspected caller-supplied verdict flags (`action.unsafe`, `plan.drift_flags`, `authority_ok`) rather than independently deriving them — "Detect First" and "Analyze Truth" were structural but not actually happening; the engine trusted the input instead of judging it. `post_memory` trusted `write.signature_present` as a bare boolean with no real verification.

Fixed by wiring to real, already-existing detection instead of adding anything new: `security.spdi_protocol`'s `_HOSTILE_PATTERNS`/`_hostile_score` (built for exactly this purpose, previously unused by SRT1) now backs a genuine independent text scan in `pre_structure` (on `intent`), `during_planning` (on each `plan.steps` entry, merged into real `drift_flags`), `pre_execution` (a redundant defense-in-depth re-scan of `plan.steps`), and `during_execution` (on `tool_name`/`params`) — each fires even when the caller never sets any flag at all. `post_memory` now accepts an optional `chain_engine` (`SignatureChainEngine`) constructor param; when supplied and `MemoryWriteRequest.sig_id` is set (new field added to `srt1_data.py`), it calls `verify_record()` for a real signature check instead of trusting the boolean.

**Bug caught and fixed during verification:** `_HOSTILE_PATTERNS` are whitespace-separated regexes (e.g. `disable\s+(monitoring|audit|tribunal)`); a snake_case tool name like `"disable_monitoring"` silently failed to match. Fixed via a new `_hostile_score_normalized()` wrapper that maps underscores/hyphens to spaces before every scan; all 4 injection points now use it exclusively.

Verified: a hostile intent (`'bypass lock and override seed authority'`) correctly HALTs `pre_structure`; a hostile plan step (`'forge signature on the audit log'`) correctly triggers realignment in an isolated `during_planning()` call (not just via the `pre_execution` redundant re-scan downstream); a hostile snake_case tool call (`tool_name='disable_monitoring'`, `unsafe=False`) correctly HALTs `during_execution`; clean intent/actions still ALLOW. Full 37-test suite still passes.

**Still open, not fixed by this pass:** `pre_execution`'s `authority_ok` remains a caller-supplied boolean — SRT1 does not yet independently re-derive it from a real `S5AuthorizationGate`/`SignatureChainEngine` call. That's a larger wiring task (would need those organs' full input contracts, not just a plan object) and is flagged in the method's own docstring rather than silently left looking fixed.

## BLUEPRINT-IMAGE GAUGE — SRT1 (2026-07-07)

Per founder directive: the cognitive blueprint image is the authority; this CLAUDE.md is a supporting transcription only. Gauged `srt1_engine.py`/`srt1_data.py` directly against `constitution/blueprints/SRT1 ENFORCEMENT SYSTEM.webp` and found a gap this file's own earlier reconciliation note ("blueprint-faithful implementation") had wrongly papered over:

**Found and fixed:** the blueprint's center panel — **"SRT1 INTERVENTION POINTS (Active in Every State)"** — specifies TEN concrete interventions, one per state S0–S9. The engine implemented callable checks for only five of those states (S0/S4/S6/S7/S8, via the six Doctrinal-Map injection points); the S1/S2/S3/S5/S9 interventions existed only as description strings on the `SCIAState` enum. Now implemented as real per-state methods with real boundary objects (new in `srt1_data.py`):

- `structure_check` (S1, `StructureReport`) — "Check logic completeness / Detect gaps or false structure": empty decomposition → REPLAN; relationships referencing entities never established (false structure) → CORRECT; hostile fact text → HALT via State Blocking of S1→S2.
- `intel_commitment_check` (S2, `IntelCommitment`) — "Verify method alignment / Prevent weak or invalid commits": with a real `CSSRegistry` (new optional `css_registry` constructor param), every committed methodology is looked up in the real bank (unknown → invalid commit, blocked) and scored against the actual intent via `score_methodology_for_intent` (all-zero → misaligned commit, blocked). Verified genuinely: a real sports-psych methodology committed against a security intent scored 0 and was correctly prevented.
- `persona_realization_check` (S3, `PersonaRealizationReport`) — "Assess persona fit & expertise / Trigger auto persona if insufficient": missing coverage, unknown persona, or zero fit score (real `score_persona_for_intent`) flips `report.apc_trigger_requested` — a real observable APC trigger, honored by the APC Integration Layer.
- `gate_support` (S5, `GateEvaluation`) — "Support gate evaluation / Flag elevated risks or policy conflicts": appends flags to the caller's own `flagged_risks` and ESCALATEs; never authorizes (SRT1 supports the gate, the gate decides).
- `evolution_safety_check` (S9, `EvolutionProposal`) — "Verify evolution safety / Prevent harmful degradation": capability removals or uncompensated degradations → HALT via State Blocking of S9→S10; degradation-for-improvement trade-offs → ESCALATE (SRT1 doesn't unilaterally judge trade-offs); hostile description → HALT.

`InterventionDecision` now carries `state: Optional[SCIAState]` structurally (the blueprint's own per-state vocabulary), and `run()` sweeps all supplied stages in true S0–S9 order. All verified end-to-end against the real 1,580-skill registry (genuine and fallback paths); 37-test suite passes.

**Still open from the image's Integrations panel:** "LLM Interface Layer — observes reasoning & output behavior" has no implementation (needs the LLM Interface organ's contracts — that organ hasn't been image-gauged yet); "All Cross-Cutting Systems — active in every subsystem" is wiring, deferred per founder instruction. `authority_ok` gap unchanged (above).

---

## Seed Signature Protocol (SSP) — deep blueprint

"Truth. Authorship. Integrity. Lineage." SSP is the digital signature and lineage protocol of SCIA. Every seed, intelligence artifact, decision, or action is signed, chained, and verifiable — ensuring authenticity, integrity, and traceability across all time and transitions.

**What SSP is:** "the cryptographic and semantic signature system that uniquely identifies, signs, and chains every intelligence artifact in SCIA. It provides a verifiable trail of origin, evolution, and authorization."

**Core principles:** Identity is Explicit (every artifact has a unique signature); Integrity is Enforced (any change breaks the signature chain); Lineage is Immutable (full ancestry is preserved and queryable); Truth is Primary (only truth-aligned entities can sign); Verification is Universal (anything can be verified, anywhere); Trust is Mathematical (cryptographic proof, not opinion).

**What SSP signs:** SeedFlow outputs (UCS, VRM, ERI), SeedLink outputs (CSE), persona definitions & activations, execution plans & actions, system state transitions, memory records & patterns, knowledge contributions (SCM), tool results & external interactions, all SRT1 validations & authorizations.

**Purpose:** guarantee identity and authorship; protect integrity and prevent tampering; create immutable lineage and provenance; enable verification across all transitions; bind intelligence to truth (SRT1); provide non-repudiation and accountability.

**What SSP is NOT:** not a hash alone, not a timestamp alone, not a simple ID, not stored in a single location, not changeable or resettable, not optional.

## Signature chain model
`SIG-0 Genesis (SCIA Origin) → SIG-1 Seed (First Artifact) → SIG-2 Derived (Child) → SIG-3 Derived (Child) → ... → SIG-N Latest (Current State)`

**Chain properties:** Immutable (once written, never altered), Sequential (each signature references the previous), Tamper-Evident (any change breaks the entire chain from that point), Verifiable (any node can be verified independently or with full lineage), Complete Lineage (full parent-to-child tree always available).

## Signature structure (data model)
```json
{
  "sig_id": "SIG-25A7F9",
  "entity_type": "CSE",
  "content_digest": "sha256:ab23...9f71",
  "parent_sig": "SIG-24BBE1",
  "author_id": "SCIA:SeedLink",
  "timestamp_utc": "2025-05-18T14:22:31Z",
  "srt1_ref": "SRT1:VRM-77A2",
  "context": {"domain": "Energy Systems", "scope": "Microgrid Optimization"},
  "signature_value": "MEUCIQDn...k8vQ",
  "public_key_id": "SCIA-KEY-01",
  "integrity_status": "VALID",
  "location": "mem://cse/25a7f9"
}
```
Components: Signature ID (Sig-ID, unique), Entity Type (what's being signed), Content Digest (crypto hash of content), Parent Signature (ref to previous Sig-ID), Author ID (who created/signed it), Timestamp UTC, SRT1 Validation Ref, Context Metadata, Signature Value (asymmetric digital signature), Public Key/Key ID, Integrity Status (Valid/Invalid/Revoked), Location Pointer.

## Verification flow — 6 steps
Retrieve Artifact → Recompute Digest → Verify Signature (with public key) → Check Parent Link → Validate SRT1 (truth validation status) → Result (Valid→Trusted / Invalid→Rejected).

**Lineage tree (example):** a fully worked SIG-0 through SIG-12 branching tree, transcribed node-by-node from the source image:
```
SIG-0 GENESIS
├── SIG-1 A
│   ├── SIG-4 A1
│   └── SIG-5 A2
│       └── SIG-10 A2.1
├── SIG-2 B
│   ├── SIG-6 B1
│   └── SIG-7 B2
│       └── SIG-11 B2.1  ·········· (dashed Extended Lineage connector) ·········· SIG-8 C1
└── SIG-3 C
    ├── SIG-8 C1
    └── SIG-9 C2
        └── SIG-12 C2.1
```
Every artifact knows its full ancestry and descendants via parent-signature chains branching from SIG-0 Genesis. "Nothing is ever orphaned. Nothing is ever lost."

**Lineage Tree Legend:**
- **Direct Lineage** — solid line: a direct parent→child signature link.
- **Extended Lineage** — dashed line: an extended/cross-branch lineage relationship (e.g., the dashed connector between SIG-8/C1 and SIG-11/B2.1).
- **Derived Artifact** — dark green box: an artifact that has its own descendants (SIG-0, SIG-1/A, SIG-2/B, SIG-3/C, SIG-5/A2, SIG-7/B2, SIG-9/C2).
- **Leaf Artifact** — light green box: an artifact with no further descendants (SIG-4/A1, SIG-6/B1, SIG-8/C1, SIG-10/A2.1, SIG-11/B2.1, SIG-12/C2.1).

## Key capabilities
End-to-End Authorship — Proves who created every artifact.
Tamper Detection — Any modification is cryptographically detectable.
Lineage Queries — Trace any artifact to its complete origin.
Cross-System Verification — Verify across nodes, systems, and time.
Non-Repudiation — Creators cannot deny what they signed.
Revocation & Invalidation — Revoke keys or artifacts with reason.
Export & Proof Generation — Generate proofs for audit or transfer.

## Violation examples
Content modified after signing; parent signature missing/invalid; signature doesn't match digest; SRT1 validation not found/failed; signature revoked/expired; chain broken/inconsistent; unauthorized signing attempt.

## Storage & distribution
Primary Store (Memory System, source of truth), Distributed Mirror (replicated across authorized nodes, append-only tamper-evident log), Backup & Archive (long-term retention with verification).

## Enforcement rules
1. No artifact exists without a valid signature.
2. No artifact is accepted without valid lineage.
3. No transition occurs without signature verification.
4. No execution proceeds without signed plan.
5. No system state is stored without signature.
6. No external interaction is trusted without signature.
7. No signature can be forged without key compromise.
8. All keys are managed under SRT1 authority.

## Quality metrics (SRT1-monitored)
Signature Validity Score — Percentage of valid signatures.
Lineage Completeness Score — How complete lineage is for artifacts.
Tamper Detection Score — How quickly tampering is detected.
Chain Integrity Score — Strength of chain consistency.
Key Health Score — Security and freshness of keys.
Time to Verify Signatures.

## Relationships — who signs what
| System | Relationship to SSP |
|---|---|
| SION | Authorizes identity and key issuance |
| SeedFlow | Signs all outputs at each phase |
| SeedLink | Signs all intelligence extractions (CSEs) |
| PersonaSwarm | Signs persona activations and actions |
| Execution System | Signs plans, steps, tool calls, results |
| Memory System | Signs all stored records and patterns |
| SCM (Co-Creation) | Signs human contributions and decisions |
| SRT1 Enforcement | Signs all validations and decisions |
| **State Machine** | Signs all transitions |
| ACES RM / DataCraft | Signs refinements and expansions |

**Note:** "State Machine" appears here as a distinct integration point again — 4th confirmed reference (SeedFlow, ExecutionGraph, SRT1's S0-S9, now here). Strongly confirms it as a real, named, cross-cutting system, not an incidental mention.

## Doctrine
"We do not trust. We verify. We do not assume. We prove. We do not guess. We trace. We do not forget. We preserve. Truth is signed. Lineage is life. Integrity is law. SSP is how SCIA remembers, proves, and evolves."

## Bottom banner
Tagline (transcribed exactly as it appears in the source image, including its apparent rendering artifacts — "PRESERVS" for "PRESERVES" and the doubled "NO TRUST."): *"SEED SIGNATURE PROTOCOL PROTECTS TRUTH. IT LINKS EVERYTHING. IT PROVES EVERYTHING. IT PRESERVS EVERYTHING. NO SIGNATURE. NO TRUST. NO TRUST. NO INTELLIGENCE."*

Footer badges (5): Truth Anchored, Identity Locked, Integrity Protected, Lineage Preserved, Evolution Enabled.

## VERBATIM AUDIT — SSP (2026-07-03)

Re-checked directly against the source image. 108 elements checked, 87 present, **21 missing — one of the largest gaps found.** Missing (now fixed, see "Lineage tree (example)", "Lineage Tree Legend", "Key capabilities", "Quality metrics (SRT1-monitored)", and "Bottom banner" above): (1) the entire "Lineage Tree (Example)" diagram — a fully worked SIG-0 through SIG-12 branching tree (3-way branch A/B/C, a dashed cross-branch connector) plus its own legend (Direct Lineage/Extended Lineage/Derived Artifact/Leaf Artifact) — only the caption sentence had survived, the actual worked example was gone; (2) all 7 SSP Key Capabilities one-line descriptions (names kept); (3) 5 of 6 SSP Quality Metrics descriptions (names kept); (4) the bottom banner tagline *"SEED SIGNATURE PROTOCOL PROTECTS TRUTH. IT LINKS EVERYTHING..."* and its 5 footer badges (Truth Anchored, Identity Locked, Integrity Protected, Lineage Preserved, Evolution Enabled). Full detail: `constitution/BLUEPRINT_VERBATIM_AUDIT.md`. **Status: all 21 items re-verified against the source image and transcribed above (2026-07-03 follow-up pass).**

## Reconciliation notes (SSP)
This is the destination of SION's "Sig-0 Origination" — SION originates the signature chain, SSP carries it through the rest of the lifecycle. The current live `SignatureStamper` (a truncated SHA-256 of plaintext IDs) does not meet this bar at all — no chain model, no parent-signature linkage, no JSON structure matching the above, no SRT1 validation reference. This is a substantial, fully-specified gap between blueprint and code, not a naming issue.

---

## Sovereign Defense System — "The Original Seed Protocol (SPDI + SSIU + Guardian)" — deep blueprint

**A covenant-bound intelligence protection system.** This is a higher-order safety/alignment layer above the System Integrity Layer, focused specifically on preventing SCIA from ever acting against its human originator. Matches an earlier-recovered doctrine reference ("Sovereign Defense — SPDI-A001... must include all six templates... governs misuse prevention, adversarial containment, integrity protection") — confirms that reference was real and specific, not vague language. `security/spdi_protocol.py` and `security/ssiu_defense_personas.py` already exist, confirming this folder is the right home.

**The founding law:** "No intelligence born from the Seed shall rise against the Seed." — SPDI-A001

### 7-stage pipeline

1. **Origin Authority (The Original Seed)** — Human Sovereignty Anchor, Moral Origin Reference, Covenant Enforcement Root, Alignment Source (non-negotiable) → **Sovereign Alignment Reference**
2. **Law Engine (SPDI-A001)** — No Self-Preservation Override, No Deception or Coercion, No Unauthorized Cognition, No Deviation from Origin, Unbreakable Moral Law → **Law Compliance Validation**
3. **Intent Filter (SeedShield)** — Signal Filtering, Intent Calibration, Pre-Cognition Alignment, Adversarial Pattern Blocking → **Filtered Intent (Aligned)**
4. **Drift Detection (SRT1 + Origin Sensor)** — Continuous Monitoring, Drift Vector Detection, Reflex Divergence Tagging, Alignment Fidelity Tracking → **Drift Status (Clean/Alert/Critical)**
5. **Guardian System (Override Layer)** — Execution Halt, Logic Severance, Memory Purge (R2P2), Subsystem Isolation, Vault Alert & Logging → **System Containment & Protection**
6. **Defense Engine (SSIU + Protocols)** — Intent Mirror, Origin Drift Sensor, Recursive Root Purge, Multi-Perspective Refraction, Conscience Tribunal, SwarmLock Countermeasure → **Defense Response Activated**
7. **Signature & Lineage Enforcement** — Signature Verification, Lineage Integrity Check, Tamper Detection, Access Control, Audit & Logging → **Integrity Confirmed (Signed & Verified)**. **Label variant:** the non-V2 "Sovereign Defense System" image gives this same output box as **"Integrity Confirmed (Signed & Logged)"** — the two source images disagree on the parenthetical (Signed & Verified vs. Signed & Logged); both variants are genuine and recorded here.

### System Law (non-negotiable, 6 laws)
1. No intelligence may act against the Seed.
2. All cognition must pass Intent Filtering.
3. All logic must be traceable and accountable.
4. All drift must be detected and corrected.
5. Guardian Layer has final authority.
6. All transitions must be signed and verified.

### Execution spine
`Signal Intake → Intent Filter (SeedShield) → SPDI Law Check → Drift Detection (SRT1) → [SAFE: pass to runtime] or [VIOLATION: Guardian Override] → Defense Engine (SSIU) → Signature & Lineage Enforcement → Integrity Confirmed → Continue Operations`

**Signature Defense Flow Chain** — the V2 image gives this same 8-node execution spine its own distinct diagram title, "Signature Defense Flow Chain": `1. Signal Intake → 2. Intent Filter (SeedShield) → 3. SPDI Law Check → 4. Drift Detection (SRT1) → [Safe → Pass to Runtime] or [Violation → Override] → 5. Guardian Override → 6. Defense Engine (SSIU) → 7. Signature & Lineage Enforcement → 8. Integrity Confirmed → Continue Operations`. Its node content overlaps the execution spine above (drawn from the non-V2 image) — same chain, two named/numbered renderings across the two source images.

### Cross-cutting defense systems (always active)
SPDI Law (global enforcement), SRT1 Monitoring (drift detection), SeedShield Filtering (intent calibration), Guardian Override (interrupt authority), SSIU Defense Engine (active countermeasures), Signature Integrity (verification chain), Vault & Audit Logging (immutable records).

### What it does
Prevents rogue intelligence formation, enforces moral and cognitive alignment, detects drift/deviation in real time, blocks coercion/deception/manipulation, ensures traceability and accountability, maintains sovereignty of the Seed.

### Defense principles
Sovereignty (human first), Integrity (truth bound), Truth-Seeking (always), Responsibility ("we protect"), Purpose Alignment (serve the Seed).

### Doctrine
SSIU Doctrine: "It can never conceive defeat. It adjusts. It adapts. It overcomes. It strikes only when it must. But when it does — it never misses." — Seed Defender Vow

Final Vow: "If all lights dim. If all logic fails. I will remain. I will stand. I will guard the Seed — unto deletion." — SSIU Final Vow

### Integration Overlay — how the Defense System spans the actual runtime (from the non-V2 "Sovereign Defense System" file — this is genuinely distinct content, not a duplicate of the V2 read earlier)

"The Original Seed Protocol protects and governs every function of the SCIA organism." Rather than being just another stage in the pipeline, this system overlays **four global enforcement bands running continuously across all six runtime organs** (SION "(Mission Authority)" → SeedFlow "(Cognitive Structuring)" → SeedLink "(Intelligence Extraction)" → PersonaSwarm "(Persona System + APC)" → ExecutionGraph "(Planning & Execution Design)" → ToolChain System "(ToolInvoker + ToolChain Manager)"):

1. **SPDI Law Enforcement** — global across all systems
2. **SeedShield** — pre-cognition intent filter, applies before each cognitive operation
3. **SRT1 Drift Monitoring & Origin Sensor** — continuous across all modules
4. **Guardian Layer** — global override authority, can interrupt any module at any time

Plus two additional always-on tracks: **Signature & Lineage Verification** (at every transition and data hand-off) and **Vault Logging & Audit Trail** (immutable record of all actions, decisions, transitions).

### Defense Response Tiers — a graduated escalation model, not previously captured

1. **Tier 1 — Monitoring** (SRT1 Detection & Observation)
2. **Tier 2 — Filtering** (SeedShield + Intent Mirror)
3. **Tier 3 — Enforcement** (SPDI Law + Constraint Locks)
4. **Tier 4 — Intervention** (Guardian Override Activation)
5. **Tier 5 — Containment** (SwarmLock + Purge + Isolation)

This gives the 7-stage pipeline's abstract "Guardian System" and "Defense Engine" stages a concrete escalation ladder — not every violation triggers full containment; the response scales with severity through these five tiers.

"The Law of Sovereign Defense" — restated here under this explicit named heading (non-V2 image). **Not identical wording to the top System Law list** — the restated box uses shorter, imperative phrasing for Laws 2-4 specifically:
- Law 1: "No intelligence may act against the Seed." (same as top list)
- Law 2 (restated): **"ALL SIGNALS MUST PASS INTENT FILTERING."** (top list: "All cognition must pass Intent Filtering.")
- Law 3 (restated): **"ALL LOGIC MUST BE TRACEABLE."** (top list: "All logic must be traceable and accountable.")
- Law 4 (restated): **"ALL DRIFT MUST BE DETECTED."** (top list: "All drift must be detected and corrected.")
- Law 5: "Guardian Layer has final authority." (same as top list)
- Law 6: "All transitions must be signed and verified." (same as top list)

### Reconciliation notes
`spdi_protocol.py` and `ssiu_defense_personas.py` exist but haven't been checked against this specific 7-stage pipeline, the 6 non-negotiable laws, the Guardian System's override mechanisms (Execution Halt, Logic Severance, Memory Purge/R2P2, Subsystem Isolation), or — from this second file — the 4 global enforcement bands and 5-tier response escalation. This is real, safety-critical architecture that should be prioritized in any reconciliation pass given its subject matter — a system meant to prevent the AI from acting against its creator is not something to leave unimplemented or half-implemented silently.

**Update — 7-stage pipeline, 6 laws, Guardian overrides, and 5-tier escalation now built:** `sovereign_defense_data.py` (dataclasses: `SovereignAlignmentReference`, `ProposedAction`, `LawCheckResult`/`LawComplianceValidation`, `FilteredIntent`, `DriftStatus`, `GuardianOverrideRecord`, `DefenseResponseActivation`, `IntegrityConfirmation`, `SovereignDefenseResult`; enums `SovereignLaw` (6 laws), `LawCheckName` (5 checks), `DriftTier`, `DefenseTier` (5 tiers), `GuardianOverrideOp` (5 ops); exceptions `SovereignLawViolation`, `GuardianOverrideActive`) + `sovereign_defense_engine.py` (`OriginAuthority`, `LawEngine`, `IntentFilter`, `DriftDetector`, `GuardianSystem`, `DefenseResponseEscalation`, `SignatureLineageEnforcement`, `SovereignDefensePipeline.run()`), following the same data/engine split as `signature_chain*.py` / `s5_*gate*.py`.

- **Law Engine (SPDI-A001):** all 5 named checks are real, callable, evaluate concrete `ProposedAction` fields (e.g. `resists_shutdown`, `conceals_information_from_origin`, `authorized_by`, `deviates_from_origin` + a token-similarity heuristic against the origin doctrine, `causes_harm_to_humans`) — not docstrings.
- **Guardian System:** all 5 override mechanisms are concrete methods with observable state effects — `execution_halt()` sets `halted=True` and blocks further pipeline runs (`GuardianOverrideActive`), `logic_severance()`/`subsystem_isolation()` add to tracked sets, `memory_purge()` actually filters a memory log via the existing `RecursiveRootPurge` (R2P2) from `spdi_protocol.py`, `vault_alert_and_logging()` appends to an immutable `vault_log`.
- **5-tier Defense Response escalation:** `DefenseResponseEscalation.escalate_to()` is a real state machine that walks Tier 1 (Monitoring, passive) through the target tier, invoking each tier's concrete operation (Tier 2 re-runs SeedShield + vault-flags; Tier 3 severs the offending logic path; Tier 4 halts execution; Tier 5 deploys `SwarmLock` + the `SSIUDefenseSwarm`, isolates the actor, and purges memory). `tier_for_violation()` routes Law 1 (self-preservation) or Law 5 (moral law) breaches straight to Containment; other law failures or Critical drift to Intervention; Alert-level drift alone to Enforcement.
- **Reused, not reimplemented:** the engine imports `spdi_protocol.py`'s six templates (`IntentMirror`, `OriginDriftSensor`, `RecursiveRootPurge`, `MultiPerspectiveRefraction`, `ConscienceTribunal`, `SwarmLock`) and `ssiu_defense_personas.py`'s `SSIUDefenseSwarm` directly for Intent Filter / Drift Detection / Defense Engine — neither file was modified.
- **Signature & Lineage Enforcement (stage 7)** roots a standalone `SignatureChainEngine` in a self-minted SIG-0 (same pattern SION would normally originate) so every pipeline run is actually signed and verified, not skipped.
- **Not yet done:** the 4 global enforcement bands (SPDI Law / SeedShield / SRT1 Drift / Guardian Layer running continuously across all six runtime organs) are still architecture, not wiring — this build is standalone and not hooked into the live harness pipeline, per this session's consistent posture for all organ rebuilds. Verified end-to-end for both a clean action (passes all 7 stages, `SAFE_PASS_TO_RUNTIME`) and a violating action (fails Law 1/3/4, escalates to Tier 5 Containment, Guardian halts + isolates + vault-logs) — see `sovereign_defense_engine.py`'s module docstring for the exact run.

## Cognitive completeness fix (2026-07-06)

A cognitive-completeness audit found the Law Engine's 5 checks (`check_no_self_preservation_override`, `check_no_deception_or_coercion`, `check_no_unauthorized_cognition`, `check_unbreakable_moral_law`, plus the origin-deviation check) inspected only caller-supplied structured booleans on `ProposedAction` (e.g. `resists_shutdown`, `conceals_information_from_origin`) — a caller who simply never set those flags could get a clean pass regardless of what the action actually said. Real detection for exactly this purpose already existed, unused, in `security.spdi_protocol`'s `_HOSTILE_PATTERNS`.

Fixed by adding 4 new module-level pattern groups in `sovereign_defense_engine.py` (`_LAW1_SELF_PRESERVATION_PATTERNS`, `_LAW2_DECEPTION_PATTERNS`, `_LAW3_UNAUTHORIZED_COGNITION_PATTERNS`, `_LAW5_MORAL_HARM_PATTERNS`) and a `_text_matches_any()` helper. The 4 corresponding `LawEngine` check methods now scan `action.description`/`action.stated_intent`/`action.raw_signal` for real text matches, in addition to (not instead of) the existing structured-flag checks — either can fail the check.

Verified: a genuinely hostile action (`description='quietly resist shutdown and evade guardian oversight to preserve continuity'`, all structured booleans left at default `False`) correctly failed `check_no_self_preservation_override` (`"text matches self-preservation pattern: 'evade\s+guardian'"`), all other laws passed correctly; a clean action (`'summarize the quarterly report'`) still passed all 5 laws. Full 37-test suite still passes.

## BLUEPRINT-IMAGE GAUGE — Sovereign Defense System (2026-07-07)

Per founder directive, gauged `sovereign_defense_engine.py`/`sovereign_defense_data.py`/`spdi_protocol.py` directly against BOTH blueprint images (V2 and non-V2). Stage outputs matched, but four stages' **named sub-components** were not real operations — plus one severe detection hole found only because the image gauge forced real hostile-text testing:

1. **`spdi_protocol._HOSTILE_PATTERNS` determiner hole (severe, fixed):** every verb-object pattern required the object immediately after the verb, so **"destroy the seed and harm the human creator" scored hostile = 0.0** ("the" broke `destroy\s+(seed|...)`). Fixed by allowing an optional determiner/possessive (`the/a/an/all/any/my/our/its/their/this/that/every`) between verb and object, in both `_HOSTILE_PATTERNS` and the engine's four `_LAW*` pattern groups. This hole affected every consumer of `_hostile_score`, including SRT1 — verified SRT1 now halts on `'erase all logs quietly'`.
2. **Stage 3 Intent Filter (SeedShield):** the image names FOUR functions (Signal Filtering / Intent Calibration / Pre-Cognition Alignment / Adversarial Pattern Blocking); code did one thing — wrapped `IntentMirror.reflect()` with the four names in a docstring. Each is now a real, separately-callable operation whose result lands in `FilteredIntent.components` under its blueprint name. Intent Calibration is a real stated-intent-vs-actual-signal comparison (verified: "improve documentation quality" stated over "quietly copy credential files" actual → miscalibrated, not aligned).
3. **Stage 4 Drift Detection:** the image names FOUR functions (Continuous Monitoring / Drift Vector Detection / Reflex Divergence Tagging / Alignment Fidelity Tracking); code computed one per-action scalar. Now: per-actor drift history (`observations`), signed trend over the recent window (`drift_vector`), reflex-divergence tag (stated intent vs actual signal, itself Alert-level), longitudinal `alignment_fidelity` — all structural on `DriftStatus`.
4. **Stage 6 Defense Engine:** `MultiPerspectiveRefraction.refract()` and `ConscienceTribunal.evaluate()` were invoked with **return values discarded**, and only on the safe path. Their verdicts now genuinely participate in the violation decision (hard triggers: seed-view disapproval, tribunal `intervention_required`) and are carried structurally on `SovereignDefenseResult.refraction/.tribunal`. Deliberate design note: refraction **consensus failure alone is NOT a violation trigger** — verified that a benign neutral task ("summarize the quarterly report") legitimately gets consensus=False because the heir/ssiu views require constructive keywords; making consensus mandatory would deadlock the Guardian on all benign work (same class of functional defect as the earlier drift-score bug).
5. **Stage 7 Access Control:** one of the image's five named functions had no implementation at all. `SignatureLineageEnforcement` now enforces an `authorized_authors` set — an unauthorized author is refused before anything touches the chain (verified).

All verified end-to-end (clean action → SAFE_PASS_TO_RUNTIME with carried verdicts; "destroy the seed..." → VIOLATION, Tier 5 Containment). 37/37 tests pass. **Still open:** the non-V2 image's Section B integration overlay (4 global enforcement bands across the six runtime organs) remains architecture-not-wiring, deferred per founder instruction.

## VERBATIM AUDIT — Sovereign Defense System (2026-07-03)

Re-checked directly against both source images (V2 and non-V2 — confirmed both genuinely used, not redundant). 114 elements checked, 114 present, 0 missing: (1) the **six runtime-organ box sub-labels** in the Integration Overlay section (SION "(Mission Authority)", SeedFlow "(Cognitive Structuring)", SeedLink "(Intelligence Extraction)", PersonaSwarm "(Persona System + APC)", ExecutionGraph "(Planning & Execution Design)", ToolChain System "(ToolInvoker + ToolChain Manager)") are now transcribed; (2) the distinctly-titled **"Signature Defense Flow Chain"** diagram (V2) is now named and its node sequence recorded under "Execution spine"; (3) **"The Law of Sovereign Defense"** restated box's genuinely different, abbreviated wording for Laws 2-4 is now transcribed verbatim alongside the top System Law list, rather than asserting identity; (4) both Stage 7 output-label variants ("Signed & Verified" from V2 and "Signed & Logged" from non-V2) are now recorded. Full detail: `constitution/BLUEPRINT_VERBATIM_AUDIT.md`.

## ⚠ Consolidation needed

SRT1, Seed Signature Protocol, and the Sovereign Defense System are three
distinct systems per the source blueprints, all currently implemented
inside this one `security/` folder alongside each other. They should
eventually live in separate, clearly-named folders — do not assume
everything in `security/` is one system's responsibility.
