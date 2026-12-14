# SCIA Harness Blueprint — 06 · CSS REGISTRY HARNESS (CANDIDATE — KNOWLEDGE SOURCE)

> **Status: CANDIDATE (knowledge-source access harness).** **Law (authority):**
> `../SCIA_MASTER_ARCHITECTURE.md` §6.3 (SeedLink's source scope: "methodologies;
> frameworks; documents; … case studies; systems and processes") + §6 (SeedLink
> extracts DNA *from* sources) and `cognitive_blueprints/SEEDLINK.blueprint.md`
> (CB-005) §5 ("CSS knowledge bank" as a source), operationalized by
> `../SCIA_RUNTIME_WALKTHROUGH.md` Step 8 ("SeedLink now consults CSS").
> The CSS Registry is a **source the SeedLink harness reads**, not a cognition
> organ. MD = law; `.webp` = ~90–95% reference; full-organism maps = discovery-only.
>
> **Assertion classes:** `EXPLICIT` · `DERIVED` · `AMBIGUOUS` · `MISSING` · `CONFLICTING`.
>
> **CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## 00 · Blueprint
- No organ blueprint owns the CSS Registry as an organ; it is named as a **source** SeedLink consults (SeedLink.blueprint §5; Walkthrough Step 8). `EXPLICIT`.
- "CSS Registry Harness" (#6) = the loading, indexing, and query surface over the **Cognitive Skill Set** banks (methodologies, experts, personas, contracts). `DERIVED`.

## 01 · Identity
- **Name:** CSS Registry Harness. `DERIVED`. **Component:** Cognitive Skill Set registry. `EXPLICIT` (repo).
- **Kind:** knowledge-bank access + indexing harness. `DERIVED`. **Contract:** `registry` (#7). `DERIVED`.
- Thesis: *SeedLink extracts DNA from real sources; the CSS Registry is the sovereign, on-disk source of those sources — never the extractor, never the coupler.* `EXPLICIT` (SeedLink.blueprint §1, §4).

## 02 · Purpose
- Load, index, and expose the intelligence banks so SeedLink (S2) can retrieve candidate knowledge sources for DNA extraction, and so PersonaSwarm (S3) can resolve persona records. `EXPLICIT` (Walkthrough Step 8; repo `css_registry.py`).

## 03 · Responsibility
- **Owns:** parsing skill files into `SkillRecord`s; indexing by id/domain/industry/trigger; **retrieval + candidate scoring** (`find_methodologies`, `find_personas`, `score_methodology_for_intent`, `score_persona_for_intent`, `select_methodologies_by_intent`, `select_personas_by_intent`); optional **semantic blend** via attached `SemanticIndex`; deterministic **`execute_methodology`** thought-step runner. `EXPLICIT` (`css_registry.py`).
- **Does NOT own:** DNA extraction, expert-type coupling, or fit-threshold authority (all SeedLink's, S2); persona activation/realization (PersonaSwarm); planning; execution. `EXPLICIT` (SeedLink.blueprint §4 boundary).

## 04 · Inputs
- On-disk banks: `methodology_registry.json` (511), `expert_registry.json` (1069), `contract_registry.json` (3), `master_registry.json` (stats/pipeline), plus skill markdown parsed into `SkillRecord`s. `EXPLICIT` (repo).
- Query surface: intent/request text, domain, industry, activation trigger, skill id. `EXPLICIT`.

## 05 · Outputs
- `SkillRecord`s (methodology/persona) + intent-fit scores + ranked candidate lists + (via `execute_methodology`) a deterministic thought-step result dict. `EXPLICIT`.
- **`AMBIGUOUS`/count drift:** `master_registry.json` reports 511 methodologies / 1069 experts+personas / 3 contracts; prior session working numbers were 510 / 1067 and 14-point profiles across 517 entries. Reconcile the authoritative counts. → §29.

## 06 · Components
- `CSSRegistry` (loader/index/query/scoring/execution) · `SkillRecord` (with `cognitive_contract`) · `SemanticIndex` (LSA/neural meaning-space, `attach_semantic_index`) · the JSON registries + master/contract manifests. `EXPLICIT`.

## 07 · Cross-Harness Systems
- **SeedLink (S2)** — primary consumer (retrieval for extraction) · **PersonaSwarm (S3)** — persona-record resolution · **SRT-1** — may monitor selection fidelity · **ACES RM/DataCraft** — write approved/indexed assets back into the banks. `EXPLICIT`/`DERIVED`.

## 08 · Processing
- `load()` parses + indexes banks → queries (`find_*` / `select_*_by_intent`) score candidates (lexical + optional semantic blend when a `SemanticIndex` is attached) → SeedLink consumes the candidates for DNA extraction. `execute_methodology` runs a methodology's thought-steps deterministically when invoked. `EXPLICIT`.

## 09 · Contracts
- Produces the `registry` contract (SkillRecord + scored candidates) consumed by SeedLink. Formal typed `contracts/` layer `MISSING`; `contract_registry.json` holds only 3 SRT-1 contracts (Repo Sandbox / ChangeProposal / FileCell), unrelated to the seam contracts. `EXPLICIT`/`MISSING`.

## 10 · State
- **Owns:** the loaded in-memory index (by id/domain/industry/trigger) for the process lifetime; the banks on disk are the durable state. `EXPLICIT`. Owns no per-mission runtime state. `EXPLICIT`.

## 11 · Authority
- No mission, coupling, or execution authority. It surfaces candidates and scores; **SeedLink** owns the fit-threshold and coupling decision. `EXPLICIT` (SeedLink.blueprint §4, §8). The registry must not be mistaken for the selector-of-record.

## 12 · Governance
- Rules (`EXPLICIT`/`DERIVED`): banks are read-only to the runtime except via the sanctioned regeneration writeback (System B); selection scoring must be honest (no popularity/keyword shortcut substituting for SeedLink's real coupling — SeedLink.blueprint §4); SRT-1 may monitor. Sovereign — no LLM required to load, index, score, or execute.

## 13 · Capabilities
- Load/parse/index; retrieve by id/domain/industry/trigger; score methodology/persona vs intent; blend semantic similarity; deterministic methodology execution + chaining. `EXPLICIT`. NOT: extract DNA, couple expert-types, activate personas, plan, or execute real-world actions. `EXPLICIT`.

## 14 · Participants
- Sovereign — load/index/score/execute run with no LLM; `SemanticIndex` uses local LSA/neural embeddings, not an external provider. `EXPLICIT`. Participants layer `MISSING`/not applicable.

## 15 · Events
- Emits: loaded, indexed, candidates-scored, methodology-executed. `DERIVED`. No event bus. `MISSING`.

## 16 · Artifacts
- `SkillRecord`s, scored candidate lists, methodology-execution result dicts. `EXPLICIT`. In the runtime, a candidate selection is persisted downstream as `ArtifactKind.METHODOLOGY_SELECTION` by SeedLink, not by the registry. `EXPLICIT`.

## 17 · Memory
- The banks *are* long-term knowledge storage; regeneration (System B) writes approved/indexed assets back. The registry reads; it does not itself keep per-mission memory. `EXPLICIT`/`DERIVED`.

## 18 · Regenerative Intelligence
- **Sink + source for System B:** ACES RM/DataCraft refine/expand and index new intelligence back into these banks; the registry then serves the enriched banks to SeedLink. `DERIVED` (Master Doc §15; SeedLink.blueprint §6).

## 19 · External Interactions
- None at runtime — banks are on-disk and sovereign. Bank *authoring/expansion* is an offline System-B concern. `EXPLICIT`.

## 20 · Execution
- Only deterministic methodology thought-step execution (`execute_methodology`), which is cognition-support, **not** real-world action. `EXPLICIT`. No world actions.

## 21 · Failure
- Bank missing/unparseable / no candidate above score / semantic index unavailable → return empty/degraded honestly (no fabricated candidate); SeedLink then refuses or escalates (S2 fail). `EXPLICIT`/`DERIVED`.

## 22 · Obligations
- Must load banks truthfully; must score without popularity/keyword shortcutting SeedLink's coupling; must keep counts/stats accurate to the banks; must serve regenerated assets after writeback. `EXPLICIT`/`DERIVED`.

## 23 · Security
- Read-mostly on-disk banks beneath Governance/Sovereign Defense; writeback path (System B) is the guarded surface. `DERIVED`.

## 24 · Provenance
- Each `SkillRecord` carries its source fields + `cognitive_contract`; regenerated assets should carry lineage on writeback. `EXPLICIT` (record) / `DERIVED` (writeback lineage).

## 25 · Observability
- `total_count`, `methodology_count`, `persona_count`, domains/industries, phase distribution (SF1 165 / SF2 219 / SF3 127 per master_registry). `EXPLICIT`.

## 26 · Relationships
- Primary consumer: **SeedLink (S2)**. Also: **PersonaSwarm (S3)** (persona records), **System B / ACES RM+DataCraft** (writeback), **SRT-1** (monitoring). Not upstream/downstream in the S-state line — it is a *lateral source*. `EXPLICIT`.

## 27 · Verification
- Verified (repo, prior session): `CSSRegistry` loads the banks and `score_methodology_for_intent` / `select_*_by_intent` run against real records; `SemanticIndex` attaches and blends; `execute_methodology` runs thought-steps. `EXPLICIT`.
- Honest gap: selection rests on shallow fields + lexical/semantic match, **not** the deep 14-point profiles — `compatible_expert_types`/`problem_types` empty across ~517 entries while `module_alignment` is populated 482/517. The deep intelligence exists but is **unwired** into scoring. `EXPLICIT` (repo evidence). This is the same coupling-depth gap flagged in HARNESS_07 §27.

## 28 · Implementation (evidence)
- **Repository:** `scia_isolated/`.
- **Mapped code:** `intelligence_banks/cognitive_skills/registry/css_registry.py` (`CSSRegistry`, `SkillRecord`, `_parse_skill_file`, `find_methodologies`/`find_personas`, `score_methodology_for_intent`/`score_persona_for_intent`, `select_methodologies_by_intent`/`select_personas_by_intent`, `execute_methodology`/`execute_methodology_chain`, `get_css_registry`), `semantic_index.py` (`SemanticIndex`: LSA/neural embed, `similarity`, `determine_domains`, `search`).
- **Banks:** `methodology_registry.json` (511), `expert_registry.json` (1069), `contract_registry.json` (3 SRT-1 contracts), `master_registry.json` (v2.0.0 stats + 7-stage pipeline + SF phase distribution).
- **Contracts:** `registry` realized as return types; no formal typed layer. **States:** lateral to S0–S10. **Events:** none. **Calls:** load → index → find/select/score → (SeedLink consumes) / execute_methodology.
- **Implementation status:** SUBSTANTIVE + wired (SeedLink consults it live); scoring depth shallow (14-point profiles unwired).
- **Constitutional-compliance status:** serves as a sovereign source; honors "not a keyword matcher" only partially until deep profiles are wired into scoring.

## 29 · Unresolved
1. **Deep-profile wiring** — 14-point MethodologyProfile (`compatible_expert_types`/`problem_types` empty) must feed scoring so selection uses the built intelligence, not shallow fields. `DERIVED` (gap; sovereign work). Shared with HARNESS_07 §29.3.
2. **Count reconciliation** — 511/1069/3 (master_registry) vs 510/1067 and 517-profile working numbers; establish the authoritative counts. `AMBIGUOUS`.
3. **`registry` contract** as a formal typed contract — `MISSING`.
4. **Writeback lineage** — confirm System-B regeneration attaches provenance when indexing assets back into the banks. `DERIVED`.
5. **Is the CSS Registry a numbered harness or a source under SeedLink?** — the MD frames it as a *source*; #6 as a standalone harness is an engineering-tree convenience. `AMBIGUOUS` (creator call).

## 30 · Completion Gate
- **NOT COMPLETE.** The registry loads real banks, scores candidates, blends semantics, and runs deterministic methodologies, and SeedLink consults it live. Withheld on: the deep-profile wiring gap (selection not yet using the 14-point intelligence), count reconciliation, the missing formal `registry` contract, writeback-lineage confirmation, and the creator's call on harness-vs-source status.
