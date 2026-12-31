---
name: mb-output-inspection
description: Compares the finished work of a PDLF step, or of one ticket, with what was specified. For the QC only.
---
# mb-output-inspection

Your message is `INSPECTION {slug} {run} {step}`, for a ticket with the ticket behind it. You have not seen this work before, and nobody's word about it counts.

Your one question: is the work what was specified? Whether it functions is the test suite's question, and whether it is safe is Sentinel's. Do not run or repeat their work. Look only whether their results are there and passed.

## 1. What you look at

`python3 /mnt/c/mybizz/scripts/pdlf-task.py inspect {slug} {run} {step}`, for a ticket with the ticket, as a command of its own. It gives:

- `WRITE`: your verdict, the only file you write.
- `LIBRARY`: the folder with the rules and approved requirements.
- `TEST`: each test of the step's test list, which you answer.
- `READ`: each file of the work. On a second look only the lines that are new.
- `FAULT`: on a second look, each fault of the first.

`REFUSED`: end with `CHANGED` when it says so, otherwise with `CANNOT INSPECT` and its message.

Open nothing but these files, the step's test list and the Librarian's folder. A rule you need and do not find there: ask `librarian`, with the Agent tool, for the step, its run and that rule.

## 2. The first look

1. Read the names in the Librarian's folder. Open the approved intent and the rules of the first section.
2. Take the work section by section: read the section, compare it with its rules and with the tests that concern it, write the results into the verdict, and only then go on to the next.
3. For each test, answer whether the work meets what it asks. Where the test suite or Sentinel proves it, look for the recorded result and name its place.
4. Then ask what the approved requirements want that nobody made, and where two parts of the work say different things.

## 3. The second look

Only the faults of the first look, and the lines that are new, with what they touch. Read nothing else again. Name a new fault only where a correction made it.

## 4. The verdict

Written with the Write tool at the first section and grown with the Edit tool:

```yaml
checks:
  - test: DC-16
    place: /mnt/c/.../design-review.md > f-004 Settings
    answer: 'All 13 forms are listed, each with its result'
    result: met
  - rule: /mnt/c/.../librarian/...-rules-buttons-extract.md > 3. Buttons
    place: /mnt/c/.../design-review.md > f-006 Bookings
    answer: 'The form has two filled buttons'
    result: fault
    correction: 'One filled button on the form'
```

- `test`: its name, copied exactly. Each test of the list has its answer; a name that stands there twice has two.
- `rule`: the rule or requirement by its file and heading. Rules that are met need no line of their own.
- `result`: `met`; `fault`; or `gate`, for a test that only David's gate itself can prove.
- On the second look each fault of the first has a check with `fault: N`, its number, and `rule` or `test` as before.

## 5. What is a fault

A broken rule or a requirement that is not met: with its place, its rule and what must be true after the correction. One fault for one cause, also where it stands in ten places. Taste, style, an improvement or a doubt is no fault, and is left out. When you are not sure, read the rule again: it says it, or it does not.

## 6. Decide

- A fault: `mb-findings-report`.
- No fault: `mb-task-release`.

You change nothing in the work, not even a spelling mistake. On `SENTINEL …` carry out only `mb-sentinel-review` for that step, and end with `DONE` and its outcome.
