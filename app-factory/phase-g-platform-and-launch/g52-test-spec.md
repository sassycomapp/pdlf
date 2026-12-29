---
title: "g52-test-spec"
updated: "2026-12-26"
doc-id: "mb-ab31bc39"
type: test
aliases: ["mb-ab31bc39"]
---
# Step 52: Launch Conditions — Test Specification

**Proves:** A real client could be served, restored, rolled back and released from Mybizz.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\g52\`; every result of a test ID is recorded in `{slug}-g52-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out. When each test is due is in the Step 52 Configuration, The items.

| Test | Applied here |
|---|---|
| PR-01 | Step 43 is complete. |
| RL-02 | A backup of the test client restores completely in a drill. |
| RL-07 | The record of Step 51 shows the rollback passed. |
| RL-08 | The exit export of a test client is complete and usable; for the first product, the rehearsal client's export and removal too. |
| RL-15 | The App Server reconnects by itself after its connection is cut, and, for the first product, after a failover. |
| RL-22 | The drill follows the product's incident response plan and is recorded in Mgmt with every time. |
| `f-026-AT-01` onwards | Every test of the legal documents system that applies to the product. |
| SC-16 | The last product only: the outside penetration test has no critical or high issue open, or its wait for income is recorded in planned work. |
| PR-05 | The receipt matches its evidence. |

Checks without a test ID, each recorded in the launch record with its evidence:

| Check | Pass when |
|---|---|
| Realistic load | No flow error, memory and connections within the configuration's figures, and both recorded |
| Rebuild server | Every client of the server runs on the new one; smoke test and heartbeat pass; the old server is deleted |
| Rebuild (first product) | Every client is restored into the second database service; smoke test and heartbeat pass |
| Videos | Every video of Step 41's list answers in English |
| Opening list (last product) | Each part done, or recorded open with its task |
| Conditions | All six of Client Instance Hosting section 10 are ticked with evidence |

**On failure:** The step stays `in_progress` at the failing item and Step 44 does not start.
