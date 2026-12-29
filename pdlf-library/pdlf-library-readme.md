---
title: "README"
doc-id: "mb-2c28aeef"
updated: "2026-12-29"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-2c28aeef"]
---
# PDLF Library

The PDLF library holds how PDLF itself works: what every step relies on. What a good Mybizz application is lives in `project-library-global`; what is true of one application lives in that application's own project library.

## Folders

| Folder | What it holds |
|---|---|
| `adr-local/` | PDLF's own decisions and why they were made |
| `planned-work/` | PDLF's planned work, one file per task, each stating why it waits and what releases it. A finished task's file is deleted |
| `specifications-local/` | What must be true of PDLF: execution discipline, gates, BFT, the ledger, artifact handover, the skill context pack and PDLF's process tests |
| `policy-local/` | How PDLF makes decisions and works; `pol-INDEX.md` lists them |
| `operating-procedures/` | PDLF's repeatable procedures, such as the health check |
| `skills-local/` | PDLF's own skills: `pdlf-init`, which starts the orchestrator |
| `templates-local/` | Blank forms PDLF fills in: the Step Receipt, the self-test checklist and the pre-project files |
| `pdlf-explainer-docs/` | What PDLF and its testing are, how they work and why; the list of every phase and step |
| `agency/` | The Agency, its four agents and the lock: scope, plan, configuration, explainer, reference, learnings and maps, and a scope for each agent in `agents/` |
| `docs-local/` | PDLF's working documents: the user manual, the update method, the skills scoping strategy, the Matt Pocock skills reference and the configuration |
| `wip/` | Working files of the moment. Not part of PDLF |

## Rules

- A fact lives in one document; every other document links to it.
- No project data is kept here. A step's outputs for a project go to that project library's `pdlf-outputs\{step}\` folder.

## Links

- **Uses:** [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-explainer]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-explainer.md) (how PDLF works); [[[pdlf:pdlf-library/docs-local/config]]](C:/pdlf/pdlf-library/docs-local/config.md) (configuration).
- **Topics:** PDLF; documents.
