---
title: "g50-test-spec"
updated: "2026-12-26"
doc-id: "mb-781a67b6"
type: test
aliases: ["mb-781a67b6"]
---
# Step 50: Platform of the Product — Test Specification

**Proves:** The product has a server joined to Mgmt that reaches the database, and nothing else reaches the database.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\g50\`; every result of a test ID is recorded in `{slug}-g50-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Step 41, Mgmt's Step 49 and the product's Step 48 are complete. |
| RL-17 | The database accepts the server and refuses this computer. |
| PR-05 | The receipt matches its evidence. |

Checks without a test ID, each recorded in the results file with its evidence:

| Check | Pass when |
|---|---|
| Server joined | Mgmt shows it `ready`, with its runner version and a last call |
| Server firewall | It allows only what Client Instance Hosting section 1 lists |
| Report token | `{slug}-deploy` holds the secret under the name its workflow reads |
| Later run | Every server answers and at least 2 places are free |

In a later run only PR-01, PR-05 and the last check apply.

**On failure:** The step stays `in_progress` at the failing item; Step 42 does not start.
