---
title: "d31-test-spec"
doc-id: "mb-c262a8da"
updated: "2026-12-26"
type: test
aliases: ["mb-c262a8da"]
---
# Step 31: Scaffold plan — Test Specification

**Proves:** Every function the screens and tickets need is planned, each with its module, access rule and test, and every listed module, server function, form and theme file has its disposition.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\d31\`; every result is recorded in `{slug}-d31-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The entry record is complete, Step 26 is complete and `screens-approved` is passed. |
| DC-10 | Every ticket traces to planned functions; every server function a screen requirement names is planned under its name; every planned function has its access rule and a test ID; every package is marked common or trade; every entry is marked "stub", "form, built at Step 35" or "outside the app". |
| Disposition | Every listed module, server function, form and theme file is keep, rework or remove; every rework and removal names its ticket; every removal of something made before PDLF has David's yes by name. |

**On failure:** `scaffold-spec.md` or the disposition list is corrected and checked again before the step ends.
