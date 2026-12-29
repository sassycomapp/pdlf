---
title: "g51-test-spec"
updated: "2026-12-26"
doc-id: "mb-55bb5ea4"
type: test
aliases: ["mb-55bb5ea4"]
---
# Step 51: Test Client Instance — Test Specification

**Proves:** A client instance like any client's runs the release, ready to be tested, a release can be rolled back, and the demo shows the same release.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\g51\`; every result of a test ID is recorded in `{slug}-g51-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

## Every release

| Test | Applied here |
|---|---|
| PR-01 | Step 42 is complete and `{tag}` is reported to Mgmt. |
| RL-04 | The test client runs the image of `{tag}` named in the image record. |
| RL-19 | The image is signed and the container references it by digest, as the image record and Mgmt's release screen show. |
| RL-05 | The test client passes the smoke test and its heartbeat names `{tag}`. |
| PR-05 | The receipt matches its evidence. |

## First release

| Test | Applied here |
|---|---|
| RL-07 | `v0.9.1` completes through Mgmt's stages and is rolled back; the test client, and for `mb-1-fda` the rehearsal client, are on `v0.9.0` again, the smoke test passes and the records written before still read. |
| RL-10 | The activation runbook's lines pass for the test client: current image, its own keys and token, its own database user and bucket, one Owner with a second factor, no other account than the `TEST_` users, the health endpoint answering. |
| RL-16 | The test client's database user carries its three limits. |
| RL-17 | A connection from this computer is refused. |
| RL-18 | An object under `backups/` in the test client's bucket cannot be deleted. |

Checks without a test ID, each recorded in the results file with its evidence:

| Check | Pass when |
|---|---|
| Behind Cloudflare | The test client's address answers with a `cf-ray` header |
| Management endpoint | A request with no token gets 401 |
| `TEST_` users | Every role of the access matrix signs in |
| Rehearsal client (`mb-1-fda`) | Registered through the private link, paid in the sandbox, made by Mgmt with no hand step, and registration is `closed` again |
| Demo | The demo app answers on the version of `{tag}` and, at a first release, its emailed sign-in code arrives; for `mb-1-fda`, the front desk answers |

A passed first-release test is not run again, except as the Step 51 Configuration, "When the rehearsal is repeated", sets out.

**On failure:** The step stays `in_progress` at the failing item; a fault is corrected as Spec: Execution Discipline, A Failure at Step 41 or Later, sets out.
