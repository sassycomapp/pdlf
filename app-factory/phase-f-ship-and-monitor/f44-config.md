---
title: "f44-config"
doc-id: "mb-1edd98fd"
updated: "2026-12-28"
type: step
tags: ["PDLF", "hosting"]
aliases: ["mb-1edd98fd"]
---
# Step 44 — Release: Configuration

The fixed values of Step 44. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-f-ship-and-monitor/f44-reference|Step 44 Reference]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f44-reference.md). What the step is and why: [[[pdlf:app-factory/phase-f-ship-and-monitor/f44-explainer|Step 44 Explainer]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f44-explainer.md). What it must prove: [[[pdlf:app-factory/phase-f-ship-and-monitor/f44-test-spec|Step 44 Test Specification]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f44-test-spec.md).

`{app}`, `{app-run}`, `{run}`, a waiting run and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) sets them.

## Identity

| Item | Value |
|---|---|
| Step | 44, Release |
| Phase | F, Ship and Monitor |
| Carried out by | David, at the gate and in Mgmt or Anvil; Claude Code prepares and checks |
| Runs for | Every release run of a product and of Mgmt |
| Previous step | 52 for a product; 41 for Mgmt |
| Next step | 45 for a product; 49 for Mgmt |
| Gate | `production-released` ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)) |
| BFT level | Full (gate) |
| Sentinel scrutiny | None |
| Conditional | No; the release action differs for a product and for Mgmt |

## Inputs

| Input | Where | For |
|---|---|---|
| Receipts and results of Steps 41, 50, 42, 51, 42A, 43 and 52 | `{slug}-project-library\pdlf-outputs\f41\`, `g50\`, `f42\`, `g51\`, `f42a\`, `f43\`, `g52\` | A product |
| Receipts and results of Step 41 | `pdlf-outputs\f41\`: the readiness report, release notes, list of help videos (`{slug}-f41-{run}-videos.md`) and, on the receipt, the line `Release tag:` | Mgmt |
| Schema migration log | `docs-local\schema-migration-log.md`, section `## Release {version}` | Mgmt |
| Open findings | `triage_findings` for the run | Both |

## Gate summary block

For a product:

```
██████████████████████████████████████████████
█  GATE — production-released
█
█  Step: 44   Run: {run}   Release: {version}   BFT: Full — all six passed
█  Readiness: passed   Regression: passed   Test client: healthy
█  Open findings: 0
█
█  A yes releases {version} to every client.
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```

For Mgmt:

```
██████████████████████████████████████████████
█  GATE — production-released
█
█  Step: 44   Run: {run}   Release: {version}   BFT: Full — all six passed
█  Readiness: passed   Help videos: all present   Table changes: additions only
█  Open findings: 0
█
█  A yes makes {version} the live Mgmt.
█  Pass this gate? (yes/no)
██████████████████████████████████████████████
```

## Release stages of a product

| Stage | Moves | Passes when |
|---|---|---|
| Test | The test client instance, which runs the release from Step 51 | Steps 42A, 43 and 52 passed |
| Ten per cent | 10% of the product's client instances | Each passes its health check |
| All | Every other client instance | Each passes its health check |

With no client instance beyond the test client, the release completes at once. A completed release is the product's current release, which **New client** in Mgmt needs. Stages, health checks and automatic rollback: [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-072/specification|f-072]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-072/specification.md), section 1. For `mb-1-fda`, Mybizz's own front desk is a client instance and moves in these stages.

## What Mgmt's environment serves

The live Mgmt serves the version David publishes in Anvil, which is the tag of Step 41, never `master`.

## Outputs

| Output | Where |
|---|---|
| Release record | `pdlf-outputs\f44\{slug}-f44-{run}-release.md`: the release notes; for a product, each stage and its health check and every waiting run it covers; for Mgmt, the published version and its smoke test |
| Ledger | the Step 44 `steps` row; the `gates` row of `production-released`; its BFT record |
| Test results | `pdlf-outputs\f44\{slug}-f44-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\f44\{slug}-f44-{run}-receipt.md` |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `44` |
| `step_type` | `gate` |
| `skill_family` | `manual` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `in_progress` when the gate is offered and until the release is complete; then `complete`; `blocked` when David says no |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\f44\{slug}-f44-{run}-release.md` |
| `inputs_used` | A product: Steps 41, 50, 42, 51, 42A, 43 and 52. Mgmt: Step 41 |
| `gates` row | Written by David with `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} production-released {run}`; the agent only reads it |

## Rows of a covered waiting run

Only the newest waiting run is released, because its Step 41 tested everything before it. After the gate passes, each remaining row of an older waiting run of the product with no open finding is completed for the steps from 50 to 46:

| Column | Value |
|---|---|
| `status` | `skipped` |
| `step_type`, `skill_family` | As that step's configuration sets them |
| `artifact_path` | This run's release record |
| `notes_for_next_session` | `released with {run}` |

A waiting run with an open finding is not covered: it is finished first.

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (deployment); `security-global\requirements\`; `test-suite\` |
| The project | `pdlf-outputs\`; `docs-local\schema-migration-log.md` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `ts_report.py --check` | Each receipt against its evidence |
| `curl` | For Mgmt, the check that each help video exists, and the signed-out smoke test |
| `gitleaks` | The secret scan of what the step wrote |
| `pdlf-gate.sh` | David's record of the gate; never run by the agent |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (the production-released gate); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (releases); [[[default:security-global/requirements/sec-requirements-release-readiness]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-release-readiness.md) (security before a release); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md) (the release tag and notes); [[[pdlf:app-factory/phase-f-ship-and-monitor/f42-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42-config.md) (the image); [[[pdlf:app-factory/phase-f-ship-and-monitor/f42a-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42a-config.md) (the regression result); [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-config.md) (the instance check); [[[pdlf:app-factory/phase-g-platform-and-launch/g51-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g51-config.md) (the test client); [[[pdlf:app-factory/phase-g-platform-and-launch/g52-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g52-config.md) (the launch conditions); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/deployment/environments/_index]]](C:/dev/project-library-global/anvil-docs/deployment/environments/_index.md) (publishing Mgmt); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-f-ship-and-monitor/f44-test-spec]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f44-test-spec.md).
- **Topics:** PDLF; hosting.
