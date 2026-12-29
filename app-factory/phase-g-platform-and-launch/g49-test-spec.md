---
title: "g49-test-spec"
updated: "2026-12-26"
doc-id: "mb-29e78058"
type: test
aliases: ["mb-29e78058"]
---
# Step 49: Platform of Mybizz — Test Specification

**Proves:** Mgmt has everything it needs to create and run client instances, and the database refuses outsiders.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `mb-5-mgmt-project-library\pdlf-outputs\g49\`; every result of a test ID is recorded in `mb-5-mgmt-g49-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 44 is complete and `production-released` is passed. |
| RL-16 | The database service: standby, stage and maintenance window. The limits of each client's database user are proved at Step 51. |
| RL-17 | A connection from this computer is refused. |
| PR-05 | The receipt matches its evidence. |

Checks without a test ID, each recorded in the results file with its evidence:

| Check | Pass when |
|---|---|
| Runner package | `cosign verify` succeeds for the named version and digest, and Mgmt names that version |
| Suppliers | Each answers: Ubicloud, Paddle, Groq and Polly through **Replaced** on the Keys screen; Cloudflare through its token check; R2 through the records copy; SES through the daily summary |
| Status endpoint | It answers `{"ok": true}` and the monitor shows Up |
| Addresses | The two registration addresses redirect to Mgmt and `mgmt.mybizz.live` answers |
| Later run | Every server runs the named runner version, or the step has nothing to do |

In a later run only PR-01, PR-05 and the last check apply, with the runner package check when a new version is published.

**On failure:** The step stays `in_progress` at the failing item; no product is released until it passes.
