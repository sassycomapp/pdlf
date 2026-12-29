---
title: "a03-config"
doc-id: "mb-235785c2"
updated: "2026-12-28"
type: step
tags: ["PDLF"]
aliases: ["mb-235785c2"]
---
# Step 3 — New application with context: Configuration

The fixed values of Step 3. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-a-init/a03-reference|Step 3 Reference]]](C:/pdlf/app-factory/phase-a-init/a03-reference.md). What the step is and why: [[[pdlf:app-factory/phase-a-init/a03-explainer|Step 3 Explainer]]](C:/pdlf/app-factory/phase-a-init/a03-explainer.md). What it must prove: [[[pdlf:app-factory/phase-a-init/a03-test-spec|Step 3 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a03-test-spec.md). The entry record, its conditions, the routes, the baseline suite, the outputs and the ledger values are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

## Identity

| Item | Value |
|---|---|
| Step | 3, entry point `new-app-with-context` |
| Phase | A, Init |
| Carried out by | The orchestrator (Step 1) |
| App worked on | App 1 |
| Run | `app1` |
| Route | `application` |
| Joins the pipeline at | Step 11, route B |
| Health check first | No |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |

## Questions to David

| Question | Recorded as |
|---|---|
| The project's name | `projects.project_name` |
| Which apps already exist: 1, 2, 3, 5 | `existing_apps` |
| The documents already in the project library, as David confirmed them | `library_documents` |
| Whether the application follows a reference platform, which, and where its material is kept | `reference_platform` |

## Outputs

Names and places: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Outputs of an entry point.

## Canonical folders

The one table for all entry points: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Canonical folders.

## Skills and tools

| Skill or tool | Used for |
|---|---|
| GBrain search, source `{slug}-project-library` | Listing the project library's documents for David to confirm |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the entries and conditions); [[[pdlf:app-factory/phase-b-discover-and-define/b11-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md) (the next step); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-a-init/a03-test-spec]]](C:/pdlf/app-factory/phase-a-init/a03-test-spec.md).
- **Topics:** PDLF.
