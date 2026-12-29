---
title: "e38-config"
doc-id: "mb-eaf9d4db"
updated: "2026-12-28"
type: step
tags: ["PDLF", "testing"]
aliases: ["mb-eaf9d4db"]
---
# Step 38 — Quality Testing: Configuration

The fixed values of Step 38. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e38-reference|Step 38 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e38-explainer|Step 38 Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e38-test-spec|Step 38 Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38-test-spec.md).

`{app}`, `{app-run}`, `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 38, Quality Testing |
| Phase | E, Build and Verify |
| Carried out by | Claude Code, with the skills below; a helper tests and measures |
| Runs for | Every ticket of the run, once each, in build order; again in a fix round |
| Previous step | 37 |
| Next step | 38A |
| Stops for David | None |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | High |
| Conditional | No. Payments only when the ticket touches them |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\` (the features whose flows are run); `specifications-global\` (testing methodology standards, integration); `test-suite\` |
| The project | `pdlf-tickets\{run}\`; `features\`; `docs-local\`; `pdlf-outputs\e35\` |

## Skills and tools

| Skill or tool | Used for, with its fixed answers |
|---|---|
| `/qa-only` | Every action and flow of the step, in the browser. GStack's own browser, not Aside (`GSTACK_SKIP_ASIDE=1`). The most thorough level. The address, the flows and the signed-in sessions are given to it, so it asks for none. Actions on hosted App 1 with `TEST_` data are allowed. Never types a password or code. Report only: it fixes and commits nothing. Reports go to `pdlf-outputs\e38\`. No web search, no mock-ups, no second AI, no upgrade, no project `CLAUDE.md` rules |
| `benchmark` | The speed of each page of the ticket's forms, against the budgets of test BR-06. Same browser, sessions, report folder and fixed answers as `/qa-only`. It sets no baseline and changes nothing |
| `browse` | Loading the sessions `ts_signin.py` saved, and the evidence pictures. Same fixed answers |
| `mb-sentinel-review` | The security review, High, as `/mb-sentinel-review 38` with the ticket. A Flag or Escalate is recorded and the run goes on |
| `ts_signin.py` | The `TEST_` users and their sessions, as [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality\|Policy: Testing and Quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md), Signing in, sets out |
| `ts_local.sh`, `ts_report.py` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `gitleaks` | The secret scan |

GStack skills also follow [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8.

## Inputs

| Input | Where |
|---|---|
| Ticket | `{slug}-project-library\pdlf-tickets\{run}\{ticket}.md` |
| Screens | The `screens.md` of the ticket's feature and its adaptation: the sections of the ticket's forms |
| Spec sheets | `C:\dev\dev-{slug}\{app}\theme\assets\docs\app{n}\`, `{n}` being the app's own number: the sheets of every form in the flows |
| User flows | `{slug}-project-library\docs-local\user-flows.md` |
| Test plans | The `test-plan.md` files among the app's documents, for the critical flows. A correction's ticket reads the plan of the feature the fault is in |
| Access matrix | `{slug}-project-library\docs-local\design\{app-run}\access-matrix.yaml` |
| The app and its test settings | `C:\dev\dev-{slug}\{app}`, committed and level with GitHub; `tests\ts-config.yaml` (`signin_addresses`, `signin_form`) |

## The flows run

| Flows | Which |
|---|---|
| The ticket's own | Every action of every spec sheet of the ticket's forms, and every flow of the ticket, as each role and signed out |
| Features the ticket changes or depends on | The flows of each such feature, built in any run: the feature of each ticket named under `Depends on`, and each feature whose forms or server functions the ticket's commits changed |
| Critical | The critical flows of the test plans |

The roles are those of the access matrix. Until the ticket that builds the sign-in form has passed its gate, every flow is run signed out.

## Where it runs

| App | Where |
|---|---|
| Every app | Hosted App 1, at `signin_addresses.hosted_app1` of `ts-config.yaml` |
| Mgmt, once `production-released` has passed for the run `mgmt` | The local runtime at `http://localhost:3030`, as [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 3, "Mgmt after launch", sets out |

## For Mgmt

Mgmt (`app_number` 5) is not a client instance.

| Item | For Mgmt |
|---|---|
| Roles | Owner, Staff and signed out |
| Language | English screens only: `screens_english_only: true` |
| Payments | Against simulated suppliers in the local runtime; in test mode on hosted App 1 before Mgmt is live |

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`, in `C:\dev\dev-mb-5-mgmt\mb-5-mgmt-deploy`:

| Item | For that repository |
|---|---|
| What is run | Every job of the runner, its refusals included, once more from the committed code, against Docker on this computer |
| Browser, `benchmark`, `TEST_` users | None |
| Findings, Sentinel, ledger, receipt | As usual |

## Outputs

| Output | Where | Read by |
|---|---|---|
| Findings, with `## Flows run` | `pdlf-outputs\e38\{slug}-e38-{run}-{ticket}-findings.md`: each finding with its evidence and severity, or a clean pass | 39 |
| Speed results | `pdlf-outputs\e38\{slug}-e38-{run}-{ticket}-benchmark.md` | 39 |
| Evidence pictures and the `/qa-only` report | `pdlf-outputs\e38\{slug}-e38-{run}-{ticket}-{name}` | 39 |
| Findings rows | `triage_findings`, `source_step` `38` | 39 |
| Test results | `pdlf-outputs\e38\{slug}-e38-{run}-{ticket}-checks.xml` | 39 |
| Step Receipt | `pdlf-outputs\e38\{slug}-e38-{run}-{ticket}-receipt.md` | 39 |
| Ledger | the Step 38 `steps` row for the ticket; its BFT record | 39 |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `38` |
| `step_type` | `skill` |
| `skill_family` | `gstack` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start; `complete` when every test has run |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\e38\{slug}-e38-{run}-{ticket}-findings.md` |
| `inputs_used` | Step 37 |

## Links

- **Governs:** [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md) (signing in for tests); [[[default:specifications-global/spec-testing-methodology-standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) (testing standards); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (access matrix and test plan); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (the ticket and user flows); [[[pdlf:app-factory/phase-c-design-and-plan/c22-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-config.md) (screen requirements); [[[pdlf:app-factory/phase-e-build-and-verify/e35-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-config.md) (the build); [[[pdlf:app-factory/phase-e-build-and-verify/e37-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-config.md) (the reviewed code); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-e-build-and-verify/e38-test-spec]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38-test-spec.md).
- **Topics:** PDLF; testing.
