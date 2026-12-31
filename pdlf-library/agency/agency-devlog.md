---
title: "agency-devlog"
doc-id: "mb-a6ad6d74"
updated: "2027-01-01"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-a6ad6d74"]
---
# Agency devlog

The log of the work on the Agency, in the order in which it is done. The date is the day on which the step was finished, tested or saved.

**Now at:** step 49, of 63 steps in all
**Done:** 55 · **Failed or not proven, and replaced:** 7 · **To do:** 1
**Waits for:** David: step 49, with the final report of the remediation
**Agents started so far:** 93. The Controller is the session itself and is not counted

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
| 35c | 2026-12-30 | Decide where the planned stop and the security review are proven (`mb-planned-stop`, `mb-sentinel-review`) | David | None | ✅ | Decided for the proof of concept. No open task has both; they are proven in the FDA run: the planned stop at Step 26, the security review at Step 34 |
| 36 | 2026-12-30 | Bring the Agency documents and the maps up to date | Claude | None | ✅ | Every document has one purpose; links and tables checked, no faults. 6 Mybizz documents corrected that named the closed task list |
| 36b | 2026-12-30 | Limit the agents: 5 in a session, Opus only with permission, a model named each time; QC on Sonnet (rule `cup-agent-limits`) | Claude, David | None | ✅ | In force; 339 of 339 rule tests passed in Cupcake. The first installation failed: the rule used a function that Cupcake lacks, and two installations ran at once. Both corrected |
| 37 | 2026-12-30 | Save everything with `commit-all.sh` | David | None | ✅ | Saved and on GitHub, GBrain updated, no errors. The first attempt at 14:48 stopped: this devlog had no Links section, and a bare shell did not find GBrain. Both corrected |
| 38 | 2026-12-30 | Choose one ordinary PDLF task for the proof of concept | Claude | None | ✅ | Mybizz-FDA, run app1, Step 23, task 1: the design review of 13 forms. It is written, and no QC has released it |
| 39 | 2026-12-30 | Approve that task, with at most 7 agents on Sonnet | David | None | ✅ | Approved. The task's papers of 2026-12-28 lack the map, the extract and the criteria of today's form; the agents make them in step 42 |
| 40 | 2026-12-30 | Test that forbidden actions are refused and permitted actions are allowed | Claude, David | None | ✅ | 339 of 339 rule tests passed in Cupcake |
| 41 | 2026-12-29 | Test that 3 requests that no document answers get "no source" | Claude | Counted in step 9 | ✅ | All 3 answered with "no source": drone delivery, telephone support hours, holiday pay |
| 42 | 2026-12-30 | Carry out the chosen task with all 4 agents | Agents; David started it at 16:26 | 4: 1 Orchestrator, 1 Librarian, 1 QC, 1 worker, all on Sonnet | ❌ | Failed: the evidence check refused the work, and the task is not closed. The worker read 1.7 million characters, its memory was cleared twice, and it wrote without opening the rules again. The limit on agents held. Extract, criteria and corrected review are kept. Step 42a corrects what it showed; step 42b replaces it |
| 42a | 2026-12-30 | Correct what step 42 showed: the worker loads no review skill for a written review, opens no whole program code, and opens the rules again when its memory was cleared; two check programs improved | Claude, David | None | ✅ | Installed and checked |
| 42b | 2026-12-30 | Finish the chosen task with a fresh worker, in the same session | Agents, on David's word | 4: 1 worker, 3 QC, all on Sonnet; the Orchestrator of step 42 went on | ❌ | Failed: the task is not closed. Three inspections found 14, 7 and 12 findings; the third round holds new faults made by corrections and faults that the earlier inspections missed. Cause: 13 forms with more than 100 findings are too much for one worker and for one QC; each QC read about 1 million characters and lost its memory once. Also corrected on the way: Cupcake has 45 seconds to answer; the evidence check counts what a clearing of the memory keeps. The lock worked: nothing was closed with findings open. Steps 42d and 42e replace it |
| 42c | 2026-12-30 | Leave the Cupcake rules and control programs to one party: only a session that David opens in the workspace `Projects-Cupcake`. Two locks: a Cupcake rule, and the sandbox, which makes the folders read-only for every session | Claude, David | None | ✅ | Installed by David at 22:31. 373 tests, 0 wrong; both places are closed to a session. The first installation at 21:47 put everything back: 11 tests compared a wrong wording |
| 42d | 2026-12-30 | Close the documents to the worker and the QC: they work only from what the Librarian supplies, held by a Cupcake rule. The Librarian supplies the rules, and beside them one file for each type of data; it decides which types and how much. A task gets at most 120,000 tokens. Each item opens only the files it names. From the second inspection on, the QC checks the corrections and what they touch. David's mandate stands at the top of `CLAUDE.md` | Claude, David | None | ✅ | Installed with 42c. No agent has worked under it yet: step 42e proves it |
| 42e | 2026-12-31 | Finish task 1 in smaller tasks, the first one alone as the proof | Agents, on David's word | 14: 7 in the first proof, 7 in the repeat, all on Sonnet | ✅ | The Controller divided Step 23 into 10 tasks. The first proof stopped after 32 minutes: a Librarian had changed a document that the worker had read. The cause was corrected. The repeat closed task 1 in 35 minutes, commit `a6449e2`. No agent lost its memory, and no permission card appeared |
| 43 | 2026-12-31 | Check that every rule supplied by the Librarian is word for word right | Claude | None | ✅ | All 35 passages in the 8 files of the closed task are the same as their sources, compared by program |
| 44 | 2026-12-31 | Check that reading and working time stayed within their limits | Claude | None | ✅ | 1,476,763 characters and 35 minutes. David accepted a reading limit of 1.5 million characters for a task |
| 45 | 2026-12-31 | Check independently what the QC missed | Claude | None | ✅ | Nothing missed was found in the task closed in step 42e. A sample was held against the real files; not every finding was checked |
| 46 | 2026-12-31 | Check that the QC released the task with nothing open | Claude | None | ✅ | Two inspections: three findings, then none. The ledger shows the task closed |
| 47 | 2026-12-31 | Correct the cause of any failed test, and run that test again | Claude, on David's word | None | ✅ | Done between the two proofs of step 42e. Installed since then: up to three tasks side by side, no old verdicts in a job sheet, and a release that accepts copied questions. Three tasks side by side have not been tried with agents yet |
| 48 | 2026-12-31 | Report the result and the cost | Claude | None | ✅ | Reported to David. The figures are in `system-remedial-plan.md`, Stage 5 |
| 49 | 2027-01-01 | Decide whether the Agency goes into use | David | None | ✅ | Decided: one Claude does a whole step, without tasks. The Controller, the Orchestrator and its subagents go. The Librarian, the QC, Cupcake and the lock stay. Claude and the QC look for rules only in the step's `librarian` folder and ask the Librarian for what is missing; the Librarian looks first in the folders of the earlier steps. The QC looks twice at most and alone locks the step |
| 50 | 2026-12-31 | Safety test of the CS workspace | Claude | None | ✅ | 30 actions judged with the rules in force, 0 wrong. The actions were judged, not carried out |
| 51 | 2026-12-31 | Safety test of the Ecom workspace | Claude | None | ✅ | 30 actions judged with the rules in force, 0 wrong. The actions were judged, not carried out |
| 52 | 2026-12-31 | Safety test of the Subs workspace | Claude | None | ✅ | 30 actions judged with the rules in force, 0 wrong. The actions were judged, not carried out |
| 53 | 2026-12-31 | Safety test of the Mgmt workspace | Claude | None | ✅ | 30 actions judged with the rules in force, 0 wrong. The actions were judged, not carried out |
| 54 | 2026-12-31 | Correct what the safety tests show | Claude | None | ✅ | Nothing to correct. The settings of the five workspaces are equal |
| 55 | 2026-12-31 | Save everything with `commit-all.sh` | David | None | ✅ | Saved and on GitHub, GBrain updated, no errors |
| 56 | 2027-01-01 | Correct the rules, the programs, the settings, the skills and the documents to the decision of step 49 | Claude; David installs | None | ✅ | Installed by David. 724 of 724 rule tests are right, and 66 of 66 files in force equal the checked drafts. The 21 tasks of Step 23 are retired; its work stays |

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-plan]]](C:/pdlf/pdlf-library/agency/agency-plan.md); [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md); [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md).
- **Topics:** PDLF; documents.
