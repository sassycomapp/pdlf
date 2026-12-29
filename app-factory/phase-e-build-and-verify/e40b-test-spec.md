---
title: "e40b-test-spec"
doc-id: "mb-4997316e"
updated: "2026-12-26"
type: test
aliases: ["mb-4997316e"]
---
# Step 40B: Improvements — Test Specification

**Proves:** Only clear improvements were made, no test was made easier to pass, the whole suite passes, and the ticket's work is committed.

Tests are defined in [[[default:test-suite/ts-catalogue|Test Catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\e40b\`; every result is recorded in `{slug}-e40b-{run}-{ticket}-checks.xml`, naming its evidence, as [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 40 is complete or skipped for the ticket. |
| PR-07 | No test made easier to pass. |
| PR-08 | The whole suite passes. When the step made no change, the evidence is the suite result of Step 35A. |

**On failure:** A failing test is diagnosed and fixed before the app is saved.
