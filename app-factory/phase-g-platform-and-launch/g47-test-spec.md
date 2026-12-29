---
title: "g47-test-spec"
updated: "2026-12-26"
doc-id: "mb-6b477579"
type: test
aliases: ["mb-6b477579"]
---
# Step 47: Client App (App 3) — Test Specification

**Proves:** App 3 holds App 1's tables and sign-in settings, one startup module and the schedules, with no form, no server module and no data.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\g47\`; every result of a test ID is recorded in `{slug}-g47-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 11 of `app3` and Step 41 of `app1` are complete. |
| RL-03 | `app3_sync.py check` passes: App 3's table definitions equal App 1's at the tag, as does every key it does not keep for itself. The table-change check and the test client of RL-03 come with a release (Steps 42 and 51). |
| ST-01 | `anvil --json validate .` in App 3 reports no error. |
| ST-10 | App 3 holds no form or server module, its only direct dependency is App 2, its packages are pinned and it has a README. |
| ST-12 | The sign-in settings are as required. |
| PR-06 | The repository was saved with `pdlf-commit.sh`; gitleaks finds no secret. |
| PR-05 | The receipt matches its evidence. |

Checks without a test ID, each recorded in the results file with its evidence:

| Check | Pass when |
|---|---|
| Startup module | It imports the architecture reference's startup form from `{app2_package}` and opens it |
| Scheduled tasks | Every task of both tables is listed once, with its schedule, and names a background task of App 1 at the tag |
| Anvil editor | David reports the tables resolved and no fault but the missing startup form |

**On failure:** The step stays `in_progress` at the failing item; Step 48 does not start.
