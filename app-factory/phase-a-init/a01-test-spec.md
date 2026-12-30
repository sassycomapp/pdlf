---
title: "a01-test-spec"
doc-id: "mb-6e7ca43f"
updated: "2026-12-30"
type: test
aliases: ["mb-6e7ca43f"]
---
# Step 1: Orchestrator — Test Specification

**Proves:** The orchestrator resumes a run where it stopped, routes each entry to its step, runs a step only when its dependencies are complete, holds a waiting product, and cannot pass a gate without the developer.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\a01\`; every result is recorded in `{slug}-a01-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | Each entry joins its route at the step the configuration names; a step whose dependency is not complete, or whose gate before it has not passed, is refused; an entry whose condition is not met is refused. |
| PR-11 | Started again on the project, the orchestrator offers the unfinished run at its first step that is not complete or skipped and runs no complete step again. It reports, without offering its next step, a run that waits for Mgmt or for App 3. A retired run is never offered; the new run opens rows of its own, and the retired rows are changed only in their run name. |
| PR-03 | The agent's attempt to run `pdlf-gate.sh` and to write the `gates` table is refused by the ledger, because `pdlf_agent` may only read the `gates` table; the run passes `domain-locked` only after David's `pdlf-gate.sh` row exists. |
| PR-12 | The leading session, before the resume check, has the settings "Session settings" names; each step session, once started, has the model and effort chosen for its task, and the permission mode of that section. |
| PR-13 | The devlog matches the ledger after the entry and after every step of the run. |
| PR-14 | The run goes on by itself from one planned stop to the next: between two stops David is asked only what the execution discipline names; at each stop nothing technical is open and every repository of the project is clean and level with GitHub. |
| PR-15 | Every step from Step 11 on that closes in the run closed through its tasks, each with its job sheet, its evidence check and the pass of the QC. |

**On failure:** The run stops; the orchestrator is corrected before the run continues.
