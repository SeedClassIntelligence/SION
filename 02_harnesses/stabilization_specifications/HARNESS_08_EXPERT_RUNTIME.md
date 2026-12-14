# SCIA Harness Blueprint — 08 · EXPERT RUNTIME HARNESS (PersonaSwarm + APC) (CANDIDATE)

> **Status: CANDIDATE.** **Law (authority):** `cognitive_blueprints/PERSONASWARM.blueprint.md`
> (CB-006, **CONVERTED — PENDING FOUNDER CONFIRMATION**) + APC (CB-007, provisional),
> consolidated by `../SCIA_MASTER_ARCHITECTURE.md` §7–§8 and operationalized by
> `../SCIA_RUNTIME_WALKTHROUGH.md` Steps 9–10 (Executive Consultation + Consultation
> Council). MD = law; `.webp` = ~90–95% reference; full-organism maps = discovery-only.
>
> **Assertion classes:** `EXPLICIT` · `DERIVED` · `AMBIGUOUS` · `MISSING` · `CONFLICTING`.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint
- Governing law: `PERSONASWARM.blueprint.md` (CB-006) + APC. **S3 Persona Realization.** `EXPLICIT` (PersonaSwarm.blueprint §1, §7).
- "Expert Runtime Harness" = target packaging of S3 (PersonaSwarm realization + APC gap-fill + the Executive Consultation). `DERIVED`.

## 01 · Identity
- **Name:** Expert Runtime Harness. `DERIVED`. **Organs:** PersonaSwarm (primary) + Auto Persona Constructor (APC). `EXPLICIT`.
- **Kind:** specialist-realization & collaboration harness (S3). `EXPLICIT`. **Contract:** `expert_runtime` (#9). `DERIVED`.

## 02 · Purpose
- Realize the coupled intelligence (CSE) as an adaptive swarm of specialist personas, construct missing expert-types via APC, and orchestrate their **Executive Consultation** into a validated Unified Intelligence Package. `EXPLICIT` (PersonaSwarm.blueprint §1; Master Doc §7; Walkthrough Steps 9–10).

## 03 · Responsibility
- **Owns (PersonaSwarm pipeline):** CSE Ingestion & Validation → Expert-Type Determination (confirm/validate the CSE's coupling + detect gaps) → Persona Activation → Gap Analysis & APC Interface → Swarm Formation & Role Assignment → Collaborative Reasoning → UIP. `EXPLICIT` (PersonaSwarm.blueprint §2).
- **Owns (APC):** construct a new specialist **only on a verified capability gap** — "No Persona, No Use." `EXPLICIT` (APC; PersonaSwarm.blueprint §6).
- **Does NOT own:** methodology/expert *determination* (that is SeedLink's — PersonaSwarm **realizes** the coupling, does not re-determine it), planning (ExecutionGraph), execution. Not roleplay, not personality simulation, not a task router, not a single-model generator, not majority-vote, not static. `EXPLICIT` (PersonaSwarm.blueprint §4; §7a boundary affirmed by Master Doc §7.4).

## 04 · Inputs
- **CoupledStackEntry (CSE)** from SeedLink (S2). `EXPLICIT`.
- Mission Context Package from SeedFlow + SeedLink; System State & Memory from the Memory System. `EXPLICIT` (PersonaSwarm.blueprint §5).

## 05 · Outputs
- **Unified Intelligence Package (UIP):** integrated solution · key reasoning paths · evidence & sources · confidence & risk · action plan · open questions · execution handoff. `EXPLICIT` (PersonaSwarm.blueprint §5). Handed to ExecutionGraph (S4) / Execution Authority (S5) — after the Consultation Council validates (Walkthrough Step 10).
- APC output: a validated, signed **ConstructedPersona** (+ its lifecycle: registry integration, deployment, monitoring) when a gap is filled. `EXPLICIT` (APC; repo `apc_lifecycle`).

## 06 · Components
- **Persona ecosystem (7):** Persona Activation Engine · Role & Responsibility Manager · Collaboration Orchestrator · Conflict Resolution Engine · Reasoning & Synthesis Engine · Adaptation & Learning Engine · APC Integration Layer. `EXPLICIT` (PersonaSwarm.blueprint §3).
- **Swarm dynamics:** Share → Challenge → Refine → Synthesize → Validate → Decide (loop). `EXPLICIT`.
- **APC 10-step:** receive requirement → registry scan → gap analysis → blueprint design → provisional build → **4-dimension validation** → sign & authorize → registry & memory integration → PersonaSwarm deployment → monitoring & evolution. `EXPLICIT` (APC blueprint; repo `swarm_engine` steps 1–7 + `apc_lifecycle` steps 8–10).
- **Consultation Council (Walkthrough Step 10):** SION = executive moderator; SeedFlow = structure/constraints provider; SeedLink+PersonaSwarm = the panel — reaching a **validated recommendation** before ExecutionGraph. `EXPLICIT` (Walkthrough §39–45) — **NOT built** (§29).

## 07 · Cross-Harness Systems
- **APC** (gap construction) · **SRT-1** (monitors output for drift/corruption; S3 "assess persona fit, trigger APC if insufficient") · **Seed Signature** (SIG-4 "Intelligence Realized"; APC personas signed) · **Memory** (history in; persona performance out) · **SION** (executive moderator of the Council). `EXPLICIT` (PersonaSwarm.blueprint §6; Harness Section Map SIG-4; Walkthrough Step 10).

## 08 · Processing
- Ingest & validate CSE → confirm expert-types + detect gaps → activate personas from the real bank → APC-build uncovered mandatory experts → form swarm + assign roles → **Executive Consultation** (Share→Challenge→Refine→Synthesize→Validate→Decide, methodology-governed) under the Consultation Council → package UIP on consensus/validated recommendation. `EXPLICIT` (PersonaSwarm.blueprint §2, §3; Walkthrough Step 10).

## 09 · Contracts
- Consumes the `seedlink` contract (CSE). Produces the `expert_runtime` contract (UIP) → planning/execution. APC raises an `AutoPersonaRequest` (gap contract) → constructs → integrates. `EXPLICIT` (artifacts exist) / `DERIVED` (formal `contracts/` layer MISSING).

## 10 · State
- **Owns:** swarm formation, activated personas, reasoning cycle state, conflicts, UIP; APC construction/lifecycle state. `EXPLICIT` (repo). Does NOT own sequencing or upstream determination. `EXPLICIT`.

## 11 · Authority
- Authority to **refuse to form/close** without a valid CSE, without covered mandatory expert-types, or without consensus/explicit rationale; to **trigger APC** on a gap; and to **escalate** unresolved conflicts to higher authority (the user, via the Council). `EXPLICIT` (PersonaSwarm.blueprint §8). No methodology-determination authority (SeedLink's). No execution authority.

## 12 · Governance
- Enforcement rules (all `EXPLICIT`, PersonaSwarm.blueprint §8): no persona without valid CSE + context · no expert-type assumed (verified or constructed) · all roles have clear scope & decision rights · conflicts surfaced not suppressed · synthesis requires evidence-weighted validation · no unified output without consensus or explicit rationale · all activities traceable · SRT-1 monitors. APC safeguards: no creation without verified gap, validation pass, SRT-1 approval, or within allowed domains. `EXPLICIT` (APC).

## 13 · Capabilities
- Activate/assemble specialists, orchestrate collaboration, resolve conflicts, synthesize UIP; construct/validate/deploy new experts on a gap. `EXPLICIT`. NOT: determine methodologies, plan, execute. `EXPLICIT`.

## 14 · Participants
- Personas are realized *intelligence*, not roleplay; sovereign (no LLM required to activate). **Note:** deep persona *reasoning content* is where an optional LLM (participant) could add voice — but the realization + orchestration are sovereign; any LLM is bounded, filtered, never the decider. `EXPLICIT` (sovereignty; PersonaSwarm.blueprint §4). Formal participants layer `MISSING`.

## 15 · Events
- Emits: cse-validated, personas-activated, gap-detected/apc-invoked, swarm-formed, reasoning-cycle events, consensus/escalation, uip-packaged. `DERIVED`. No event bus. `MISSING`.

## 16 · Artifacts
- UIP (SIG-4 "Collective Intelligence"); ConstructedPersona (+ lineage) from APC. `EXPLICIT`.

## 17 · Memory
- Reads system state/history; writes persona performance/outcomes; APC links new personas to Memory. `EXPLICIT` (PersonaSwarm.blueprint §5; APC step 8).

## 18 · Regenerative Intelligence
- Persona performance feeds Cognitive Reconstitution/Metacognitive (System B, offline); APC monitoring emits governance-pending evolution candidates. `EXPLICIT` (PersonaSwarm.blueprint §6; repo `apc_lifecycle` step 10). Not in-line regeneration.

## 19 · External Interactions
- None required (sovereign realization). Optional LLM only via the LLM Interface, bounded. `EXPLICIT`.

## 20 · Execution
- None. PersonaSwarm consults and recommends; it does not act. Execution is S6. `EXPLICIT` (Walkthrough Step 9: "still, nobody has executed anything").

## 21 · Failure
- No valid CSE → refuse; uncovered mandatory expert not activatable nor APC-constructable → honest block; no consensus → escalate to user (higher authority). State Machine: S3 fail → Auto Persona Constructor engages. `EXPLICIT` (PersonaSwarm.blueprint §8; State Machine).

## 22 · Obligations
- Must validate the CSE, realize (not re-determine) its coupling, fill genuine gaps via APC, surface conflicts, require evidence-weighted consensus, sign (SIG-4), and only emit a UIP on a validated recommendation. `EXPLICIT`.

## 23 · Security
- Beneath Sovereign Defense + SRT-1; APC personas signed & SRT-1-approved before activation. `EXPLICIT` (APC).

## 24 · Provenance
- SIG-4 on the UIP; ConstructedPersona carries signature + lineage. `EXPLICIT`.

## 25 · Observability
- Quality metrics (SRT-1-monitored): Swarm Coherence, Reasoning Depth, Conflict Resolution, Synthesis Quality, Adaptation, Execution Readiness. APC: the 7 quality gates (Coverage/Accuracy/Reliability/Safety/Utility/Adaptability/Overall). `EXPLICIT` (PersonaSwarm source; repo `apc_lifecycle`).

## 26 · Relationships
- Upstream: **SeedLink (S2)** (CSE). Downstream: **ExecutionGraph (S4)** / Execution Authority (S5) via the validated UIP. Uses: **APC**, Memory, SRT-1, ACES RM/DataCraft. Moderated by: **SION** (Consultation Council). `EXPLICIT`.
- **Boundary with SeedLink (RESOLVED):** SeedLink determines/couples; PersonaSwarm realizes/orchestrates. `EXPLICIT` (Master Doc §7.4).

## 27 · Verification
- Verified (repo, this session): full S3 pipeline runs on real missions — CSE ingest/validate, activation from the real 1,067-persona bank, APC gap-fill (fit-insufficient → APC, routing fix), swarm formation, collaborative reasoning, UIP. APC lifecycle (steps 8–10 + 4-dim validation + 7 quality gates) verified. `EXPLICIT`.
- Honest gaps: (a) UIP content is composed-but-shallow (sovereign synthesis increment; still templated depth); (b) the **Consultation Council** (SION-moderated, validated-recommendation gate) is **stubbed/not built**; (c) the live-wired APC in `genesis/` is the weaker simulated one (the faithful APC is `swarm_engine`+`apc_lifecycle`, not yet swapped in). `EXPLICIT` (repo evidence).
- NOT verified as a clean `expert_runtime/` harness (harness.py + activation + consultation + methodology_runtime + synthesis + verification). `MISSING`.

## 28 · Implementation (evidence)
- **Repository:** `scia_isolated/`.
- **Mapped organ code:** `core_architecture/persona_swarm/swarm_engine.py` (`PersonaSwarmRealizationEngine`: ingest_and_validate_cse → determine_expert_types → activate_personas → analyze_gaps_and_invoke_apc → form_swarm → run_collaborative_reasoning → package_unified_intelligence, + `_compose_sovereign_deliverable`); `AutoPersonaConstructor` (steps 1–7); `core_architecture/persona_swarm/apc_lifecycle.py` (steps 8–10 + validation + 7 gates). Weaker live APC copy: `genesis/scia_genesis_engine.py`.
- **Consultation Council:** `harness/mission_traverse.py::consultation_council` is a STUB (founder call — SION re-enters at execution); the Council-with-moderator + validated-recommendation gate is not built.
- **Mapped contracts:** CSE (in) / UIP (out) dataclasses; `AutoPersonaRequest`/`SeedLinkExecutionStack` in `seedlink_selection.py` (derived path). No formal `expert_runtime` contract file. **States:** S3. **Events:** none. **Calls:** CSE → swarm pipeline → UIP.
- **Implementation status:** SUBSTANTIVE + wired (S3 runs live) — UIP depth shallow; Consultation Council unbuilt; faithful APC not swapped into the live path; clean `expert_runtime/` folder absent.
- **Constitutional-compliance status:** "No Persona No Use" (APC gap-fill) enforced & verified; consensus/escalation enforced; SIG-4 signing present; boundary with SeedLink honored.

## 29 · Unresolved
1. **CB-006 confirmation** — PersonaSwarm blueprint CONVERTED-pending; the SeedLink-boundary is affirmed by the Master Doc, so confirmation should be straightforward. `AMBIGUOUS` (creator mark).
2. **Consultation Council** — SION-moderated council + validated-recommendation gate before ExecutionGraph: `MISSING` (Walkthrough Step 10 priority seam).
3. **UIP depth** — composed but shallow; deepening persona reasoning sovereignly (optionally LLM-voiced, never LLM-decided) is real work. `DERIVED` (gap).
4. **Live APC swap** — replace the simulated `genesis/` APC with the faithful `swarm_engine`+`apc_lifecycle` path. `CONFLICTING` (two APCs).
5. **`expert_runtime` contract** + clean `expert_runtime/` harness folder — `MISSING`.

## 30 · Completion Gate
- **NOT COMPLETE.** The S3 realization pipeline (PersonaSwarm + APC gap-fill + APC lifecycle) is implemented, wired, and verified, and the SeedLink boundary is RESOLVED. Withheld on: CB-006 not yet RATIFIED; the **Consultation Council** unbuilt; UIP depth shallow; the live-APC swap (two APCs); the missing formal contract + clean harness folder. Completion withheld on those, not on the realization doctrine.
