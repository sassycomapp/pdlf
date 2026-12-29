---
title: "f43-config"
doc-id: "mb-c55a9572"
updated: "2026-12-28"
type: step
tags: ["PDLF", "hosting", "testing"]
aliases: ["mb-c55a9572"]
---
# Step 43 — Client Instance Check: Configuration

The fixed values of Step 43. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-reference|Step 43 Reference]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-reference.md). What the step is and why: [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-explainer|Step 43 Explainer]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-explainer.md). What it must prove: [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-test-spec|Step 43 Test Specification]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-test-spec.md).

`{app}`, `{app-run}` and `{run}` are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, sets them.

## Identity

| Item | Value |
|---|---|
| Step | 43, Client Instance Check |
| Phase | F, Ship and Monitor |
| Carried out by | Claude Code, with the skills below; David does the hand actions |
| Runs for | Every release run of a product |
| Previous step | 42A |
| Next step | 52 |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |
| Conditional | No; test RL-10 only at a first release |

A first release is a release of a product for which no run has passed the gate `production-released`.

## Inputs

| Input | Where |
|---|---|
| Test client instance | Address: `C:\dev\dev-{slug}\{app}\tests\ts-config.yaml`, `signin_addresses.test_client`; client record of Step 51, `pdlf-outputs\g51\`. For `mb-1-fda`, Mybizz's own front desk is not tested here; Mgmt moves it at Step 44. |
| Heartbeat | The test client's screen in Mgmt, read by David |
| Release version and schema fingerprint | The release's screen in Mgmt, read by David |
| Hosting specification | [[[default:specifications-global/spec-client-instance-hosting\|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) |

## Outputs

| Output | Where |
|---|---|
| Results | `pdlf-outputs\f43\{slug}-f43-{run}-results.md`: smoke test, heartbeat, SC-14 and, at a first release, RL-10 |
| Health baseline | `pdlf-outputs\f43\{slug}-f43-{run}-baseline.md`: the figures of `/canary` and of the heartbeat |
| Ledger | the Step 43 `steps` row; its BFT record |
| Test results | `pdlf-outputs\f43\{slug}-f43-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\f43\{slug}-f43-{run}-receipt.md` |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `43` |
| `step_type` | `skill` |
| `skill_family` | `gstack` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `complete` when every check passes |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\f43\{slug}-f43-{run}-results.md` |
| `inputs_used` | Step 42A |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (client instance hosting, deployment, client activation runbook); `security-global\cloud\`; `test-suite\` |
| The project | `pdlf-outputs\g51\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| GStack `/qa-only` | The quick smoke test, report only |
| GStack `/canary` | The health baseline |
| `ts_signin.py` | A signed-in session for the smoke test |
| `gitleaks` | The secret scan of what the step wrote |

## Fixed answers for `/qa-only`

| Question in the skill | Answer |
|---|---|
| Mode | `--quick` |
| Address to test | The test client instance |
| Sign-in | The session `ts_signin.py` saved; no password is typed or asked of David |
| What to test | Sign in, read one record, write one `TEST_` record, remove it |
| Fixing what it finds | No: report only |
| Web search, pictures, second AI, upgrade, routing rules | Declined ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |

## Fixed answers for `/canary`

| Question in the skill | Answer |
|---|---|
| Mode | `--baseline` |
| Address | The test client instance |
| Working folder | The project library |
| Which pages | The home page, the sign-in page, every public page and the Owner's dashboard |
| A baseline is already there | Replace it: it belongs to an earlier release |
| Web search, pictures, second AI, upgrade, routing rules | Declined ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (client instances); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (releases); [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) (a new client); [[[default:security-global/testing/sec-testing-live-verification-standard]]](C:/dev/project-library-global/security-global/testing/sec-testing-live-verification-standard.md) (proof on the live system); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-f-ship-and-monitor/f42a-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42a-config.md) (the regression result); [[[pdlf:app-factory/phase-g-platform-and-launch/g51-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g51-config.md) (the test client); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/how-to/app-server/_index]]](C:/dev/project-library-global/anvil-docs/how-to/app-server/_index.md) (the App Server); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-test-spec]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-test-spec.md).
- **Topics:** PDLF; hosting; testing.
