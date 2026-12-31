---
name: mb-step-breakdown
description: Divides one PDLF step into tasks that each fit one subagent, names their model, effort and size, and records the task map in the ledger. For the Controller only.
---
# mb-step-breakdown

## 1. What the step asks and what the project holds

Look first at what is saved: `python3 /mnt/c/mybizz/scripts/extract.py saved {slug} step {step} inputs outputs`. What it does not answer, ask `librarian`, in one request: what Step {step} must produce for `{slug}`, run `{run}`, and which of its inputs the project holds, with the size of each in characters.

- An input that an earlier step should have made and that is missing is corrected before the step starts.
- The output of a later step that is missing is no fault.
- A step that was under way without a map: its unfinished work is the first task, and what is finished is checked, not made again.

## 2. Divide

- One task fits one subagent. Its **size** is the characters it must read (the step's documents, the rules, what it works on) and three times the characters it will write. At most 300,000, for a ticket 600,000; the record refuses more. One Sonnet agent holds about 365,000 tokens, more than a million characters, before its memory is cleared, and its instructions, tool results, re-reading and corrections come on top.
- What it must open (job sheet, Librarian's files, documents under `full`) stays under 150,000 characters, for a ticket 300,000; the job sheet is refused above that.
- For screens: three or four forms, and one only where it holds sign-in, payment or roles that differ much.
- A broad step is divided by feature, or by a few small features together. A narrow, deep step stays one task when its size allows.
- Every task writes a file of its own. Where several feed one document, each writes its part as a separate file and the last task joins them.
- With several tasks, the last one, with the highest number, checks all parts against each other, runs the step's own tests and writes its receipt.
- A ticket of the build loop is one task, recorded under Step 39. It covers Steps 35 to 39.
- `needs` holds only a real dependency. Tasks without one, that write different files, run side by side, three at a time. A task on `opus` runs alone.

## 3. Model and effort

The lightest that does the work well. A task has at most 8 agents in all.

| `model` | When |
|---|---|
| `sonnet` | Work the rules decide, fixed checks, stubs, corrections of a named list, documents built from settled ones |
| `opus` | A decision later steps rest on, design across several features, code with security, money or simultaneous use, a fault without a known cause |

| `effort` | When |
|---|---|
| `low` | Each action is named |
| `medium` | Judgement inside settled decisions |
| `high` | The work sets decisions, or a lighter setting failed on it |

## 4. Write and record the map

The file is `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/tasks/{slug}-{step folder}-{run}-{part}map.yaml`. The step folder is `c23` for Step 23, and `e39` for a ticket; `{part}` is empty, or the ticket followed by a hyphen.

```yaml
project: '{slug}'
run: app1
step: 23                      # for a ticket: 39, and a line  ticket: 05-f-001-sign-in-and-second-factor
tasks:
  - task: 1
    title: Design review of sign-in
    output: The section of the design review for f-001
    scope: Feature f-001, every new and changed form. Not the findings on DESIGN.md, which are task 4
    model: sonnet
    effort: medium
    size: 190000
    minutes: 60
    needs: []
    writes: ['/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/c23/{slug}-c23-app1-design-review.md']
```

- `writes` names every file of the task: also the evidence of its tests, and the copy in the step folder of an output whose own place is elsewhere.
- `minutes` is the time the task is expected to take. Take it from tasks already measured; without one, 60, and 180 for a ticket.

Then record it, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py map {path}`. A refusal names what to correct.

## A task that proved too large

Close nothing. Reduce its scope in the map to the items that are finished, add a new task for the rest with the next free number, and record the map again. The Orchestrator then records the job sheet of the first again.
