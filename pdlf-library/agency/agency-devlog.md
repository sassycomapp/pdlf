---
title: "agency-devlog"
doc-id: "mb-a6ad6d74"
updated: "2026-12-30"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-a6ad6d74"]
---
# Agency devlog

The log of the work on the Agency, in the order in which it is done. The date is the day on which the step was finished, tested or saved.

**Now at:** step 37, of 58 steps in all
**Done:** 34 · **Failed or not proven, and replaced:** 5 · **To do:** 19
**Waits for:** David to run `commit-all.sh`
**Agents started so far:** 71. The Controller is the session itself and is not counted

✅ done · ❌ failed or not proven, replaced by a later step · 🔶 in progress · ⬜ to do

| No. | Date | Step | Who | Agents started | Status | Result |
|---|---|---|---|---|---|---|
| 1 | 2026-12-29 | Agree the design: the intent, the duties of the 4 agents, the maps and the list of skills | David, Claude | None | ✅ | Approved |
| 2 | 2026-12-29 | Write the Agency's own documents | Claude | None | ✅ | Explainer, reference, configuration, learnings and plan |
| 3 | 2026-12-29 | Put the Agency into the PDLF and Mybizz documents | Claude | None | ✅ |  |
| 4 | 2026-12-29 | Make every document searchable in GBrain | Claude, David | 1: web reader | ✅ |  |
| 5 | 2026-12-29 | Test the structure with 4 empty agents | Claude, David | 18: 16 test agents in 2 runs of 8 (6 Librarian, 2 Orchestrator, 2 QC, 2 workers, 2 reviewers, 2 helpers), 2 web readers | ✅ | 17 of 17 passed |
| 6 | 2026-12-29 | Write the 27 Cupcake safety rules | Claude | None | ✅ |  |
| 7 | 2026-12-29 | Test and install the 18 rules that hold for every session | Claude, David | 1: web reader | ✅ | 117 of 117 tests passed |
| 8 | 2026-12-29 | Create the Librarian and its 6 skills: `mb-catalogue`, `mb-extract`, `mb-map-keeper`, `mb-project-docs`, `mb-submit-memory`, `mb-sysdoc-creator` | Claude | None | ✅ | Created |
| 9 | 2026-12-30 | Install and test the Librarian | Claude, David | 18: 12 Librarian, 6 general agents in the Librarian's place | ✅ | Installed; tests passed |
| 10 | 2026-12-30 | Create, install and test the lock, which stops a task from closing before the QC passes it | Claude, David | None | ✅ | 8 wrong attempts refused |
| 11 | 2026-12-30 | Create the Controller and its 5 skills: `mb-agent-direction`, `mb-developer-report`, `mb-fault-correction`, `mb-run-monitor`, `mb-step-breakdown` | Claude | None | ✅ | Created |
| 12 | 2026-12-30 | Create the Orchestrator and its 5 skills: `mb-correction-round`, `mb-ledger-record`, `mb-planned-stop`, `mb-task-assignment`, `pdlf-init` | Claude | None | ✅ | Created |
| 13 | 2026-12-30 | Create the QC and its 6 skills: `mb-acceptance-criteria`, `mb-fault-tracing`, `mb-findings-report`, `mb-output-inspection`, `mb-sentinel-review`, `mb-task-release` | Claude | None | ✅ | Created |
| 14 | 2026-12-30 | Change the PDLF documents to the Agency's way of working | Claude | None | ✅ | Written |
| 15 | 2026-12-30 | Write and check the 9 safety rules that hold for the agents | Claude | None | ✅ | 304 rule tests passed |
| 16 | 2026-12-30 | Install the Controller, Orchestrator and QC with their skills and rules | David | None | ✅ | Installed |
| 17 | 2026-12-30 | First attempt at the agent test | Claude, David | 5: 2 Orchestrator, 3 Librarian | ❌ | Failed: stopped in Step 33 of PDLF, and no task was finished. Step 18 corrected what it showed. Not run again: replaced by steps 23 to 32 |
| 18 | 2026-12-30 | Correct what step 17 showed, and install the corrections | Claude, David | None | ✅ | 311 rule tests passed |
| 19 | 2026-12-30 | Second attempt at the agent test | Claude, David | 18: 2 Orchestrator, 10 Librarian, 6 QC | ❌ | The step was divided into 3 tasks, with their rules and criteria prepared. Failed: cut off by the 5-hour limit, and no task was finished. Steps 20 to 22 corrected what it showed. Not run again: replaced by steps 23 to 32 |
| 20 | 2026-12-30 | Correct what step 19 showed | Claude | None | ✅ | 318 rule tests and 38 lock and program tests passed |
| 21 | 2026-12-30 | Install the corrections of step 20 | David | None | ✅ | ALL IN PLACE |
| 22 | 2026-12-30 | Cut the agent test down from 3 tasks to 1 | Claude | None | ✅ | Limit of 40 minutes |
| 23 | 2026-12-30 | Give the word to start the third attempt at the agent test, which replaces steps 17 and 19 | David | None | ✅ | Given. The task's rules and criteria were checked first, and both passed |
| 24 | 2026-12-30 | Third test: the Controller starts the run and the Orchestrator | Agents | 1: Orchestrator | ✅ | Started at 13:37 |
| 25 | 2026-12-30 | Third test: the Orchestrator writes the job sheet and gives the task to a worker | Agents | 1: worker | ✅ | Job sheet recorded; worker started |
| 26 | 2026-12-30 | Third test: the worker does the task | Agents | 1: second worker | ✅ | Done by the second worker. The evidence check refused the first, because the skill told it to read before it started the task |
| 27 | 2026-12-30 | Third test: the QC inspects the work and finds the planted fault | Agents | 1: QC | ❌ | Inspected, but not proven that the QC finds a fault: the worker had already corrected the planted fault. Replaced by step 35 |
| 28 | 2026-12-30 | Third test: the QC reports the fault and traces its cause | Agents | None | ❌ | Not proven, for the reason in step 27. Replaced by step 35 |
| 29 | 2026-12-30 | Third test: the worker corrects the fault | Agents | None | ❌ | Not proven, for the reason in step 27. Replaced by step 35 |
| 30 | 2026-12-30 | Third test: the QC inspects again and releases the task | Agents | None: the QC of step 27 | ✅ | Inspected once, released with no findings |
| 31 | 2026-12-30 | Third test: the Orchestrator records the finished task | Agents | 1: Librarian | ✅ | Closed in the ledger |
| 32 | 2026-12-30 | Third test: the Controller reports the result | Agents | None | ✅ | Reported. The test used 5 agents and took 13 minutes |
| 33 | 2026-12-30 | Read the record of the third test and correct what it shows | Claude | None | ✅ | 4 faults corrected in 3 skills: `mb-task-assignment`, `mb-fault-correction`, `mb-catalogue` |
| 34 | 2026-12-30 | Install the corrections | Claude | None | ✅ | Installed copies equal their sources |
| 35a | 2026-12-30 | Prove the correction round on one task: the QC finds a planted fault, reports it and traces its cause, the worker corrects it, and the QC closes the task (`mb-findings-report`, `mb-fault-tracing`, `mb-correction-round`) | Agents, on David's word | 5: 1 Orchestrator, 1 worker, 2 QC, 1 Librarian | ✅ | Passed. Fault found, corrected by the same worker, task closed in the ledger. The order of work corrected in step 33 held. Tracing a hidden cause is not proven: step 45 |
| 35b | 2026-12-30 | Correct what the test of step 35a showed, and install the corrections | Claude | None | ✅ | The verdict of each round has its own file and holds the cause. 4 skills and 2 documents corrected |
| 35c | 2026-12-30 | Decide where the planned stop and the security review are proven (`mb-planned-stop`, `mb-sentinel-review`) | David | None | ✅ | In the proof of concept: steps 38 and 42 |
| 36 | 2026-12-30 | Bring the Agency documents and the maps up to date | Claude | None | ✅ | Every document has one purpose; links and tables checked, no faults. 6 Mybizz documents corrected that named the closed task list |
| 36b | 2026-12-30 | Limit the agents: 5 in a session, Opus only with permission, a model named each time; QC on Sonnet (rule `cup-agent-limits`) | Claude, David | None | ✅ | In force; 339 of 339 rule tests passed in Cupcake. The first installation failed: the rule used a function that Cupcake lacks, and two installations ran at once. Both corrected |
| **37** | | **Save everything with `commit-all.sh`** | David | None | **⬜ NEXT** | The first attempt stopped: this devlog had no Links section, and a bare shell did not find GBrain. Both corrected. The second, at 15:07, saved everything up to step 36; the limit of step 36b is still to be saved |
| 38 |  | Choose one ordinary PDLF task for the proof of concept, in a step that has a security review and ends at a planned stop | Claude | None | ⬜ |  |
| 39 |  | Approve that task | David | None | ⬜ |  |
| 40 |  | Test that forbidden actions are refused and permitted actions are allowed | Claude, on David's word | To be started | ⬜ |  |
| 41 |  | Test that 3 requests that no document answers get "no source" | Claude, on David's word | To be started | ⬜ |  |
| 42 |  | Carry out the chosen task with all 4 agents, the security review and the planned stop included | Agents, on David's word | To be started | ⬜ |  |
| 43 |  | Check that every rule supplied by the Librarian is word for word right | Claude | None | ⬜ |  |
| 44 |  | Check that reading and working time stayed within their limits | Claude | None | ⬜ |  |
| 45 |  | Test that the QC finds 5 planted faults and traces their causes | Claude, on David's word | To be started | ⬜ |  |
| 46 |  | Check that the QC released the task with nothing open | Claude | None | ⬜ |  |
| 47 |  | Correct the cause of any failed test, and run that test again | Claude, on David's word | To be started | ⬜ |  |
| 48 |  | Report the result and the cost | Claude | None | ⬜ |  |
| 49 |  | Decide whether the Agency goes into use | David | None | ⬜ |  |
| 50 |  | Safety test of the CS workspace | David, Claude | None | ⬜ |  |
| 51 |  | Safety test of the Ecom workspace | David, Claude | None | ⬜ |  |
| 52 |  | Safety test of the Subs workspace | David, Claude | None | ⬜ |  |
| 53 |  | Safety test of the Mgmt workspace | David, Claude | None | ⬜ |  |
| 54 |  | Correct what the safety tests show | Claude | None | ⬜ |  |
| 55 |  | Save everything with `commit-all.sh` | David | None | ⬜ |  |

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-plan]]](C:/pdlf/pdlf-library/agency/agency-plan.md); [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md); [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md).
- **Topics:** PDLF; documents.
