---
title: "f41-config"
doc-id: "mb-dccc0401"
updated: "2026-12-28"
type: step
tags: ["PDLF", "testing", "hosting", "security"]
aliases: ["mb-dccc0401"]
---
# Step 41 — Release Readiness: Configuration

The fixed values of Step 41. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-reference|Step 41 Reference]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-reference.md). What the step is and why: [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-explainer|Step 41 Explainer]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-explainer.md). What it must prove: [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-test-spec|Step 41 Test Specification]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-test-spec.md).

`{app}`, `{app-run}`, `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them. `{tag}` is this release's tag.

## Identity

| Item | Value |
|---|---|
| Step | 41, Release Readiness |
| Phase | F, Ship and Monitor |
| Carried out by | Claude Code, with the skills below; David downloads the backups, commits where a correction is needed, tags and pushes |
| Runs for | Every run that ends in a release: the app's first run, each feature and correction run, each Release run, and Mgmt's runs |
| Previous step | 39 of the run's last ticket; for a Release run, the entry |
| Next step | 50, after the wait ([[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), The wait); for Mgmt, 44 |
| Stops for David | Missing hosted keys; each backup download; a finding only he may leave open; missing legal texts; the tag command; the end |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | None; Sentinel reviewed every feature in Phase E |
| Conditional | No. The first-release checks only at a first release |

A **first release** is a run of an app that has no tag `v1.0.0` or later.

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `test-suite\`; `shared-features\` (the features whose flows are run); `specifications-global\` (deployment; client app and deploy) |
| The project | `pdlf-tickets\{run}\`; `features\`; `docs-local\`; `docs-standard-local\`; `adr-local\`; `pdlf-outputs\`, the step folders `a04\` to `a10\`, `e38a\` and `e39\` |

## Skills and tools

| Skill or tool | Used for, with its fixed answers |
|---|---|
| `tdd` | Running the whole suite and the release tests. It writes no code in this step |
| `security-audit-methodology` | The pre-release part of the assessment plan in the threat model. Authorized scope: the app of this run |
| `/cso` | A full static scan of `{app}`. Report only: it changes nothing |
| `/qa-only` | Every flow of every feature, in Chrome. GStack's own browser, not Aside (`GSTACK_SKIP_ASIDE=1`). The most thorough level. The address, the flows and the signed-in sessions are given to it. Actions with `TEST_` data are allowed. Never types a password or code. Report only: it fixes and commits nothing |
| `benchmark` | `/benchmark {address} --baseline` for the public pages, or the sign-in page of an app without public pages. Same browser. Run from a new folder in `C:\temp`, never from the app or a repository; its files are copied into the step folder |
| `browse` | Loading the sessions `ts_signin.py` saved. Same fixed answers |
| OWASP ZAP | One passive scan of the app's address, as "The dynamic scan" sets out |
| `ts_local.sh`, `ts_scan.py`, `ts_signin.py`, `ts_report.py` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `wizard` | David's numbered hand actions, written as steps in the conversation, never a script that asks for a key |
| `gitleaks` | The secret scan |

Not used: GStack's `/ship`, because it commits and pushes itself.

Every GStack skill (`/cso`, `/qa-only`, `benchmark`, `browse`) also: no web search, no pictures or mock-ups, no second AI, no upgrade, no project `CLAUDE.md` rules; and follows [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8, the `~/.gstack` check included.

## Inputs

| Input | Where |
|---|---|
| Entry record (route, `app_number`, `start_commit`) | The entry's `steps` row |
| Closed tickets, section `## Closed`, for a run with tickets | `pdlf-tickets\{run}\{ticket}.md` |
| Step 39 receipts, lines `App commit:` and `Deploy commit:` | `pdlf-outputs\e39\{slug}-e39-{run}-{ticket}-receipt.md` |
| Step 39 suite results and test lists | `pdlf-outputs\e39\…-suite.xml`, `…-checks.xml`; the `## Gate block` of `…-triage.md` |
| Step 39 rows, `build-verified` gates, findings | Ledger `steps`, `gates`, `triage_findings` |
| Rework items marked cleared | `docs-local\design\{run}\rework.md`, where the run has one |
| Test plans, requirement indexes, design documents | The app's documents |
| Access matrix and threat model, with its assessment plan | `docs-local\design\{app-run}\` |
| User flows and migration log | `docs-local\user-flows.md`, `docs-local\schema-migration-log.md` |
| Screens and spec sheets | Each feature's `screens.md` and adaptation; `theme\assets\docs\app{n}\` in the app |
| Baseline suite results | `pdlf-outputs\a{nn}\{slug}-a{nn}-{run}-suite.xml`, for a run of entry 04, 05, 06, 09 or 10 |
| Server packages | `pdlf-outputs\e38a\{slug}-e38a-{run}-{ticket}-packages.md`, where any exists; else `server_spec` in the app's `anvil.yaml` |
| The app and its test settings | `C:\dev\dev-{slug}\{app}`, committed and level with GitHub; `tests\`, `tests\ts-config.yaml`. For Mgmt also `mb-5-mgmt-deploy` |
| Mybizz's legal texts for the product (first release) | `C:\data-mybizz-mgt\business\`, the product's or `mybizz-live` folder |

## The release's tag

The tag is `v{major}.{middle}.{last}`. Compare only the app's own tags of `v1.0.0` or later.

| Case | Tag |
|---|---|
| The app has no such tag | `v1.0.0` |
| This run already has a tag (a failure after it was pushed) | The latest tag, last number raised by one |
| A feature run | The latest tag, middle number raised by one, last number 0 |
| A correction run or a Release run | The latest tag, last number raised by one |

The first public release is the latest tag the product holds when it is released, not always `v1.0.0`. `v0.9.x` is for rehearsal only. A tag is never moved or used twice. David is not asked for the number.

## Where the app is tested

| App | Where | Address |
|---|---|---|
| Every app | Hosted App 1; for Mgmt, hosted `mb-5-mgmt` | `signin_addresses.hosted_app1` of `ts-config.yaml` |
| Mgmt, once `production-released` has passed for the run `mgmt` | The local runtime, as [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 3, "Mgmt after launch", sets out | `http://localhost:3030` |

## The flows run

Every flow of every feature of the app, once, one feature at a time, as each role of the access matrix and signed out. The features are those of the requirement indexes among the app's documents. A flow with a payment takes a successful, a declined and an authentication-required test payment, in test mode. Each flow gives its stated result, each role reaches only its own forms, the console shows no error and only approved hosts are contacted.

## Backups

Before the flows, and again after they pass, never of a failing state. Not on the local runtime.

| Item | Value |
|---|---|
| What | Each table the agent names: those holding rows made by hand (settings and configuration). `users` and test data are not downloaded |
| How | David presses **Download** on each table in the Data Tables editor of the app |
| Where | `C:\temp\{slug}-f41-backup\before\` and `\after\`, outside every repository |
| Check | The agent compares the two: the same rows (IN-18) |

## The dynamic scan

One passive scan per release, at this step only. The agent writes `pdlf-outputs\f41\{slug}-f41-{run}-zap-plan.yaml` and runs `bash` with `~/mybizz-test-tools/ZAP_2.17.0/zap.sh -cmd -autorun {that file}`, outside the sandbox, with David's approval, with no browser open.

```yaml
env:
  contexts:
    - name: app
      urls: ["{address}"]
  parameters:
    failOnError: true
jobs:
  - type: spider
    parameters: {context: app, maxDuration: 5}
  - type: passiveScan-wait
    parameters: {maxDuration: 10}
  - type: report
    parameters: {template: traditional-json, reportDir: "{step folder}", reportFile: "{slug}-f41-{run}-zap.json"}
```

`{step folder}` is the full path of `pdlf-outputs\f41\`. A high or medium alert is a failure. An alert on something only Anvil's hosting controls is put to David with its evidence.

## First-release checks

| Check | Pass when |
|---|---|
| Legal texts | Mybizz's Privacy Policy, Terms of Service and Cookie Policy for the product (for Mgmt, Mybizz's own) exist (DC-14) |
| Media host | `media.mybizz.live` sets no cookie (`curl -sI` of one video shows no `Set-Cookie`). Not for Mgmt |

The exit export, the restore drill, rollback, the legal documents system on a client instance and the penetration test are proved after the test client instance exists, not here.

## For Mgmt

Mgmt (`app_number` 5) is not a client instance.

| Item | For Mgmt |
|---|---|
| Roles | Owner, Staff and signed out |
| Own release tests | `RL-13`, `RL-14`, `RL-20`, `RL-21` (a FreeAgent sandbox company) and `RL-23` (Paddle's test environment), against simulated suppliers in the local runtime |
| Public pages | The registration pages also in Firefox and WebKit, with `tests\browser\`, on the local runtime: `bash ts_local.sh APP_FOLDER run pytest tests/browser --browser firefox --browser webkit --base-url http://localhost:3030 --junitxml=OUT.xml` |
| Repository `mb-5-mgmt-deploy` | Its tests are part of the whole suite. It gets no tag here; Step 49 publishes it |

For a product, public pages in other browsers are tested at Step 42A.

## A failure

The rule is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), A Failure at Step 41 or Later, with A Second Pass. A failure is: a failing or missing test, a flow that does not give its result, a High or Critical finding, a ZAP high or medium alert, a missing release test. A fault in Mgmt or the platform is a correction of Mgmt (the same rule, item 8). Step 41 fixes nothing itself.

The one correction ticket of a pass holds every failure of the pass: `pdlf-tickets\{run}\{ticket}.md`, with the sections under "Ticket contents" in [[[pdlf:app-factory/phase-c-design-and-plan/c19-config|Step 19 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md). `{nn}` is the next number of the run (`01` for a Release run); `f-nnn` and the name are those of the first feature a fault is in.

## David's commands

The tag, after the report is clean. For Mgmt the folder is `mb-5-mgmt`.

```bash
cd /mnt/c/dev/dev-{slug}/{app} && git pull && git tag {tag} && git push origin {tag}
```

## Outputs

| Output | Where | Read by |
|---|---|---|
| Readiness report | `pdlf-outputs\f41\{slug}-f41-{run}-readiness.md` | David, 44 |
| Release notes, five languages | `…-release-notes.md` | 51; for Mgmt 44 |
| Performance baseline | `…-benchmark.json`, `…-benchmark.md` | 45 |
| Migration plan | `docs-local\schema-migration-log.md`, section `## Release {tag}` | 42 |
| Help video list | `…-videos.md` | 52, the film pipeline |
| Findings and failures | `…-findings.md`, a section for each round; `triage_findings`, `source_step` `41` | 44 |
| Flow, assessment, `/cso`, ZAP and baseline-comparison reports | `…-flows.md`, `…-assessment.md`, `…-cso.md`, `…-zap.json`, `…-compare.md` | David |
| Correction ticket, on a failure | `pdlf-tickets\{run}\{ticket}.md` | 35 |
| Tag | In the app, on the release commit | 42, 47, 48; for Mgmt 44 |
| Test results | `…-checks.xml`, `…-suite.xml` | 44 |
| Step Receipt, with lines `Release tag:` and `Release commit:` | `pdlf-outputs\f41\{slug}-f41-{run}-receipt.md` | 42, 44, 47, 48 |
| Ledger | the Step 41 `steps` row; its BFT record | 44 |

All paths without a repository name are inside `{slug}-project-library\`. Names starting `…-` are in `pdlf-outputs\f41\` and begin `{slug}-f41-{run}`.

The readiness report has these headings: `## Verdict`, `## Tickets`, `## Suite and baseline`, `## Flows`, `## Security`, `## Performance`, `## Schema`, `## Server packages`, `## Findings left`, `## Release`; for Mgmt also `## Release tests` and `## Other browsers`; at a first release also `## First release`.

The release notes have, under each language heading, the notes in plain text and a line `Action required:` with the action or "None". At a first release they also have `## Rehearsal versions`: one line in each of the five languages.

The video list is a table: video (from the `Help videos` column of the requirement index), feature, screen, and whether new or changed in this release.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `41` |
| `step_type` | `skill` |
| `skill_family` | `claude-code` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start; `pending` after a correction ticket is written; `complete` after David's tag is pushed |
| `notes_for_next_session` | The last finished item, and the last feature whose flows finished |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\f41\{slug}-f41-{run}-readiness.md` |
| `inputs_used` | Step 39 of the run's last ticket; for a Release run, the entry row |

## Links

- **Governs:** [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (releases); [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) (App 3 and release repository); [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md) (test levels); [[[default:security-global/requirements/sec-requirements-release-readiness]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-release-readiness.md) (security before a release); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (access matrix and threat model); [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (migration log); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (tickets and user flows); [[[pdlf:app-factory/phase-e-build-and-verify/e38a-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38a-config.md) (server packages); [[[pdlf:app-factory/phase-e-build-and-verify/e39-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e39-config.md) (the ticket results); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/data-tables/multiple-databases]]](C:/dev/project-library-global/anvil-docs/data-tables/multiple-databases.md) (databases and migration); [[[default:anvil-docs/server/custom-packages/_index]]](C:/dev/project-library-global/anvil-docs/server/custom-packages/_index.md) (Python packages); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-test-spec]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-test-spec.md).
- **Topics:** PDLF; testing; hosting; security.
