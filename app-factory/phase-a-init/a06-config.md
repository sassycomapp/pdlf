---
title: "a06-config"
doc-id: "mb-93fc7e2a"
updated: "2026-12-28"
type: step
tags: ["PDLF", "hosting"]
aliases: ["mb-93fc7e2a"]
---
# Step 6 — Release into App 2: Configuration

The fixed values of Step 6. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-a-init/a06-reference|Step 6 Reference]]](C:/pdlf/app-factory/phase-a-init/a06-reference.md). What the step is and why: [[[pdlf:app-factory/phase-a-init/a06-explainer|Step 6 Explainer]]](C:/pdlf/app-factory/phase-a-init/a06-explainer.md). What it must prove: [[[pdlf:app-factory/phase-a-init/a06-test-spec|Step 6 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a06-test-spec.md). The entry record, its conditions, the routes, the baseline suite, the outputs and the ledger values are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

## Identity

| Item | Value |
|---|---|
| Step | 6, entry point `compile-master-template` |
| Phase | A, Init |
| Carried out by | The orchestrator (Step 1) |
| App worked on | App 2 |
| Run | `app2-{n}` |
| Route | `release` |
| Joins the pipeline at | Step 41 |
| Health check first | Yes: [[[pdlf:pdlf-library/operating-procedures/sop-health-check\|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |

## Questions to David

| Question | Recorded as |
|---|---|
| Confirmation that App 1's approved work is to be released into App 2 | `route` |

## Outputs

Names and places: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Outputs of an entry point.

| Output | Read by |
|---|---|
| Health check report | The entry itself |
| Baseline suite results | Step 41, which compares its whole-suite run with them |

## Canonical folders

The one table for all entry points: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Canonical folders.

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the entries and conditions); [[[pdlf:pdlf-library/operating-procedures/sop-health-check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) (the health check); [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md) (the next step); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-a-init/a06-test-spec]]](C:/pdlf/app-factory/phase-a-init/a06-test-spec.md).
- **Topics:** PDLF; hosting.
