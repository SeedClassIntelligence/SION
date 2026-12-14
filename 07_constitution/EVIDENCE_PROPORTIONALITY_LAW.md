# Evidence Proportionality Law

**Status:** governance reasoning law (founder-directed, 2026-07-10). Companion to
`AUTHORITY_PRECEDENCE_LAW.md`. Where the authority law governs *how architectural
authority flows*, this law governs *how an AI assistant may reason about the
repository*. Design-only; no code, no runtime change.

**CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## The principle

**Every conclusion must be proportional to the evidence reviewed.** A claim's
scope may never exceed the breadth of what was actually read.

- Reading one file cannot justify a repository-wide architectural conclusion.
- Reading one subsystem cannot justify ownership decisions for another subsystem.
- Reading one blueprint cannot redefine SCIA.
- The larger the claim, the broader the evidence required.

## Operational rules

1. **Confidence + evidence on every finding.** Every architectural conclusion
   carries a confidence level (`VERY HIGH · HIGH · MEDIUM · LOW`) and an explicit
   evidence list (which blueprints / constitution sections / doctrine / code /
   tests were read), plus any contradictory evidence and the required action.
   Example:
   > Finding: ACES RM and DataCraft are one subsystem. Confidence: (per evidence).
   > Evidence: 1 blueprint, 1 constitution section, 1 doctrine doc, N code files.
   > Contradictory evidence: constitution.py encodes them as two separate modules.
   > Action: founder reconciliation.

2. **Coverage report after every read/inventory batch.** State measurably:
   files reviewed (count), by architectural domain, confidence, which subsystem is
   now covered, and what remains. Never say "I've read the repository" — say
   "I've read N of M architecture-bearing files covering these domains."

3. **Insufficient-coverage stop.** When coverage is incomplete for a question,
   return `INSUFFICIENT ARCHITECTURAL COVERAGE — NO CONCLUSION AUTHORIZED` rather
   than guessing or reconstructing SCIA from a partial read.

## Why this exists

An assumption that hardens quietly into a "fact" — from a partial read — is how
architectural drift enters. This law forces every claim to declare its evidentiary
basis, so an over-broad conclusion is visible before it propagates.
