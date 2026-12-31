---
name: mb-ledger-record
description: Writes the step rows, checkpoints, findings and devlog of a PDLF run, saves the project's repositories, and closes a step. For Claude in a PDLF run.
---
# mb-ledger-record

Each command stands alone, exactly in this form: no `cd`, no variable, no pipe, nothing joined to it.

- The ledger: `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "<SQL>"`. Its tables and allowed values are in `/mnt/c/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md`; open the table before you write to it the first time.
- Save: `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {repository} "{message}"`. It must say `SAVED`. At `STOPPED`, correct what it names.
- The devlog: `bash /mnt/c/mybizz/scripts/pdlf-sql.sh --devlog {slug}`, then `python3 /mnt/c/mybizz/scripts/pdlf-devlog.py {slug}`, as set out under "The devlog" in `a01-config.md`, after every change of a step's status and of a finding.

## Opening a step

Write the row with `status` `in_progress` and `started_at`, or set the existing row to `in_progress`. Then the devlog. Then `pdlf-task.py start`, as `pdlf-init` sets out.

The ledger's lock speaks of tasks and job sheets. "Has no task map" or "no job sheet" means that the step was not started with `pdlf-task.py start`; "a task is not closed" means that the QC has not locked it.

## During a step

Write the last finished item of the step's reference into the row's `notes_for_next_session`. In a ticket, write after every step from 35 to 38A its row, its BFT record, its findings and the devlog, and save the app.

## Closing a step

Only when `python3 /mnt/c/mybizz/scripts/pdlf-task.py show {slug} {run} {step}` says that it is done.

1. **Nothing is open.** Every finding of the step is resolved. One that waits for something that does not exist yet has the label `ready-for-human`, what releases it, and a file in `planned-work/` that names its `finding_id`.
2. The BFT record, at the step's level.
3. The step's row, every column, as substep 8 of `spec-execution-discipline.md` sets out. A gate step's row stays `in_progress` until its gate has passed.
4. The Step Receipt is in the step's folder, and `ts_report.py --check` passes on it.
5. The session page, `sessions/{YYYY-MM-DD}-{slug}-step-{step}.md`: what was done with its evidence, what David decided, what was found out. Under `## Facts for approval`: each lasting rule, decision or lesson that no document states yet, one line each, or "none". No front matter.
6. The devlog, then `python3 /mnt/c/mybizz/scripts/pdlf-devlog.py {slug} --check`.
7. Scan for secrets with `gitleaks`, then save every repository that changed: `Step {step}: {name}`.

The five lines of the report:

```
Step {step}, {name}: finished
Done: {what this step produced}
Fixed: {problems solved along the way, or "nothing"}
Open: {what is not finished, or "nothing"}
You: {what David must do or decide, or "nothing"}
Next: {the next step, or the planned stop}
```
