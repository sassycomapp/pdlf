---
title: "systems-manager-plan"
updated: "2026-12-28"
doc-id: "mb-98f1270e"
---
# Systems Manager

**Build the Systems Manager:** a live data map of the Mybizz system, an agent that works from it, and a lock, so that every PDLF task finds the exact information it needs at its source and cannot close until the evidence shows it was applied. Proved first on Step 22 and then on Step 23.

- **Why it waits:** each stage below needs David's approval.
- **Released by:** David's go-ahead for each stage. Each stage releases the next.
- **What waits for it:** Step 23 of the `mb-1-fda` run.

## The mandate

David's mandate, which every part of this plan serves:

> My vision is to establish an industrial-grade, fully integrated data management and data access system in which information is systematically organised, interconnected and made readily discoverable through comprehensive linking, mapping, indexing and metadata tagging. The objective is to enable any agent, whenever it requires a specification, policy, standard, procedure, reference document or any other form of information, to identify and retrieve the exact information it needs, directly from its authoritative source and at the point of need. This must be a live, on-demand data access model rather than one that depends on agents reading, retaining and attempting to recall information from their working memory. Memory-dependent access is inherently limited, inefficient and unreliable. The system must instead provide agents with a continuously accessible, structured and navigable knowledge environment in which the right information can be located and retrieved when required, without depending on what an agent happens to remember.

What the mandate requires of the system:

| Requirement | What it means here |
|---|---|
| One authoritative source | Each fact has one home. Everything else points to that home |
| Permanent identity | Every document is known by its `doc-id`, whatever its name or folder |
| Links that say what they mean | A link states its kind, so that an agent knows what a document is to the task |
| Topics from one fixed list | Every document on a subject carries the same word for it |
| Exact retrieval | An agent opens the section that holds the rule, not a whole library |
| At the point of need | The rule is opened at its source when the work that needs it begins |
| A rebuildable index | GBrain and every map are built by script from the files, and can be built again at any time |
| Known effect of a change | For any shared item, the map shows every project and document that uses it |

## Objective

Finished when all of these are true:

1. From any PDLF task, the map leads to every rule and document that governs the task, down to the section.
2. Every task starts from a job sheet drawn from that map, and every step closes only when all its tasks have closed.
3. The evidence comes from the session's record and from tests of the finished work, never from the session's own statement.
4. The ledger refuses to complete a task or a step that has not passed.
5. David is asked about intent and direction only.
6. Step 23 has run this way from start to end.

## Why it is needed

[[[pdlf:pdlf-library/adr-local/global-content-discovery-and-application-discipline]]](C:/pdlf/pdlf-library/adr-local/global-content-discovery-and-application-discipline.md) states the fault: documents are missed, or treated as optional, when nothing forces the agent to them. Its remedy is the Step Receipt, which the step session writes about itself. [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) adds a quality check by the leading session, which is a written rule.

Step 22 of the `mb-1-fda` run closed as complete with no open issues. How many of the longer lines of its inputs reached the step session:

| Document | Lines that reached the session |
|---|---|
| `spec-ui-standards` | 137 of 137 |
| `spec-translation` | 40 of 54 |
| `spec-nomenclature` | 13 of 94 |
| `spec-component-properties` | 3 of 75 |
| `mo-ui-production` | 0 of 60 |
| `mybizz-feature-register` | 0 of 220 |
| `scope.md` of the 24 features | 387 of 534 |
| `specification.md` of the 24 features | 903 of 1,302 |
| `tests.md` of the 24 features | 63 of 603 |

What the record shows:

- **Too much for one memory.** The step's inputs come to about 970,000 characters. The session's memory was cleared twice, at about 380,000 and 370,000 tokens.
- **Reading is not applying.** The session had every line of the UI standards, and its screens broke the rules on filled buttons and help videos.
- **The session passed itself.** It recorded test DC-16 as passed, and the text of DC-16 never reached it. The receipt lists the test catalogue, the base inventory and the theme's component files as read; at most about one line in nine of any of them reached the session.
- **The records did not help.** 38 of the session's 311 actions were spent on records, and every record said "passed".
- **A ruling did not reach the system.** The run's record holds David's ruling of 2026-12-26 on models. The table in [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) still states the opposite.
- **Nothing in the ledger stops it.** `pdlf_agent` can change any row of `steps`.

## Who does what

| Part | Decides or does | Never does |
|---|---|---|
| Orchestrator (Step 1, the leading session) | What is done next; the model and effort of each task; runs the task sessions; judges the quality of the result | Decides which standards apply |
| Systems Manager | Cuts the step into tasks; states how hard each task is; how the work must be done: rules, documents, skills, method, checks; runs the checks and reads the finished work | Does or changes the work; runs PDLF |
| Task session | The work, from the job sheet | Passes its own work |
| Lock | Refuses a start or a close that lacks its pass | Judges quality |
| David | Intent, direction and every planned stop | Technical questions and technical checks |

Where the orchestrator and the Systems Manager disagree, the canonical document decides. A question the documents do not settle, on intent, goes to David.

## Steps and tasks

- **A step belongs to PDLF.** It is the same for every product and names no product.
- **A task belongs to the project.** The Systems Manager makes the task map when a step starts, from what that project holds. The map is kept in the project library. PDLF holds only the rule for cutting.
- **A task fits one session**, with room for the work, the corrections and the report. What a task must open takes no more than a third of the session's memory.
- **The cut follows the shape of the step.** A broad step is cut by feature or group of features. A narrow, deep step stays whole and opens more documents in full.
- **The cut adjusts during the work.** A task that grows too big stops at a finished item, and the Systems Manager writes a new job sheet for the rest.
- **The last task of every step** checks all its parts together.

## How a task runs

1. The orchestrator gives the Systems Manager the step, the run and the project.
2. The Systems Manager follows the map, opens the canonical folders and returns the task map, with a job sheet for each task and its difficulty.
3. The orchestrator picks the model and effort of the task: the lightest that does the task well. A session starts others at no more than its own effort, so the orchestrator's own effort is at least that of the hardest task it starts.
4. The lock allows the task to start only when its job sheet exists.
5. The task session works through the job sheet. Before each item it opens the rules that govern the item, at their source. After a memory clear it opens them again.
6. The check script compares the job sheet with the session's record, and tests the finished work against the rules.
7. The Systems Manager reads the finished work and passes the method, or returns the work to the same session with the list.
8. The orchestrator passes the quality, or returns the work to the same session.
9. The lock allows the task to close only when both passes are recorded and no finding is open, except one held in `planned-work` as [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) allows. The step closes when its last task has closed.

The Systems Manager is called fresh each time, and holds nothing between calls. It reads the maps and documents each time.

## The parts

| Part | What it is | Home |
|---|---|---|
| Data map | The links, their kinds, the topics and the uses of every shared item, across all documentation repositories. Built by script from the files | GBrain and the files themselves |
| `docmap.md` | Where every folder is and what it is for. It exists and stays as it is | `C:\mybizz\mybizz-os-docs\os-reference-docs\` |
| `sysmap.md` | For each PDLF step: the systems, skills, standards and documents it uses, and how the systems connect. Built by a script. It points to facts and copies none | The same folder |
| Reading-list tool | A script. From one task it follows the map across repositories, opens the canonical folders, and returns the governing documents and sections | `C:\mybizz\scripts\` |
| Task map and job sheets | One task map per step and run, one job sheet per task | The step's folder in the project's `pdlf-outputs` |
| Check script | Compares the job sheet with the session's record: what was opened, how much of it, and when. Tests the finished work against the rules | `C:\mybizz\scripts\` |
| Systems Manager | The agent, with its four documents and its row in the skills catalogue | Source in `C:\mybizz\mb-systems-manager\`; documents in `C:\mybizz\mybizz-config-docs\mb-systems-manager\` |
| Lock | A rule in the ledger, because a database rule holds whatever command is used | The PDLF ledger |

A job sheet holds:

1. The task's workflow, item by item, and its outputs.
2. For each item, the governing rules by document and section.
3. Documents opened in full, further documents as pointers, and files that only scripts use, each listed separately.
4. The GBrain searches and the skills.
5. The checks the finished work must pass, each tied to its rule.

## The kinds of link

| Kind | Meaning for a task |
|---|---|
| governs | Must be opened and applied |
| uses | Opened when the work touches it |
| built from | The source to compare the result with |
| tested by | The proof the result must pass |
| varies | A project's difference from a shared item |

Stage 3 proves these kinds on real documents and fixes the final list.

## Rules of the design

- **Find, do not remember.** No task depends on what a session read earlier or on an agent's memory notes. The source is opened when it is needed.
- **The hub comes first.** `project-library-global` and the shared resources are the canonical hub. A project starts from the hub and records only its variations. The hub never depends on a project; the map shows which projects use each shared item.
- **Reach, not number.** The map is complete when every task's governing documents can be reached. The expected size is 5,000 to 10,000 links; a link that leads no one to anything useful is not added.
- **Scripts write what the files already state.** Where a file names a feature, a ticket, a step or a document, a script makes the link. An agent judges only what the files do not state.
- **A pass is made from evidence.** The task session cannot write a pass, and neither can any other agent by a plain ledger command.
- **Reading and applying are proved separately.** The record proves what was opened, how much and when. Tests and the Systems Manager's reading prove that the work follows the rules, and that the documents agree with each other.
- **The lock fails closed.** Where the check cannot run, the task stays open. Only David can release it by hand, and the release is recorded.
- **Correct the fault and its cause.** An error found is corrected, and so is whatever let it through: the rule, the link or the check. Where a script can test for the error, that test becomes permanent.
- **A ruling reaches the system.** When David gives a ruling during a run, the orchestrator finds every canonical document it touches, corrects those documents, and tells David in one line which earlier rule the ruling replaces. A quick fix never stays only in a session or in one run's record.
- **David is asked for intent and direction.** A question to David says in plain words what will be different for Mybizz, and gives one recommendation. A technical matter is decided by Claude and reported. An approval that needs a file list has the plain meaning first and the list below it.
- **Learnings have two homes.** A learning that would hold for a different product belongs to the PDLF step. A learning that holds for one product belongs to that project's library.
- **No record without a use.** A record is kept only where a later step, a check or David uses it. The job sheet and its check replace existing records; they are not added on top.
- **PDLF takes any project.** The steps, the agent and the maps name no product. What each step does and produces is not redesigned during a product's run; the change is in how work is found, started, checked and closed.
- **GBrain is the index, never the source.** Search by meaning finds the entry point, the links are followed in both directions, and the real file is opened. The canonical folders are also listed from the disk, so that a missing link cannot hide a document. GBrain itself is not changed or upgraded.

## Stages

Each stage begins with David's approval. No stage starts while the one before it has anything open.

### Stage 1: Settle Step 22 — done

Every Step 22 output agrees with the documents the session missed. The corrections are made and checked.

### Stage 2: Paper test on Step 22 — done

| Question | Result |
|---|---|
| Would the lock have refused the start? | Yes: no job sheet |
| Would the lock have refused the close? | Yes: governing documents unread, a receipt that was not true, and no independent pass |
| Does proof of reading account for every fault? | No. It accounts for wrong names, tooltips that cannot show, missing titles and labels, wrong events, text styles and one wrong feature number |
| What accounts for the rest? | Tests of the finished work, checks that documents agree with each other, and the Systems Manager's own reading |

These results are built into the parts and rules above.

### Stage 3: The data map

1. Bring what GBrain misses to zero, without changing or upgrading GBrain. **Done.** Every file is named so that GBrain reads it, with its folder's name in front of `schema.md` or `readme.md`. Agents follow links with `C:\mybizz\scripts\map-links.py`, which covers every documentation repository.
2. Fix the kinds of link and the topic list, and the place where each is written. **Done:** they are in [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md).
3. Prove both on one real chain. **Done:** Step 22, its rules, `shared-f-031`, its five tickets and the project `mb-1-fda`.
4. Add the links and topics across the documentation repositories: by script where the files state them, by judgement elsewhere. **Under way:** every document that carries links has its Links section. The missing links that the sample check found are still to be added, and all of it saved and checked in GBrain.
5. Record for every shared item which projects use it. **Done:** `map-links.py --used-by` works it out from the feature register and the links.
6. Make new documents carry their links and topics from the start, the tickets Step 19 writes included. **Done:** the commit check stops a new document without them, and Step 19 writes them into each ticket.

**Done when:** GBrain reads every saved document of the documentation repositories, except files in hidden folders, and holds every link the documents hold; and for each of the 49 steps, the links alone lead to every document its configuration names.

### Stage 4: Build the maps and the tools

1. The reading-list tool and the check script.
2. The script that builds `sysmap.md`, and `sysmap.md` for all 49 steps.

**Done when:** for Step 22, the tool returns every document of the paper job sheet; the check script gives the same result as the table above; and its tests, run on the uncorrected Step 22 screens held in Git, find every Stage 1 fault a script can find. The rest are named as the Systems Manager's reading.

### Stage 5: Build the Systems Manager and the lock

1. The agent, its four documents and its catalogue row.
2. The lock in the ledger. A change to the ledger's structure is David's: Claude prepares it and proves it on a separate test database first, and David runs one command.
3. The rules that name the new way of working: Step 1's files, [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) and the `pdlf-init` skill, source and installed copy together. The rule that a thing is read once becomes the rule that a rule is opened at the point of need.
4. The table of models in [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) gives way to the orchestrator's choice for each task, by David's ruling: Sonnet for every job Sonnet does well, Opus only where a job really needs it, and effort as low as the job allows.
5. Each project workspace may write to `project-library-global`, besides its own project. The other protections stay. Saving that library stays with David's `commit-all.sh`.
6. The list of records that the new way replaces, for David's approval. Nothing is removed before that.

**Done when:** every test of the next stage passes.

### Stage 6: Prove that the lock refuses

Each test is run live, on test rows that belong to no product.

| No. | Test | Must happen |
|---|---|---|
| 1 | Start a task without a job sheet | Refused |
| 2 | Close a task with one governing rule unopened | Refused, and the rule is named |
| 3 | Close a task whose report claims a document that was not opened | Refused |
| 4 | Close a task with an open finding | Refused |
| 5 | Close a task with only one of the two passes | Refused |
| 6 | An agent writes a pass by a plain ledger command | Refused |
| 7 | The check script cannot run | The task stays open |
| 8 | Close a task whose finished work breaks a rule | Refused, and the rule is named |
| 9 | Close a task whose rule was opened only after the work it governs, or not again after a memory clear | Refused |
| 10 | Close a task that leaves a note for later in its work | Refused |
| 11 | Close a step with one task open | Refused |
| 12 | A task that meets everything | Closes |

After any settings change, the governance proof test of [[[mybizz-config-docs:claude-code/claude-code-reference]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-reference.md) is run in a new session of each project workspace changed.

**Done when:** all twelve give the stated result.

### Stage 7: The acid test, Step 23

1. David starts the run with `/pdlf-init` in `Projects-FDA`.
2. Step 23 runs through the Systems Manager and the lock.
3. Claude checks by hand, from the sessions' record, that the result the lock accepted is true.

**Done when:** every governing rule was opened at the point of need and applied, the design review meets its reference and test specification, nothing is left open, and David was asked nothing technical and nothing the documents already answer.

### Stage 8: The rest

1. What Step 23 teaches is written where it belongs: the PDLF step, or the project's library.
2. The way of working stands for every later step of every product.
3. Extending the data map and the Systems Manager to all Mybizz work becomes its own planned task, with its own design for work that has no orchestrator.

## If a stage fails

The work stops at that stage. The fault is found and fixed there, and the stage is run again in full. If the lock cannot be made to refuse reliably, Step 23 does not run on it, and David is told plainly.
