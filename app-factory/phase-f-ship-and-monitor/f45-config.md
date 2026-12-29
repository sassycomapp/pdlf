---
title: "f45-config"
doc-id: "mb-165902b2"
updated: "2026-12-28"
type: step
tags: ["PDLF", "hosting", "security"]
aliases: ["mb-165902b2"]
---
# Step 45 — Production Check: Configuration

The fixed values of Step 45. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-f-ship-and-monitor/f45-reference|Step 45 Reference]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f45-reference.md). What the step is and why: [[[pdlf:app-factory/phase-f-ship-and-monitor/f45-explainer|Step 45 Explainer]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f45-explainer.md). What it must prove: [[[pdlf:app-factory/phase-f-ship-and-monitor/f45-test-spec|Step 45 Test Specification]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f45-test-spec.md).

`{app}`, `{app-run}`, `{run}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) sets them.

## Identity

| Item | Value |
|---|---|
| Step | 45, Production Check |
| Phase | F, Ship and Monitor |
| Carried out by | Claude Code, with the skills below; David does the hand actions |
| Runs for | Every release run of a product and of Mgmt |
| Previous step | 44 for a product; 49 for Mgmt |
| Next step | 46 |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | Medium |
| Conditional | No |

A first release is a release of an app for which no earlier run passed the gate `production-released`.

## Watch period

24 hours from the time the release of Step 44 completed. The step stays `in_progress` meanwhile.

## What is watched

| Release | Watched | Does not apply |
|---|---|---|
| A product with client instances | Every client instance's heartbeat in Mgmt | None |
| A first release of a product | The test client instance | None |
| Mgmt | Its status endpoint `https://mgmt.mybizz.live/_/api/status`, its error list and its scheduled tasks | RL-05 and RL-12 |

## Thresholds

The figures of [[[default:specifications-global/spec-deployment|Deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md), section 9, against the baseline.

| Measure | Passes | Roll back at once | Investigate, then David decides |
|---|---|---|---|
| Errors across instances | Below 5% | Above 10% | Above 5% |
| Response time and throughput | Within 20% of baseline | — | Worse by more than 50% |
| Heartbeats | Every one arrives | — | One missing |
| Booking, payments, sign-in | Work | Broken | — |
| Data | Intact | Corruption found | — |
| Security | No new vulnerability | A vulnerability introduced | — |
| Customer complaints | None rising | — | A rising pattern |

## Periodic checks

Written into the app's security calendar, `docs-local\security-calendar.md`: one line for each check, with its next date and who does it.

| Check | Every |
|---|---|
| Dependency audit | Month |
| Vault access review | Month |
| Retention check | Month |
| Ages of secrets | Three months |
| Who has access | Three months |
| Penetration test | Year |
| Clients' GDPR scope | Year |
| Policy review | Year |

A line that already stands keeps its date. A new line takes the release date plus its interval. The restore drill and the backup check have a line each, named as run by Mgmt itself, with no date.

## Inputs

| Input | Where |
|---|---|
| Release record | `{slug}-project-library\pdlf-outputs\f44\` |
| Health baseline | `pdlf-outputs\f43\{slug}-f43-{run}-baseline.md`, for a product |
| Performance baseline | `pdlf-outputs\f41\{slug}-f41-{run}-benchmark.md` |
| Assessment plan | The app's threat model, in the app's documents |
| Platform record | `mb-5-mgmt-project-library\docs-local\platform-record.md`, for Mgmt, from Step 49 |

## Outputs

| Output | Where |
|---|---|
| Production report | `pdlf-outputs\f45\{slug}-f45-{run}-production.md` |
| Security calendar | `docs-local\security-calendar.md` |
| Ledger | the Step 45 `steps` row; its BFT record; its `triage_findings` row |
| Test results | `pdlf-outputs\f45\{slug}-f45-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\f45\{slug}-f45-{run}-receipt.md` |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `45` |
| `step_type` | `skill` |
| `skill_family` | `gstack` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `in_progress` during the watch period; `complete` when it has passed |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\f45\{slug}-f45-{run}-production.md` |
| `inputs_used` | Step 44; for Mgmt, Steps 44 and 49 |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (deployment); `security-global\testing\`, `security-global\secrets\`; `test-suite\` |
| The project | `pdlf-outputs\f41\`, `f43\`, `f44\`; `docs-local\design\`, `docs-local\security-calendar.md`; for Mgmt, `docs-local\platform-record.md` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| GStack `/canary` | The released app against its baseline |
| `curl` | Mgmt's status endpoint |
| `security-audit-methodology` | The post-release part of the assessment plan |
| `mb-sentinel-review` | The Sentinel review of the production report |
| `gitleaks` | The secret scan of what the step wrote |

## Fixed answers for `/canary`

| Question in the skill | Answer |
|---|---|
| Mode | `--duration 30m` at the start of the watch; `--quick` when the watch period has passed; never `--baseline` |
| Address | The test client instance at a first release; otherwise the client instances in turn, through their public and sign-in pages |
| Working folder | The project library |
| Which pages | Those of the Step 43 baseline |
| No baseline on this computer | Compare with the figures of the health baseline file |
| An alert | Judge it by the thresholds above and tell David |
| Web search, pictures, second AI, upgrade, routing rules | Declined ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |

## Links

- **Governs:** [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (limits after a release); [[[default:security-global/secrets/sec-secret-rotation-policy]]](C:/dev/project-library-global/security-global/secrets/sec-secret-rotation-policy.md) (periodic checks); [[[default:security-global/testing/sec-testing-live-verification-standard]]](C:/dev/project-library-global/security-global/testing/sec-testing-live-verification-standard.md) (proof on the live system); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md) (performance baseline); [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-config.md) (health baseline); [[[pdlf:app-factory/phase-f-ship-and-monitor/f44-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f44-config.md) (the release); [[[pdlf:app-factory/phase-g-platform-and-launch/g49-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g49-config.md) (Mgmt's platform); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-f-ship-and-monitor/f45-test-spec]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f45-test-spec.md).
- **Topics:** PDLF; hosting; security.
