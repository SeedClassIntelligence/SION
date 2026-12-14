# SCIA Harness Blueprint — 07 · SEEDLINK ASSEMBLY HARNESS (CANDIDATE)

> **Status: CANDIDATE.** **Law (authority):** `cognitive_blueprints/SEEDLINK.blueprint.md`
> (CB-005, **CONVERTED — PENDING FOUNDER CONFIRMATION**), consolidated by
> `../SCIA_MASTER_ARCHITECTURE.md` §6 and operationalized by
> `../SCIA_RUNTIME_WALKTHROUGH.md` Step 8. MD = law; `.webp` = ~90–95% reference;
> full-organism maps = discovery-only.
>
> **Assertion classes:** `EXPLICIT` · `DERIVED` · `AMBIGUOUS` · `MISSING` · `CONFLICTING`.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint
- Governing law: `SEEDLINK.blueprint.md` (CB-005). SeedLink = **Intelligence DNA extraction & coupling** at **S2**. `EXPLICIT` (SeedLink.blueprint §1, §7; Master Doc §6).
- "SeedLink Assembly Harness" = target packaging of the S2 organ; "Assembly" names the CoupledStack assembly step (pipeline step 8). `DERIVED`.

## 01 · Identity
- **Name:** SeedLink Assembly Harness. `DERIVED`. **Organ:** SeedLink. `EXPLICIT`.
- **Kind:** intelligence-extraction/coupling harness (S2). `EXPLICIT`. **Contract:** `seedlink` (#8) / `registry` (#7, via CSS access). `DERIVED`.
- Thesis: *selection is not enough; extraction is the goal. One engine, any source.* `EXPLICIT` (SeedLink.blueprint §1).

## 02 · Purpose
- Retrieve, decompose, extract, validate, and **couple intelligence DNA** from any human knowledge source, binding it to the correct expert-type — producing a CoupledStackEntry for realization. `EXPLICIT` (SeedLink.blueprint §1–§2; Master Doc §6.2).

## 03 · Responsibility
- **Owns (9-step pipeline):** Need Profile Reception → Knowledge Source Retrieval → DNA Decomposition → **DNA Extraction (4 organs)** → Intelligence Reconstruction → **Expert-Type Coupling** → Validation & Fit Scoring → CoupledStackEntry Creation → Handoff to PersonaSwarm. `EXPLICIT` (SeedLink.blueprint §2).
- **Owns the determination:** SeedLink decides *which* expert-types + methodologies and emits that alignment in the CSE. `EXPLICIT` (Master Doc §7.4 boundary; PersonaSwarm.blueprint §7a).
- **Does NOT own:** cognition (SeedFlow), persona activation/realization (PersonaSwarm), planning (ExecutionGraph), execution. Not a popularity selector, keyword matcher, summarizer, static lookup, persona activator, or black-box recommender. `EXPLICIT` (SeedLink.blueprint §4).

## 04 · Inputs
- From SeedFlow (S1): **Structured Need Profile + context + constraints + objectives + ERI** (Requirement Graph, confidence, readiness), signed. `EXPLICIT` (SeedLink.blueprint §5; Walkthrough Step 8).
- **Any human knowledge source:** methodologies, frameworks, documents, conversations, expert knowledge, experience, case studies, systems/processes, prior execution traces, SCM contributions, DataCraft outputs. `EXPLICIT` (SeedLink.blueprint §5; Master Doc §6.3).
- **CSS (Cognitive Skill Set) knowledge bank.** `EXPLICIT` (Walkthrough Step 8: "SeedLink now consults CSS").

## 05 · Outputs
- **CoupledStackEntry (CSE):** 4-organ intelligence DNA · expert-type coupling (+rationale) · fit score & justification · applicability map · constraints/boundaries (when NOT to use) · lineage & trace. `EXPLICIT` (SeedLink.blueprint §5; Master Doc §6.5). Handed to PersonaSwarm.
- **`AMBIGUOUS`/naming:** the Walkthrough (Step 8) calls the output **SeedLinkExecutionStack**; the blueprint calls it **CoupledStackEntry (CSE)**. Same coupling artifact under two names, or a stack that *contains* the CSE — needs reconciliation. → §29.

## 06 · Components
- Need-Profile Reception · Knowledge-Source Retrieval · DNA Decomposition Engine · **DNA Extraction (4 organs: Ontology, Epistemology, Procedure, Reflexivity)** · Intelligence Reconstruction · Expert-Type Coupling · Validation & Fit Scoring · CSE Assembly · Handoff. `EXPLICIT` (SeedLink.blueprint §2–§3).

## 07 · Cross-Harness Systems
- **CSS/knowledge bank** (source) · **SRT-1** (monitors fidelity/drift) · **Seed Signature** (SIG-3 "DNA Extracted") · **Memory** (stores extracted DNA/outcomes; supplies history) · **ACES RM/DataCraft** (consume extracted DNA; supply approved indexed assets back). `EXPLICIT` (SeedLink.blueprint §6; Harness Section Map SIG-3).

## 08 · Processing
- Receive Need Profile → retrieve candidate knowledge sources → decompose → extract the 4 DNA organs → reconstruct unified DNA → couple to expert-type(s) → validate & fit-score (anti-correlation applied) → assemble CSE → sign (SIG-3) → hand to PersonaSwarm. **No execution; no personas speak — only coupling.** `EXPLICIT` (SeedLink.blueprint §2; Walkthrough Step 8).

## 09 · Contracts
- Consumes the `seedflow` contract (ERI/Structured Need Profile). Produces the `seedlink` contract (CSE) → PersonaSwarm. `EXPLICIT` (artifacts exist) / `DERIVED` (formal `contracts/` layer MISSING).

## 10 · State
- **Owns:** per-mission extraction/coupling state (candidate sources, extracted DNA, coupling, fit) until the CSE is assembled. `EXPLICIT` (repo: `SeedLinkDnaEngine`). Does NOT own sequencing or downstream state. `EXPLICIT`.

## 11 · Authority
- Authority to **refuse coupling below the fit threshold** ("fit below threshold = do not use") and to apply **anti-correlation** (reveal when a source should NOT be used). `EXPLICIT` (SeedLink.blueprint §8). No execution authority.

## 12 · Governance
- Enforcement rules (all `EXPLICIT`, SeedLink.blueprint §8): no CSE without 4-organ DNA extraction · no persona activated without a valid CSE · no fragment used without validation/scoring · all extractions traceable/signable · fit below threshold = do not use · boundaries respected · anti-correlation applied · SRT-1 monitors.

## 13 · Capabilities
- Retrieve, decompose, extract DNA, reconstruct, couple to expert-type, fit-score, assemble CSE. `EXPLICIT`. NOT: activate personas, plan, execute, or select by keyword/popularity. `EXPLICIT`.

## 14 · Participants
- Sovereign — no participant/LLM required for coupling; any LLM is optional and never the coupler. `EXPLICIT` (sovereignty; SeedLink.blueprint §4 "not a black-box recommender"). Participants layer `MISSING`/not applicable.

## 15 · Events
- Emits: source-retrieved, DNA-extracted, coupled, fit-scored, CSE-assembled, handed-off. `DERIVED`. No event bus. `MISSING`.

## 16 · Artifacts
- CoupledStackEntry (CSE), signed SIG-3 ("DNA Package / DOPMR"). `EXPLICIT`.

## 17 · Memory
- Reads history/patterns; writes extracted DNA/outcomes to Memory. `EXPLICIT` (SeedLink.blueprint §6).

## 18 · Regenerative Intelligence
- SeedLink's extracted DNA is *consumed by* ACES RM/DataCraft (System B) and receives approved indexed assets back — but SeedLink itself does not regenerate. `EXPLICIT` (SeedLink.blueprint §6; Master Doc §15.5 "route back through DNA extraction").

## 19 · External Interactions
- May extract from external knowledge sources (documents, data) as *sources*, but does not call external models to do the coupling. `EXPLICIT`.

## 20 · Execution
- None. SeedLink couples; it does not act. `EXPLICIT` (Walkthrough Step 8 "no execution occurs").

## 21 · Failure
- No valid source / zero-fidelity DNA / fit below threshold / anti-correlation veto → honest refusal (do-not-use), surfaced not forced. State Machine: S2 fail → return to S1 or escalate to S3. `EXPLICIT` (SeedLink.blueprint §8; State Machine).

## 22 · Obligations
- Must extract 4-organ DNA before any CSE; must validate/score and apply anti-correlation; must sign (SIG-3) and preserve lineage; must not hand a persona a shallow label. `EXPLICIT` (SeedLink.blueprint §8; Master Doc §6.6).

## 23 · Security
- Beneath Sovereign Defense + SRT-1 monitoring; all extractions signable/traceable. `EXPLICIT`.

## 24 · Provenance
- SIG-3 on the CSE; full lineage & trace (source → extraction → coupling → validation) in the CSE. `EXPLICIT` (SeedLink.blueprint §5).

## 25 · Observability
- Quality metrics (SRT-1-monitored): DNA Fidelity, Expert-Type Fit, Applicability Confidence, Boundary Integrity. `EXPLICIT` (SeedLink.blueprint §8).

## 26 · Relationships
- Upstream: **SeedFlow (S1)** (ERI). Downstream: **PersonaSwarm (S3)** (CSE). Also: SION (mission intent), Memory, SRT-1, ACES RM/DataCraft. `EXPLICIT`.
- **Boundary with PersonaSwarm (RESOLVED):** SeedLink **determines/couples**; PersonaSwarm **realizes/orchestrates** — PersonaSwarm consumes the coupling, does not re-determine it. `EXPLICIT` (Master Doc §6.6, §7.4; PersonaSwarm.blueprint §7a proposed boundary now affirmed by Master Doc).

## 27 · Verification
- Verified (repo, this session): the 9-step `SeedLinkDnaEngine` runs end-to-end on real missions (real CSS coupling + semantic selection + 0.75 fit bar + anti-correlation veto), producing a real CSE handed to PersonaSwarm. `EXPLICIT`.
- Honest gap: coupling/fit still rest on lexical+semantic matching over shallow fields, not the deep 14-point profiles / DNA organs (which exist but aren't wired into selection); `module_alignment` populated 482/517, `compatible_expert_types`/`problem_types` empty. `EXPLICIT` (repo evidence).
- NOT verified as a clean `seedlink/` harness (harness.py + candidate_filter + semantic_alignment + compatibility + selector + assembler). `MISSING`.

## 28 · Implementation (evidence)
- **Repository:** `scia_isolated/`.
- **Mapped organ code:** `core_architecture/seedlink/dna_engine.py` (`SeedLinkDnaEngine`: receive_need_profile → retrieve_knowledge_sources → decompose_and_extract → couple_expert_type → validate_and_score_fit → create_coupled_stack_entry → handoff_to_persona_swarm); `core_architecture/seedlink/dna.py` (CSE + 4-organ DNA + fit).
- **Derived-additive (OFF the live path, NOT in the blueprint):** `core_architecture/seedlink/modules/` (module-first router) + `seedlink_selection.py` (`SeedLinkModuleSelector`) + `universal_module_standard/`. Preserved but not the authoritative extraction+coupling doctrine (SeedLink.blueprint §9). `EXPLICIT`.
- **CSS bank:** `intelligence_banks/cognitive_skills/registry/css_registry.py` (+ `semantic_index.py`). 510 methodologies / 1,067 personas / 14-point profiles.
- **Mapped contracts:** CSE dataclass (no formal `seedlink` contract file). **States:** S2. **Events:** none. **Calls:** ERI → dna_engine 9-step → CSE → PersonaSwarm.
- **Implementation status:** SUBSTANTIVE + wired (S2 runs live); coupling depth shallow (see §27); clean `seedlink/` harness folder absent; a parallel derived module-router exists off-path.
- **Constitutional-compliance status:** 4-organ extraction + fit-threshold + anti-correlation present and verified; "no persona from shallow labels" honored via the CSE handoff.

## 29 · Unresolved
1. **Output naming:** `CoupledStackEntry (CSE)` (blueprint) vs `SeedLinkExecutionStack` (Walkthrough Step 8) — same artifact, or stack-contains-CSE? `AMBIGUOUS`.
2. **Module-first router** (`modules/`, `seedlink_selection.py`, `universal_module_standard/`) — derived-additive, off-path per the blueprint; keep, retire, or ratify as SeedLink's narrowing layer? `AMBIGUOUS` (creator call).
3. **Coupling depth / 14-point profiles** — selection matches shallow fields, not the deep profiles; `compatible_expert_types`/`problem_types` empty across 517. Wiring the deep intelligence into coupling is sovereign work. `DERIVED` (gap).
4. **`seedlink` contract** as a formal typed contract — `MISSING`.
5. **Clean `seedlink/` harness folder** — `MISSING`.
6. **CB-005 confirmation** — SeedLink blueprint still CONVERTED-pending; creator confirmation moves it to RATIFIED.

## 30 · Completion Gate
- **NOT COMPLETE.** The extraction+coupling doctrine and the S2 pipeline are implemented, wired, and verified, and the PersonaSwarm boundary is now RESOLVED. Withheld on: CB-005 not yet RATIFIED; the CSE/SeedLinkExecutionStack naming reconciliation; the module-router disposition; the coupling-depth gap (deep profiles unwired); the missing formal `seedlink` contract and clean harness folder. Completion withheld on those, not on doctrine.
