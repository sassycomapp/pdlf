---
title: "a05-test-spec"
doc-id: "mb-b7fcc34c"
updated: "2026-12-26"
type: test
aliases: ["mb-b7fcc34c"]
---
# Step 5: Update to App 1 — Test Specification

**Proves:** The entry record is complete and true, the project is healthy, and the run joins its route at Step 12 for a feature, or at Step 35 with one ticket for a correction.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\a05\`; every result is recorded in `{slug}-a05-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The entry record holds the statement, the route, the unique update slug and `start_commit`; a correction also has its ticket and its diagnosis. |
| PR-02 | The health check passes before any work. |
| PR-08 | App 1's whole suite ran as the baseline; any failure is recorded as a finding of the existing app. |

**On failure:** The entry stops; nothing joins the pipeline until the failure is resolved.
