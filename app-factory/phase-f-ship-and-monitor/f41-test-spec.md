---
title: "f41-test-spec"
doc-id: "mb-8fd2257d"
updated: "2026-12-26"
type: test
aliases: ["mb-8fd2257d"]
---
# Step 41: Release Readiness — Test Specification

**Proves:** The whole app is ready to release: every ticket passed, every test and every flow passes, the security assessment is clean, the release is described in five languages and tagged.

Tests are defined in [[[default:test-suite/ts-catalogue|Test Catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\f41\`; every result is recorded in `{slug}-f41-{run}-checks.xml`, naming its evidence, as [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Every ticket's Step 39 and `build-verified` gate; for a Release run, the entry row. |
| PR-09 | The local runtime and its connections work before the suite. |
| RL-01 | Every feature passed `build-verified`; the suite passes; no High or Critical finding is open. The image findings, end-of-life and signature parts are proved at Step 42. |
| ST-10 | `ts_scan.py` passes on the app, relative imports included. |
| Release tests | Every release test the test plans name passes; for Mgmt also RL-13, RL-14, RL-20, RL-21 and RL-23. |
| BR-07 | Every flow of every feature passes once. |
| SC-17 | The threat model is current. |
| SC-18 | The ZAP passive scan leaves no high or medium alert open. |
| BR-06 | The performance baseline is recorded. |
| DC-14 | Release notes and migration plan; before a first release, the legal texts. |
| IN-18 | No `TEST_` user or row remains, and the hand-made rows match the backup. |
| PR-05 | The Step 39 receipts match their evidence. |
| PR-06 | David's tag is on the release commit and on GitHub. |

**Particular to this step:** the comparison with the baseline: no test that passed at the entry fails or is missing now.

**On failure:** One correction ticket holds every failure of the pass; it goes through Steps 35 to 39 and its gate, and Step 41 runs again.
