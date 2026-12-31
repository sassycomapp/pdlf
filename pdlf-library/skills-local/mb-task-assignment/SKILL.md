---
name: mb-task-assignment
description: Prepares one PDLF task with its rules and criteria, records its job sheet, and gives it to a subagent with the right model and effort. For the Orchestrator only.
---
# mb-task-assignment

All files of a task stand under `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/`. For a ticket the step folder is `e39`. Each name starts with `{slug}-{step folder}-{run}-{part}`; `{part}` is empty, or the ticket followed by a hyphen.

An extract and criteria that an earlier Orchestrator had made for this task, with the same output and scope in the map, are used as they stand. Check them first, each as a command of its own: `python3 /mnt/c/mybizz/scripts/extract.py check {extract}` and `python3 /mnt/c/mybizz/scripts/check-task.py criteria {criteria} {extract}`. Only what is missing or refused is made.

## 1. The rules

Start `librarian`: "The task: {title}. It produces: {output}. Its scope: {scope}. Step {step}, project {slug}, run {run}{, ticket}. Save the extract as task {nn}." Never name the documents you expect.

It returns the address of the extract and of each material file. `TOO LARGE` goes to the Controller, who divides the task. What it lists under conflicts or no source goes to the Controller as `QUESTION`, unless the task does not depend on it, or the task map or the criteria already settle it. When it could not make the extract: `STOPPED` to the Controller, with its exact words.

The Librarian and the QC are started fresh for every request and never continued.

## 2. The criteria

Start `qc`: `CRITERIA {slug} {run} {step} {ticket or -} {task}`. Nothing else. It adds what the extract lacks itself. A fault of the map that it names goes to the Controller as `QUESTION`; the tasks it does not touch go on.

## 3. The job sheet

Read the extract and the criteria. Write `tasks/…task-{nn}.yaml`:

```yaml
project: mb-1-fda
run: app1
step: 23
task: 1                       # for a ticket also  ticket: 05-f-001-sign-in-and-second-factor
map: /mnt/c/.../tasks/mb-1-fda-c23-app1-map.yaml
extract: /mnt/c/.../librarian/mb-1-fda-c23-app1-task-01-extract.md
criteria: /mnt/c/.../tasks/mb-1-fda-c23-app1-task-01-criteria.yaml
items:                        # the work, in order
  - do: Compare the sign-in forms of f-001 with the inventory of the theme
    outputs: [/mnt/c/.../pdlf-outputs/c23/mb-1-fda-c23-app1-design-review.md]
    material: [/mnt/c/.../librarian/mb-1-fda-c23-app1-task-01-screens-extract.md]
    passages: [1, 4]          # the passages of the extract that govern this item. One that no item names governs the whole task
full: []                      # opened in full
pointers: []                  # code or folders the work touches; never a document
skills: [plan-design-review]
```

- **`material`** of an item names the Librarian's files by type of data, such as `…task-01-screens-extract.md`, that this item needs, and no other. The evidence check holds the subagent to those.
- **`full`** holds the step's `-config.md`, `-reference.md` and `-learnings.md`, `a01-learnings.md`, the results of earlier tasks that this one builds on, and a document that the task itself writes or corrects. For a ticket: those files of Steps 35 to 39. Nothing else; a rule reaches the subagent as a passage.
- **`skills`** are those the step's configuration prescribes for making the output. None of the Agency's own, and none where the task corrects and completes an output that is already written.

Record it, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py sheet {path}`. A refusal names what is missing. Correct that, never by leaving out a rule that governs.

## 4. Model and effort

The lightest that does the work well, from `difficulty` in the map. Your use of these two fields is asked for here.

| `model` | When |
|---|---|
| `sonnet` | Work the rules decide, fixed checks, stubs, corrections of a named list, documents built from settled ones |
| `opus` | A decision later steps rest on, design across several features, code with security, money or simultaneous use, a fault without a known cause |

| `effort` | When |
|---|---|
| `low` | Each action is named in the job sheet |
| `medium` | Judgement inside settled decisions |
| `high` | The work sets decisions, or a lighter setting failed on it |

`qc` runs on Sonnet. For a task of the `opus` row, start it with `model` `opus`, for the criteria and for each inspection.

The number of agents in a session and the use of Opus have a limit that only the developer sets. A refusal under it: `STOPPED` to the Controller, with what is done, what is left and how many agents that needs. Never get the work done another way.

## 5. Start the subagent

With the Agent tool, `subagent_type` `general-purpose`, in the foreground, with this message, filled in:

> You do one task of PDLF: {title}. Project `{slug}`, run `{run}`, step {step}, ticket {ticket or none}. Your job sheet: `{path}`. The entry record of the run: {the `inputs_used` of the entry's row in the ledger, as it stands}. David's words that bear on this task: {his words, or none}.
> 1. Start the task before you read anything, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py start {path}`. The check counts only what you read after the start. Then, before you write an output, read the job sheet, its criteria and every document under `full`. Do not read all the Librarian's files in one go: for each item, open the passages of the extract and the files under `material` that the item names, just before you do it, and at the start the passages that no item names. Read every section of the step's own documents that the criteria name as a source. The extract holds everything that governs; the documents behind it are closed to you. Something missing in it is a `QUESTION`: say exactly what, and the Librarian adds it. Of source code, open only the lines that settle a point, never whole files: your memory is limited.
> 2. Do the items in order. On a long task your memory is cleared without warning; a summary at the start of what you hold is the sign. Before your next write, open again the passages and the material of the item you are at, and every document under `full`. A write made before that fails the evidence check for good, and the task then needs a new subagent. Your work follows `Who Does What a Step Names` in `/mnt/c/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md`; read that section first.
> 3. Do not search the libraries or GBrain. What the job sheet does not answer is a question.
> 4. Write files with the Write and Edit tools. A command is plain: one program with its paths written out; no `cat >`, no heredoc, no `$`, no braces, no `-exec`. Another form waits for a click that nobody can give, and is refused. What Cupcake, the workspace or the ledger refuses is not done in another form.
> 5. Never leave anything for later. Every fault you meet in your task is corrected.
> 6. When all is done, run as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py check {path}`. It names what is missing. Correct it and run it again until it passes.
> End your turn with one of these words and what belongs to it:
> `READY` the check has passed. `QUESTION` what you need to know, and why. `RECORD` what must be written in the ledger or saved, exactly. `TOO LARGE` what is finished, item by item, and what is not. `STOPPED` what failed, its exact error, and what you tried.
> When a message continues you, send your answer with SendMessage to the address it came from.

When two tasks may run at the same time, start both in one message.

## 6. What comes back

| Word | What you do |
|---|---|
| `READY` | `mb-correction-round` |
| `QUESTION` | A rule or a fact: ask `librarian`, saved as an addition to the task's extract when it governs the work. Then record the job sheet again, and continue the subagent with the address. Intent: `QUESTION` to the Controller |
| `RECORD` | `mb-ledger-record`, then continue the subagent |
| `TOO LARGE`, `STOPPED` | The Controller, with the same word |

Continue a subagent with SendMessage to its id, and end your turn with the one word `WAITING`. Its answer starts you again.

A subagent that ended without one of the words, or failed: start a new one with the same message, and the line "Items finished before you: {list}. Read what governs them, check them, and correct what is wrong. Then save each of their outputs yourself with the Write tool, also when nothing in it changes: the check counts only what you wrote."
