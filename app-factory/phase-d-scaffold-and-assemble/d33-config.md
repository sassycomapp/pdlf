---
title: "d33-config"
doc-id: "mb-273c04d9"
updated: "2026-12-30"
type: step
tags: ["PDLF"]
aliases: ["mb-273c04d9"]
---
# Step 33 — Pull to Local: Configuration

The fixed values of Step 33. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d33-reference|Step 33 Reference]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d33-reference.md). What the step is and why: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d33-explainer|Step 33 Explainer]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d33-explainer.md). What it must prove: [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d33-test-spec|Step 33 Test Specification]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d33-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 33, Pull to local |
| Phase | D, Scaffold and Assemble |
| Carried out by | Claude Code, which runs the pull and checks it |
| Runs for | Every run that reached Step 32. When Step 32 pushed nothing, it checks only that the app is level with GitHub |
| Previous step | 32 |
| Next step | 34 |
| Gate | None |
| BFT level | None |
| Sentinel scrutiny | None |
| Conditional | No |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `test-suite\` |
| The project | `pdlf-outputs\d32\`, `pdlf-outputs\d33\` |

## Inputs

`{app}` (the app's folder) and `{app-run}` (the app's own run) are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

| Input | Where |
|---|---|
| Stub list and Step 32 receipt | `{slug}-project-library\pdlf-outputs\d32\` |
| The app | `C:\dev\dev-{slug}\{app}` |

## The procedure

| Item | Value |
|---|---|
| Procedure, command and checks | Step 18's, in [[[pdlf:app-factory/phase-c-design-and-plan/c18-config\|Step 18 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c18-config.md) |
| Recorded commit compared with | The one in Step 32's receipt |
| Expected change | Every module and function on the stub list, and `tests\ts-config.yaml` |
| Nothing pushed at Step 32 | Only the Clean and Level checks |

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`: no stub, so nothing of that repository is pulled here.

## Outputs

| Output | Where |
|---|---|
| Test results | `pdlf-outputs\d33\{slug}-d33-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\d33\{slug}-d33-{run}-receipt.md`, recording the commit `master` now points to |
| Ledger | the Step 33 `steps` row |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `33` |
| `step_type` | `manual` |
| `skill_family` | `manual` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `complete` when every check passes |
| `synthesized` | `false` |
| `artifact_path` | `{app}` |
| `inputs_used` | Step 32 |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names); [[[pdlf:app-factory/phase-c-design-and-plan/c18-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c18-config.md) (the procedure); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d32-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d32-config.md) (stub list and commit); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/workflows/version-control/git/_index]]](C:/dev/project-library-global/anvil-docs/workflows/version-control/git/_index.md) (pulling the app); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d33-test-spec]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d33-test-spec.md).
- **Topics:** PDLF.
