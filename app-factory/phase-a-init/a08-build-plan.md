---
title: "a08-build-plan"
doc-id: "mb-b38b9010"
updated: "2026-12-25"
---
# Step 8 — Create Mgmt: Build Plan

## Step entry

### Phase A — Init

#### Step 8: Entry point `create-management-app`

**Must achieve:** Mgmt, the management app, entered into PDLF for the project `mb-5-mgmt`, once the four projects are built and shown healthy, so that Step 11 sets it up and Steps 12 to 16 design it: it creates, releases to and removes client instances through each application server's provisioning runner, receives every client instance's heartbeat, resizes a client's container and the database service at their thresholds, enforces every fair-use limit, receives Paddle's billing notifications, suspends and unsuspends clients by their payments, runs each client's exit handover, and carries Mybizz's business reminders and incident record.

**Starts from:** the project folder `C:\dev\dev-mb-5-mgmt\`; Mgmt, `mb-5-mgmt`; the `mb-5-mgmt` `projects` row, written at Mgmt's first entry; the approved App 1 design docs of the four projects; David's answers; the values in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

**Produces:** the entry-point `steps` row holding the entry record; the health check report; the checks file and the Step Receipt in `pdlf-outputs\a08\`; the Light BFT record.

**Carried out by:** the orchestrator (Step 1), with David answering every question.

**Must be built so that:**
- it works on Mgmt, run `mgmt`, and its run follows the Management app route of [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), joining at Step 11, route C;
- the project's health check, [[[pdlf:pdlf-library/operating-procedures/sop-health-check|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md), passes first, before any other work, and its report is saved; at Mgmt's first entry, when no `projects` row exists, the entry writes the row and the health check runs at the end of Step 11 instead;
- Mgmt is designed by Steps 12 to 16 from its own concept document and feature folders in `mb-5-mgmt-project-library`, the approved App 1 design docs of the four projects, and the management, observability and five-app documents of `project-library-global`: it runs the New client, Release and Remove actions of [[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) through each application server's provisioning runner, receives every client instance's heartbeat, carries out the operations automation of [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility|Mybizz Management Visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (the scheduled checks, both resizes of [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing|Automatic Resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md), the limits of [[[default:adr-global/adr-fair-use-limits|Fair-Use Limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md), the **Suspend** and **Rebuild** actions, the status endpoint, the audit record, the daily summary and immediate messages, the business reminders, the read-only FreeAgent connection of [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-081/decisions/adr-freeagent-integration|FreeAgent Integration]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-081/decisions/adr-freeagent-integration.md), and the incident record), receives Paddle's billing notifications and acts on them as set out in [[[default:shared-features/shared-f-013/specification|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md), and runs the client exit handover of [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover|Client R2 Storage and Exit Handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md);
- it writes the entry record into the `inputs_used` of its own `steps` row, with the fields of [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), so every step of the run reads how the run began from one place;
- it changes nothing in the project's folders: it records, and the steps it joins act.

**BFT level:** Light, because the entry record shapes the whole run.

**References:** [[[pdlf:app-factory/phase-a-init/a01-reference|Step 1 Reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md); [[[pdlf:app-factory/pdlf-build-plan|PDLF Build Plan]]](C:/pdlf/app-factory/pdlf-build-plan.md), section 4.

**Skills.** Every skill's output is used by the step named after the arrow.
- None. The orchestrator asks David the questions and writes the entry record → Step 11, route C.

**Layers with no skill:** every layer of the application: an entry point builds nothing.

**Testing:** [[[pdlf:app-factory/phase-a-init/a08-test-spec|Step 8 Test Specification]]](C:/pdlf/app-factory/phase-a-init/a08-test-spec.md).

**Standards:** [[[default:specifications-global/spec-five-app-architecture-model|Five-App Architecture Model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md): the app this entry works on.

## Why it is built this way

- **Designed, unlike App 3.** Mgmt is an application of its own, with its own users and work, so it runs through the design steps.
- **The entry record in the entry's own row.** Every step of the run reads it from one place, and the entry is itself a step that is checked and recorded.
