---
title: "f42a-config"
doc-id: "mb-1de372f7"
updated: "2026-12-28"
type: step
tags: ["PDLF", "testing", "hosting"]
aliases: ["mb-1de372f7"]
---
# Step 42A — Release Regression: Configuration

The fixed values of Step 42A. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-f-ship-and-monitor/f42a-reference|Step 42A Reference]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42a-reference.md). What the step is and why: [[[pdlf:app-factory/phase-f-ship-and-monitor/f42a-explainer|Step 42A Explainer]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42a-explainer.md). What it must prove: [[[pdlf:app-factory/phase-f-ship-and-monitor/f42a-test-spec|Step 42A Test Specification]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42a-test-spec.md).

`{app}`, `{app-run}`, `{run}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) sets them.

## Identity

| Item | Value |
|---|---|
| Step | 42A, Release Regression |
| Phase | F, Ship and Monitor |
| Carried out by | Claude Code, with the skills below; David does the hand actions |
| Runs for | Every release run of a product |
| Previous step | 51 |
| Next step | 43 |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |
| Conditional | No |

## Inputs

| Input | Where |
|---|---|
| Test client instance | Address: `C:\dev\dev-{slug}\{app}\tests\ts-config.yaml`, `signin_addresses.test_client`. For `mb-1-fda`, Mybizz's own front desk is not tested here; Mgmt moves it at Step 44. |
| `TEST_` users of every role | Made at Step 51; `ts_signin.py` reads them from its own file, which the agent never opens |
| Release on the test client instance | Client record of Step 51, `pdlf-outputs\g51\` |
| Release image | `pdlf-outputs\f42\{slug}-f42-{run}-image.md`, line `Release image:` |
| Flows to test | `user-flows.md` and the test plans of the app's documents |
| Assessment plan | The app's threat model, in the app's documents |
| Public pages and checkout tests | `C:\dev\dev-{slug}\{app}\tests\browser\` |

## Outputs

| Output | Where |
|---|---|
| Findings | `pdlf-outputs\f42a\{slug}-f42a-{run}-findings.md` |
| Assessment results | `pdlf-outputs\f42a\{slug}-f42a-{run}-assessment.md`: the release part of the assessment plan, and the headers and TLS record |
| Ledger | the Step 42A `steps` row; its BFT record |
| Test results | `pdlf-outputs\f42a\{slug}-f42a-{run}-checks.xml`; the Firefox and WebKit results, `{slug}-f42a-{run}-browsers.xml` |
| Step Receipt | `pdlf-outputs\f42a\{slug}-f42a-{run}-receipt.md` |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `42A` |
| `step_type` | `skill` |
| `skill_family` | `gstack` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `complete` when every flow passes |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\f42a\{slug}-f42a-{run}-findings.md` |
| `inputs_used` | Step 51 |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `test-suite\`; `security-global\testing\` |
| The project | `docs-local\user-flows.md`; `docs-local\design\`; `pdlf-outputs\f42\`, `g51\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| GStack `/qa-only` | Every flow in Chrome, report only |
| `ts_signin.py` | A signed-in session for each role |
| Playwright, through `ts_local.sh` | Public pages and checkout in Firefox and WebKit |
| `security-audit-methodology` | The release part of the assessment plan |
| `gitleaks` | The secret scan of what the step wrote |

GStack's `/qa` is not used, because it commits its own fixes.

## Fixed answers for `/qa-only`

| Question in the skill | Answer |
|---|---|
| Mode | The full run; `--quick` and `--regression` are not used |
| Address to test | The test client instance |
| Sign-in | The session `ts_signin.py` saved for the role; no password is typed or asked of David |
| What to test | The flows in the inputs, through the app's pages |
| Fixing what it finds | No: report only |
| Web search, pictures, second AI, upgrade, routing rules | Declined ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |

## Links

- **Governs:** [[[default:security-global/testing/sec-testing-regression-prevention]]](C:/dev/project-library-global/security-global/testing/sec-testing-regression-prevention.md) (tests after a release); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the app's documents); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (user flows); [[[pdlf:app-factory/phase-f-ship-and-monitor/f42-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42-config.md) (the image); [[[pdlf:app-factory/phase-g-platform-and-launch/g51-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g51-config.md) (the test client); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-f-ship-and-monitor/f42a-test-spec]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42a-test-spec.md).
- **Topics:** PDLF; testing; hosting.
