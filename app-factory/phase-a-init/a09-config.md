---
title: "a09-config"
doc-id: "mb-77e5e2b5"
updated: "2026-12-26"
---
# Step 9 — Feature for Mgmt: Configuration

The fixed values of Step 9. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-a-init/a09-reference|Step 9 Reference]]](C:/pdlf/app-factory/phase-a-init/a09-reference.md). What the step is and why: [[[pdlf:app-factory/phase-a-init/a09-explainer|Step 9 Explainer]]](C:/pdlf/app-factory/phase-a-init/a09-explainer.md). What it must prove: [[[pdlf:app-factory/phase-a-init/a09-test-spec|Step 9 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a09-test-spec.md). The entry record, its conditions, the routes, the baseline suite, the outputs and the ledger values are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

## Identity

| Item | Value |
|---|---|
| Step | 9, entry point `add-feature-management-app` |
| Phase | A, Init |
| Carried out by | The orchestrator (Step 1) |
| App worked on | Mgmt, `mb-5-mgmt` |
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
| The feature, in David's words | `statement` |

## Outputs

Names and places: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Outputs of an entry point.

| Output | Read by |
|---|---|
| Health check report | The entry itself |
| Baseline suite results | Step 41, which compares its whole-suite run with them |

## Canonical folders

The one table for all entry points: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Canonical folders.
