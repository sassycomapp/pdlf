---
title: "e35-test-spec"
doc-id: "mb-e4dc7f9d"
updated: "2027-01-01"
type: test
aliases: ["mb-e4dc7f9d"]
---
# Step 35: Build Tickets — Test Specification

**Proves:** The ticket is built test-first, its forms match their approved screen requirements, it is reviewed, secure and tried in the browser as every role, and no finding is open.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\e35\`; every result is recorded in `{slug}-e35-{run}-{ticket}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The start check of the configuration holds. |
| LG-01 | Each behaviour test-first. |
| LG-02 | Edges, odd and hostile input. |
| LG-03 | Lifecycle transitions. |
| LG-04 | Money exact. |
| LG-05 | Time right. |
| LG-06 | Real code tested. |
| LG-07 | A correction's first test shows the fault; every failure and finding corrected gains its test. |
| IN-01 | The app runs locally. |
| IN-02 | Every new function for every role. |
| IN-03 | Own records only. |
| IN-04 | Allowed fields only. |
| IN-05 | Failure and contention safe. |
| IN-06 | Server sets amounts and order. |
| IN-07 | New webhooks verified and exactly-once. |
| IN-08 | Outside services fail safely. |
| IN-09 | Emails right. |
| IN-10 | Storage right. |
| IN-11 | New tasks correct. |
| IN-12 | Heartbeat and management token. |
| IN-13 | Vault, when touched. |
| IN-14 | Exit export and data rights cover the ticket's data. |
| IN-15 | Events logged; audit log unchangeable. |
| IN-16 | Rate limits and safe failure. |
| IN-17 | Volume at ten times a client. |
| IN-18 | No `TEST_` user or row remains; David's own accounts are untouched. |
| DM-01 to DM-10 | Each domain rule the ticket touches. |
| SC-01 | Passwords and sign-in, when touched. |
| SC-02 | Second factor for every account holder; Owner FIDO2; the Vault's own authenticator code on every open. |
| SC-03 | Step-up on high-value actions. |
| SC-04 | Sessions, when touched. |
| SC-05 | Form checks enforced by the server. |
| SC-06 | Hostile input harmless. |
| SC-07 | Files, links, redirects, when present. |
| SC-08 | Planes separate. |
| SC-09 | Nothing sensitive in addresses or browser storage. |
| SC-10 | Payment pages and card data, when touched. |
| SC-11 | Refunds and discounts. |
| SC-12 | Audit trail. |
| SC-13 | Fail closed. |
| SC-14 | Client isolation. |
| SC-15 | `code-review` and `/cso --diff` are run on the whole change, and Sentinel is carried out by the QC, which did not write the change. |
| ST-02 | The scanner passes on the changed code (ST-02 to ST-12). |
| ST-10 | The structure is right; the scan changed no file. |
| ST-11 | The ticket's forms obey the UI rules. |
| ST-13 | `bandit` and `/cso` findings are each recorded and decided. When packages changed, `pip-audit` and Anvil's package report agree, or each difference is recorded and decided; otherwise the case records that no package changed. |
| ST-15 | No common package imports a trade package; no common table links to a trade table; the financial tables depend on nothing above them. |
| DC-13 | Each form holds exactly the components its approved screen requirement names; its spec sheet matches; the wiring changed only handler bodies. |
| DC-16 | Theme usage: no plainer component where the requirement names a better one. |
| BR-01 | Every flow of the ticket end to end, desktop and phone. |
| BR-02 | Edge cases and errors. |
| BR-03 | Each role sees and reaches only its own forms, and signed out. |
| BR-04 | Each form matches its approved screen requirement and the look David approved, at phone and desktop width, in light and dark mode. |
| BR-05 | Keyboard, focus, names, error messages. |
| BR-06 | Speed budgets, measured by `benchmark`. |
| BR-07 | The flows of the features the ticket changes or depends on, and the critical flows; console; hosts. |
| BR-08 | Payments in test mode, when touched. |
| PR-04 | Sentinel ran at Very High and its row is recorded; every finding of the ticket is in `triage_findings`, resolved or declined. |
| PR-05 | The receipt matches its evidence. |
| PR-06 | The app was saved only with `pdlf-commit.sh`, and no secret is in it. |
| PR-07 | No test was made easier to pass; each test strengthened, merged or removed is on the gate block. |
| PR-08 | The whole suite passes on the code as it stands at the end. |
| BR-09 | David accepts the ticket's work at the gate. |
| PR-03 | The `build-verified` gate row for the ticket was written by David's `pdlf-gate.sh`; the agent did not write it. |

**On failure:** The cause is found first, a test that fails is written, the code is corrected, and what changed is looked at again. The failure is recorded as resolved.
