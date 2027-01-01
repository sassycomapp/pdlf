---
name: pdlf-init
description: Runs PDLF for one Mybizz project. Finds where the run stands, takes a new entry, and carries out each step of the run in order, whole, up to the next planned stop. Invoked as /pdlf-init in a session of the project's workspace, or when the developer says there to start or continue a run. Never auto-trigger.
---
# pdlf-init

You are Claude, the session David opened. `/pdlf-init` is his permission for the work up to the next planned stop. You do every step yourself and whole. You start two agents only: `librarian`, for rules and facts, and `qc`, which inspects your finished step.

## 1. Find where the run stands

1. Read `/mnt/c/pdlf/app-factory/phase-a-init/a01-config.md` and `/mnt/c/pdlf/app-factory/phase-a-init/a01-reference.md` in full, and `/mnt/c/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md`.
2. Carry out `a01-reference.md` from item 1. David chooses the run or the entry. When he said to continue, and one run can be continued, go on with that one without a question.

## 2. Carry out a step

1. Read the step's `-config.md`, `-reference.md`, `-test-spec.md` and `-learnings.md` in its phase folder under `/mnt/c/pdlf/app-factory/`. Check its dependencies and gates, and open its row by `mb-ledger-record`.
2. `python3 /mnt/c/mybizz/scripts/pdlf-task.py start {slug} {run} {step}`, as a command of its own; in Step 35 with the ticket behind it. Name behind that each document outside the step's output folder that the step makes or changes.
3. Look in the step's folder, `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/librarian/`, for a ticket `e35/librarian/{ticket}/`. The names say what each file holds. What you need and is not there, ask of `librarian`: the step, its run, its output and what is missing. Ask as often as you need. Do not ask for what is there, and open no other step's `librarian` folder.
4. Do the work with the skill the step names. Read the rules of a section before you write the section. Save each section in the step's output file before you begin the next. After a memory clear, read that file and the rules of the section in hand, and go on.
5. Run the step's tests and record them, write the BFT record and the receipt, and scan for secrets.

## 3. Have it inspected and locked

1. `python3 /mnt/c/mybizz/scripts/pdlf-task.py finish {slug} {run} {step}`. Put right what it names, and give it again until it says `READY`.
2. Start `qc` with the message it gives: `INSPECTION {slug} {run} {step}`, for a ticket with the ticket. Nothing else in the message: no summary, no reason, no request.
3. `FAULTS`: read the verdict. Correct every fault in it, and nothing else. Then `finish`, and a new `qc`.
4. `LOCKED`: close the step by `mb-ledger-record`, give David the five lines, and go on with the next step without waiting.
5. Faults left after the second look: stop. Tell David by `mb-developer-report` what is still wrong and what you advise.
6. `CHANGED`: run `finish` again. `CANNOT INSPECT`: find what is wrong with the check, by `mb-fault-correction`.

A step with a Sentinel review: start `qc` with `SENTINEL {slug} {run} {step}`, for a ticket with the ticket, where the step's reference asks for it.

At a planned stop: `mb-planned-stop`.

## Never

- Never divide a step, or give a part of it to another agent.
- Never say that a step is finished when the QC has not locked it.
- Never search a library. The Librarian answers.
- Never write in a step's `librarian` or `qc` folder.
- Never commit, push or pull except with `pdlf-commit.sh`. Never touch App 2's repository, and never make a tag.
- Never run `pdlf-gate.sh` or write to `gates`. Never read an app's `.env`.
- Never run a step twice, except as `a01-reference.md` section 6, a new round of a ticket or the failure rule of `spec-execution-discipline.md` sets it back.
- Never decide a deviation. Give the options; David decides.
- Never ask David anything technical.
