---
title: "e36-test-spec"
doc-id: "mb-45226792"
updated: "2026-12-26"
type: test
aliases: ["mb-45226792"]
---
# Step 36: Design Review — Test Specification

**Proves:** Each form matches its approved screen requirement, uses the theme fully, is accessible, and shows each role only what it may.

Tests are defined in [[[default:test-suite/ts-catalogue|Test Catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\e36\`; every result is recorded in `{slug}-e36-{run}-{ticket}-checks.xml`, naming its evidence, as [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 40B is complete or skipped for the ticket. |
| BR-04 | Each form matches its approved screen requirement and the look David approved, at phone and desktop width, in light and dark mode. |
| BR-05 | Keyboard, focus, names, error messages. |
| BR-03 | Each role sees only its forms. |
| DC-16 | Theme usage: no plainer component where the requirement names a better one. |
| SC-09 | Nothing sensitive in addresses or browser storage. |
| IN-18 | No `TEST_` user remains. |

A skipped step records PR-01 only.

**On failure:** Each finding waits for the fix round at Step 39; nothing is fixed in this step.
