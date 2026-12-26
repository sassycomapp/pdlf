---
title: "e40b-config"
doc-id: "mb-25f93005"
updated: "2026-12-26"
---
# Step 40B — Improvements: Configuration

The fixed values of Step 40B. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e40b-reference|Step 40B Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40b-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e40b-explainer|Step 40B Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40b-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e40b-test-spec|Step 40B Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40b-test-spec.md).

`{app}` (the app's folder), `{app-run}` (the app's own run), `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 40B, Improvements |
| Phase | E, Build and Verify |
| Carried out by | Claude Code, with the skills below; David commits at Stop 2 |
| Runs for | Every ticket of the run, once each, in build order |
| Previous step | 40 |
| Next step | 36 |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |
| Conditional | Yes; `skipped` when the scan report marks nothing `apply`. Stop 2 stands either way |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (`spec-anvil-platform-standards`); `test-suite\` |
| The project | `docs-standard-local\`; `pdlf-outputs\e40\`, `e35\` and `e35a\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `codebase-design` | Each improvement, kept inside its planned module |
| `server-code` | An improvement in server code |
| `client-modules` | An improvement in a client module |
| `client-forms` | An improvement in a form's code |
| `data-models` | An improvement in how data passes between client and server. No table changes |
| `tdd` | The tests run again, unchanged |
| `diagnosing-bugs` | The root cause of a failing test, before its fix |
| `ts_local.sh`, `ts_scan.py`, `ts_report.py` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `gitleaks` | The secret scan |

## Inputs

| Input | Where |
|---|---|
| Scan report | `{slug}-project-library\pdlf-outputs\e40\{slug}-e40-{run}-{ticket}-scan.md`; none when Step 40 is `skipped` |
| Scaffold specification | `{slug}-project-library\docs-standard-local\scaffold-spec.md` |
| Suite results of the ticket | `pdlf-outputs\e35a\` and `e35\…-suite.xml` |
| Review notes | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-reviews.md` |
| The app and its tests | `C:\dev\dev-{slug}\{app}` |
| Standards | [[[default:specifications-global/spec-anvil-platform-standards\|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) sections 2, 3 and 16 |

## Stop 2

It stands at the end of this step, also when the step is `skipped`, whenever the app holds something uncommitted or not pushed: all the work since Stop 1. One command:

| Where | What David does | Exact command |
|---|---|---|
| WSL terminal | Commits the app | `cd /mnt/c/dev/dev-{slug}/{app} && gcp "{ticket}"` |

Done when the app is clean and level with GitHub and its last commit is named `{ticket}`.

## Outputs

| Output | Where | Read by |
|---|---|---|
| The improvements, committed | `{app}` | 36, 37, 38 |
| Improvement report | `pdlf-outputs\e40b\{slug}-e40b-{run}-{ticket}-improvements.md`: every finding of the scan report with its outcome, `done` or `not done`, and the reason; or the statement that there was none or that no scan ran | 39 |
| "See again" marks | `## The look` of the Step 35 review notes, for a form whose look changed | 39 |
| Ledger | the Step 40B `steps` row for the ticket; its BFT record; a `triage_findings` row with `source_step` `40B` for each failure corrected | 36, 39 |
| Test results | `pdlf-outputs\e40b\{slug}-e40b-{run}-{ticket}-checks.xml`; `…-suite.xml`; `…-ts-scan.xml` | 39 |
| Step Receipt | `pdlf-outputs\e40b\{slug}-e40b-{run}-{ticket}-receipt.md` | 39 |

All paths without a repository name are inside `{slug}-project-library\`.

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`, in `C:\dev\dev-mb-5-mgmt\mb-5-mgmt-deploy`:

| Item | For that repository |
|---|---|
| Skills | No Anvil skill |
| Checks | Its `pytest` tests and `bandit`; no `ts_scan.py`, no Anvil runtime |
| Stop 2 | `cd /mnt/c/dev/dev-mb-5-mgmt/mb-5-mgmt-deploy && gcp "{ticket}"` |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `40B` |
| `step_type` | `optional` |
| `skill_family` | `claude-code` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start; after Stop 2, `complete`, or `skipped` when nothing is marked `apply` |
| `synthesized` | `false` |
| `artifact_path` | `{app}`, or `mb-5-mgmt-deploy` for a ticket outside the app |
| `inputs_used` | Step 40 |
