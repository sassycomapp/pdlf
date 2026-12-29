---
title: "g48-test-spec"
updated: "2026-12-26"
doc-id: "mb-c784fc5d"
type: test
aliases: ["mb-c784fc5d"]
---
# Step 48: Release Image Definition — Test Specification

**Proves:** `{slug}-deploy` builds, checks and scans the product's release image on this computer, the whole suite passes on that image, and nothing in the repository is secret or unpinned.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\g48\`; every result of a test ID is recorded in `{slug}-g48-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 47 is complete. |
| PR-08 | The whole suite passes on the trial image. |
| RL-03 | The table-change check stops a removed, renamed or retyped column or table, and records a first release. |
| ST-10 | The App 3 check stops a form or a server module in App 3. |
| PR-04 | Sentinel reviewed the step. |
| PR-06 | The repository was saved with `pdlf-commit.sh`; gitleaks finds no secret. |
| PR-05 | The receipt matches its evidence. |

Checks without a test ID, each recorded in the results file with its evidence:

| Check | Pass when |
|---|---|
| Release checks | Every test of `checks/tests` passes: a bad App 3, a changed table, a missing or unpinned package and an empty Mgmt answer are each stopped |
| Actions pinned | Every `uses:` in both workflows names a commit of 40 characters; cosign and trivy are refused unless their SHA-256 matches |
| Image content | The build context holds no `tests` folder, no `.git`, no `.md` file and no `theme/assets/docs` |
| Python 3.11 | The trial image builds: App 1's packages install and its code compiles |
| Scan | The trial image holds no end-of-life software; its High and Critical findings are listed |
| Every route | Each route and form opens on the trial image with no error |
| Clean up | The trial image and `TEST_` users are removed; nothing was published |

The signature and the report to Mgmt are proved at the first build, at Step 42 (RL-19, RL-01).

**On failure:** The step stays `in_progress`, or `blocked` for a fault of the release; Step 50 does not start.
