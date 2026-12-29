---
title: "f42a-test-spec"
doc-id: "mb-1d651bfe"
updated: "2026-12-26"
type: test
aliases: ["mb-1d651bfe"]
---
# Step 42A: Release Regression — Test Specification

**Proves:** Every flow works on the release image, public pages and checkout work in three browser engines, and the release's assessment is clean.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\f42a\`; every result is recorded in `{slug}-f42a-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 51 is complete. |
| RL-06 | Every flow passes on the release image in Chrome; public pages and checkout also pass in Firefox and WebKit. |
| SC-09 | Headers and TLS are recorded; nothing sensitive is in an address or in browser storage after sign-out. |
| Release assessment | The release part of the app's assessment plan has no open finding. |

**On failure:** The release is stopped in Mgmt and the failure goes back to the build steps.
