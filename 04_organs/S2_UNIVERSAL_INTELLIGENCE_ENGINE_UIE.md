# Universal Intelligence Engine (UIE) — Universal Intelligence Inheritance & Regeneration Architecture

**Source of truth:** `scia_isolated/constitution/blueprints/UNIVERSAL INTELLIGENCE ENGINE (UIE).webp`.
This CLAUDE.md is orientation for the code in this folder, not a
replacement for the blueprint image or the Constitution (see repo-root
`CLAUDE.md`'s authority ordering).

**Architecture position:** an SRT-1 component, Signature: Sig-3
Intelligence Engine. Per the blueprint's own "SCIA System Integration"
panel: SeedFlow is UIE's Core Runtime, **SeedLink is UIE's Connector (not
the extraction engine itself)**, PersonaSwarm is UIE's Intelligence
Network, SRT-1 is UIE's Orchestrator.

## What's implemented here

`dna.py` — pure dataclasses, stdlib only, field names matching the
blueprint's stage-output labels exactly (`CognitiveDNA`, `CulturalProfile`,
`QualityProfile`, `SynthesizedIntelligence`, `ValidationResult`,
`IntelligenceModule`, `IntelligenceLibrary`, `AttributionChain`,
`DeployableAsset`), plus `IntelligenceSource` for the Source Intake Layer.

`engine.py` — `UniversalIntelligenceEngine`, implementing all 8 blueprint
pipeline stages as real deterministic heuristics (regex/keyword/frequency
analysis over actual text — same technique family as
`core_architecture/seedlink/dna_engine.py`), plus the Source Intake Layer
and the Feedback & Evolution Loop (`reingest_and_enrich`). Named exception
classes enforce the blueprint's structural rules (see engine.py's module
docstring for the full list). `run()` is the pipeline convenience method.

Standalone / self-contained: no `harness/` imports, no import dependency
on `core_architecture/seedlink/`. Not wired into the live pipeline — same
posture as the SION/SeedFlow/SeedLink rebuilds elsewhere in
`core_architecture/`.

## Reconciliation — why this is a rebuild, not a promotion

See `engine.py`'s module docstring for the full account. Summary: the
archived proof-of-concept at
`scia_isolated/_archive/universal_intelligence_ingestion_poc/` has real,
working code for exactly 2 of the blueprint's 8 stages (Stage 1 ingestion,
Stage 4 synthesis), with a heavy external-dependency footprint (spaCy,
NLTK, scikit-learn, transformers, BeautifulSoup, requests) inconsistent
with every other rebuilt organ in this directory. This folder implements
all 8 stages, stdlib-only, verified end-to-end. The archive is left
untouched, non-destructively, with a pointer back to here.

## Relationship to SeedLink — documented, not wired

`core_architecture/seedlink/dna.py`'s module docstring and
`core_architecture/seedlink/CLAUDE.md` (reconciliation note 2) both flag
the same open question from the other side: SeedLink's 4-organ DNA
extraction (Ontology/Epistemology/Procedure/Reflexivity) may actually
belong here, in UIE, with SeedLink calling into it as a connector. That
question is **not resolved** by this build. Per this task's hard
constraints, no live import dependency exists between the two organs in
either direction — this is a documented compatibility note, not a wiring
decision. A future integration task should decide it explicitly.

## Open items for a future session

1. Decide the SeedLink/UIE extraction-ownership question above.
2. UIE's Synthesis stage (Stage 4) here correlates on literal shared
   vocabulary (`key_concepts` set intersection) — same honest limitation
   the archived PoC's own notes flagged for its synthesis stage
   (mechanically real, semantically shallow on short/dissimilar texts).
   A TF-IDF/embedding-based similarity would surface more cross-source
   concepts than exact top-10-keyword overlap; not implemented here to
   keep this rebuild stdlib-only, matching the sibling-organ convention.
3. `_detect_language` is an honest-minimal ASCII-ratio heuristic, not real
   language identification — flagged inline in `engine.py`.
4. Not cross-referenced against the Sig-0–Sig-8 vs. SIG-0/SIG-N signature
   numbering question raised in the archive's CLAUDE.md.

## Creator

William Darnell Jernigan IV — Patent USPTO #63/827,977

## SRT-1 Tag

`CORE_ARCHITECTURE :: UIE :: SIG-3_INTELLIGENCE_ENGINE`
