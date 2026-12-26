---
title: "a04-config"
doc-id: "mb-6c5ff3d0"
updated: "2026-12-26"
---
# Step 4 — Feature for App 1: Configuration

The fixed values of Step 4. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-a-init/a04-reference|Step 4 Reference]]](C:/pdlf/app-factory/phase-a-init/a04-reference.md). What the step is and why: [[[pdlf:app-factory/phase-a-init/a04-explainer|Step 4 Explainer]]](C:/pdlf/app-factory/phase-a-init/a04-explainer.md). What it must prove: [[[pdlf:app-factory/phase-a-init/a04-test-spec|Step 4 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a04-test-spec.md). The entry record, its conditions, the routes, the baseline suite, the outputs and the ledger values are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

## Identity

| Item | Value |
|---|---|
| Step | 4, entry point `add-feature-main-app` |
| Phase | A, Init |
| Carried out by | The orchestrator (Step 1) |
| App worked on | App 1 |
| Run | The feature's short name |
| Route | `feature` |
| Joins the pipeline at | Step 12, route C |
| Health check first | Yes: [[[pdlf:pdlf-library/operating-procedures/sop-health-check\|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |

## Questions to David

| Question | Recorded as |
|---|---|
| The feature, in David's words; a whole release specification kept in `docs-local\releases\v{n}\` may be named instead | `statement` |

## Outputs

Names and places: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Outputs of an entry point.

| Output | Read by |
|---|---|
| Health check report | The entry itself |
| Baseline suite results | Step 41, which compares its whole-suite run with them |

## Canonical folders

The one table for all entry points: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Canonical folders.
