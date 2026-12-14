# LLM Interface — Agnostic Intelligence Layer

"Bridge to external LLMs — organs, not the brain." "LLMs are our eyes, ears, and voice. SCIA is the brain, body, and soul. LLMs are external organisms in our ecosystem — connected, governed, and purposeful."

**Core doctrine:** LLM is an external organ, not the brain; SCIA decides what to ask, what to accept, and what to do; all I/O is structured, filtered, validated, and aligned to Seed Signature & SRT1; one of many organisms in our ecosystem.

**What it is:** "the controlled bridge between SCIA and external LLM organisms. It structures all communication, enforces policies, validates responses, and ensures outputs are refined into SCIA's intelligence framework before being used."

**Core principles:** LLM is a Tool, Not the Thinker (SCIA owns intent/reasoning/decisions/execution); Structured In, Structured Out (no raw data in, no raw output out); Verify Before You Trust (everything validated against SRT1/Seed Signature/truth); Ecosystem, Not Dependency (LLM is one organism among many); Agnostic & Replaceable (model-agnostic, swap/add/remove without lock-in).

**Two modes:**
1. **Overlay Mode (default)** — SCIA orchestrates and wraps an external LLM; full control, full filtering, full alignment.
2. **Native SCIA Mode** — SCIA operates independently; LLM is optional, invoked only when needed (e.g. internal execution, synthetic reasoning, tools).

**LLM is NOT the brain:** does not own goals, does not decide, does not remember long-term, does not act, does not evolve SCIA, does not override SCIA, does not bypass SRT1.

## Interface flow — 9 steps

1. **User/System Input** — raw input, goals, context, constraints
2. **SION** — understands intent, extracts meaning, establishes mission
3. **SeedFlow (P1–P3)** — structures, filters, prepares optimal prompt package
4. **LLM Interface Gate** — applies policies, routes to selected LLM organism
5. **LLM Organism (external)** — processes request, provides response
6. **Return Filter** — validates, sanitizes, checks alignment, detects risks
7. **SeedFlow (P3)** — refines output, ensures structure, maps to SCIA format
8. **SCIA Organs** — routes to Memory, Execution, PersonaSwarm, SeedLink, or other
9. **Learn & Evolve** — outcomes feed Cognitive Reconstitution for continuous growth

## Deep dive — 7 internal stages

1. **Input Adaptation** — normalize input, detect intent type, apply context window, enforce constraints, remove noise & risk, create structured packet
2. **Prompt Engine** — optimized for model, inject system context, include guardrails, enforce output schema, attach verification hooks, token & cost awareness
3. **LLM Routing Layer** — select best-fit LLM, load balance, health & latency check, cost/capability match, fallback strategy, multi-LLM orchestration
4. **LLM Organism (external)** — provider-agnostic, multiple models, one of many organs, executes prompt, returns raw response, **no memory of SCIA**
5. **Return Filter & Validation** — strip unsafe content, validate truth (SRT1), check schema, detect hallucination, score confidence, enforce policies
6. **Output Refinement** — re-structure output, map to SCIA models, add metadata, link to lineage, prepare for routing, ensure actionability
7. **Internal Routing** — Memory System, Execution System, PersonaSwarm, SeedLink (DNA), Cognitive Reconstitution, External Tools

## Interface guardrails (SRT1-aligned) — eight gates
Truthfulness Gate, Safety Gate, Coherence Gate, Relevance Gate, Boundary Gate, Provenance Gate, Policy Gate, Integrity Gate — must align with truth/be safe & ethical/be logical & consistent/be applicable & useful/respect scope & limits/have lineage & traceability/comply with all SCIA rules/not corrupt or bypass system.

## What SCIA provides to the LLM (context package)
Mission & Goals, Current Context & State, Constraints & Policies, Available Tools & Capabilities, Output Schema & Format, Examples & Patterns, Memory References.

## LLM organism ecosystem (providers)
OpenAI (GPT Series), Anthropic (Claude Series), Google (Gemini Series), Meta (Llama Series), Mistral (Mixtral Series), Cohere, xAI (Grok Series), Local/Private Models, Custom Fine-Tuned Models, Future Organisms. "All treated equally. All governed by SCIA."

## Integrations

`SION → SeedFlow → LLM Interface → Memory, Execution` (solid flow), plus dashed connections from LLM Interface to `PersonaSwarm`, `SeedLink (DNA)`, and `Cognitive Reconstitution`.

## Interface capabilities
Model agnostic, Multi-model orchestration, Streaming & batch, Function/tool calling, Vision/audio/multi-modal, Long-context handling, Cost/latency/quality control, Security & privacy enforcement, Audit/logging & lineage, Real-time health monitoring.

## Metrics
Response Quality Score, Truth Alignment Score, Hallucination Risk Score, Relevance Score, Coherence Score, Latency Score, Cost Efficiency Score, Overall Interface Score (0–100).

## Failover & resilience
Auto-retry with backoff, Alternate model fallback, Degraded mode operations, Circuit breaker protection, Local model fallback, Graceful degradation.

## Outputs
Validated & structured intelligence, Actionable insights & recommendations, Code/content/artifacts, Analysis/reasoning/synthesis, Answers/summaries/strategies, Prepared data for execution.

## Doctrine
"LLM gives us vision. LLM gives us voice. SCIA gives us mind. SCIA gives us will. SCIA gives us action. Together, we are an unstoppable organism." "LLMs are organs. SCIA is the organism. We direct. We verify. We evolve. We win."

**Bottom footer icons (6):** Sovereign Intelligence, Verifiable Truth, Continuous Growth, Agnostic Freedom, Ecosystem Power, Infinite Potential.

## VERBATIM AUDIT (2026-07-03)

Re-checked directly against the source image (two independent passes, consistent). 34 elements checked, 34 present, 0 missing: (1) **LLM Organism Ecosystem** provider list now includes "Series" for all 5 named providers (OpenAI GPT Series, Anthropic Claude Series, Google Gemini Series, Meta Llama Series, Mistral Mixtral Series); (2) the **"Integrations"** box/diagram is now a dedicated section; (3) the bottom footer's 6 icon labels are now transcribed under Doctrine. Full detail: `constitution/BLUEPRINT_VERBATIM_AUDIT.md`.

## Reconciliation notes
This organ's code currently spans two folders: `interfaces/` (this one — `llm_interface.py`, `cross_platform_deployment.py`, `universal_natural_interface.py`) and `llm_substrate/` (`natural_conversation_interface.py`, `universal_llm_interface.py`). Per the Master Architecture Audit, `interfaces.llm_interface`/`genesis.AutoPersonaConstructor` are live (called via `sion_orchestrator.py`/`stage_augmenter.py`), but `llm_substrate/` is entirely orphaned. Neither has been checked against this blueprint's specific 7-stage deep-dive structure, the 8 guardrail gates, or the two-mode (Overlay/Native) framing. `MockLLMInterface` in the test suite only fakes the external LLM boundary — worth checking it actually exercises the Return Filter & Validation stage's SRT1/hallucination/schema checks, not just a stub response.

## KNOWLEDGE ACCESS LAYER (KAL) — formalized (2026-07-08, founder LLM Usage Framework)

The founder supplied the full **SCIA LLM Usage Framework**, which names the **Knowledge Access Layer (KAL)** as "the official control layer for LLM usage" — the single gateway through which personas/organs reach outside knowledge (CSS registry, files, vector db, documents, web, LLMs, government/enterprise sources, domain APIs) WITHOUT any external model gaining authority over SCIA. This resolves the long-flagged "External Knowledge Interface" box (`constitution/SYSTEM_WIDE_MAPS_FULL.md`: Provider-Agnostic Connection · Model Abstraction Layer · Knowledge Access External · "Not Sovereign. Not Authoritative.") — that box IS KAL.

**Built (additive, standalone):**
- `interfaces/kal_data.py` — `KnowledgeSource` (9, verbatim from the framework), `LLMTask` (only inform/explain/retrieve/draft/summarize — no decide/authorize/execute/select task exists to request), `RiskLevel`, `PersonaKnowledgeProfile` (verbatim field set: allowed_sources/denied_sources/allowed_llm_tasks/max_risk_level/citation_required/validation_required/escalation_rules), `KnowledgeRequest`, `ValidatedKnowledgeResponse` (`authority` invariant = "informational"), typed `KALRefusal` exceptions.
- `interfaces/knowledge_access_layer.py` — `KnowledgeAccessLayer` gateway enforcing, per request: authorization → persona permission (profile registered, source allowed/not denied, LLM task allowed, risk within ceiling) → source scope (connector registered) → response validation (content, citation-if-required, confidence) → **no raw authority transfer** (response is always informational). `KnowledgeSourceConnector` ABC; `CSSRegistryConnector` (sovereign, read-only, live — KAL never mutates CSS); `LLMSourceConnector` (dormant slot wrapping the existing `LLMOrganismConnector`, unregistered by default).
- `interfaces/persona_knowledge_profiles.py` — sovereign default profile derivation from bank data (`default_profile_for`, `allow_llm=False` by default), so the framework's "every persona should have a knowledge profile" is satisfiable without hand-authoring 1,069.

**Reuses, does not duplicate:** the existing LLM Interface boundary (`LLMOrganismConnector`, `CallerAuthorization`, the guardrail gates) is the substrate KAL sits on; KAL is the persona-scoped access-control layer above it.

**Founder posture honored (2026-07-08):** the LLM/web/db sources are registered-CAPABLE-but-dormant. The LLM placements discussed earlier (SeedLink semantic retrieval, SeedFlow expansion, SION communication) are deliberately NOT wired into the live selection/retrieval pipeline — they stay parked as a future fallback "in case what we're doing doesn't work." KAL is the ready gateway; the module system remains fully sovereign. Verified: `tests/test_knowledge_access_layer.py` (6/6) proves an unprofiled persona is refused, sovereign CSS knowledge flows with real citations and no LLM, denied/unauthorized/over-risk requests refuse, the LLM source is parked by default, and even the opt-in LLM path returns only `authority="informational"` and is task-bounded. 50/50 tests pass repo-wide.

**Cross-reference of prior session work against the framework (2026-07-08):** ALIGNED — sovereign-first/replaceable posture, module-first routing (LLM does not select), SRT1/Sovereign Defense (LLM may not bypass), SCION executor (LLM may not execute). ONE CONTRADICTION FLAGGED, deliberately left per founder direction — `intelligence_banks/cognitive_skills/registry/semantic_index.py`'s neural backend hard-codes `fastembed`/`BAAI` (violates "SCIA talks to the adapter; does not hard-code a provider"); it is dormant (HF blocked in this env; LSA always runs) and the founder said to keep ignoring the LLM placements for now, so it is recorded here as a known item to route through KAL/an adapter WHEN the LLM fallback is activated, not fixed in this pass. STILL OPEN (framework, not yet built): the full `LLMProviderAdapter` field set (capabilities/context_window/cost_profile/safety_profile/domain_strengths/local_or_cloud) beyond the existing thinner connector.
