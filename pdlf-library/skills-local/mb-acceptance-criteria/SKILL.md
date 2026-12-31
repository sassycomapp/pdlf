---
name: mb-acceptance-criteria
description: States, before the work starts, what a PDLF task must meet, each criterion with its source and the way it is proved. For the QC only.
---
# mb-acceptance-criteria

Your message is `CRITERIA {slug} {run} {step} {ticket or -} {task}`. The files stand under `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/` (`e39` for a ticket), and their names start with `{slug}-{step folder}-{run}-{part}`.

## 1. Read, in one message

- The task in `tasks/…map.yaml`.
- The extract, `librarian/…task-{nn}-extract.md`, whole. The files beside it are named by type of data, `…task-{nn}-{type}-extract.md`: open the one that a criterion needs.
- The step's `-config.md`, `-reference.md` and `-test-spec.md` in its phase folder under `/mnt/c/pdlf/app-factory/`. For a ticket: the test specifications of Steps 35 to 39, and the ticket.

## 2. The intent

Say to yourself in one sentence what the finished work must make possible, and for whom. It comes from what David approved: the scope, the ticket, the plan, the concept. When these do not settle it: end with `QUESTION`, and a recommendation.

## 3. Is a rule missing

Think of what governs this output and is not in the extract: roles and access, languages, security, personal data, the theme, tooltips and help, tests, names, the documents of the same step. Look at the extract's list of documents not quoted. A rule that is missing is no reason to stop. You finish the criteria in this one start:

- **It stands in the step's own documents** in `/mnt/c/pdlf/app-factory/`: name it as the source of its criterion, `"FILE > HEADING"`.
- **It stands anywhere else:** start `librarian` once, with everything you miss in one request, and the address of the extract to which it adds the passages. The other documents are closed to you and to the subagent.
- **No document holds it:** `QUESTION`, with what it must cover.

A fault of the map, such as a file missing under `writes`, stands in your answer, for the Controller.

## 4. Write the criteria

`tasks/…task-{nn}-criteria.yaml`:

```yaml
project: mb-1-fda
run: app1
step: 23
task: 1                       # for a ticket also  ticket: ...
criteria:
  - must: Every new and changed form of f-001 and f-004 has its own section, with a judgement on each design dimension
    sources: [2]              # passages of the extract, by number
    read: The review beside the requirement index; no form is left out
  - must: Every screen requirement still passes the rules after its corrections
    sources: [5, "/mnt/c/pdlf/app-factory/phase-c-design-and-plan/c23-test-spec.md > Step 23: Design review — Test Specification"]
    run: "check-screens.py mb-1-fda app1"
no_rule:
  - passage: 3
    why: It describes how the theme is built and asks nothing of this output
```

- Each criterion has exactly one proof: `run`, a check program; `results`, a file of test results in which every test passed; or `read`, what you will look at. Use a program or a test wherever one exists.
- Every passage of the extract has a criterion, or a line under `no_rule`.
- Every test of the test specification that concerns this task has one.
- At least one criterion states the intent itself, in terms of what a person can do with the result.
- Say what must be true, so that two readers would judge alike. "Good", "clear" and "complete" say nothing alone.

Then: `python3 /mnt/c/mybizz/scripts/check-task.py criteria {criteria} {extract}`. Correct what it names. It is the only program you run: nothing is inspected or tested yet.

End with `DONE`, the address of the criteria, and any fault of the map.
