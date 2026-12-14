# Authority Precedence Law

**Status:** governance law (Architecture Stabilization, Phase 0). Founder-directed
2026-07-10. Strengthens the prior `doctrine/README.md` rule ("a `.py`↔`.md`
disagreement is a bug") into a directional precedence law.

**One of the three permanent constitutional documents** (read all three before
touching SCI): `AUTHORITY_PRECEDENCE_LAW.md` (this file — how authority flows),
`ARCHITECTURE_BASELINE_SUMMARY.md` (what the architecture is),
`SCIA_BUILD_PROTOCOL.md` (how changes may occur).

> **Constitution Level 1 — frozen.** Any modification to these three documents
> requires a deliberate governance review, because changes here propagate through
> the entire repository.

**CREATOR:** William Darnell Jernigan IV — Patent USPTO #63/827,977

---

## The precedence chain

```
Architecture            what the system IS (the founder's intent, the organism)
   ↓ governs
Doctrine                the written law that captures the architecture
   ↓ governs
Blueprint               the structural/visual specification of a subsystem
   ↓ governs
Engineering Contract    the precise interface/schema a component must satisfy
   ↓ governs
Code                    the implementation
```

Each layer **governs** the one below it. Authority flows strictly downward.

## The law

**Code may never redefine architecture.**

If a lower layer disagrees with a higher layer, the lower layer is **wrong** —
not "different," not "an implementation variance," not "a pragmatic exception."

In particular:

```
Blueprint  ≠  Code   →   the CODE is wrong.
Doctrine   ≠  Code   →   the CODE is wrong.
Architecture ≠ Doctrine → the DOCTRINE is wrong (fix the doctrine to the architecture).
```

Wrong is not a maybe. When a conflict is found, the resolution direction is fixed
by this chain: correct the lower layer to match the higher one (or, if the higher
layer is genuinely mistaken, the founder amends it deliberately and the change
flows downward). Code is never permitted to be the reason architecture "actually"
means something other than what the blueprint/doctrine says.

## Why this exists

Phase-0 audit found the enforcement code (`constitution/constitution.py`) encoding
a **superseded** SION doctrine (SION = "subordinate executor only, not the brain,"
`authority=LOW`) while the current architecture makes SION mission control that
greets, executes, and owns both ends of the lifecycle. Under a weaker "it's a
bug" framing, such drift can be rationalized as an implementation difference and
left in place — which is exactly how "correct according to the code, wrong
according to the architecture" defects accumulate. This law removes that escape
hatch: the drifted code is simply wrong and must be corrected to the architecture.

## How it maps to the existing authority order

The existing order (`SCIA_BUILD_PROTOCOL.md`: *folder blueprint > SCIA_CONSTITUTION
> root CLAUDE.md > code*) is the same chain, named by artifact:

| This law's layer | Concrete artifact(s) |
|---|---|
| Architecture | the founder's intent; the organism the charts depict |
| Doctrine | `SCIA_CONSTITUTION.md`, `constitution/doctrine/*`, the binding runtime docs |
| Blueprint | `constitution/blueprints/*.webp` (per organ) + their faithful transcriptions |
| Engineering Contract | schemas/specs (e.g. `core_architecture/seedlink/universal_module_standard/*`) |
| Code | `scia_isolated/**/*.py` |

## Enforcement note

This law is stated here; encoding it into the runtime enforcement triad
(`constitution.py` / `constitution_contract.py`) — and correcting the drift it
exposed — is a gated Phase-0 action (see
`architecture_stabilization/SION_ENFORCEMENT_CONTRADICTION.md`), not performed
merely by writing this document.
