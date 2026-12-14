# DataCraft — Synthetic Data & Scenario Generation Engine (deep blueprint)

"The metabolic engine of SCIA." DataCraft creates high-quality synthetic data and scenarios to train, test, and evolve the system — the second half of the ACES RM + DataCraft pipeline (see `scia_isolated/aces_rm/CLAUDE.md` for shared principles, pipeline, and input sources).

## What DataCraft creates
Synthetic Datasets (realistic, structured data), Case Studies & Scenarios (real-world-like situations), Question Sets (for testing and training), Edge Cases (rare/extreme/boundary cases), Contradictions & Conflicts (for robustness testing), Perturbations & Environments (for reasoning and execution).

## Generation methods
Pattern Modeling (learn patterns from real data), Combinatorial Generation (mix and recombine elements), Constraint-Guided Creation (ensure logical and realistic outputs), Adversarial Generation (create difficult or deceptive cases), Stochastic Variation (introduce controlled randomness).

## Quality controls
Realism Score (how real does it feel?), Diversity Score (how different is it?), Utility Score (how useful is it?), Difficulty Score (how challenging is it?), Novelty Score (how new is it?).

## Output examples
10K synthetic customer cases, 5K technical failure scenarios, Q&A sets for expert testing, multi-turn dialog simulations, adversarial edge cases, time-series synthetic data, decision trees & game states.

## Safeguards
No PII unless authorized, bias detection and mitigation, adversarial misuse detection, ethical generation enforced, rate limits and resource control, audit trails for all generations, revocable and updatable outputs.

## Quality Gates (SRT1 Aligned)

Shared by ACES RM and DataCraft — sits between the two panels in the source blueprint (`constitution/blueprints/ACES RM AND DATACRAFT.webp`) and applies to the combined pipeline's output before it is accepted:
- **Truthfulness Gate** — Must align with truth.
- **Relevance Gate** — Must be applicable.
- **Coherence Gate** — Must be logically consistent.
- **Safety Gate** — Must be safe and ethical.
- **SRT1 Compliance Gate** — Must pass all SRT1 rules.
- **Provenance Gate** — Must have lineage.

## Position in the shared pipeline
Step 5 of ACES RM's 8-step pipeline: Ingest → Normalize & Structure → Analyze & Refine → Expand & Enrich → **Synthetic Generation (DataCraft)** → Validate & Score → Store & Index → Refeed & Evolve.

## Integrations
Same as ACES RM: SeedLink, Memory System, PersonaSwarm, Execution System, SRT1 Enforcement, SCM.

## Doctrine
"We refine. We expand. We regenerate. We create the fuel that powers evolution."

## VERBATIM AUDIT (2026-07-03)

Original pass: re-checked directly against the source image (DataCraft's own panel of `ACES RM AND DATACRAFT.webp`). 32/32 elements present in this file's own content — fully verbatim. One shared cross-reference gap was found and has since been fixed: the **"Quality Gates (SRT1 Aligned)"** box (6 items, not 7 as originally miscounted: Truthfulness/Relevance/Coherence/Safety/SRT1 Compliance/Provenance Gates) sits between the ACES RM and DataCraft panels in the source image and applies to the combined pipeline output — it has been added, with identical wording, to both this file and `aces_rm/CLAUDE.md`. Full detail: `constitution/BLUEPRINT_VERBATIM_AUDIT.md`.

## Reconciliation notes
Per the Master Architecture Audit, `datacraft/cross_source_synthesis.py` (1290 lines) cannot import (`ModuleNotFoundError`), and this module is tested only in isolation, never wired into `mission_runner.py`'s live path. The audit's doctrine framing ("creative expansion engine generating candidate assets, not a validation engine") remains consistent with this deep blueprint. None of the 5 generation methods, quality control scores, or safeguards above are implemented as such in current code.
