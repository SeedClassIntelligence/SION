# Repo Sandbox Contract
**Contract ID:** `SRT1-CONTRACT-SANDBOX-001`
**System:** SRT-1
**Between:** Repo Folder ↔ SRT-1 Engine
**Version:** 1.0.0
**Status:** CANONICAL
**Patent ref:** USPTO #63/827,977
**Source:** srt1_contracts.json

---

## Purpose
Establish a bounded, observable sandbox around a repository or module. Every repo SRT-1 tracks must have one active Repo Sandbox Contract.

## Parties

| Party | Role |
|-------|------|
| **Repo Folder** | Define role here |
| **SRT-1 Engine** | Define role here |

## Obligations

### Repo Folder SHALL:
- Remain accessible at repo_root while contract is ACTIVE
- Provide consistent filesystem structure between scans

### SRT-1 Engine SHALL:
- Register the sandbox before any indexing begins
- Respect excluded_paths absolutely
- Emit events on all indexing operations
- Never write to any file within repo_root

## Events Emitted

- `repo_sandbox_registered`
- `repo_index_started`
- `repo_index_completed`
- `sandbox_error`

---

## NEEDS_SOURCE
- [ ] Registry storage backend
- [ ] Maximum concurrent active sandboxes
- [ ] Whether FILE_CHANGE trigger uses inotify, polling, or webhook

---
*This contract governs the Repo Folder ↔ SRT-1 Engine relationship within SRT-1.*
*Do not modify without updating all dependent skills and event registries.*
