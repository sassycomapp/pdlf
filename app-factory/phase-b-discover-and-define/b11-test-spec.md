---
title: "b11-test-spec"
updated: "2026-12-26"
doc-id: "mb-ec4af50a"
type: test
aliases: ["mb-ec4af50a"]
---
# Step 11: Init — Test Specification

**Proves:** The project's repositories, project library, ledger row and GBrain source are sound, nothing secret is public, and the app worked on is ready to be tested.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\b11\`.

| Test | Applied here |
|---|---|
| PR-01 | The `projects` row and the entry record are complete; the project folder and the project library hold every folder listed under Standard folders in [[[pdlf:app-factory/phase-b-discover-and-define/b11-config\|Step 11 Configuration]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md); for route B, every file of the approved refile map is at its new path with its Git history, and no link is broken. |
| ST-01 | The app set up validates with `anvil --json validate .`. |
| ST-12 | App 1, App 3 and Mgmt have the sign-in settings of f-001 specification section 1.1, as the Step 11 configuration lists them. On App 3, which the scanner skips for this test, the agent compares `anvil.yaml` with the table. |
| ST-10 | App 1 and Mgmt depend on `m3-custom-theme` (`UGGJBAZUZ74XZ7VU`) on its `master` branch and on no other theme, and on Anvil Routing (`3PIDO5P3H4VPEMPL`) at `v0.7.0`. App 3's only direct dependency is `{slug}-app2`, and App 3 holds no form and no server module. The app set up has every line of the configuration's `.gitignore` text, and every package in it has an exact version. App 1 and Mgmt have `tests\` with `conftest.py`, `pytest.ini`, `ts-config.yaml` and `integration\test_pr09_environment.py`. A release repository the step set up holds its `.gitignore`. |
| PR-09 | For App 1 and Mgmt: the local runtime starts the app on an empty database, both Uplink connections work, a `TEST_` user signs in with a second factor, and the mail catcher receives an email (`test_pr09_environment.py`, run through `ts_local.sh`). |
| PR-06 | No secret is in any repository the step created or touched; `.env` is not tracked. |
| PR-04 | Sentinel ran at High. |
| PR-02 | The health check passes as the step's self-audit. |

**On failure:** The step stops with a deviation; a published secret is removed and rotated before the step ends.
