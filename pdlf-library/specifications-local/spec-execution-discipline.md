---
title: "spec-execution-discipline"
doc-id: "mb-913cd6af"
updated: "2026-12-26"
---
# PDLF Execution Discipline

**Purpose:** This file is the single source of truth for how every PDLF step executes. Each
step file (01 through 52) references this document rather than inlining
the execution sequence. When a step file says "Follow the execution sequence in `spec-execution-discipline`," the agent loads this file and runs the procedure below.

**Use:** The orchestrator loads this file at every step. The agent applies the execution
sequence to the current step and does not skip a substep without a deviation request.

---

## Execution Sequence

Every step follows this sequence. The agent never skips a substep without a deviation request.

0. Open the step's `steps` row with `status = 'in_progress'` and `started_at`, or, when the row exists from an earlier attempt of the same run, set it back to `in_progress`. The open row is how the orchestrator resumes a run that stopped part-way through a step, and the row a gate's approval refers to. Then update the devlog (The Devlog, below).
1. Read the canonical sources, as Reading Canonical Sources, below, sets out, and search GBrain:
   - Search GBrain on the step's subject across the federated documentation sources (the project library, `default`, which is `project-library-global`, and `pdlf`), adding `anvil-agent-references-code` when the step needs Anvil knowledge. Read in full each file a result points to. GBrain is advisory; where a result differs from its file, follow the file and report the difference.
   - Record each canonical file read; the Step Receipt lists them with what the step applied from each.
   - Search GBrain again at the start of every later task within the step.
   - Application code is read directly from the app folder, never through GBrain.
1a. Every statement in a canonical document is a requirement. Never treat one as prior material, never summarise it in place of carrying it, and never drop or reinterpret a statement. A conflict between canonical documents, or between a canonical document and a skill's output, is put to David with a recommended resolution.
2. Check step type: SKILL / MANUAL / OPTIONAL / GATE.
3. If OPTIONAL: present recommendation + justification, wait for RUN/SKIP decision.
4. If MANUAL: present instructions + references, wait for "done," verify.
5. If SKILL or agent-native: invoke the skill or perform the documented procedure.
5a. Carry out the step's reference section after section without stopping. Stop only for: a test or check that still fails after one fix attempt; a disagreement between approved documents; a change that needs David's decision, such as a new table, screen or module, or a change in what the application does; a deviation; any other decision only David may make; a hand action for David (a terminal command or an action in a website or the Anvil editor); or a gate. At each stop, report what was done, what stopped the work, and what is needed from David. Every step also ends with a stop; The Ticket Run, below, is the one exception.
6. Finish the step's work in this order:
   1. **Document and output checks.** Every expected output exists and passes the step's checks. If one is missing: STOP and present a deviation request.
   2. **Sentinel**, where the step has a Sentinel review.
   3. **David's approval**, where the step's reference asks for it. What he approves is what the earlier checks and Sentinel have already passed.
   4. **Copies** to the step's output folder ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 4).
   5. **Secret scan** of everything the step wrote that will be committed (`gitleaks`), before any commit command is given. A secret found is removed and the scan run again.
7. Run the BFT checkpoint at the step's assigned level (Full / Light / None) per [[[pdlf:pdlf-library/specifications-local/spec-bft]]](C:/pdlf/pdlf-library/specifications-local/spec-bft.md).
8. Complete the `steps` ledger row opened at substep 0, per [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md): `step_number`, `run`, `ticket` (Steps 35 to 40B only), `app_number`, `step_type` and `skill_family` in their allowed lowercase values, `status`, `artifact_path`, `synthesized`, and `inputs_used` listing every earlier step whose output this step used, so that input notices reach every later step. A gate step's row stays `in_progress` until its gate is passed ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)). Then update the devlog.
9. Check every test of the step's test specification has its result in the step's output folder, recorded as [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5 sets out. Generate and save the Step Receipt, with the table `ts_report.py` prints for this run's evidence in the step's output folder, under the name set in [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 4.
10. Explain to the developer, in plain language, what was done and why, and show the Step Receipt.
11. STOP and ask the developer to run `/mb-close-out`.
12. Wait for "continue". The next step runs in a new Claude Code session, started in the project's workspace and started with `/pdlf-init`, which resumes the run from the ledger and sets the session's model, effort and permission mode for the step.

Every step follows this sequence, including agent-native steps. The one exception to substeps 10 to 12 is the ticket run below.

---

## Reading Canonical Sources

Which documents are canonical is set in [[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge|Policy: Memory and Knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md). The step reads every canonical file that bears on it, in a way that fits one session:

- The step's Canonical folders table names only what the step needs. The agent lists those folders itself and reads in full each file that bears on the step. A GBrain search never decides alone what is read.
- `anvil-docs` is searched, never read whole.
- The project's own documents that the table names are read in full.
- A thing is read once. A skill run in the same session is told what has been read and is not given it again.
- Features are read one at a time, and each one's part of the step's output is written before the next is read.
- A feature run reads the application's plan, that feature's folder and the files that bear on it.

---

## The Ticket Run

In Steps 35 to 40B one ticket runs in one session, from Step 35 to the gate in Step 39, in the order set by [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).

- Steps 35 to 38A each write their ledger row, BFT record (every step except 38A) and Step Receipt, and go straight on. They have no close-out and no wait for "continue" of their own. Only Step 39 ends with a stop and a close-out.
- The ticket run has two planned stops before the gate, set out in the configurations of Steps 35 and 40B: one numbered list of David's hand actions once the ticket is built, and one commit. Apart from these it stops only for the reasons of substep 5a.
- A Sentinel Flag or Escalate is recorded with its label, corrected in Step 35 or carried to Step 39, and shown on the gate block. It does not stop the run. In Step 34 it does stop, because its gate allows no open finding.
- Technical choices of the build phase are the agent's: the plan of the code, which weak tests to strengthen or remove, and which code improvements to make. David is shown a short plain list of them at the next gate. Removing something made before PDLF, or changing what the app does, needs David's yes. No test is ever made easier to pass: test PR-07 of [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests|Spec: PDLF Process Tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md).
- The next ticket starts in a new session.

### Reviews Run in Helpers

Every review of a ticket's code, forms or design runs in a helper: a separate agent with an empty memory, given only the change, the ticket, the screens and the standards. The agent that wrote the code never reviews it. The helper writes its findings file and ends.

### Corrections and the Fix Round

- A failure in Step 35, 35A or 40B, before the reviews, is corrected at once, with its cause found first, and recorded as resolved.
- From Step 36 on, a finding is recorded and waits. All are fixed together in one **fix round** at Step 39, which is part of that step and not a deviation:
  1. The rows of Steps 35, 35A, 36, 37, 38 and 38A go back to `pending`, and their evidence is kept as A Second Pass, below, sets out. Step 39's row stays `in_progress` and names the round.
  2. Each fix gets a test that fails first. The agent corrects handler bodies itself.
  3. There is one commit.
  4. Step 36 looks only at the forms changed, Step 37 only at the changes since the last review, and Step 38 at the ticket's actions and flows. Steps 40 and 40B do not run again.
- A finding still there after the second round stops for David.

---

## Long Steps and Resuming

- A step that handles many features works one feature at a time. Its ticket list, index or report shows which features are finished. It may take several sessions and still ends with one stop. A step resumed this way starts again at the first unfinished feature, not at its beginning.
- After each numbered item of its reference, and at each stop, a long step records the last finished item in the row's `notes_for_next_session`, and resumes after it. Files already there are checked, not made again.

A stopped ticket (Steps 35 to 39) resumes where this table says, not at the beginning of its step. Its waiting and review rows hold for every step:

| Stopped | Resumes |
|---|---|
| Inside a step | At the item after the last one recorded in the row's `notes_for_next_session` |
| Waiting at a planned stop or a hand action | The agent asks which part of the list is done, checks it in Git, and goes on from there |
| Between two steps | At the first step of the ticket that is not `complete` or `skipped` |
| During a review | That review starts again, because a helper keeps nothing and writes its findings file only when it ends |
| In a fix round | At the first step set back to `pending` |
| At the gate | Step 39 shows the gate block again. After a no, the row is `blocked` with the reason |

## The Devlog

`{slug}-project-library\planned-work\devlog.md` shows David where every step of the project stands. What it holds and the two commands that make it are in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), The devlog.

- It is first made when the project's first entry is written to the ledger. Where the project library has no `planned-work\` or `temp\` folder yet, Step 11 makes it as soon as those folders are there.
- It is updated after every change to the status of a `steps` row, after a gate is passed or reopened, and after a finding or deviation is recorded or resolved. Changes written together need one update. In a ticket run this holds for every step of the ticket.
- The last update comes before the step's stop, so that close-out commits it with the step's work.
- A devlog that cannot be made does not stop the step, because the ledger holds the state: the agent reports the script's exact message at the next stop.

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

1. **One fix attempt.** When a check or test fails, the agent makes at most one attempt to fix it. If that attempt fails, it STOPS and raises a flag.
2. **No experimenting.** The agent never writes trial scripts, starts trial servers or processes, or tries an untested alternative. When the reference does not say what to do, it STOPS and raises a flag.
3. **No changes to shared tools or documents during a run.** The agent never writes to `/mnt/c/pdlf`, `/mnt/c/dev/project-library-global` or `/mnt/c/mybizz`. When one of them is wrong or missing something, it STOPS and raises a flag, and never asks for a grant to change it. One exception: where a step's reference names the write itself, such as a feature's folder or its row in the feature register, a shared screen, or the source a lesson goes into, exactly that write is made, after David's permission, as Writing Outside the Project's Folder, below, sets out.
4. **The flag.** A flag is this block, and the agent then waits:

```
FLAG — Step NN, section k, item i

Failed: <what failed>
Exact error: <the error text, copied>
Tried: <the one fix attempted, or "nothing">
State: <what is running, what was changed>
```

The developer takes the flag to the engineer. The fix is made at its source, and the agent continues from the item that failed.

---

## Writing Outside the Project's Folder

A project's workspace refuses every write outside the project's own folder, whatever permission David gives in the session. That protection stays as it is. So where a step's reference names a write outside that folder, in `project-library-global` or any other repository, the agent prepares the file and David puts it in place:

1. The agent makes the changed or new file under `{slug}-project-library\pdlf-outputs\{step}\outside\{repository}\`, at the same path it has in its own repository. An existing file is first copied there, then changed. From then on, the step reads that copy wherever it names the file.
2. David approves the change where the step asks for his approval.
3. The agent checks that the original has not changed since it was copied. Then it gives David one command for his WSL terminal, with every name filled in: `cp -rv "/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step}/outside/{repository}/." "{the repository's folder}/"`.
4. **Check:** each file in place equals its copy (`cmp`). The agent then deletes its `outside\` folder, so that no second copy of a document is ever committed.

This is done before the step's checks on that repository, before a skill or helper reads the file, and always before the step or its session ends. The receipt names each file put in place.

---

## Step-Type Routing

### Optional Steps

Present a recommendation with justification:
```
Step NN is optional.

Recommendation: [RUN / SKIP]
Reason: [justification]

Your decision? (run/skip)
```
Do not proceed until the developer answers.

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

GBrain searching runs automatically at substep 1. Searching is read-only and has no side effects.
The agent never commits or pushes. Only the developer commits,
with `commit-all`. Close-out is `/mb-close-out`, run when the developer asks for it; new knowledge
and every lesson reach GBrain only through the memory governor and `mb-submit-memory`.

---

## Output Routing

Every artifact is written to its canonical place, and where that place is outside the step's output folder a copy is written there too ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 4).

---

## Checkpoint Writing

The ledger row, the BFT record and the Step Receipt are the complete checkpoint. No other
register is kept; the devlog is a view made from the ledger. The Step Receipt
is generated from the ledger row just written — it IS the ledger row, formatted for reading.
Never compose a receipt separately.
