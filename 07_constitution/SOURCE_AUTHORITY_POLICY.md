# Source-Authority Policy

**Status:** governance policy (founder-locked, 2026-07-10). Companion to
`AUTHORITY_PRECEDENCE_LAW.md` and `EVIDENCE_PROPORTIONALITY_LAW.md`. Governs **which
source wins when architectural sources disagree** — the precedence used during
architecture reclamation and Cognitive Blueprint conversion. Design-only.

**CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## The locked precedence (highest → lowest)

```
1. Ratified Cognitive Blueprint
      ↓
2. Authoritative creator-provided source
      ↓
3. Current architecture doctrine & direct executive correction
      ↓
4. Validated implementation evidence
      ↓
5. Provisional diagrams or .webp files
      ↓
6. Legacy code comments & inferred naming
```

When two sources conflict, the **higher tier wins**, and the lower source is
treated as provisional/superseded for that claim.

## Tier definitions

1. **Ratified Cognitive Blueprint** — a Cognitive Blueprint the founder has ratified
   and entered into the registry. The machine-readable/authoritative form of an
   organ's architecture.
2. **Authoritative creator-provided source** — a source the founder supplies and
   designates authoritative (e.g. the *Canonical Developer Architecture Description*
   PDFs for ACES RM+DataCraft and SRT-1). The direct input a ratified blueprint is
   built from.
3. **Current architecture doctrine & direct executive correction** — the current
   constitution/doctrine plus explicit founder statements/corrections in-session.
4. **Validated implementation evidence** — code proven to actually run the behavior
   (reachable, tested, exercised) — not the mere existence of a file/stub/class.
5. **Provisional diagrams / `.webp`** — the 31 `.webp` Cognitive Blueprint images.
   Founder clarification (FC2, 2026-07-10): these are **close, usable references** to
   each organ's role/distinction (with small changes as the system evolves) — not
   wholesale-suspect — but they are **not final authority.** Two
   (`SRT1 ENFORCEMENT SYSTEM.webp`, `ACES RM AND DATACRAFT.webp`) are superseded by
   tier-1 blueprints; the remaining 29 are close references, provisional until
   confirmed by a tier-1/2/3 source.
6. **Legacy code comments & inferred naming** — the weakest signal; never
   authoritative on its own.

## Conversion working-source decision (founder, 2026-07-10)

Absent an authoritative PDF for an organ, **convert its Cognitive Blueprint from the
organ's `.webp`**, which the founder confirms is **90–95% correct.** The resulting
document is status **`CONVERTED (from .webp) — PENDING FOUNDER CONFIRMATION`** — not
yet ratified. The founder reviews each **one at a time** and corrects anything wrong;
on confirmation the blueprint becomes **RATIFIED (tier 1)**. Tier-3 executive
corrections already on record (e.g. FC1 SION, FC5 counts) are folded into the
conversion. This does not change the precedence above — a `.webp` is still the
*input* to conversion, not the final authority.

## Operating rules

- Every conclusion based **solely** on a tier-5 (`.webp`) or tier-6 source is marked
  **PROVISIONAL** until confirmed by a tier-1/2/3 source. (Reinforces
  `EVIDENCE_PROPORTIONALITY_LAW.md`.)
- **File/stub/class existence is not implementation evidence** (tier 4). A component
  is validated only when it is reachable, tested, and actually exercised. Claims of
  "complete / fully integrated / deployment-ready" unsupported by tier-4 evidence are
  **false-completion signals** (SRT-1's false-completion detection).
- `.webp` remain in the repo for discovery; they are not deleted. Superseded ones are
  recorded in `blueprints/SUPERSEDED.md` and in the Cognitive Blueprint Registry.
- This policy does not authorize wiring, merging, renaming, or resolving modules. It
  governs *which description is authoritative*, not implementation changes.
