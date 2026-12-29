---
title: "f42-test-spec"
doc-id: "mb-60334d81"
updated: "2026-12-26"
type: test
aliases: ["mb-60334d81"]
---
# Step 42: Release to App 2 — Test Specification

**Proves:** App 2 is exactly the release, App 3 and `{slug}-deploy` are level with it, and the release image is signed, scanned, passes the whole suite and is known to Mgmt.

Tests are defined in [[[default:test-suite/ts-catalogue|Test Catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\f42\`; every result is recorded in `{slug}-f42-{run}-checks.xml`, naming its evidence, as [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 50 is complete. |
| RL-04 | App 2 equals the tag except for `name`, `package_name` and the package name in form templates; App 3 holds no form or server module. |
| ST-10 | The structure of App 2 and App 3 is right. |
| ST-12 | App 3's sign-in settings are right. |
| RL-03 | The App 3 script's `check` passes, and the tables only add over the previous release. |
| RL-19 | The signature of each image verifies. Mgmt's refusal of an unsigned image is proved on the test client instance. |
| RL-01 | No end-of-life software, and no High or Critical image finding past its date. |
| PR-08 | The whole suite passes on the image, by digest. |
| PR-06 | David committed App 2 and tagged the three repositories; App 3 and `{slug}-deploy` were saved with `pdlf-commit.sh`. |

**On failure:** Nothing is moved onto any client instance. The configuration's "A failure" says what happens.
