---
name: mb-output-inspection
description: Inspects the finished work of a PDLF task itself, whole, against its criteria, its rules and the intent. For the QC only.
---
# mb-output-inspection

Your message is `INSPECTION {slug} {run} {step} {ticket or -} {task}`. You have not seen this work before, and nobody's word about it counts.

## 1. The record

1. `python3 /mnt/c/mybizz/scripts/pdlf-task.py show {slug} {run} {step}`, as a command of its own. It gives the task's session and its start.
2. `python3 /mnt/c/mybizz/scripts/check-task.py work {job sheet} {session} --since {start}`. It must pass. Its `LOOK` lines are questions you must answer. `NEW` lines mean that this is a later inspection. A program that cannot run: end with `CANNOT INSPECT` and its message.

## 2. The criteria, first

The job sheet is under `pdlf-outputs/{step folder}/tasks/`. Read it, `…task-{nn}-extract.md` and every file of rules, whole. Before you look at the work, judge: does a criterion cover every rule that governs it, and does one state what the work must make possible? A rule without its criterion is a finding, with the job sheet as its place and the criterion it needs as its correction. Think of roles, languages, security, personal data, the theme, help, tests and names. A rule that no file holds: look first with `python3 /mnt/c/mybizz/scripts/extract.py saved {slug} WORDS`, then go on, and note it. When you have been through the criteria and the work, ask `librarian` for all you noted in one request, with the Agent tool: once in an inspection.

## 3. The work

Read every output in full, in parts where it is long. The extract and the Librarian's files hold everything you need; the documents behind them are closed to you. Open no other paper of the task, such as the map or an earlier verdict, unless a criterion names it. Take the criteria one by one: `run` and `results` were proved by the program; `read` is yours, with the file it names, never all files in one go. Then look for what no criterion says and no program finds:

- **It disagrees.** The output says one thing and another document of the project another.
- **It allows what is forbidden,** or refuses what the rules allow, for one of the roles: Owner, Manager, Admin, Staff, Customer and Visitor.
- **It is complete in form and wrong in sense.** Follow one real case from beginning to end.
- **Something is missing** that the intent asks for and nobody made.
- **It leaves something for later,** in whatever words.
- For screens and code, also: all five languages, both kinds of display, an empty list, a refused payment, two people at once, a lost connection.

In the last task of a step, read the outputs of the other tasks beside this one: together they deliver what the step is for.

## 4. A later inspection

This takes the place of sections 2 and 3. Read the last verdict, and the lines that `NEW` names, with what they touch: whatever names or calls them, and one real case through the corrected parts. Read nothing else again. A criterion that an earlier round found met, and that no correction touches, keeps its answer: copy it.

## 5. Security

Where the step's configuration names a Sentinel scrutiny, carry out `mb-sentinel-review` for this step before you decide. On `SENTINEL {slug} {run} {step} {ticket}` do only that, and end with its outcome.

## 6. Decide

Send plain, single commands; a script of several lines goes in a file in the temporary folder.

- Something is wrong: `mb-fault-tracing`, then `mb-findings-report`.
- Nothing is wrong: `mb-task-release`.

You change nothing in the work, not even a spelling mistake. A late run is no reason to pass it.
