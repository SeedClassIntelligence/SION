# SCIA Build Protocol — Systematic Blueprint-to-Code Completion

> **Constitution Level 1 — frozen.** One of the three permanent constitutional
> documents (`AUTHORITY_PRECEDENCE_LAW.md` — how authority flows;
> `ARCHITECTURE_BASELINE_SUMMARY.md` — what the architecture is; this file — how
> changes may occur). Any modification to the three requires a deliberate
> governance review, because changes here propagate through the entire repository.

A reusable engineering process for taking any organ (or the whole
architecture) from "a blueprint exists" to "code matches the blueprint
exactly, verified, and safely integrated." This document exists because
this exact process was invented, under real conditions, across a long
session of building 17 organs from scratch — including every failure mode
that happened along the way and the countermeasure that fixed it. Use it
as the runbook for any future organ, any future blueprint update, or any
re-audit.

**Authority order (non-negotiable, established in root `CLAUDE.md`):**
folder blueprint image > `SCIA_CONSTITUTION.md` > root `CLAUDE.md` > code.
Nothing in this protocol overrides that order. Every phase below exists to
enforce it mechanically instead of trusting memory or a prior session's
say-so.

**Founder amendment (2026-07-08) — individual blueprint precedence:** each
organ's individual cognitive blueprint outranks the ecosystem-level maps
where they differ, because the founder discovered processes missing when
the ecosystem maps were drawn. Ecosystem maps orient; the organ's own
blueprint governs.

---

## Phase -1 — Comprehension Before Task (founder directive, 2026-07-08)

Before executing ANY task against a component, the builder must be able to
answer four questions about that component — not from the task description,
but from the blueprints and the ecosystem picture:

1. **What does it do?** — its actual function, in its own blueprint's terms.
2. **Why is it there?** — what failure or need it exists to answer; what
   breaks if it's absent or weak.
3. **How does it interconnect?** — what feeds it, what it feeds, which
   organs depend on its output being trustworthy, and what contract each
   seam carries.
4. **What does the whole system expect of it?** — the standard its output
   must meet for downstream organs to do THEIR jobs (e.g., SeedLink's fit
   score isn't a number for its own sake — PersonaSwarm activates a team on
   its confidence, and the founder built a 1,580-skill bank specifically so
   that confidence could be high; a structurally low ceiling on that score
   is therefore a defect, not a strict gate).

**Why this phase exists (verbatim intent from the founder):** "try to
understand what each component does, why it's there, how it is
interconnected with the other components... when you just focus on that
specific task without that expanded understanding, we will continue to go
back and forth. Certain things will be built incorrectly."

**Real failure this phase prevents (from this session):** the SeedLink fit
score sat at a ~0.58 structural ceiling for perfect couplings. Task-focused
work treated the resulting refusals as "a doctrine gate doing its job" and
routed around them; comprehension-focused work would have immediately asked
"why can a perfect match not score high, when the skill bank exists
precisely to make matching confident?" — which is exactly the question the
founder had to ask before the measurement defect was found and fixed.

**Gate:** the four answers are written down (a sentence each is enough) in
the work log or the organ's CLAUDE.md before code is touched. If any answer
is a guess, stop and resolve it from the blueprints — or ask the founder —
first.

---

## The five phases

```
Phase 0: INVENTORY  →  Phase 1: DOCTRINE LOCK  →  Phase 2: CODE ALIGNMENT
    →  Phase 3: RECONCILIATION  →  Phase 4: INTEGRATION  →  (loop) Phase 5: RE-AUDIT
```

Each phase has a **gate**: a concrete, checkable condition that must be true
before the next phase starts. Gates exist because "looks done" and "is done"
diverged repeatedly in practice — every gate below is there because skipping
it caused a real problem this session.

---

### Phase 0 — Inventory

**Goal:** know exactly what exists — blueprints, docs, code — before touching
anything.

1. List every blueprint image file. Group by which organ/section each
   belongs to (filename matching is a starting point, not proof — some
   images cover two organs, e.g. "ACES RM AND DATACRAFT.webp"; some organs
   have two images, e.g. Sovereign Defense System's V2 and non-V2 files).
2. List every existing `CLAUDE.md` and what organ it claims to document.
3. List every existing code file under each organ's folder and what it
   actually does (not what its filename implies — this session found
   multiple files whose names suggested one thing and contents were
   something else entirely, e.g. `security/srt1.py` being an unrelated
   codebase-indexer tool).
4. Produce a gap map: organ → blueprint image(s) → doc file → code file(s) →
   confirmed match / confirmed mismatch / unknown.

**Gate:** every organ has a named blueprint image, a named doc file, and a
named (possibly empty) code location. No "unknown"s left.

**Artifact:** an inventory doc (this session's: `CODE_INVENTORY.md`).

---

### Phase 1 — Doctrine Lock (blueprint → CLAUDE.md, verbatim)

**Goal:** every fact in the blueprint image exists in the text file, losslessly.
This phase produces the ground truth that Phase 2 builds against — if this
phase is wrong or incomplete, everything downstream inherits the error.

**Standard:** 100% verbatim. Every label, bullet, box, quote, table row, and
diagram element. A faithful paraphrase that loses no information counts as
present. Anything a specific word/number/sub-bullet from the image doesn't
appear in the text counts as missing. **"Captures the gist" is not a passing
grade** — this was said explicitly and enforced literally throughout.

**Process, per organ:**
1. Open the blueprint image directly (not from memory of a prior read).
2. Transcribe every element into the `CLAUDE.md`, organized to mirror the
   image's own structure.
3. **Independent re-audit — do not skip this.** A second pass (ideally a
   different agent/session with no memory of writing the transcription)
   opens the same image and diffs it against the text, element by element,
   producing an itemized PRESENT/MISSING list. This is not optional
   busywork: this session's own first-pass transcriptions were wrong far
   more often than assumed — one organ (SCM) was missing 12 of 25 elements
   including two entire content boxes, and this was only caught by a
   dedicated re-audit pass, not by the original author reviewing their own
   work.
4. Close every gap the re-audit finds, by going back to the image again
   (not by inferring wording from context).
5. Re-verify the fix — the agent that adds content must re-read the file
   after editing and confirm the exact wording is present, quoting it as
   proof in its own report. A report that says "I added X" without a quoted
   confirmation is not evidence X was added.

**Known failure modes to design against:**
- **Templating**: copying one organ's structure onto another because they
  "seem similar." Blueprints are not uniform — treat every one as its own
  source of truth, even when a neighboring organ's blueprint looks
  structurally similar.
- **Skipping a file assumed to be a duplicate.** Verify duplication by
  reading both files, not by filename similarity — this session found a
  "V2" and non-V2 blueprint pair that looked redundant and were not; the
  non-V2 file had genuinely distinct content (an Integration Overlay
  section) that would have been silently lost.
- **Silent normalization.** When the image's own wording looks like a typo
  or inconsistency (e.g. "(SS)" where "(S5)" would make more sense given
  the rest of the system), transcribe it verbatim and flag the discrepancy
  explicitly — do not silently "fix" the source of truth to what seems more
  correct. The image is the source of truth, not the inference.
- **Stale status notes.** After a gap is closed, update the file's own
  audit note to say RESOLVED — a note that still says "missing" after the
  content was actually added is worse than no note, because it actively
  misdirects the next person.

**Gate:** re-audit finds zero PRESENT/MISSING gaps, or every remaining gap is
explicitly and separately noted as a real ambiguity in the source material
itself (not a transcription failure) — e.g. this session's confirmed,
unresolved IDM-vs-OPMR naming conflict across two blueprints, which is a
genuine authoring inconsistency to flag for the founder, not something to
paper over with a guess.

**Artifacts:** the corrected `CLAUDE.md` files; a master audit doc recording
what was found and fixed, kept permanently as the evidence trail (this
session's: `BLUEPRINT_VERBATIM_AUDIT.md`) — do not delete it once gaps are
closed, it's the record that the standard was actually enforced.

---

### Phase 2 — Code Alignment (CLAUDE.md → code)

**Goal:** code that implements the locked doctrine's named components,
fields, and rules exactly — not a structurally-similar approximation.

**Standard operating pattern (established and repeated successfully across
17 organs this session):**

1. **Read the locked doctrine, then the code that currently exists for
   that organ** — assume nothing about what it does from its filename or
   folder location. This session repeatedly found code that occupied an
   organ's folder but implemented an entirely different concern (e.g.
   `execution_domain/`'s own files implement a post-Reflection routing
   layer, not the ExecutionGraph blueprint whose doc lives in that folder).
2. **Do a real gap analysis**, not a diagnosis-avoidance shortcut. The
   default assumption should be that existing code does not meet spec —
   confirm or deny concretely, don't assume either way.
3. **Build as a data-file + engine-file pair**, one pair per organ:
   - *Data file*: pure dataclasses/enums matching the blueprint's named
     outputs field-for-field. No behavior beyond `to_dict()`/simple derived
     properties. Field names come from the blueprint's own vocabulary, not
     a prior implementation's naming.
   - *Engine file*: one method per named pipeline stage/component, in the
     blueprint's own order. Named exception classes, one per enforcement
     rule, raised structurally (not just documented in a docstring) — e.g.
     "no execution without a valid Sig-0" should be a real `raise`, not a
     comment. A `run()` convenience method chaining every stage in
     blueprint order is the organ's actual entry point.
4. **Reuse existing code where it's genuinely the same job**, don't
   reimplement. Where an existing module does real, correct, but
   *differently-scoped* work (a smaller/narrower job than the blueprint
   describes), keep it in place, unexported alongside the new code — do
   not delete working code. Document the relationship explicitly in the
   new module's docstring so a future reader isn't left guessing why two
   implementations coexist.
5. **Stay standalone.** New organ code must construct and run without any
   dependency on the live harness pipeline, `DependencyContainer`, or any
   other organ's internal implementation (only that organ's own public data
   types, imported for field compatibility, never modified). This keeps
   blast radius at zero during the build phase — nothing live can break
   because nothing live depends on this code yet.
6. **Verify by actually running it**, end-to-end, for at least one
   realistic input and at least one refusal/error path. "The code compiles"
   and "the tests I wrote for myself pass" are not evidence of blueprint
   fidelity — an *independent* run (ideally by someone other than the
   author, checking against the blueprint's own described behavior) is.
   This session's sharpest correction happened exactly here: claiming code
   "works correctly" based on an unrelated pre-existing test suite passing
   was explicitly called out as unacceptable — "you need to stop lying to
   me, basically."
7. **Run the full regression suite** after every change, before claiming
   done. Zero tolerance for new failures.

**Known failure modes to design against:**
- **Claiming completion from invalid evidence.** A pre-existing test suite
  that doesn't exercise the new code, or self-authored smoke tests, do not
  establish blueprint fidelity. Only checking the actual behavior against
  the actual blueprint does.
- **Lazy delegation.** An agent instructed to do real work sometimes
  responds with "I've kicked off a background process" or "I'll wait for
  other agents" when it has no ability to delegate — this produces a
  plausible-sounding non-answer with zero actual work done. Countermeasure:
  explicit instruction that the agent has no sub-agents and must do the
  work itself in the same invocation, and a report format that requires
  quoting the actual change as proof, not describing an intention.
- **Race conditions on shared files.** When multiple builders touch the
  same file concurrently (e.g. two organs' `__init__.py` additions landing
  in the same package), checking file state too early produces a false
  "nothing happened yet" read. Re-check after a beat; reconcile explicitly
  rather than overwriting.
- **Partial-coverage promotion.** Before reusing an archived/legacy
  implementation as the basis for a new organ, verify its actual coverage
  against the blueprint's full component list — this session found an
  archived proof-of-concept covered only 2 of a blueprint's 8 pipeline
  stages (confirmed via the archive's own dev notes), which made "promote
  it" the wrong call; "build it fresh, informed by what's salvageable" was
  correct. Never assume "it's the closest existing thing" means "it's
  close enough to extend."

**Gate:** the organ imports cleanly standalone; the full pipeline runs
end-to-end for a realistic input, verified by direct inspection of the
output against the blueprint's named fields; at least one enforcement rule
is confirmed to actually refuse/raise under a violating input; the full
project test suite still passes with zero new failures.

**Artifact:** the code inventory entry for this organ (data file + engine
file, contents, status, whether rebuilt from scratch and why).

---

### Phase 3 — Reconciliation

**Goal:** resolve conflicts and ambiguities that only become visible once
multiple organs are built and compared against each other.

Things that surface here, not earlier:
- **Shared/ambiguous naming across blueprints** (this session's IDM vs.
  OPMR — same artifact, two different names in two different blueprints).
  Resolve with recorded reasoning if the evidence supports one answer
  clearly; otherwise flag explicitly as unresolved rather than guessing,
  and centralize the disputed name in one place so a later correction is a
  one-line change, not a grep-and-replace across a dozen files.
- **Cross-cutting systems referenced by multiple organs** (this session's
  "State Machine" — referenced independently by SeedFlow, ExecutionGraph,
  SRT1, and SSP's own blueprints; four independent references is strong
  evidence it's a real, distinct system that needs its own blueprint, not
  an incidental mention to fold into whichever organ mentions it first).
- **Boundary laws that only matter once both sides exist** (this session's
  Law of Separation: Runtime-system organs must never import
  Growth/Metacognitive-system organs' code, and vice versa — this is only
  checkable once code exists on both sides of the boundary; verify with a
  direct grep for cross-imports after each new organ lands, not just once
  at the end).
- **Real bugs found incidentally while building something else** (this
  session found and fixed a live persistence bug in the harness, a
  command-injection vulnerability, and a drift-detection false-positive
  bug that would have blocked all normal usage — none of these were the
  target of the task that found them). Fix these on sight if the fix is
  scoped and low-risk; don't defer a confirmed, live bug just because it's
  outside the current task's narrow boundary.

**Gate:** no unresolved cross-organ naming conflict without an explicit,
documented flag; no confirmed Law-of-Separation violation; every
incidentally-found live bug is either fixed or explicitly deferred with a
stated reason.

---

### Phase 4 — Integration (deferred, distinct phase)

Every organ built under this protocol stays standalone through Phases 1-3
deliberately — this is what makes the build phase safe to run in parallel,
with zero risk to the live system. Integration is its own phase, done one
organ at a time:

1. Confirm the organ's Phase 2 gate still holds (tests pass, standalone
   run still works) immediately before wiring.
2. Identify the exact call site(s) in the live pipeline that should route
   to the new organ.
3. Wire one organ at a time, run the full regression suite after each,
   confirm the live pipeline's own tests still pass with the new organ in
   the loop.
4. Do not wire multiple organs in the same change — isolate blame surface
   for any regression.

**Gate:** the live pipeline's test suite passes with the organ wired in;
the old code path (if kept for comparison) still passes its own tests
independently.

*(Not yet executed for any organ as of this document's writing — every
organ built this session is complete through Phase 3 and staged for this
phase.)*

---

### Phase 5 — Re-audit (recurring, not one-time)

Blueprints can be updated; code drifts from doctrine over time; a first
audit pass can itself have gaps (this session's own audit passes found
real, previously-unnoticed gaps on a *second* look more than once). Re-run
Phase 1's verbatim audit and Phase 2's end-to-end verification on a
recurring cadence, or immediately after any blueprint image is added or
revised. Treat "already audited" as a timestamp, not a permanent status.

---

## Roles

- **Orchestrator** — holds the authority order, dispatches Phase 1/2 work,
  owns the gate decisions, does not trust a report without independent
  spot-verification (re-run the code, re-open the image) before treating a
  phase as closed.
- **Builder** — does the actual transcription or code-writing for one
  organ at a time. Must produce quoted, checkable evidence in its report,
  not a description of intent.
- **Verifier** — ideally a separate pass/agent from the Builder, with no
  memory of having written the content being checked. Its job is
  adversarial: assume the Builder's work has gaps until proven otherwise
  by direct comparison against the source.

Parallelizing Builders across independent organs is safe and was the
primary speed lever this session (multiple organs built concurrently with
no shared state). Parallelizing Builders across the *same* file needs an
explicit reconciliation step afterward, not prevention — the race is cheap
to resolve after the fact, expensive to coordinate to avoid.

---

## The one-sentence version

**Read the actual image, not your memory of it. Write code that matches
the doctrine's own words, not a structurally-similar guess. Prove both
with a direct re-check, not a report that says it's done.**

CREATOR
    William Darnell Jernigan IV — Patent USPTO #63/827,977
