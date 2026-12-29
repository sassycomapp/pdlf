---
title: "a02-config"
doc-id: "mb-052a9eac"
updated: "2026-12-28"
type: step
tags: ["PDLF"]
aliases: ["mb-052a9eac"]
---
# Step 2 — New application, no context: Configuration

The fixed values of Step 2. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-a-init/a02-reference|Step 2 Reference]]](C:/pdlf/app-factory/phase-a-init/a02-reference.md). What the step is and why: [[[pdlf:app-factory/phase-a-init/a02-explainer|Step 2 Explainer]]](C:/pdlf/app-factory/phase-a-init/a02-explainer.md). What it must prove: [[[pdlf:app-factory/phase-a-init/a02-test-spec|Step 2 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a02-test-spec.md). The entry record, its conditions, the routes, the baseline suite, the outputs and the ledger values are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

## Identity

| Item | Value |
|---|---|
| Step | 2, entry point `new-app-no-context` |
| Phase | A, Init |
| Carried out by | The orchestrator (Step 1) |
| App worked on | App 1 |
| Run | `app1` |
| Route | `application` |
| Joins the pipeline at | Step 11, route A |
| Health check first | No |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |

## Questions to David

| Question | Recorded as |
|---|---|
| The project's name | `projects.project_name` |

## Outputs

Names and places: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Outputs of an entry point.

## Canonical folders

The one table for all entry points: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Canonical folders.

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the entries and conditions); [[[pdlf:app-factory/phase-b-discover-and-define/b11-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md) (the next step); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-a-init/a02-test-spec]]](C:/pdlf/app-factory/phase-a-init/a02-test-spec.md).
- **Topics:** PDLF.
