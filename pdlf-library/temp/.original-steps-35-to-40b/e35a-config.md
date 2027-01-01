---
title: "e35a-config"
doc-id: "mb-b18165ee"
updated: "2026-12-28"
type: step
tags: ["PDLF", "testing", "security"]
aliases: ["mb-b18165ee"]
---
# Step 35A — Testing: Configuration

The fixed values of Step 35A. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e35a-reference|Step 35A Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e35a-explainer|Step 35A Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e35a-test-spec|Step 35A Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-test-spec.md).

`{app}`, `{app-run}`, `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 35A, Testing |
| Phase | E, Build and Verify |
| Carried out by | Claude Code, with the skills below |
| Runs for | Every ticket of the run, once each, in build order |
| Previous step | 35 |
| Next step | 40 |
| Stops for David | None |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |
| Conditional | No |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\` (the ticket's feature); `specifications-global\` (testing methodology standards); `test-suite\` |
| The project | `pdlf-tickets\{run}\`; `features\`; `docs-local\design\`; `pdlf-outputs\e35\` |

## Skills and tools

| Skill or tool | Used for, with its fixed answers |
|---|---|
| `tdd` | The test plan's edge-case, integration and security tests. Seams and behaviours: those of the ticket and the test plan. No question goes to David |
| `diagnosing-bugs` | The root cause of every failing test, before its fix |
| `test-audit` | Weak or duplicate tests in the ticket's test files only. Report only: it asks nothing and changes nothing. No upgrade, no project `CLAUDE.md` rules |
| `/cso --supply-chain` | The ticket's dependencies and tooling, in `{app}` only. No web search, no pictures, no second AI, no upgrade, no project `CLAUDE.md` rules; report, change nothing |
| `pip-audit` | The app's server packages (`anvil.yaml`, `server_spec`) and the test tools' environment |
| `ts_local.sh`, `ts_report.py` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `gitleaks` | The secret scan |

GStack skills also follow [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8.

## Inputs

| Input | Where |
|---|---|
| Ticket | `{slug}-project-library\pdlf-tickets\{run}\{ticket}.md` |
| Feature folder | `scope.md`, `specification.md` and `tests.md` of the ticket's feature, with its adaptation: `project-library-global\shared-features\shared-f-nnn\` and `{slug}-project-library\features\{slug}-f-nnn\` and `-a\` |
| Test plan | `{slug}-project-library\docs-local\design\{run}\test-plan.md`; for a correction, the test plan of the feature the fault is in, among the app's documents |
| Access matrix and threat model | `{slug}-project-library\docs-local\design\{app-run}\` |
| The app and its tests | `C:\dev\dev-{slug}\{app}`; `tests\` |
| Testing standards | [[[default:specifications-global/spec-testing-methodology-standards\|Testing Methodology Standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) |

## For Mgmt

Mgmt (`app_number` 5) is not a client instance.

| Item | For Mgmt |
|---|---|
| Heartbeat and management token | Tested on the receiving side |
| Exit export and data rights | Mgmt's own daily copy (f-070) and its own retention rules |
| Client isolation | Each instance's token reaches only its own record |
| Roles | Owner, Staff and signed out |
| Language | English screens only: `screens_english_only: true` |

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`, the step runs as usual on that repository (`C:\dev\dev-mb-5-mgmt\mb-5-mgmt-deploy`). The suite is its `pytest` tests; no Anvil runtime is started. The `pip-audit` check reads its requirements file.

## Outputs

| Output | Where | Read by |
|---|---|---|
| Added tests | `{app}\tests\` | 39, 41 |
| Test audit | `pdlf-outputs\e35a\{slug}-e35a-{run}-{ticket}-test-audit.md`, with `## For the gate block` | 39 |
| `pip-audit` result | `pdlf-outputs\e35a\{slug}-e35a-{run}-{ticket}-pip-audit.json` | 38A |
| Supply-chain report | `pdlf-outputs\e35a\{slug}-e35a-{run}-{ticket}-cso.md` | 39 |
| Findings | `triage_findings` rows, `source_step` `35A` | 39 |
| Test results | `pdlf-outputs\e35a\{slug}-e35a-{run}-{ticket}-checks.xml`; `…-suite.xml` | 39, 41 |
| Step Receipt | `pdlf-outputs\e35a\{slug}-e35a-{run}-{ticket}-receipt.md` | 39 |
| Ledger | the Step 35A `steps` row for the ticket; its BFT record | 39 |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `35A` |
| `step_type` | `skill` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start; `complete` when every test passes |
| `synthesized` | `false` |
| `artifact_path` | `{app}\tests\`, or the tests of `mb-5-mgmt-deploy` |
| `inputs_used` | Step 35 |

## Links

- **Governs:** [[[default:specifications-global/spec-testing-methodology-standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) (testing standards); [[[default:security-global/infrastructure/sec-dependency-skill-supply-chain]]](C:/dev/project-library-global/security-global/infrastructure/sec-dependency-skill-supply-chain.md) (packages and tools); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (test plan and threat model); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (the ticket); [[[pdlf:app-factory/phase-e-build-and-verify/e35-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-config.md) (the build); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-e-build-and-verify/e35a-test-spec]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-test-spec.md).
- **Topics:** PDLF; testing; security.
