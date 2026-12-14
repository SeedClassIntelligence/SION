# ChangeProposal Contract
**Contract ID:** `SRT1-CONTRACT-CHANGEPROP-001`
**System:** SRT-1
**Between:** SRT-1 Engine / AI Assistant ↔ Runtime Law / SION
**Version:** 1.0.0
**Status:** CANONICAL
**Patent ref:** USPTO #63/827,977
**Source:** srt1_contracts.json

---

## Purpose
Define the structure, validation rules, and lifecycle of every proposed file change before it reaches SION for execution. No ChangeProposal = No Mutation.

## Parties

| Party | Role |
|-------|------|
| **SRT-1 Engine / AI Assistant** | Define role here |
| **Runtime Law / SION** | Define role here |

## Obligations

### SRT-1 Engine / AI Assistant SHALL:
- Generate proposals with all required fields
- Validate all fields before forwarding to Runtime Law
- Monitor execution status (observer only)
- Verify post-execution diff against proposed diff

### Runtime Law / SION SHALL:
- Runtime Law: Authorize or reject proposals by risk tier
- SION: Only execute authorized proposals with active Execution Lease
- SION: Never mutate outside declared scope

## Events Emitted

- `change_proposal_created`
- `change_proposal_validated`
- `change_proposal_authorized`
- `change_proposal_rejected`
- `execution_requested`
- `verification_passed`
- `verification_failed`

---

## NEEDS_SOURCE
- [ ] ChangeProposal storage format
- [ ] Rollback mechanism implementation
- [ ] Whether proposals expire after authorization_ttl

---
*This contract governs the SRT-1 Engine / AI Assistant ↔ Runtime Law / SION relationship within SRT-1.*
*Do not modify without updating all dependent skills and event registries.*
