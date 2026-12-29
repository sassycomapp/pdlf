---
title: "a08-config"
doc-id: "mb-40ed67de"
updated: "2026-12-28"
type: step
tags: ["PDLF", "hosting", "business"]
aliases: ["mb-40ed67de"]
---
# Step 8 — Create Mgmt: Configuration

The fixed values of Step 8. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-a-init/a08-reference|Step 8 Reference]]](C:/pdlf/app-factory/phase-a-init/a08-reference.md). What the step is and why: [[[pdlf:app-factory/phase-a-init/a08-explainer|Step 8 Explainer]]](C:/pdlf/app-factory/phase-a-init/a08-explainer.md). What it must prove: [[[pdlf:app-factory/phase-a-init/a08-test-spec|Step 8 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a08-test-spec.md). The entry record, its conditions, the routes, the baseline suite, the outputs and the ledger values are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

## Identity

| Item | Value |
|---|---|
| Step | 8, entry point `create-management-app` |
| Phase | A, Init |
| Carried out by | The orchestrator (Step 1) |
| App worked on | Mgmt, `mb-5-mgmt`, in the project `mb-5-mgmt` (`C:\dev\dev-mb-5-mgmt\mb-5-mgmt`); the slug is always `mb-5-mgmt` |
| Run | `mgmt` |
| Route | `management-app` |
| Joins the pipeline at | Step 11, route C; then Step 12, route B |
| Health check first | Yes, except Mgmt's first entry: [[[pdlf:pdlf-library/operating-procedures/sop-health-check\|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |

## Questions to David

| Question | Recorded as |
|---|---|
| The project's name, at Mgmt's first entry only | `projects.project_name` |
| Whether Mgmt already exists | `existing_apps` |

## Condition

Mgmt's first entry is taken only when the four products are built, each `app1` run having Step 41 `complete` in the ledger, and David confirms the standards audit is done and Mgmt's scope adjusted ([[[mb-5-mgmt-project-library:planned-work/enter-pdlf|Mgmt enters PDLF]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/planned-work/enter-pdlf.md)). If either is missing, the entry stops ([[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Conditions of the entries).

## What Mgmt is designed from

Steps 12 to 16 design Mgmt from these.

| Source | What it gives the design |
|---|---|
| [[[mb-5-mgmt-project-library:docs-local/mb-5-mgmt-concept\|Mgmt concept]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/docs-local/mb-5-mgmt-concept.md) and the feature folders of `mb-5-mgmt-project-library` | Mgmt's scope |
| The approved App 1 design documents of the four products | What Mgmt manages |
| [[[default:specifications-global/spec-five-app-architecture-model\|Five-App Architecture Model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) | Mgmt's place among the apps |
| [[[default:specifications-global/spec-client-instance-hosting\|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) | The New client, Release and Remove actions through each application server's provisioning runner |
| [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility\|Mybizz Management Visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) | Monitoring and operations automation |
| [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing\|Automatic Resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md) | Both resizes |
| [[[default:adr-global/adr-fair-use-limits\|Fair-Use Limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) | The limits Mgmt enforces |
| [[[default:shared-features/shared-f-013/specification\|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) | Billing notifications, suspension and unsuspension |
| [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover\|Client R2 Storage and Exit Handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) | The client exit handover |
| [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-081/decisions/adr-freeagent-integration\|FreeAgent Integration]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-081/decisions/adr-freeagent-integration.md) | The read-only FreeAgent connection |

## Outputs

Names and places: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Outputs of an entry point.

| Output | Read by |
|---|---|
| Health check report, not at Mgmt's first entry | The entry itself |

## Canonical folders

The one table for all entry points: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Canonical folders.

## Links

- **Governs:** [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (Mgmt's place among the apps); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (client instances); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (limits Mgmt enforces); [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md) (resizing); [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (monitoring); [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) (client exit); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the entries and conditions); [[[pdlf:pdlf-library/operating-procedures/sop-health-check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) (the health check); [[[pdlf:app-factory/phase-b-discover-and-define/b11-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md) (the next step); [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) (billing notices and suspension); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-a-init/a08-test-spec]]](C:/pdlf/app-factory/phase-a-init/a08-test-spec.md).
- **Topics:** PDLF; hosting; business.
