# Harnesses — where they are and what they bound

**Creator:** William Darnell Jernigan IV — Patent USPTO #63/827,977.

**Paths:** where a path in this file begins with `scia_isolated/` or names another THE-SEED folder, it points to **THE-SEED**. The copy in this repository is listed in the root `README.md` under *Where THE-SEED paths live in this repository*.

## Files in this folder

| Path | What |
|---|---|
| `authority_specifications/SCIA Master Harness Authority Specification.md` | **Master Harness — Specification 00** (authority) |
| `authority_specifications/00_master_harness_authority_specification.md` | Same specification: identical words, different Markdown formatting |
| `authority_specifications/GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md` | **Governance Harness — SCIA-AUTH-H01** (authority) |
| `authority_specifications/GOVERNANCE_HARNESS_00-30_SERIALIZATION.md` | Governance 00–30 |
| `authority_specifications/INTAKE_HARNESS_00-30_SERIALIZATION.md` | Intake (S0), candidate |
| `authority_specifications/SEEDFLOW_HARNESS_00-30_SERIALIZATION.md` | SeedFlow Cognitive (S1), candidate |
| `authority_specifications/HANDOFF_PACKAGE_HARNESS_00-30_SERIALIZATION.md` | Handoff / Package (every seam), candidate |
| `authority_specifications/CSS_REGISTRY_HARNESS_00-30_SERIALIZATION.md` | CSS Registry, candidate |
| `authority_specifications/SEEDLINK_HARNESS_00-30_SERIALIZATION.md` | SeedLink Assembly (S2), candidate |
| `authority_specifications/EXPERT_RUNTIME_HARNESS_00-30_SERIALIZATION.md` | Expert Runtime (S3), candidate |
| `authority_specifications/EXECUTION_CONTINUITY_HARNESS_00-30_SERIALIZATION.md` | Execution / Continuity (S4–S6 + continuity), candidate |
| `stabilization_specifications/HARNESS_01_MASTER.md` … `HARNESS_10_EXECUTION.md` | Earlier stabilization specifications, one per harness (incl. `HARNESS_09_EXECUTIONGRAPH.md`) |
| `stabilization_specifications/SYSTEM_RECONCILIATION.md` | System reconciliation across harnesses |
| `stabilization_specifications/CROSS_HARNESS_OPEN_ITEMS_LEDGER.md` | Open cross-harness items |
| `HARNESS_SECTION_MAP_AND_EXTRACTION_REPORT.md` | The Six Harness Sections deep blueprint and the harness extraction report |

**Where the harnesses sit inside SION:** `../01_architecture/02_SION_PROCESS_MAP.md`, section 4 (three layers, Master → each harness contract table, contracts at each harness boundary).

## Harness Register

| Harness | Bounds | Authority files | Status of spec | Code today | Retrofit |
|---|---|---|---|---|---|
| **Master** | The whole body's order and hand-offs | `harness_authority_specifications/SCIA Master Harness Authority Specification.md` (+ identical-words variant `00_master_harness_authority_specification.md`); `architecture_stabilization/harness_specifications/HARNESS_01_MASTER.md`; `SYSTEM_RECONCILIATION.md` | Authority spec | 4 spines (R-14) | **CONSOLIDATE** + **NEW** |
| **Governance** | Permission at every checkpoint | `GOVERNANCE_HARNESS_AUTHORITY_SPECIFICATION.md` (H01, primary); `GOVERNANCE_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_02_GOVERNANCE.md` | Authority spec | Fragments (R-16) | **NEW** |
| **Intake** | S0 | `INTAKE_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_03_INTAKE.md` | Candidate | `sion_engine.py`, `intake_gate/` (R-17) | **REBUILD** |
| **SeedFlow Cognitive** | S1 | `SEEDFLOW_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_04_SEEDFLOW.md`; CB-004 | Candidate; organ ratified | `seedflow_organ.py` (R-18) | **REBUILD** |
| **Handoff / Package** | Every seam | `HANDOFF_PACKAGE_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_05_HANDOFF_PACKAGE.md` | Candidate | types + `contract_validator.py` (R-19) | **UNIFY** + **NEW** |
| **CSS Registry** | Registry access | `CSS_REGISTRY_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_06_CSS_REGISTRY.md` | Candidate | `css_registry.py` (R-21) | **KEEP** + fixes |
| **SeedLink Assembly** | S2 | `SEEDLINK_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_07_SEEDLINK.md` | Candidate | `dna_engine.py` + `modular_intelligence/` (R-20) | **REBUILD** + **INTEGRATE** |
| **Expert Runtime** | S3 | `EXPERT_RUNTIME_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_08_EXPERT_RUNTIME.md` | Candidate | `swarm_engine.py` (R-22) | **REBUILD** + **NEW** adapter |
| **Execution / Continuity** | S4–S6 + continuity hand-off | `EXECUTION_CONTINUITY_HARNESS_00-30_SERIALIZATION.md`; `HARNESS_09_EXECUTIONGRAPH.md`; `HARNESS_10_EXECUTION.md` | Candidate | R-23 to R-26 | **REBUILD** + **CONSOLIDATE** |

All harness authority files are under `scia_isolated/constitution/harness_authority_specifications/` or `scia_isolated/constitution/architecture_stabilization/harness_specifications/`. Cross-harness open items are listed in `scia_isolated/constitution/architecture_stabilization/CROSS_HARNESS_OPEN_ITEMS_LEDGER.md`. The spec-by-spec conformance findings are in `SAP1_AUDIT/slices/ALL_HARNESS_CONFORMANCE.md`.
