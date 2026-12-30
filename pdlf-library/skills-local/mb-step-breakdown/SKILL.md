---
name: mb-step-breakdown
description: Divides one PDLF step into tasks that each fit one subagent, and records the task map in the ledger. For the Controller only.
---
# mb-step-breakdown

## 1. What the step asks and what the project holds

Ask `librarian`, in one request: what Step {step} must produce for `{slug}`, run `{run}`, and which of its inputs the project holds, with the size of each. It answers with an extract; open it.

- An input that an earlier step should have made and that is missing is corrected before the step starts.
- The output of a later step that is missing is no fault.
- A step that was under way without a map: its unfinished work is the first task, and what is finished is checked, not made again.

## 2. Divide

- One task fits one subagent. All it must open stays under 400,000 characters; aim at half, so that the correction fits too.
- A broad step is divided by feature, or by a few small features together. A narrow, deep step stays one task.
- Two tasks never write the same part of one file. Where they feed one file, each writes its own part and the last task joins them.
- With several tasks, the last one, with the highest number, checks all parts against each other, runs the step's own tests and writes its receipt.
- A ticket of the build loop is one task, recorded under Step 39. It covers Steps 35 to 39.
- `needs` holds only a real dependency. Two tasks without one, that write different files, may run at the same time.

## 3. Write and record the map

The file is `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/tasks/{slug}-{step folder}-{run}-{part}map.yaml`. The step folder is `c23` for Step 23, and `e39` for a ticket; `{part}` is empty, or the ticket followed by a hyphen.

```yaml
project: mb-1-fda
run: app1
step: 23                      # for a ticket: 39, and a line  ticket: 05-f-001-sign-in-and-second-factor
tasks:
  - task: 1
    title: Design review of sign-in and settings
    output: One section for each of the two features in the design review
    scope: Features f-001 and f-004, every new and changed form. Not the findings on DESIGN.md, which are task 5
    difficulty: Judgement inside settled rules; 11 forms, two of them with roles that differ
    minutes: 60
    needs: []
    writes: [/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-outputs/c23/mb-1-fda-c23-app1-design-review.md]
```

- `writes` names every file of the task: also the evidence of its tests, and the copy in the step folder of an output whose own place is elsewhere.
- `difficulty` says what makes the work easy or hard. The Orchestrator chooses the model and effort from it.
- `minutes` is the limit at which you look at the agents. Take it from tasks already measured, by `agency-watch.py`; without one, 60, and 180 for a ticket.

Then record it, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py map {path}`. A refusal names what to correct.

## A task that proved too large

Close nothing. Reduce its scope in the map to the items that are finished, add a new task for the rest with the next free number, and record the map again. The Orchestrator then records the job sheet of the first again.
