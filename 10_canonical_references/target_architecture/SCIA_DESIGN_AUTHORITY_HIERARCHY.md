# SCIA Design Authority Hierarchy

**Founder authorization:** 2026-07-19  
**Version:** 1.0  
**Status:** `AUTHORITATIVE · PHASE-1 FROZEN INDEX`

## Governing order

| Level | Authority | Current target artifact | Function |
|---|---|---|---|
| 1 | SCIA Constitution | `SCIA_CONSTITUTION_TARGET_AUTHORITY.md` | Identity, immutable principles, authority chain, constitutional prohibitions |
| 2 | Architecture Authority | `SCIA_ARCHITECTURE_AUTHORITY_DOCUMENT.md` | Modules, harnesses, contracts, calls, state/artifact ownership, runtime and regeneration lifecycle |
| 2 control | Architectural Compliance Standard | `SCIA_ARCHITECTURAL_COMPLIANCE_STANDARD.md` | Uniform profiles, audit evidence, dispositions, acceptance and drift controls |
| 3 | Cognitive Blueprints | One founder-approved blueprint per module | Internal component design conforming to Levels 1–2 |
| 4 | Engineering Specifications | APIs, schemas, events, packages, persistence, file/deployment designs | Implementation detail conforming to Levels 1–3 |
| 5 | Implementation | Python, FastAPI, TypeScript, React, tests, Docker, CI/CD, adapters | Executable realization conforming upward |
| Validation | Runtime Validation | Contract, conformance, integration, governance, security, and lifecycle tests | Evidence that implementation satisfies the authority chain |

## Change route

```text
Constitutional identity/principle change
  → amend Level 1
  → reconcile Level 2
  → revise affected Blueprints
  → revise Engineering Specifications
  → migrate Implementation
  → rerun Validation

Ownership/call/lifecycle/artifact change
  → amend Level 2
  → revise affected Blueprints and specifications
  → migrate Implementation
  → rerun Validation

API/schema/file-only change
  → revise Level 4 within existing higher-level authority
  → update Implementation
  → rerun affected Validation
```

No lower-level change may silently amend a higher level.

## Historical evidence boundary

Artifacts under `../runtime_reconstruction/` and `../architecture_stabilization/` remain evidence, audit history, and decision lineage. They do not override this target hierarchy. They may identify nonconformance or support an explicit amendment proposal.

## Next authorized deliverable

The next architecture-controlled deliverable is the **Code Compliance Matrix**. It must classify the existing implementation against Levels 1–2 using the Compliance Standard. It must not redesign the target architecture from code findings.

`CONSTITUTION → AUTHORITY → BLUEPRINT → SPECIFICATION → CODE → VALIDATION`
