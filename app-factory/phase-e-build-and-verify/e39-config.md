---
title: "e39-config"
doc-id: "mb-a9424736"
updated: "2026-12-30"
type: step
tags: ["PDLF", "testing"]
aliases: ["mb-a9424736"]
---
# Step 39 — Triage: Configuration

The fixed values of Step 39. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e39-reference|Step 39 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e39-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e39-explainer|Step 39 Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e39-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e39-test-spec|Step 39 Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e39-test-spec.md).

`{app}`, `{app-run}`, `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 39, Triage |
| Phase | E, Build and Verify |
| Carried out by | Claude Code, with the skills below. Items 1 to 16 of the reference by the ticket's subagent; the group review and the gate by the Controller; the closing by the Orchestrator. David tries the features and answers the gate |
| Runs for | Every ticket of the run, once each, in build order |
| Previous step | 38A |
| Next step | 35 of the next ticket of the group, with a new subagent; after the last ticket of the group, the group review; after the last group, 41 |
| Stops for David | A decision only he may make; the group review |
| Gate | `build-verified`, for this ticket, asked once for the whole group ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)) |
| BFT level | Full (gate) |
| Sentinel scrutiny | None. The findings of its earlier reviews are triaged here |
| Conditional | No. A fix round only when a finding is to be fixed |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `test-suite\`; `specifications-global\` (Anvil platform standards, severity) |
| The project | `pdlf-tickets\{run}\`; `pdlf-outputs\`, the step folders `e35\` to `e38a\`; `docs-local\design\{run}\`; `docs\agents\` |

## Skills and tools

| Skill or tool | Used for, with its fixed answers |
|---|---|
| `triage` | A typed-only skill: the agent reads and follows it. Its list is the findings files and `triage_findings`; it reads and makes no GitHub issue, comment or label. It waits for no direction, grills nobody, writes no `.out-of-scope\` file and runs no setup: without the label file the step stops. Each finding gets one category and one label; the brief for a fix is its entry in the triage record |
| `diagnosing-bugs` | The root cause of each finding to be fixed, before its test is written |
| `ts_local.sh`, `ts_report.py`, `ts_scan.py` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `ts_signin.py` | `check`, and for Mgmt after launch `make`, `login` and `remove`, as [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality\|Policy: Testing and Quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md), Signing in, sets out |
| `browse` | Mgmt after launch only: loads David's test session and opens the browser visibly for him (`handoff`). GStack's own browser, not Aside; no upgrade, no project `CLAUDE.md` rules ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |
| `gitleaks` | The secret scan |

## Inputs

| Input | Where |
|---|---|
| Findings | `triage_findings`: every row of the step rows of this run and ticket. Findings files: `{slug}-project-library\pdlf-outputs\` `e36\`, `e37\`, `e38\` `…-findings.md`; `e35a\` `…-test-audit.md` and `…-cso.md`; `e38a\` `…-packages.md` |
| Review notes | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-reviews.md`: `## Choices`, `## For the gate block` |
| Test audit | `## For the gate block` of the `e35a` test audit |
| Pictures of forms | `pdlf-outputs\e36\{slug}-e36-{run}-{ticket}-{form}-{width}-{mode}-{role}.png`; the newest of a form, in `e36\` or a `round-{n}\` folder of it |
| Improvement report | `pdlf-outputs\e40b\{slug}-e40b-{run}-{ticket}-improvements.md` |
| Scan report | `pdlf-outputs\e40\{slug}-e40-{run}-{ticket}-scan.md`, for what was not done |
| Receipts and evidence | Steps 35 to 38A of the ticket |
| Label vocabulary | `{slug}-project-library\docs\agents\triage-labels.md` |
| Ticket | `{slug}-project-library\pdlf-tickets\{run}\{ticket}.md` |
| Rework list | `{slug}-project-library\docs-local\design\{run}\rework.md`, where the run has one |
| The app | `C:\dev\dev-{slug}\{app}`: its code, its `tests\`, `tests\ts-config.yaml` |
| Commit to compare the tests with | The commit Step 37 compares with for this ticket, as [[[pdlf:app-factory/phase-e-build-and-verify/e37-config\|Step 37 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-config.md) sets |

## Which findings are fixed

| Finding | Decided by |
|---|---|
| A fault | Fixed, unless David declines it with his reason |
| A Sentinel Flag or Escalate | David, when it is to be declined |
| Shown by evidence to be no fault | The agent declines it, with that evidence as the reason; it is listed on the gate block |
| A change to what the app does, or removal of something made before PDLF | David |
| A new module, table or screen, or a change to an approved document | David, as [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), A Change After a Gate, sets |
| Still there after a fix round | Another round, by rule 1 of Failure and Flag Rules of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline\|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) |

## The fix round

The rule is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), The Ticket Run, Corrections and the Fix Round, and A Second Pass. The passes of a ticket are numbered: the first run of Steps 35 to 38A is pass 1, the first fix round pass 2, and so on. Before a pass, the files of the ticket's earlier pass move to `round-{n}\` in their step folder:

| Step folder | Stays in place and gains a section; everything else of the ticket moves |
|---|---|
| `e35\` | `…-reviews.md` |
| `e35a\` | `…-test-audit.md`, `…-cso.md` |
| `e36\`, `e37\`, `e38\` | `…-findings.md` |
| `e38a\` | Nothing stays |

The round's one commit:

| Ticket | Command |
|---|---|
| Of the app | `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {app} "{ticket}"` |
| Of `mb-5-mgmt-deploy` | `bash /mnt/c/mybizz/scripts/pdlf-commit.sh mb-5-mgmt mb-5-mgmt-deploy "{ticket}"` |

## Gate summary block

One block for the whole group, shown at the group review:

```
██████████████████████████████████████████████
█  GATE — build-verified, group {n} of {m}
█
█  Step: 39   Run: {run}   Tickets: {first} to {last}   BFT: Full — all six passed for each
█  Whole suite passing. No finding open. Receipts of Steps 35 to 38A match their evidence.
█
█  A yes signs off these tickets and lets the next group start.
█
█  TRY IN THE BROWSER, at {address}:
█  {for each ticket: its name in plain words, then numbered actions, each with its role and what
█   counts as right; every screen of the ticket is opened by one of them}
█
█  FOR YOUR INFORMATION, for each ticket:
█  1. Problems found and fixed: {number, and the ones that matter in one line each}
█     Findings declined, each with its reason: {list}
█  2. Functions added to the plan: {list}
█  3. Tests strengthened, merged or removed: {list}
█  4. Technical choices made: {list}
█
█  Pass this gate? (yes / no / yes except ticket {nn})
██████████████████████████████████████████████
```

The address is `signin_addresses.hosted_app1` of `ts-config.yaml`. An empty list says "none". The actions cover each ticket's acceptance tests in the browser, in one order David can follow from top to bottom across the group; until the sign-in form exists, he tries them signed out.

## David's own accounts

At the group review of the group that builds the sign-in form of f-001, the list below stands above the gate block, filled in for the app. The accounts are his: no name starts with `TEST_`, they stay, and neither `ts_signin.py`, test IN-18 nor any clean-up touches them. A release carries no data, so they never reach App 2, App 3 or a client.

| # | Where | What David does |
|---|---|---|
| 1 | Anvil editor, `{app}`, Server console | Creates the first Owner with his own email address: `create_owner_account`, with the line to paste filled in from the server module |
| 2 | His email and the browser, at the app's address | Opens the set-password link, sets a password and enrols his own passkey |
| 3 | The app, signed in as Owner | Invites one Manager, one Admin and one Staff, each with an email address of his |
| 4 | His email and the browser | Accepts each invitation and enrols its second factor |
| 5 | The app, or the Server console | Creates one Customer the way the app offers; where no screen does yet, with the line the agent gives him |

A role the app cannot yet make is added to the review of the group that builds the screen for it. For Mgmt the roles are Owner and Staff.

## For Mgmt

Mgmt (`app_number` 5) is not a client instance.

| Item | For Mgmt |
|---|---|
| Roles | Owner, Staff and signed out |
| Language | English screens only: `screens_english_only: true` |
| Once `production-released` has passed for the run `mgmt` | David tries on the local runtime, as [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 3, "Mgmt after launch", sets out. The agent starts it, makes a `TEST_` user of each role to be tried, signs it in, opens the visible browser with that session for him, and removes the users after his answer |

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`:

| Item | For that repository |
|---|---|
| Fix round | Rows go back as for any ticket; Steps 36 and 38A are `skipped` again |
| Whole suite | Includes that repository's tests |
| Gate block | In place of what to try, the list of the runner's jobs and their results from Step 38 |

## Outputs

| Output | Where | Read by |
|---|---|---|
| Triage record | `pdlf-outputs\e39\{slug}-e39-{run}-{ticket}-triage.md` | David at the gate |
| Closed ticket | `pdlf-tickets\{run}\{ticket}.md`, with a `## Closed` section | 41 |
| Rework items marked cleared | `docs-local\design\{run}\rework.md` | 41 |
| The app's commit | Line `App commit:` of the Step 39 receipt; line `Deploy commit:` too where `mb-5-mgmt-deploy` exists | Step 37 of the next ticket; 41 |
| Findings decided | `triage_findings` | 41 |
| Test results | `pdlf-outputs\e39\{slug}-e39-{run}-{ticket}-checks.xml`; `…-suite.xml` | 41 |
| Step Receipt | `pdlf-outputs\e39\{slug}-e39-{run}-{ticket}-receipt.md` | Step 37 of the next ticket; 41 |
| Ledger | the Step 39 `steps` row for the ticket; its BFT record | Step 35 of the next ticket; 41 |
| Gate | the `gates` row `build-verified`, written by David | Step 35 of the next ticket; 41 |

All paths without a repository name are inside `{slug}-project-library\`.

The triage record has these headings:

| Heading | Holds |
|---|---|
| `## Findings` | A table: finding, step, severity, category, label, decision, reason, pass in which it was fixed |
| `## Fix round {n}` | For each fix: root cause, the test that fails first, the change, the commit |
| `## Gate block` | This ticket's part of the block |
| `## David's answer` | His answer, and on a no his words |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `39` |
| `step_type` | `gate` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start, while the ticket waits for its group and while the gate is offered; `complete` after the gate passes; `blocked` when David says no |
| `blockers` | On a no, his reason |
| `notes_for_next_session` | The last finished item, and `fix round, pass {n}` while one runs. First line `Ready for the group review` once only the gate is left |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\e39\{slug}-e39-{run}-{ticket}-triage.md` |
| `inputs_used` | Steps 35 to 38A |
| `gates` row | Written by David with `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} build-verified {run} {ticket} {ticket} ...`; the agent only reads it |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (the build-verified gate); [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md) (signing in for tests); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (the ticket); [[[pdlf:app-factory/phase-e-build-and-verify/e35-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-config.md) (the build); [[[pdlf:app-factory/phase-e-build-and-verify/e35a-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-config.md) (test results); [[[pdlf:app-factory/phase-e-build-and-verify/e36-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e36-config.md) (design findings); [[[pdlf:app-factory/phase-e-build-and-verify/e37-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-config.md) (code findings); [[[pdlf:app-factory/phase-e-build-and-verify/e38-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38-config.md) (quality findings); [[[pdlf:app-factory/phase-e-build-and-verify/e38a-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38a-config.md) (package findings); [[[pdlf:app-factory/phase-e-build-and-verify/e40-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40-config.md) (the scan); [[[pdlf:app-factory/phase-e-build-and-verify/e40b-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40b-config.md) (the improvements); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-e-build-and-verify/e39-test-spec]]](C:/pdlf/app-factory/phase-e-build-and-verify/e39-test-spec.md).
- **Topics:** PDLF; testing.
