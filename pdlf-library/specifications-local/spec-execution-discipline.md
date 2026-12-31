---
title: "spec-execution-discipline"
doc-id: "mb-913cd6af"
updated: "2027-01-01"
type: specification
tags: ["PDLF"]
aliases: ["mb-913cd6af"]
---
# PDLF Execution Discipline

**Purpose:** This file is the single source of truth for how every PDLF step executes. Each
step file (01 through 52) references this document rather than inlining
the execution sequence. When a step file says "Follow the execution sequence in `spec-execution-discipline`," the agent loads this file and runs the procedure below.

**Use:** Claude, the session that David opens in the project's workspace, runs every step by this file. A substep is not skipped without a deviation request.

---

## Execution Sequence

Every step follows this sequence. The agent never skips a substep without a deviation request.

0. Open the step's `steps` row with `status = 'in_progress'` and `started_at`, or, when the row exists from an earlier attempt of the same run, set it back to `in_progress` or leave it so. The open row is how a run that stopped part-way through a step is resumed, and the row a gate's approval refers to. Then update the devlog (The Devlog, below), and start the step in the lock, as One Step, One Claude, One Lock, below, sets out.
1. Read the step's own `-config.md`, `-reference.md`, `-test-spec.md` and `-learnings.md`. Everything else the step needs to know is in the step's `librarian` folder, as Reading Canonical Sources, below, sets out:
   - Look there first. What is not there is asked of the Librarian, as often as needed.
   - The passages that govern an item are read before the item is begun.
   - Application code is read directly from the app folder.
1a. Every statement in a canonical document is a requirement. Never treat one as prior material, never summarise it in place of carrying it, and never drop or reinterpret a statement. A conflict between canonical documents is a fault of the system: the documents settle it, and the wrong one is corrected in this step. Only what they do not settle, a question of intent, is put to David, with a recommended resolution. Where a skill's output differs from a canonical document, the document holds.
2. Check step type: SKILL / MANUAL / OPTIONAL / GATE.
3. If OPTIONAL: run or skip it by the condition its configuration names, and record the reason.
4. If MANUAL: present instructions + references, wait for "done," verify.
5. If SKILL or agent-native: invoke the skill or perform the documented procedure.
5a. Carry out the step's reference section after section without stopping. Every technical matter is the agent's to solve, as Failure and Flag Rules, below, sets out. Stop only for what is David's:
   - a question of intent: what the application does or for whom, a new table, screen or module, a disagreement between approved documents that the documents do not settle, or the removal of something made before PDLF;
   - a deviation;
   - a hand action only he can do: in the Anvil editor, on a website or in Mgmt, a password or key, money, an account, a release tag;
   - a gate or another planned stop.

   At each stop, say what is needed from David, with a recommendation and its reason. A question that does not hold up the rest of the step waits until the rest is done, so that David is asked once.
6. Finish the step's work in this order:
   1. **Document and output checks.** Every expected output exists and passes the step's checks. If one is missing: STOP and present a deviation request.
   2. **Sentinel**, where the step has a Sentinel review.
   3. **David's approval**, where the step's reference asks for it. What he approves is what the earlier checks and Sentinel have already passed.
   4. **Copies** to the step's output folder ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 4).
   5. **Secret scan** of everything the step wrote that will be committed (`gitleaks`), before any commit command is given. A secret found is removed and the scan run again.
7. Run the BFT checkpoint at the step's assigned level (Full / Light / None) per [[[pdlf:pdlf-library/specifications-local/spec-bft]]](C:/pdlf/pdlf-library/specifications-local/spec-bft.md).
8. When the QC has locked the step, complete the `steps` ledger row opened at substep 0; the ledger refuses it before. Write it per [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md): `step_number`, `run`, `ticket` (Steps 35 to 40B only), `app_number`, `step_type` and `skill_family` in their allowed lowercase values, `status`, `artifact_path`, `synthesized`, and `inputs_used` listing every earlier step whose output this step used, so that input notices reach every later step. A gate step's row stays `in_progress` until its gate is passed ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)). Then update the devlog.
9. Check every test of the step's test specification has its result in the step's output folder, recorded as [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5 sets out. This comes before `finish` in the lock, so before substep 8. Generate and save the Step Receipt from the `steps` row as it then stands (`in_progress`, without a completion time) and from the BFT record, with the table `ts_report.py` prints for this run's evidence in the step's output folder, under the name set in [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 4.
10. Have the step inspected and locked by the QC, as One Step, One Claude, One Lock, below, sets out. Then close the step, as Closing a Step, below, sets out.
11. End with the step report to David, and go on to the next step of the stretch, or hold the planned stop.

Every step follows this sequence, including agent-native steps. Steps 35 to 38A of a ticket leave out substeps 10 and 11: the ticket is closed once, at Step 39.

---

## One Step, One Claude, One Lock

One Claude does the whole step, with the skill that the step names. The step is not divided. Every step from Step 11 on is locked by the QC; Steps 02 to 10 are David's own answers and are not. A ticket of the build loop is one piece of work from Step 35 to Step 39, locked once, at Step 39, before the group review.

1. **Start.** `python3 /mnt/c/mybizz/scripts/pdlf-task.py start {slug} {run} {step}`, with the ticket behind it in Steps 35 to 40B. A document of the project outside the step's output folder, which the step makes or changes, is named behind that; from then on it may be opened. The command may be given again with more files.
2. **Work.** Claude carries out substeps 1 to 7 and 9. It writes the output section by section into the step's own output file, and saves each section before it begins the next. After a memory clear it reads that file and goes on where the file ends.
3. **Finish.** `python3 /mnt/c/mybizz/scripts/pdlf-task.py finish {slug} {run} {step}`. The program looks whether the receipt is there (at a gate step it comes after the gate; for a ticket it looks for those of Steps 35 to 38A), every recorded test passed, nothing is left for later, no finding is open and the Librarian's files still say what their sources say. What it names is put right, and the command is given again.
4. **Inspection.** Claude starts the QC, a separate agent with an empty memory, with the message `INSPECTION {slug} {run} {step}` and nothing else. The QC compares the finished work with what was specified: the step's test list, and the rules and approved requirements in the Librarian's folder. It does not repeat what the test suite proves or what Sentinel covers, and it changes nothing. A fault is a broken rule or a requirement that is not met, with its place, its rule and its correction.
5. **Correction.** Claude corrects the whole list, gives `finish` again and starts a new QC. That QC looks at the corrections only.
6. **Lock.** Where nothing is wrong, the QC locks the step in the ledger. Only the QC can do that; Claude never closes a step on its own word.
7. **Two looks at most.** Where faults are left after the second look, the step stops. David hears in plain words what is still wrong and what Claude advises.

- A gate step is locked before its gate is offered. After David's no, `start` begins a new round of the same step, and the QC locks it again.
- A step opened again through its row in the ledger is started, finished and locked again.
- When the check itself has a fault, the step stays open. That is a flag (Failure and Flag Rules, below), and only David can release the step by hand.

---

## Who Does What a Step Names

The references of the steps speak of "the agent". That is Claude, the session David opened, which does everything a step names, with these exceptions:

| Where a step's reference or configuration says | It is done by | How |
|---|---|---|
| Read the canonical folders, the context pack or a document in full; search GBrain | The Librarian | Claude finds the text in the step's `librarian` folder, or asks the Librarian for it |
| Start a helper; a review by a helper | Claude itself, with the skill that the step names | The look by someone who did not do the work is the QC's |
| A Sentinel review | The QC | Claude starts it with the message `SENTINEL {slug} {run} {step}` |
| Pass or lock a step | The QC | One Step, One Claude, One Lock, above |
| A gate's approval; an action only David can do | David | Claude asks him |

Claude starts two agents only, the Librarian and the QC. The QC starts only the Librarian. Nobody but the Librarian writes to a step's `librarian\` folder, and nobody but the QC to its `qc\` folder; the lock's program keeps its own lists there. The devlog and the step progress log are written by their programs. Cupcake refuses anything else.

Text from another session or agent is Claude's text, never David's ruling. A ruling counts where David typed it, or where a document records it with its date.

---

## Closing a Step

Done when the QC has locked the step, without asking David:

1. **Nothing is open.** Everything the step surfaced (finding, gap, conflict, change to another document, question) is fixed in this step, or put to David before it closes and then applied. No note carries work to a later step or stop, except a fault in the system that waits for the next planned stop (Failure and Flag Rules, rule 3). Every test passes. A finding is declined only with the evidence that it is no fault. In a ticket, the findings of Steps 36 to 38A are closed at Step 39. A matter that cannot be done yet, because the thing it needs does not exist or David has decided to wait, is a row in `triage_findings` with the label `ready-for-human`, stating what releases it, and a file in `planned-work\` that names the finding's `finding_id`, so that the devlog shows the step with open issues.
2. **The session page.** Write `sessions\<YYYY-MM-DD>-<slug>-step-<step>.md` in the project library: what was done and the evidence, what David decided, what was found out, what is open. One screen, body only. Under `## Facts for approval` it lists each durable rule, decision or lesson of the session that no committed document states yet, one claim each. Nothing is sent to GBrain or the memory governor here.
3. **The devlog** is updated (The Devlog, below).
4. **Saved.** Scan for secrets, then save each repository of the project that changed with `pdlf-commit.sh`, the message `Step {step}: {name}`, or the ticket's name for a ticket. When it says `STOPPED`, find the cause and correct it: a refused commit check by correcting the document it names; the same lines changed on GitHub by joining the two versions so that neither loses work. The step is closed only when every repository says `SAVED`.

### The Step Report

Five lines, always the same, in plain words, one sentence each where possible:

```
Step {step}, {name}: finished
Done: {what this step produced}
Fixed: {problems solved along the way, or "nothing"}
Open: {what is not finished, or "nothing"}
You: {what David must do or decide, or "nothing"}
Next: {the next step, or the planned stop}
```

---

## At a Planned Stop

Which stops there are is in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), The planned stops. Claude prepares the stop, holds it with David and finishes it, in this order:

1. **Check** that every step of the stretch is closed, no technical finding is open, every fault on the list of Failure and Flag Rules, rule 3, is corrected, and every repository of the project is clean and level with GitHub. What is not, is put right first.
2. **Show David** what the stop is for: the gate block, the group review, or the result to read; then the facts of every session page since the last stop and the changes of the project's documents, both prepared by the Librarian; then every question of the stretch that waits for him, each with a recommendation. He answers once for the whole.
3. **On his answer,** carry out what follows from it: at a gate, [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md). A no is corrected in this stretch, and the stop is held again.
4. **Close out the stretch** (Librarian): the approved facts by `mb-submit-memory`, the project's documents by `mb-project-docs`, the catalogue and the maps.
5. **Update the devlog and save** the project library.
6. **Report** in the five lines, for the whole stretch. "You" names what David does next: open a new session and type `/pdlf-init`. End.

---

## Reading Canonical Sources

Which documents are canonical is set in [[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge|Policy: Memory and Knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md). A rule is read at its source or in the Librarian's copy of it, at the point of need, never from memory:

- **One folder.** Claude and the QC look for every rule and fact in the step's own folder first: `{slug}-project-library\pdlf-outputs\{step folder}\librarian\`. They open no `librarian` folder of another step. Besides it they open the step's own documents, the work itself and the application's code.
- **Not there: ask the Librarian,** as often as needed, with the step, its run and what is missing. What stands in the folder is not asked again.
- **Only the Librarian searches** in a project workspace. The Librarian looks first in the `librarian` folders of the earlier steps. A file there that still says what its source says is copied into this step's folder; one that does not is fetched anew from the source. Then comes the catalogue, then GBrain with `search`, never `query`.
- **The files hold what governs.** Each holds one subject and says so in its name. A program copies the passages from their sources, word for word with their address, and compares them again at `finish`, so reading a passage there is reading it at its source.
- **Before each item,** the passages that govern it are read, before anything the item produces is written.
- **After a memory clear** the passages of the item in hand are read again before the work goes on. A summary of an earlier part is no source.
- **Read, not searched.** A passage is opened whole with the Read tool. A search that shows one line of it does not count.
- Features are taken one at a time: each one's passages are read and its part of the output written before the next is opened.
- A skill run in the step is given the passages of the Librarian's files.
- Where a step's configuration or reference orders canonical folders, a context pack or whole documents to be read, it names what the Librarian's files must cover. The Librarian reads them; Claude reads the files.

---

## The Ticket Run

In Steps 35 to 40B Claude does one ticket from Step 35 to the end of Step 39, in the order set by [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

- Steps 35 to 38A each write their ledger row, BFT record (every step except 38A) and Step Receipt, and the app is saved at the end of each. Where the step has a Sentinel review, the QC is called for it. The run goes straight on.
- The agent builds, wires, commits, reviews, tests and corrects the ticket without a planned stop. It stops only for the reasons of substep 5a.
- A Sentinel Flag or Escalate is recorded with its label, corrected in Step 35 or carried to Step 39, and shown on the gate block. It does not stop the run. In Step 34 it is corrected before the gate is offered, because that gate allows no open finding.
- Technical choices of the build phase are the agent's: the plan of the code, which weak tests to strengthen or remove, and which code improvements to make. David is shown a short plain list of them at the group review. Removing something made before PDLF, or changing what the app does, needs David's yes. No test is ever made easier to pass: test PR-07 of [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md).
- **Ready for the group.** A ticket whose Step 39 has nothing left to do but the gate keeps that row `in_progress`, and the first line of its `notes_for_next_session` is `Ready for the group review`. The next ticket of the group then starts.

### The Group Review

When every ticket of a group is ready, Claude holds the planned stop. David tries the finished features of the whole group in the browser and answers once, for all or for single tickets. The review, the gate and the closing of each ticket are in [[[pdlf:app-factory/phase-e-build-and-verify/e39-reference|Step 39 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e39-reference.md). No ticket of the next group starts before every ticket of this group has passed its gate.

### The Reviews of a Ticket

Claude carries out each review that Steps 35 to 38 name itself, with the skill the step names, against the change, the ticket, the screens and the standards, and writes its findings file. No review stands on that alone: the security review of Step 37 is Sentinel's, carried out by the QC, and the whole ticket is inspected and locked by the QC, which did not write the change.

### Corrections and the Fix Round

- A failure in Step 35, 35A or 40B, before the reviews, is corrected at once, with its cause found first, and recorded as resolved.
- From Step 36 on, a finding is recorded and waits. All are fixed together in a **fix round** at Step 39, which is part of that step and not a deviation:
  1. The rows of Steps 35, 35A, 36, 37, 38 and 38A go back to `pending`, and their evidence is kept as A Second Pass, below, sets out. Step 39's row stays `in_progress` and names the round.
  2. Each fix gets a test that fails first. The agent corrects handler bodies itself.
  3. There is one commit.
  4. Step 36 looks only at the forms changed, Step 37 only at the changes since the last review, and Step 38 at the ticket's actions and flows. Steps 40 and 40B do not run again.
- A finding still there after a round gets another round, by rule 1 of Failure and Flag Rules, below. A round never ends with a finding declined because it was hard to fix.

---

## Long Steps and Resuming

- A step that handles many features works one feature at a time. Its ticket list, index or report shows which features are finished. Each feature's part of the output is saved before the next is begun. A step resumed starts at the first unfinished feature, not at its beginning. It may take several sessions: a new session gives `start` for the step, and the work of the earlier one stays part of it.
- After each numbered item of its reference, and at each stop, the last finished item is recorded in the row's `notes_for_next_session`, and the step resumes after it. Files already there are checked, not made again.

A stopped ticket (Steps 35 to 39) resumes where this table says, not at the beginning of its step. Its waiting and review rows hold for every step:

| Stopped | Resumes |
|---|---|
| Inside a step | At the item after the last one recorded in the row's `notes_for_next_session` |
| Waiting for David | With his answer. A hand action is checked where it can be seen, then the step goes on from there |
| Between two steps | At the first step of the ticket that is not `complete` or `skipped` |
| During a review | That review starts again, unless its findings file shows how far it came |
| In a fix round | At the first step set back to `pending` |
| Ready for the group review | Claude holds the group review, once every ticket of the group is ready |
| After a no at the group review | At Step 39's item on a no, with David's words from the row's `blockers` |

## The Devlog

`{slug}-project-library\planned-work\devlog.md` shows David where every step of the project stands. What it holds and the two commands that make it are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), The devlog.

- It is first made when the project's first entry is written to the ledger. Where the project library has no `planned-work\` or `temp\` folder yet, Step 11 makes it as soon as those folders are there.
- It is updated after every change to the status of a `steps` row, after a gate is passed or reopened, and after a finding or deviation is recorded or resolved. Changes written together need one update. In a ticket run this holds for every step of the ticket.
- It is also updated when a step begins or ends waiting for David.
- The last update comes before the step is saved, so that it is committed with the step's work.
- A devlog that cannot be made does not stop the step, because the ledger holds the state: the agent corrects what the script names, and otherwise reports its exact message in the step report.

---

## Steps With Nothing to Do

Every step of a run's route runs for every run. A step with nothing to do says so on its receipt and completes; its gate, if it has one, is still asked. This covers work that belongs only to a first release and comes round again later. A step outside a run's route gets no ledger row.

## A Second Pass

A fix round, and the failure rule below, run steps again. Rows set back for another pass are `pending`; only the step now being worked on is `in_progress`.

Before a step's second pass, the evidence files of its earlier pass, the receipt included, move to `round-{n}\` inside the step's output folder, `{n}` being the number of that earlier pass. `ts_report.py` leaves out every folder named `round-*`. A findings file is the exception: it stays and gains a section for each round. Nothing of an earlier round is overwritten.

---

## A Failure at Step 41 or Later

From Step 41 on, a fault is corrected by going back through the build steps, never by changing a release:

1. A failure at Step 41: Step 41 writes one correction ticket in the same run. It goes through Steps 35 to 39 and its gate, and Step 41 runs again.
2. A failure after Step 41 does the same. The rows of Step 41 and of every later step already done go back to `pending`, and those steps run again in order.
3. A correction's ticket reads the application's own documents. A Release run has no approved plan of its own, so its ticket reads them too.
4. A release tag is never moved or used twice. The corrected release takes the next patch number.
5. For Mgmt, David first presses `stop_release` on the failed release, because Mgmt allows one release under way for each product. That release's image is never released again.
6. A failure found after the gate `production-released`: first the rollback (for clients through Mgmt; for Mgmt itself, David publishes the earlier tag in Anvil). Then David reopens the gate with `bash /mnt/c/mybizz/scripts/pdlf-gate.sh reopen {slug} production-released {run} "{reason}"`, and the correction ticket runs. Step 44 asks the gate again.
7. Work that belongs only to a first release and has passed (the rehearsal of Step 51, items of Step 52) is not repeated, unless the correction touched it.
8. A fault found in Mgmt or the platform during a product's release is a correction of Mgmt. The product's row is set `blocked` and names that run. It resumes when that run's Step 45 is complete.
9. A fault in App 3 or `{slug}-deploy` only, found after a tag was pushed, needs no ticket: Step 42 corrects it. The rows of Steps 41 and 42 go back to `pending`, and Step 41 runs again and tags the next patch number.

---

## Failure and Flag Rules

These rules apply at every substep of every step.

1. **Fix it until it is fixed.** When a check or test fails, the agent finds the root cause with `diagnosing-bugs` before it changes anything, corrects the cause, and runs the check again. Each further attempt rests on a cause newly found, never on a guess. After three causes corrected and the check still failing, a flag is raised.
2. **Trials stay harmless.** To find a cause the agent may write trial scripts and start the local runtime. Trial files are kept in the session's own temporary folder and never in a repository. Nothing is tried on a client instance, on App 2, on a live service or with David's own accounts. No program is installed or upgraded.
3. **A fault in the system** (a tool, a setting, a program, a skill, or a document of PDLF or Mybizz-OS). A fault that stops the task or threatens security is corrected at once. Any other goes on one list and waits until the next planned stop. Claude corrects a document at its source, and prepares a control program as a file that David puts in place, both as Writing Outside the Project's Folder, below, sets out. The QC writes to neither `/mnt/c/pdlf` nor `/mnt/c/mybizz`. A fault in the system is never a question for David.
4. **Never made to pass.** A check is never weakened, skipped or worked around, and a document never changed to match a fault.
5. **The flag.** The last resort, when rule 1 is used up. A flag is this block, and the agent then waits:

```
FLAG — Step NN, section k, item i

Failed: <what failed>
Exact error: <the error text, copied>
Tried: <each cause found and what was corrected>
State: <what is running, what was changed>
```

The devlog shows the step as blocked. David is told in plain words what is wrong and what Claude advises. The work continues from the item that failed.

---

## Writing Outside the Project's Folder

`project-library-global` is the hub every project starts from, and a project's workspace may write there. What serves several products, and every correction of a shared document, is written in its place there, directly. A question of intent in it goes to David first. Before writing, the agent sees who else uses the document, with `python3 /mnt/c/mybizz/scripts/map-links.py --used-by`, and leaves no other product's documents in disagreement. David saves that library with `commit-all`, at the stop.

Claude and the Librarian correct a document of PDLF (`/mnt/c/pdlf`) or of Mybizz-OS (`/mnt/c/mybizz`) directly at its source. PDLF is project agnostic and builds five applications, so every correction must be right for all five; a project's name and facts never go into such a document and stay in that project's library. Before writing, the agent sees who else uses the document, as above. David saves these repositories with `commit-all`, at the stop.

Every other write outside the project's own folder is refused by the workspace, whatever permission David gives in the session. That protection stays as it is. A control program, such as a script, a rule or a setting, is installed only by David. Where a step's reference names such a write, or a control program must change, the agent prepares the file and David puts it in place:

1. The agent makes the changed or new file under `{slug}-project-library\pdlf-outputs\{step}\outside\{repository}\`, at the same path it has in its own repository. An existing file is first copied there, then changed. From then on, the step reads that copy wherever it names the file.
2. David approves the change where the step asks for his approval.
3. The agent checks that the original has not changed since it was copied. Then it gives David one command for his WSL terminal, with every name filled in: `cp -rv "/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step}/outside/{repository}/." "{the repository's folder}/"`.
4. **Check:** each file in place equals its copy (`cmp`). The agent then deletes its `outside\` folder, so that no second copy of a document is ever committed.

This is done before the step's checks on that repository and before a skill reads the file. Every change is approved and put in place before the step closes, so no `outside\` folder outlives its step. Once files are in place in another repository, David saves them with one `commit-all`, at the stop. The receipt names each file put in place.

---

## Step-Type Routing

### Optional Steps

The agent runs or skips the step by the condition its configuration names, and writes the reason on the receipt. A step without such a condition is run.

### Manual Steps

Present instructions and reference documents. Wait for the developer to confirm "done."
Verify the expected output exists before proceeding.

### Skill Steps

Invoke the named skill. Read the skill's own SKILL.md first — never trust a skill name
alone. If the skill cannot be invoked, present a deviation request. Do not silently do the
work manually.

### Gate Steps

Gate steps follow the expanded gate procedure defined in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md): Full BFT,
gate summary block, and explicit developer approval.

---

## Deviation Request Mechanism

If the agent cannot complete a step, it does not skip silently. It presents:

```
DEVIATION REQUEST — Step NN

Prescribed tool: <name>
Status: BLOCKED
Reason: <specific reason>

Options:
  A) Authorize deviation — <alternative action>
  B) Do not authorize — attempt to resolve the blocker
  C) Skip this step — proceed to next step
     Impact: <what is lost>

Your decision? (A/B/C)
```

The agent never decides to deviate. All deviations are recorded in the `deviations` table
with description, options presented, decision, and timestamp. The developer decides.

---

## Synthesized Flag Propagation

A step that produced its output from pre-existing inputs instead of running its skill sets its row's `synthesized` flag to `true`. A step that is not run sets its `status` to `skipped`. Which steps may do either is stated in [[[pdlf:pdlf-library/policy-local/pol-step-conditional-state|Policy: Step Conditional State]]](C:/pdlf/pdlf-library/policy-local/pol-step-conditional-state.md).

**Downstream propagation:** Before invoking any step, the agent checks whether any of the step numbers listed in that step's `inputs_used` correspond to a ledger row with `synthesized = true` or `status = "skipped"`. If so, the Step Receipt for the current step shows an INPUT NOTICE:

- Synthesized: `INPUT NOTICE: Input from Step {N} was synthesized (the agent produced it from pre-existing inputs), not a full skill run. Treat this step's output as provisional to the same degree.`
  - A scoped application's Step 12 is different: its input is the scope David approved. The notice is `INPUT NOTICE: Input from Step 12 was taken from the approved scope, not a full skill run.`, and nothing is provisional.
- Skipped: `INPUT NOTICE: Input from Step {N} was skipped. Treat this step's output as provisional.`

This keeps a shortcut visible at every step downstream of it.

---

## Commits and Memory

Only the Librarian searches GBrain.

Claude saves the project's own repositories with `pdlf-commit.sh` and in no other way: when a step is closed, and where a step's reference says so. It never commits or pushes App 2, never makes or pushes a tag, and never saves a repository outside the project; those are David's. New knowledge and every lesson reach GBrain only through the memory governor and `mb-submit-memory`, after David's approval at a planned stop.

---

## Output Routing

Every artifact is written to its canonical place, and where that place is outside the step's output folder a copy is written there too ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 4). Every new lasting document ends with its Links section, as [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md) sets out; the commit check stops one without it.

---

## Checkpoint Writing

The ledger row, the BFT record and the Step Receipt are the complete checkpoint. No other
register is kept; the devlog is a view made from the ledger. The Step Receipt
is generated from the ledger row as it stands when the receipt is written — it IS the ledger row,
formatted for reading. The completion time comes later and stands in the ledger, and the commits of
the close stand in the repositories; the receipt is not written again for them. Never compose a receipt separately.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md) (the Librarian and the QC); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (outputs); [[[pdlf:pdlf-library/specifications-local/spec-bft]]](C:/pdlf/pdlf-library/specifications-local/spec-bft.md) (thinking); [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (gates); [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (recording); [[[pdlf:pdlf-library/policy-local/pol-step-conditional-state]]](C:/pdlf/pdlf-library/policy-local/pol-step-conditional-state.md) (conditional steps); [[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md) (facts); [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md) (process tests); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (testing).
- **Topics:** PDLF.
