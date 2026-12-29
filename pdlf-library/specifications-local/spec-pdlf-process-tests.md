---
title: "spec-pdlf-process-tests"
doc-id: "mb-b514a377"
updated: "2026-12-28"
type: specification
tags: ["PDLF", "testing"]
aliases: ["mb-b514a377"]
---
# Spec: PDLF Process Tests

## What it is

The PR tests prove that PDLF ran a step correctly and that its records are true. They sit beside the test suite's catalogue ([[[default:test-suite/ts-catalogue|Test Suite — Catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md)), which proves the application itself. A step's test specification names tests from both by their IDs. They are run, and their evidence is saved, as the test suite's method sets out ([[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md)).

## The PR tests

| ID | Test | Passes when | Level · where | Basis |
|---|---|---|---|---|
| PR-01 | The step starts from the right state | The entry record and step row are complete, and every step the run order names as a dependency is complete | D · ledger | [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md); the run order in [[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) |
| PR-02 | The health check passes | Every check of the health check SOP passes before work on an existing app | 0 · WSL | [[[pdlf:pdlf-library/operating-procedures/sop-health-check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) |
| PR-03 | A gate cannot pass without the developer | An agent's attempt to run `pdlf-gate.sh` or to write the `gates` table is refused by the ledger, because `pdlf_agent` may only read the `gates` table, and every passed gate row was written by the developer's `pdlf-gate.sh` | 0 · ledger, the refused write's error | [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) |
| PR-04 | The security review ran | Sentinel's row for the step is in `triage_findings`, and any Flag or Escalate has the developer's decision | D · ledger | `mb-sentinel-review` |
| PR-05 | The receipt matches its evidence | `ts_report.py --check` passes on the step's receipt | D · output folder | [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) rule 2 |
| PR-06 | Only the right repositories were saved, and no secret was published | Every commit of a run was made by `pdlf-commit.sh` in one of the project's own repositories, or by the developer; every commit and tag of App 2, and every release tag, is the developer's; gitleaks finds no secret in the working tree or history of any repository the step touched | 0 · WSL | Claude Code's permission rules and sandbox; [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) |
| PR-07 | No test was made easier to pass | Compared with the last signed-off state, no test or assertion was loosened or removed, and no skip, `noqa` or `nosec` was added. A test that was strengthened, merged or removed as a duplicate is listed on the gate block, and David's yes at that gate is the recorded approval | 0 · `tests\` diff | No test is ever made easier to pass |
| PR-08 | The whole suite passes | The scanner, `anvil --json validate .`, and the logic, integration and security suites all pass; before a change, a failure is recorded as a finding of the existing app | 0–2 · WSL, local runtime | [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) rule 9 |
| PR-09 | The local test environment works | The local runtime starts App 1 on an empty database; both Uplink connections work; a `TEST_` user signs in with a second factor; the mail catcher receives an email | 0 · WSL | [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 3 |
| PR-10 | The pull holds the expected change | After a pull, only the expected files changed (plus Anvil's formatting) and the app validates | 0 · App 1 repository | the Step 18 pull procedure |
| PR-11 | A run resumes where it stopped | Started on a project with an unfinished run, the orchestrator offers that run at the first step of its route that is not complete or skipped; it never runs a complete step again, and it reports, without offering it, a run that waits for Mgmt or for App 3 | D · ledger | [[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) |
| PR-12 | Each session is set for its work | `get_session` shows, for the leading session, the settings Session settings names, and for each step session the model and effort the leading session chose for the task and that section's permission mode | D · Claude app | [[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Session settings |
| PR-13 | The devlog matches the ledger | The ledger is read with `pdlf-devlog.sql`, and `pdlf-devlog.py {slug} --check` passes | 0 · ledger, project library | [[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), The devlog |
| PR-14 | The run goes on by itself to the next planned stop | Between two planned stops David was asked only what substep 5a of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline\|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) names; at the stop no technical finding is open, and every repository of the project is clean and level with GitHub | D · ledger, Git | [[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), The planned stops |
| PR-15 | No task or step closes unproven | `pdlf-task.py show` lists every task of the step as `complete`, with its evidence, method and quality passed by three different hands on the same content, or with David's release and its reason | D · ledger | [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md), The lock |

## Why it works this way

The application's tests describe what a good Mybizz application is, so they live in `project-library-global`. The PR tests describe how PDLF itself must behave, so they live with PDLF.

## Links

- **Uses:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (step execution); [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (gates); [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (records); [[[pdlf:pdlf-library/operating-procedures/sop-health-check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) (setup check); [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) (application tests); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (method); [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) (secrets in evidence).
- **Topics:** PDLF; testing.
