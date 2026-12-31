---
title: "e37-test-spec"
doc-id: "mb-5a7320b0"
updated: "2027-01-01"
type: test
aliases: ["mb-5a7320b0"]
---
# Step 37: Code Review — Test Specification

**Proves:** The ticket's changes meet Anvil's rules, the Mybizz standards and their ticket, its forms match their screen requirements, and its security has been reviewed independently.

Tests are defined in [[[default:test-suite/ts-catalogue|Test Catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\e37\`; every result is recorded in `{slug}-e37-{run}-{ticket}-checks.xml`, naming its evidence, as [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 36 is complete or skipped for the ticket. |
| SC-15 | `code-review` and `/cso --diff` are run on the whole change, and Sentinel is carried out by the QC, which did not write the change. |
| ST-02 | The scanner passes on the changed code (ST-02 to ST-12). |
| ST-15 | No common package imports a trade package; no common table links to a trade table; the financial tables depend on nothing above them. |
| DC-13 | Each form and spec sheet matches its approved screen requirement; the wiring changed only handler bodies. |
| ST-13 | `bandit` and `/cso` findings are each recorded for decision. |
| PR-04 | Sentinel ran at Very High; its row is recorded. |

For a ticket outside the app, ST-02, ST-15 and DC-13 do not apply.

**On failure:** Each finding waits for the fix round at Step 39; nothing is fixed in this step.
