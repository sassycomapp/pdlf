---
title: "a07-config"
doc-id: "mb-0b4e0294"
updated: "2026-12-26"
---
# Step 7 — Create App 3: Configuration

The fixed values of Step 7. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-a-init/a07-reference|Step 7 Reference]]](C:/pdlf/app-factory/phase-a-init/a07-reference.md). What the step is and why: [[[pdlf:app-factory/phase-a-init/a07-explainer|Step 7 Explainer]]](C:/pdlf/app-factory/phase-a-init/a07-explainer.md). What it must prove: [[[pdlf:app-factory/phase-a-init/a07-test-spec|Step 7 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a07-test-spec.md). The entry record, its conditions, the routes, the baseline suite, the outputs and the ledger values are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

## Identity

| Item | Value |
|---|---|
| Step | 7, entry point `create-client-template` |
| Phase | A, Init |
| Carried out by | The orchestrator (Step 1) |
| App worked on | App 3 |
| Run | `app3` |
| Route | `client-template` |
| Joins the pipeline at | Step 11, route C |
| Health check first | Yes: [[[pdlf:pdlf-library/operating-procedures/sop-health-check\|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |

## Questions to David

| Question | Recorded as |
|---|---|
| Whether App 3 already exists | `existing_apps` |

## Condition

The entry is taken once the product's `app1` run has Step 41 `complete`, while the product waits for its release, because App 3 holds App 1's tables ([[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Conditions of the entries).

## Outputs

Names and places: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Outputs of an entry point.

| Output | Read by |
|---|---|
| Health check report | The entry itself |

## Canonical folders

The one table for all entry points: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Canonical folders.
