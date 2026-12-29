---
title: "f44-test-spec"
doc-id: "mb-d92170d3"
updated: "2026-12-26"
type: test
aliases: ["mb-d92170d3"]
---
# Step 44: Release — Test Specification

**Proves:** The release had David's approval on clean evidence, and reached every client stage by stage, or Mgmt serves the approved version.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\f44\`; every result is recorded in `{slug}-f44-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The step before this one in the run's route is complete or skipped. |
| RL-01 | The readiness report passed and no finding is open. |
| PR-05 | Each input step's receipt matches its evidence. |
| PR-03 | The `production-released` gate row was written by David's `pdlf-gate.sh`. |
| Staged release | For a product, each stage passed its health check before the next. |
| Videos and tables | For Mgmt, every listed help video exists in English and every table change is an addition. |
| Published version | For Mgmt, the live environment serves the tag and the smoke test passes. |

**On failure:** An open finding stops the release; a failed stage rolls back by itself.
