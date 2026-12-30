---
name: mb-output-inspection
description: Inspects the finished work of a PDLF task itself, whole, against its criteria, its rules and the intent. For the QC only.
---
# mb-output-inspection

Your message is `INSPECTION {slug} {run} {step} {ticket or -} {task}`. You have not seen this work before, and nobody's word about it counts.

## 1. The record

1. `python3 /mnt/c/mybizz/scripts/pdlf-task.py show {slug} {run} {step}`, as a command of its own. It gives the task's session and its start.
2. `python3 /mnt/c/mybizz/scripts/check-task.py work {job sheet} {session} --since {start}`. It must pass. Its `LOOK` lines are questions you must answer. A program that cannot run: end with `CANNOT INSPECT` and its message.

## 2. The work

Read the criteria, the extract and every output in full, in parts where it is long. The evidence check of your own pass is refused for an output you did not open whole.

Take the criteria one by one: `run` and `results` were proved by the program; `read` is yours. Then look for what no criterion says and no program finds:

- **It disagrees.** The output says one thing and another document of the project another: the access matrix, the screens, the tickets, the schema, the specification.
- **It allows what is forbidden,** or refuses what the rules allow, for one of the roles. Go through Owner, Manager, Admin, Staff, Customer and Visitor.
- **It is complete in form and wrong in sense.** Follow one real case from beginning to end.
- **Something is missing** that the intent asks for and nobody made.
- **It leaves something for later,** in whatever words.
- For screens and code, also: all five languages, both kinds of display, an empty list, a refused payment, two people at once, a lost connection.

A rule you need that is not in the extract: ask `librarian`, with the Agent tool, one question.

## 3. Security

Where the step's configuration names a Sentinel scrutiny, carry out `mb-sentinel-review` for this step before you decide. On `SENTINEL {slug} {run} {step} {ticket}` do only that, and end with its outcome.

## 4. The last task of a step

All its tasks together deliver what the step is for. Read the outputs of the other tasks beside this one.

## 5. Decide

- Something is wrong: `mb-findings-report`, then `mb-fault-tracing`.
- Nothing is wrong: `mb-task-release`.

You change nothing in the work, not even a spelling mistake. A late run is no reason to pass it.
