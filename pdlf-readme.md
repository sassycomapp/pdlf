---
title: "README"
doc-id: "mb-eba493f3"
updated: "2026-12-28"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-eba493f3"]
---
# PDLF

PDLF (Project Development Lifecycle Framework) is a system, not a project. It builds Anvil applications. The developer starts its orchestrator in Claude Code, in the project's workspace, with `/pdlf-init`; the orchestrator then runs the steps of the chosen route, one at a time, from the application's definition to its release. The applications PDLF builds are the projects. PDLF itself has no code repository.

PDLF has 49 steps in seven phases. It draws its knowledge and standards, Anvil knowledge included, from `project-library-global`, a separate and permanent repository. This repository holds only how PDLF itself works.

## Connections

| Item | Value |
|---|---|
| GitHub | `sassycomapp/pdlf` (public), branch `main` |
| GBrain | source `pdlf` (federated), covering all of `C:\pdlf` |
| Local path | `C:\pdlf` (WSL `/mnt/c/pdlf`) |

## Folders

| Folder | What it holds |
|---|---|
| `app-factory/` | The steps, one folder per phase. Each step has five files (configuration, reference, test specification, explainer and decision tree); `pdlf-build-plan.md` sits at the top. See `app-factory/app-factory-readme.md` |
| `pdlf-library/` | What every step shares: ADRs, specifications, policies, templates, explainers and working documents. See `pdlf-library/pdlf-library-readme.md` |

## Files at the top

| File | Purpose |
|---|---|
| `AGENTS.md` | Standing rules for any agent working here. Read it before starting |
| `.env` | Connection settings for the PDLF ledger. Never committed, and no agent reads it |
| `.gitignore` | Keeps `.env` and compiled Python files out of Git |
| `.gbrain-source` | Names this repository's GBrain source (`pdlf`) |

## Links

- **Uses:** [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-explainer]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-explainer.md) (how PDLF works); [[[pdlf:pdlf-library/docs-local/pdlf-user-manual]]](C:/pdlf/pdlf-library/docs-local/pdlf-user-manual.md) (how to run it); [[[pdlf:pdlf-library/pdlf-library-readme]]](C:/pdlf/pdlf-library/pdlf-library-readme.md) (the library).
- **Topics:** PDLF; documents.
