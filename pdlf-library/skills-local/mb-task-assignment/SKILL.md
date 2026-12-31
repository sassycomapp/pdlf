---
name: mb-task-assignment
description: Prepares one PDLF task with its rules and criteria, records its job sheet, and gives it to a subagent with the model and effort of the task map. For the Orchestrator only.
---
# mb-task-assignment

All files of a task stand under `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/`. For a ticket the step folder is `e39`. Each name starts with `{slug}-{step folder}-{run}-{part}`; `{part}` is empty, or the ticket followed by a hyphen.

A job sheet and files that an earlier Orchestrator made for this task, with the same output and scope in the map, are used as they stand: `python3 /mnt/c/mybizz/scripts/check-task.py sheet {path}` names what is missing, and only that is made.

## 1. The files

Look first at what is saved: `python3 /mnt/c/mybizz/scripts/extract.py saved {slug} WORDS / OTHER WORDS`. Then start `librarian`: "The task: {title}. It produces: {output}. Its scope: {scope}. Step {step}, project {slug}, run {run}{, ticket}. Save the files as task {nn}." Never name the documents you expect.

It returns the files with what each holds. `TOO LARGE` goes to the Controller, who divides the task. What it lists under conflicts or no source goes to the Controller as `QUESTION`, unless the task does not depend on it or the map settles it. When it could not make the files: `STOPPED`, with its exact words.

The Librarian and the QC are started fresh for every request and never continued.

## 2. The criteria

You write what the finished work must meet, from the Librarian's files and nothing else. Open `task-{nn}-extract.md` and every file of rules, whole.

- Each criterion has exactly one proof: `run`, a check program; `results`, a file of test results in which every test passed; or `read`, what the QC looks at. A program or a test wherever one exists.
- Every passage of the extract and of each file of rules has a criterion, or a line under `no_rule` with its reason.
- Every test of the test specification that concerns the task has one.
- At least one states the intent itself: what a person can do with the result. When the files do not settle the intent: `QUESTION`, with a recommendation.
- Say what must be true, so that two readers judge alike.

A verdict of an earlier session is not named in the job sheet: a fault in it that may still stand becomes a criterion, in words of its own.

The QC judges first whether the criteria cover the rules. A criterion is never weakened or dropped to get work passed.

## 3. The job sheet

Write `tasks/…task-{nn}.yaml`:

```yaml
project: '{slug}'
run: app1
step: 23
task: 1                       # for a ticket also  ticket: 05-f-001-sign-in-and-second-factor
map: /mnt/c/.../tasks/{slug}-c23-app1-map.yaml
extract: /mnt/c/.../librarian/{slug}-c23-app1-task-01-extract.md
criteria:
  - must: Every new and changed form of f-001 has its own section, with a judgement on each design dimension
    sources: [2, "rules-design:1"]   # passage 2 of the extract, passage 1 of the file rules-design; or "FILE > HEADING"
    read: The review beside the requirement index; no form is left out
  - must: Every screen requirement still passes the rules after its corrections
    sources: [3]
    run: "check-screens.py {slug} app1"
no_rule:
  - passage: "rules-design:2"
    why: It describes how the theme is built and asks nothing of this output
items:                        # the work, in order
  - do: Compare the sign-in forms of f-001 with the inventory of the theme
    outputs: ['/mnt/c/.../pdlf-outputs/c23/{slug}-c23-app1-design-review.md']
    files: ['/mnt/c/.../librarian/{slug}-c23-app1-task-01-rules-design-extract.md', '/mnt/c/.../librarian/{slug}-c23-app1-task-01-screens-f-001-extract.md']
full: []                      # opened in full
pointers: []                  # code or folders the work touches; never a document
skills: [plan-design-review]
```

- **`files`** of an item names only what that item needs. The evidence check holds the subagent to them. Every file of rules is in at least one item.
- **`full`** holds the step's `-config.md`, `-reference.md` and `-learnings.md`, `a01-learnings.md`, the results of earlier tasks that this one builds on, and a document that the task itself writes or corrects. For a ticket: those files of Steps 35 to 39. Nothing else; a rule reaches the subagent in a file.
- **`skills`** are those the step's configuration prescribes for making the output. None of the Agency's own, and none where the task corrects and completes an output that is already written.

This form is complete: never open the source of a program for it, or an earlier task's papers. Record it, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py sheet {path}`. A refusal names what is missing. Correct that, never by leaving out a rule that governs.

## 4. Model and effort

The task map states `model` and `effort` of the task: use them for the subagent. Where the model is `opus`, start the QC with `model` `opus` too. All other agents run on Sonnet. A task has at most 8 agents. A refusal under that limit: `STOPPED` to the Controller, with what is done and what is left. Never get the work done another way.

## 5. Start the subagent

With the Agent tool, `subagent_type` `general-purpose`, in the foreground, with this message, filled in:

> You do one task of PDLF: {title}. Project `{slug}`, run `{run}`, step {step}, ticket {ticket or none}. Your job sheet: `{path}`. The entry record of the run: {the `inputs_used` of the entry's row in the ledger, as it stands}. David's words that bear on this task: {his words, or none}.
> 1. Start the task before you read anything, as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py start {path}`. The check counts only what you read after the start. Then, before you write an output, read the job sheet with its criteria, the extract and every document under `full`. For each item, open its `files` just before you do it. Where several items write one output, draft each part in the temporary folder and join them at the end: each file must be open before the first writing of its output. These files hold everything that governs; the documents behind them are closed to you. Of source code, open only the lines that settle a point: your memory is limited.
> 2. Do the items in order. A summary at the start of what you hold means your memory was cleared: before your next write, open again the extract, the files of the item you are at and every document under `full`. A write made before that fails the evidence check for good. Your work follows `Who Does What a Step Names` in `/mnt/c/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md`; read that section first.
> 3. Do not search the libraries or GBrain. Before you ask, look in what the Librarian saved: `python3 /mnt/c/mybizz/scripts/extract.py saved {slug} WORDS`. A rule that stands in a saved file and governs your work: name the file in your `QUESTION`.
> 4. Write files with the Write and Edit tools. A command is plain: one program with its paths written out; no `cat >`, no heredoc, no `awk`, no `-exec`, and no `$`, brace, bracket or `*` outside a quoted search word. Another form waits for a click that nobody can give, and is refused. What Cupcake, the workspace or the ledger refuses is not done in another form.
> 5. Never leave anything for later. Every fault you meet in your task is corrected.
> 6. When all is done, run as a command of its own: `python3 /mnt/c/mybizz/scripts/pdlf-task.py check {path}`. It names what is missing. Correct it and run it again until it passes.
> End your turn with one of these words and what belongs to it:
> `READY` the check has passed. `QUESTION` what you need to know, and why. `RECORD` what must be written in the ledger or saved, exactly. `TOO LARGE` what is finished, item by item, and what is not. `STOPPED` what failed, its exact error, and what you tried.
> When a message continues you, send your answer with SendMessage to the address it came from.

The tasks of a group: ask for their files in one message to a Librarian each, and start their subagents in one message.

## 6. What comes back

| Word | What you do |
|---|---|
| `READY` | `mb-correction-round` |
| `QUESTION` | A rule or a fact: when a saved file holds it, name that file in the item; otherwise ask `librarian` to add it. Then record the job sheet again, and continue the subagent with the address. Intent: `QUESTION` to the Controller |
| `RECORD` | `mb-ledger-record`, then continue the subagent |
| `TOO LARGE`, `STOPPED` | The Controller, with the same word |

Continue a subagent with SendMessage to its id, and end your turn with the one word `WAITING`. Its answer starts you again.

A subagent that ended without one of the words, or failed: start a new one with the same message, and the line "Items finished before you: {list}. Read what governs them, check them, and correct what is wrong. Then save each of their outputs yourself with the Write tool, also when nothing in it changes: the check counts only what you wrote."
