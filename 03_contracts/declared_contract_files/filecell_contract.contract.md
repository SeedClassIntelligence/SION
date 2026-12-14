# FileCell Contract
**Contract ID:** `SRT1-CONTRACT-FILECELL-001`
**System:** SRT-1
**Between:** Runtime Law ↔ SION
**Version:** 1.0.0
**Status:** CANONICAL
**Patent ref:** USPTO #63/827,977
**Source:** srt1_contracts.json

---

## Purpose
Define the precise read and write permissions granted to SION for a single execution. One FileCell per Execution Lease.

## Parties

| Party | Role |
|-------|------|
| **Runtime Law** | Define role here |
| **SION** | Define role here |

## Obligations

### Runtime Law SHALL:
- Derive and authorize FileCell from validated ChangeProposal only
- Set expires_at to match Execution Lease TTL
- Revoke FileCell immediately if Execution Lease is revoked

### SION SHALL:
- Check FileCell status is ACTIVE before any operation
- Stay within writable_paths absolutely
- Halt and report filecell_violated if any boundary check fails
- Never carry FileCell state from one Lease to another

## Events Emitted

- `filecell_manifest_derived`
- `filecell_authorized`
- `filecell_activated`
- `filecell_consumed`
- `filecell_violated`

---

## NEEDS_SOURCE
- [ ] Whether FileCells are stored in memory or persisted to disk
- [ ] How content_hash_required verification is implemented in SION
- [ ] Rollback mechanism when SION halts mid-execution

---
*This contract governs the Runtime Law ↔ SION relationship within SRT-1.*
*Do not modify without updating all dependent skills and event registries.*
