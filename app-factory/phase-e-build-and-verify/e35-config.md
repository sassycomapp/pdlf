---
title: "e35-config"
doc-id: "mb-d062d332"
updated: "2027-01-01"
type: step
tags: ["PDLF", "screens", "security", "testing"]
aliases: ["mb-d062d332"]
---
# Step 35 — Build Tickets: Configuration

The fixed values of Step 35. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e35-reference|Step 35 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e35-explainer|Step 35 Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e35-test-spec|Step 35 Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-test-spec.md).

`{app}` (the app's folder), `{app-run}` (the app's own run), `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 35, Build Tickets |
| Phase | E, Build and Verify |
| Carried out by | Claude Code, with the skills below. The QC carries out the Sentinel review, and inspects and locks the ticket. David tries the features and answers the gate |
| Runs for | Every ticket of the run, once each, in build order. A run of the step is named by the ticket's number and name, for example `05-f-001-sign-in-and-second-factor` |
| Previous step | As "The dependencies" of Step 1 Configuration sets |
| Next step | 35 for the next ticket of the group; after the last ticket of the group, the group review; after the last group, 41 |
| Stops for David | The package report, only when packages changed; a decision only he may make; the group review |
| Gate | `build-verified`, for each ticket, asked once for the whole group ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)) |
| BFT level | Full |
| Sentinel scrutiny | Very High |
| Conditional | No. Forms, wiring, rework items, the scan, the package check and payments only where the ticket has them |

## The activities

| No. | Name | Skill or tool |
|---|---|---|
| 1 | Start check | None |
| 2 | Access rules | None |
| 3 | Server code | `tdd`, `server-code`, `client-modules`, `data-models`, `codebase-design`, `secure-software-engineering`, `anvil-yaml` |
| 4 | Forms | `mb-form-builder` |
| 5 | First save | `gitleaks`, `pdlf-commit.sh` |
| 6 | Wiring | `client-forms` |
| 7 | Wider tests | `tdd` |
| 8 | Test audit | `test-audit` |
| 9 | Architecture scan | `graphify`, `improve-codebase-architecture`, `codebase-design` |
| 10 | Improvements | `codebase-design`, the Anvil skill for the code |
| 11 | Whole suite | `ts_local.sh`, `ts_scan.py` |
| 12 | Second save | `gitleaks`, `pdlf-commit.sh` |
| 13 | Package check | `pip-audit`, `/cso --supply-chain` |
| 14 | Code review | `code-review` |
| 15 | Security check | `bandit`, `/cso --diff` |
| 16 | Sentinel | `mb-sentinel-review`, by the QC |
| 17 | Corrections from the reviews | `diagnosing-bugs`, `tdd` |
| 18 | Test users | `ts_signin.py` |
| 19 | Design review | `browse` |
| 20 | Quality testing | `/qa-only` |
| 21 | Speed | `benchmark` |
| 22 | Clean-up | `ts_signin.py` |
| 23 | Triage and corrections | `triage`, `diagnosing-bugs`, `tdd` |
| 24 | Final suite | `ts_local.sh` |
| 25 | Final checks | `ts_signin.py`, `gitleaks` |
| 26 | Report and receipt | `ts_report.py` |
| 27 | Inspection and lock | `pdlf-task.py`, the QC |
| 28 | Group review | None |
| 29 | Gate | `pdlf-gate.sh`, by David |
| 30 | Close the tickets | None |

## Start check

| Ticket | Must be true |
|---|---|
| The first ticket of a run | Step 34 of the run is `complete`, and its gate `architecture-verified` is passed |
| A later ticket of the same group | Step 35 of the previous ticket is `complete`, or ready for the group review |
| The first ticket of a later group, also a ticket Step 41 writes | Step 35 of every ticket before it is `complete`, and its gate `build-verified` is passed |
| A correction's ticket | The run's entry row is `complete`, and the app's own run is `complete` to Step 41 |
| The correction ticket of a `release` run | The run's entry row is `complete` |

## The commit to compare with

| Ticket | Commit |
|---|---|
| The first ticket of a run | The one in Step 33's receipt, `pdlf-outputs\d33\{slug}-d33-{run}-receipt.md` |
| The first ticket Step 41 writes in a `release` run | `start_commit` of the entry record |
| A later ticket, also any other ticket Step 41 writes | Line `App commit:` of the previous ticket's receipt, `pdlf-outputs\e35\{slug}-e35-{run}-{previous ticket}-receipt.md` |
| The correction ticket the entry writes | `start_commit` of the entry record |
| What a correction changed (activities 17 and 23) | The last `Commit reviewed` of the ticket's report |
| A ticket outside the app | The parent of the oldest commit named `{ticket}` in the repository; where that commit has none, every file is reviewed |

## When the scan runs

A module is a Python file under `server_code\`, or one under `client_code\` that is neither a form's class nor a translation file. The scan runs when one of these lists a module, `{commit}` being the commit to compare with:

```text
git -C /mnt/c/dev/dev-{slug}/{app} diff --name-only {commit}
git -C /mnt/c/dev/dev-{slug}/{app} ls-files --others --exclude-standard
```

## A clear improvement

The agent decides each finding of the scan. It is marked `apply` only when all of these are true; otherwise it is marked `not done`, with the reason.

| It | Meaning |
|---|---|
| Is rated `Strong` | By the skill's own rating |
| Stays in the plan | Inside the modules of `scaffold-spec.md`; no new module; contradicts no ADR |
| Changes nothing seen from outside | No server function's name, arguments, result or access rule; no table, screen or behaviour |
| Touches the ticket's code | Files the ticket added or changed |
| Keeps every test | Every existing test can pass unchanged |

## When the package check runs

It runs when `server_spec` in the app's `anvil.yaml`, or the requirements of the test tools, differ from their value at the commit to compare with. It also runs for the first ticket of a run, so that every run begins from checked packages. For a ticket of `mb-5-mgmt-deploy` it reads that repository's requirements file, and Anvil's report is not asked for.

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\` (the ticket's feature, and the features whose flows are run); `docs-platform\` (`mo-ui-production`, the authoritative schema's global rules); `specifications-global\`; `policy-global\`; `security-global\`; `adr-global\`; `test-suite\` |
| The project | `pdlf-tickets\{run}\`; `features\`; `docs-local\`; `docs-standard-local\`; `adr-local\`; `docs\agents\`; `pdlf-outputs\d33\`; `pdlf-outputs\a05\` or `a10\` (a correction) |
| `m3-custom-theme-project-library` | `docs\` |

The Librarian's files for a ticket stand in the ticket's own folder, `pdlf-outputs\e35\librarian\{ticket}\`.

## Skills and tools

| Skill or tool | Used for, with its fixed answers |
|---|---|
| `tdd` | Every behaviour test-first, and the test plan's edge-case, integration and security tests. Seams: those `scaffold-spec.md` sets. Behaviours: those of the ticket and the test plan. No question goes to David |
| `server-code`, `client-modules`, `data-models` | Server code, client modules and data flow. The ticket's files only; the architecture `scaffold-spec.md` sets |
| `anvil-yaml` | An app setting the ticket needs. Never `db_schema`: tables are Step 17's |
| `codebase-design` | The code, and each improvement, inside its planned modules. No new module |
| `secure-software-engineering` | The ticket's security criteria, built and tested |
| `diagnosing-bugs` | The cause of every failure and finding, before its correction |
| `mb-form-builder`, which follows `client-forms` | The ticket's forms and no others. When its gate stops it, the step stops |
| `client-forms` | The wiring: filling the empty event handlers, each as the form's spec sheet states. Handler bodies only; no component, layout, name or style of a form is changed |
| `test-audit` | Weak or duplicate tests in the ticket's test files only. Report only: it asks nothing and changes nothing |
| `improve-codebase-architecture` | The scan. Typed-only: the agent reads its `SKILL.md` and follows it. The ticket's code only, so it does not ask where to look; a plain Markdown report in place of the web page, opened for nobody; the glossary is the project's `GLOSSARY.md` and the ADRs are those of `adr-global` and `adr-local`; it asks which finding to explore: none; no questioning round; it writes no glossary and no ADR |
| `graphify` | The code graph of the app, from its code files only, `--no-viz`, as the evidence of coupling. Never kept: `graphify-out\` is left out of Git |
| `pip-audit` | The app's server packages (`anvil.yaml`, `server_spec`) and the test tools' environment |
| `cso`, as `/cso --supply-chain` | The ticket's dependencies and tooling, in `{app}` only; report, change nothing |
| `code-review` | Standards and ticket, one after the other, in this session: no agent is started for them. The fixed point is the commit to compare with; the specification is the ticket, the test plan, `scaffold-spec.md`, the feature folder, the screens and the spec sheets, given by path; the standards are those below; there is no issue tracker and its setup is not run |
| `cso`, as `/cso --diff --base {commit}` | The security of the changes. No repair proposals beyond the finding |
| `mb-sentinel-review` | The security review of the whole change, Very High, by the QC, as `/mb-sentinel-review 35` with the ticket. A Flag or Escalate is recorded and the run goes on |
| `browse` | Each form, running, and the evidence pictures. Loads the sessions `ts_signin.py` saved |
| `/qa-only` | Every action and flow, in the browser, at its most thorough level. The address, the flows and the signed-in sessions are given to it, so it asks for none. Report only |
| `benchmark` | The speed of each page of the ticket's forms, against the budgets of test BR-06. It sets no baseline and changes nothing |
| `triage` | Typed-only: the agent reads and follows it. Its list is `triage_findings`; it reads and makes no GitHub issue, comment or label. It waits for no direction, grills nobody, writes no `.out-of-scope\` file and runs no setup: without the label file the step stops. Each finding gets one category and one label |
| `ts_local.sh`, `ts_scan.py`, `ts_signin.py`, `ts_report.py`, `bandit` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `gitleaks` | The secret scan |

For every GStack skill (`test-audit`, `cso`, `browse`, `/qa-only`, `benchmark`): GStack's own browser, not Aside (`GSTACK_SKIP_ASIDE=1`); actions on hosted App 1 with `TEST_` data are allowed; it never types a password or code; reports go to `pdlf-outputs\e35\`; no web search, no mock-ups, no second AI, no upgrade, no project `CLAUDE.md` rules ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8).

Not used: Matt Pocock's `implement`, GStack's `/design-review` and GStack's `/review`, because each commits or changes work itself.

## Inputs

| Input | Where |
|---|---|
| Ticket | `{slug}-project-library\pdlf-tickets\{run}\{ticket}.md`. `ticket-list.md` in the same folder is not a ticket |
| Entry record | The `inputs_used` of the run's entry `steps` row |
| Feature folder | `scope.md`, `specification.md` and `tests.md` of the ticket's feature, with its adaptation: `project-library-global\shared-features\shared-f-nnn\` and `{slug}-project-library\features\{slug}-f-nnn\` and `-a\` |
| Screens | The `screens.md` of the ticket's feature and its adaptation: the sections of the ticket's forms |
| Design system | `{slug}-project-library\docs-local\DESIGN.md` |
| Scaffold specification | `{slug}-project-library\docs-standard-local\scaffold-spec.md` |
| Application schema | `{slug}-project-library\docs-local\application-schema.md` |
| Glossary and decisions | `{slug}-project-library\docs-local\GLOSSARY.md`; `adr-local\` |
| Access matrix and threat model | `{slug}-project-library\docs-local\design\{app-run}\` |
| Test plan | `{slug}-project-library\docs-local\design\{run}\test-plan.md`; for the critical flows, the `test-plan.md` files among the app's documents |
| User flows | `{slug}-project-library\docs-local\user-flows.md` |
| Rework and disposition lists | `{slug}-project-library\docs-local\design\{run}\rework.md` and `disposition.md`, where the run has them |
| Label vocabulary | `{slug}-project-library\docs\agents\triage-labels.md` |
| The app and its test settings | `C:\dev\dev-{slug}\{app}`; `tests\ts-config.yaml` (`signin_addresses`, `signin_form`), `tests\component-inventory.yaml` |
| Theme components | `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\` |
| Method | [[[default:docs-platform/mo-ui-production\|UI Production Method]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md), section 4 |

## Standards

| Standard | Covers |
|---|---|
| The `SKILL.md` of Anvil's `server-code`, `client-modules`, `client-forms`, `data-models` and `anvil-yaml` | How Anvil code, forms, data and settings are written |
| [[[default:specifications-global/spec-anvil-platform-standards\|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) | Mybizz's Anvil patterns |
| [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications\|Common Aspects for Mybizz Anvil Applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) | The aspects every app shares |
| [[[default:specifications-global/spec-ui-standards\|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) and the approved screen requirements | The forms and spec sheets |
| [[[default:specifications-global/spec-testing-methodology-standards\|Testing Methodology Standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) | The tests |

## For a correction

| Input | Where a correction finds it |
|---|---|
| Ticket and diagnosis | The entry writes both: `pdlf-tickets\{run}\{ticket}.md` and `pdlf-outputs\a05\` or `a10\{slug}-a{nn}-{run}-diagnosis.md` |
| Screens, application schema, scaffold specification, access matrix, threat model | The app's current ones |
| Test plan | The test plan of the feature the fault is in, among the app's documents |
| For a ticket Step 41 writes | The ticket is the diagnosis: it holds each failure with its test and evidence, and names the findings file of the step that failed |
| Rework and disposition lists | None |

A new table, screen or module makes the correction a feature: the step stops. A change to an existing screen is made in its `screens.md` after David's yes.

## Saving the app

Each with `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {app} "{ticket}"` (for Mgmt, `{app}` is `mb-5-mgmt`). The code reaches GitHub, and from there Anvil.

| Activity | Why |
|---|---|
| 5, First save | The review compares the wiring with this commit |
| 12, Second save | The reviews and the browser use saved code only |
| 17 and 23, where something was corrected | What was corrected is looked at again from saved code |

Saving says `SAVED` when the app is level with GitHub. Where hosted App 1 does not yet show the saved code, wait a minute and read it again. Where Anvil reports that the app and GitHub are out of step, David chooses **Merge changes** in the Anvil editor, never **Discard the remote changes**: a hand action only he can do.

## Signing in

The step makes its own `TEST_` users, and removes them ([[[pdlf:pdlf-library/policy-local/pol-testing-and-quality|Policy: Testing and Quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md), Signing in). On hosted App 1, at the address in `ts-config.yaml`, `signin_addresses.hosted_app1`, the tool runs as `bash ts_local.sh APP_FOLDER run-hosted ts_signin.py ...` with `make ROLE...`, `login ROLE --url URL --state FILE`, `remove` and `check`; `login` prints the `browse` commands that load the session. A session ends after 30 idle minutes: run `login` again. Run `remove` before any `ts_local.sh start` while hosted `TEST_` users exist. Until the sign-in form exists, the forms and flows are tried signed out. The sign-in ticket checks the layouts for every role.

## The views of the design review

| Which | Width | Mode | Pictures |
|---|---|---|---|
| Each form, in the role that sees the most of it by its screen requirement | 390 px and 1440 px | Light and dark | All four |
| Each form, in every other role the access matrix lets use it, and signed out where it is public | 1440 px | Light | One check that the role sees only what it may; a picture only where the screen differs or a finding needs it |

Each form is checked for:

| Subject | Check |
|---|---|
| Screen requirement | Every element present, with the theme component, role, text and empty state it gives, and nothing extra |
| Theme | No plainer component where the requirement names a better one; no colour, font or spacing that differs from the theme and `DESIGN.md` |
| Accessibility ([[[default:specifications-global/spec-ui-standards\|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) section 13) | Keyboard order; visible focus; names on icon buttons; error messages that say what to fix; no state shown by colour alone |
| Always-available controls | The tooltips switch, help videos and dashboard button work |
| Sensitive data | Nothing sensitive in a page address or in browser storage |

## The flows run

| Flows | Which |
|---|---|
| The ticket's own | Every action of every spec sheet of the ticket's forms, and every flow of the ticket, as each role and signed out |
| Features the ticket changes or depends on | The flows of each such feature, built in any run: the feature of each ticket named under `Depends on`, and each feature whose forms or server functions the ticket's commits changed |
| Critical | The critical flows of the test plans |

The roles are those of the access matrix.

## Which findings are fixed

| Finding | Decided by |
|---|---|
| A fault | Fixed, unless David declines it with his reason |
| A Sentinel Flag or Escalate | David, when it is to be declined |
| Shown by evidence to be no fault | The agent declines it, with that evidence as the reason; it is listed on the gate block |
| A change to what the app does, or removal of something made before PDLF | David |
| A new module, table or screen, or a change to an approved document | David, as [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure\|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), A Change After a Gate, sets |
| Still there after its correction | Corrected again, by rule 1 of Failure and Flag Rules of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline\|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) |

## Gate summary block

One block for the whole group, shown at the group review:

```
██████████████████████████████████████████████
█  GATE — build-verified, group {n} of {m}
█
█  Step: 35   Run: {run}   Tickets: {first} to {last}   BFT: Full — all six passed for each
█  Whole suite passing. No finding open. Each receipt matches its evidence.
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
| Heartbeat and management token | Tested on the receiving side |
| Exit export and data rights | Mgmt's own daily copy (f-070) and its own retention rules |
| Client isolation | Each instance's token reaches only its own record |
| Payments | Against simulated suppliers in the local runtime; in test mode on hosted App 1 before Mgmt is live |
| The browser, once `production-released` is passed for the run `mgmt` | The local runtime at `http://localhost:3030`, as [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 3, "Mgmt after launch", sets out, with `run` in place of `run-hosted` |
| The group review, once that gate is passed | David tries on the local runtime. Start it and run `ts_signin.py make ROLE` and `ts_signin.py login ROLE --url http://localhost:3030` through `bash ts_local.sh APP_FOLDER run`; then, through `bash ts_local.sh APP_FOLDER browse`, the `goto`, `cookie-import` and `goto` that `login` prints, and `handoff "Try the feature, then answer in Claude"`. After his answer run `browse stop`, `ts_signin.py remove` and `bash ts_local.sh APP_FOLDER stop` |

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`, in `C:\dev\dev-mb-5-mgmt\mb-5-mgmt-deploy`:

| Item | For that repository |
|---|---|
| Level 0 | `bandit` on its Python, `pip-audit` on its requirements, `gitleaks`. No Anvil checks and no `ts_scan.py` |
| Level 1 | Its `pytest` tests, which are also its whole suite |
| Levels 2 and 3 | The runner's jobs, its refusals included, run against Docker on this computer |
| A module | A Python file outside its tests |
| Standards | `spec-testing-methodology-standards`; `security-global\`; the ticket and feature f-074 of Mgmt |
| Skills | No Anvil skill |
| Forms, wiring, pictures, speed, `TEST_` users | None |
| Gate block | In place of what to try, the list of the runner's jobs and their results |
| Saving | `bash /mnt/c/mybizz/scripts/pdlf-commit.sh mb-5-mgmt mb-5-mgmt-deploy "{ticket}"` |

## Where a stopped ticket resumes

At the activity after the last one recorded in the row's `notes_for_next_session`, as [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming, sets out.

## Outputs

| Output | Where | Read by |
|---|---|---|
| Server code, client modules, forms, tests | `{app}\server_code\`, `client_code\`, `tests\` | 41 |
| Spec sheets | `{app}\theme\assets\docs\app{n}\`, `{n}` being the app's own number | 41 |
| Phrase keys | `{app}\client_code\shared\translations\en.py` | 41 |
| Access matrix, confirmed | `docs-local\design\{app-run}\access-matrix.yaml` | 41 |
| Scaffold specification, when a planned module gains a function | `docs-standard-local\scaffold-spec.md` | The next ticket |
| The ticket's report | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-report.md` | David at the gate; 41 |
| Pictures | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-{form}-{width}-{mode}-{role}.png` | David at the gate |
| Security audit report | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-cso.md` | 41 |
| Package reports, only when the package check ran | `…-pip-audit.json`; `…-cso-supply-chain.md`; `…-packages.md` (Anvil's report as copied, and each difference) | 41 |
| Test results | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-checks.xml`; `…-suite.xml`; `…-ts-scan.xml`; `…-bandit.json` | 41 |
| Step Receipt | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-receipt.md`, with the lines `App commit:` and, where `mb-5-mgmt-deploy` exists, `Deploy commit:` | The next ticket; 41 |
| Closed ticket | `pdlf-tickets\{run}\{ticket}.md`, with a `## Closed` section | 41 |
| Rework items marked cleared | `docs-local\design\{run}\rework.md` | 41 |
| Ledger | the Step 35 `steps` row for the ticket; its BFT record; its `triage_findings` rows | The next ticket; 41 |
| Gate | the `gates` row `build-verified`, written by David | The first ticket of the next group; 41 |

All paths without a repository name are inside `{slug}-project-library\`.

The report is one file, written activity by activity. It has these headings:

| Heading | Holds |
|---|---|
| `## Start check` | What was found, and what was corrected |
| `## Scan and improvements` | A table: files, finding, strength, decision (`apply` or `not done`), reason; or that no scan ran |
| `## Packages` | The differences and vulnerabilities; or that no package changed |
| `## Reviews` | The lines `Compared with:` and `Commit reviewed:`; the two reports of `code-review`; what `bandit`, `/cso --diff` and Sentinel found |
| `## Browser` | The flows run, each with its result; the forms looked at |
| `## Speed` | The result of each page against its budget |
| `## Findings` | A table: finding, activity, file or form, severity, category, label, decision, cause, the test that fails first, commit; or the clean-pass statement |
| `## Gate block` | This ticket's part of the block: what to try, problems fixed and declined, functions added, tests changed, technical choices |
| `## David's answer` | His answer, and on a no his words |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `35` |
| `step_type` | `gate` |
| `skill_family` | `claude-code` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start, while the ticket waits for its group and while the gate is offered; `complete` after the gate passes; `blocked` when David says no |
| `blockers` | On a no, his reason |
| `notes_for_next_session` | The last finished activity. First line `Ready for the group review` once only the group review is left |
| `synthesized` | `false` |
| `artifact_path` | `{app}`, or `mb-5-mgmt-deploy` for a ticket outside the app |
| `inputs_used` | Step 34; Step 35 of the previous ticket; or the entry row |
| `triage_findings.source_step` | `35` |
| `triage_findings.triage_label` | `needs-triage` for a new finding, until activity 17 corrects it or `triage` decides it in activity 23 |
| `gates` row | Written by David with `pdlf-gate.sh`; the agent only reads it |

## Links

- **Governs:** [[[default:docs-platform/mo-ui-production]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) (building forms); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (Anvil patterns); [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) (common aspects); [[[default:specifications-global/spec-testing-methodology-standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) (tests first); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (every form); [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md) (signing in for tests); [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (the build-verified gate); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (server functions); [[[default:security-global/requirements/sec-requirements-pre-merge-master-template]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-pre-merge-master-template.md) (code meant for App 2); [[[default:security-global/infrastructure/sec-dependency-skill-supply-chain]]](C:/dev/project-library-global/security-global/infrastructure/sec-dependency-skill-supply-chain.md) (packages and tools); [[[default:security-global/infrastructure/sec-dependency-version-currency]]](C:/dev/project-library-global/security-global/infrastructure/sec-dependency-version-currency.md) (package versions); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (test plan, access matrix and threat model); [[[pdlf:app-factory/phase-b-discover-and-define/b16-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-config.md) (glossary and ADRs); [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (application schema); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (the ticket and user flows); [[[pdlf:app-factory/phase-c-design-and-plan/c20-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c20-config.md) (design system); [[[pdlf:app-factory/phase-c-design-and-plan/c22-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-config.md) (screen requirements); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-config.md) (scaffold specification); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d33-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d33-config.md) (the first commit to compare); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d34-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d34-config.md) (the approved structure); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/client/forms/forms-as-html]]](C:/dev/project-library-global/anvil-docs/client/forms/forms-as-html.md) (form templates); [[[default:anvil-docs/client/component-properties/data-bindings]]](C:/dev/project-library-global/anvil-docs/client/component-properties/data-bindings.md) (data bindings); [[[default:anvil-docs/server/server-modules/_index]]](C:/dev/project-library-global/anvil-docs/server/server-modules/_index.md) (server modules); [[[default:anvil-docs/data-tables/model-classes/patterns]]](C:/dev/project-library-global/anvil-docs/data-tables/model-classes/patterns.md) (model classes); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (transactions); [[[default:anvil-docs/workflows/app-architecture/structuring-your-app]]](C:/dev/project-library-global/anvil-docs/workflows/app-architecture/structuring-your-app.md) (app structure); [[[default:anvil-docs/workflows/security/_index]]](C:/dev/project-library-global/anvil-docs/workflows/security/_index.md) (Anvil security); [[[default:anvil-docs/server/custom-packages/_index]]](C:/dev/project-library-global/anvil-docs/server/custom-packages/_index.md) (Python packages); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-e-build-and-verify/e35-test-spec]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-test-spec.md).
- **Topics:** PDLF; screens; security; testing.
