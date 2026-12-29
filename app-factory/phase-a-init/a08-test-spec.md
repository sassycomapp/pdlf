---
title: "a08-test-spec"
doc-id: "mb-210a9629"
updated: "2026-12-26"
type: test
aliases: ["mb-210a9629"]
---
# Step 8: Create Mgmt — Test Specification

**Proves:** The entry record is complete and true, the project is healthy, the condition held, and the run joins its route at Step 11, route C.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\a08\`; every result is recorded in `{slug}-a08-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The entry record is complete; at Mgmt's first entry the `projects` row holds the slug and the name. |
| PR-02 | The health check passes before any work; at Mgmt's first entry it runs at the end of Step 11 instead. |

**On failure:** The entry stops; nothing joins the pipeline until the failure is resolved.
