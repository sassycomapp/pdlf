---
title: "e38-test-spec"
doc-id: "mb-4ca3ae2d"
updated: "2026-12-26"
type: test
aliases: ["mb-4ca3ae2d"]
---
# Step 38: Quality Testing — Test Specification

**Proves:** Every spec-sheet action gives its stated result, the features the ticket touches still work, and the ticket's pages meet their speed budget.

Tests are defined in [[[default:test-suite/ts-catalogue|Test Catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\e38\`; every result is recorded in `{slug}-e38-{run}-{ticket}-checks.xml`, naming its evidence, as [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 37 is complete or skipped for the ticket. |
| BR-01 | Every flow of the ticket end to end. |
| BR-02 | Edge cases and errors. |
| BR-03 | Each role, and signed out. |
| BR-06 | Speed budgets, measured by `benchmark`. |
| BR-07 | The flows of the features the ticket changes or depends on, and the critical flows; console; hosts. |
| BR-08 | Payments in test mode, when touched. |
| SC-10 | Payment pages and card data, when touched. |
| IN-18 | The `TEST_` rows and users are removed. |
| PR-04 | Sentinel ran at High. |

**On failure:** Each finding is recorded and waits for Step 39; nothing is fixed in this step.
