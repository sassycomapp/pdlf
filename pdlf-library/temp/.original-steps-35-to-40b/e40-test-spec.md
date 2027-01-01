---
title: "e40-test-spec"
doc-id: "mb-57eabeaa"
updated: "2026-12-26"
type: test
aliases: ["mb-57eabeaa"]
---
# Step 40: Architecture Scan — Test Specification

**Proves:** The scan changed nothing, and every finding has a decision and its reason.

Tests are defined in [[[default:test-suite/ts-catalogue|Test Catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\e40\`; every result is recorded in `{slug}-e40-{run}-{ticket}-checks.xml`, naming its evidence, as [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 35A is complete or skipped for the ticket. |
| ST-10 | The structure is still right; the scan changed no file. |

A skipped step records PR-01 only.

**On failure:** A file the scan changed is put back before the step ends. A finding without a decision is decided before the step ends.
