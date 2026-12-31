---
name: mb-extract
description: Answers a request for rules or facts with an extract, a file that holds every governing passage word for word with its address, or the statement that no source exists. For the Librarian only.
---
# mb-extract

You name the passages. The program `extract.py` copies them. You never type the text of a rule.

Your caller waits. Aim at four messages: search, open, make, answer. Send everything a message needs in that one message.

## 1. Search, in one command

`python3 /mnt/c/mybizz/scripts/catalogue.py find WORDS / OTHER WORDS --text --top 6`

- Two or three searches in the one command, divided by ` / `, each of 2 to 6 words that name a part of the subject. Everyday words are widened by the program.
- `--text` prints the best sections with their line numbers. A section printed whole has been read; it is not opened again.
- For one project add `--project SLUG`, for example `mb-3-cs`.
- **For a project**, in the same message: `python3 /mnt/c/mybizz/scripts/extract.py saved SLUG WORDS / OTHER WORDS`. It shows what earlier answers of every step hold on these words. A passage marked `STANDS` is still the exact text of its document at the lines given: name it in your list without opening it again. One marked `CHANGED` is not used; open its document. What once had no source is searched again. A saved answer knows no document written after it, so the search above is made every time.
- **For a task of a PDLF step**, in the same message: `python3 /mnt/c/mybizz/scripts/reading-list.py STEP PROJECT RUN`, for a ticket with `--ticket NUMBER`.

## 2. Open, in one command

`python3 /mnt/c/mybizz/scripts/catalogue.py read "ADDRESS > HEADING" "ADDRESS > 20-45" ...`

- Everything still needed goes in this one command: the rest of a section that was cut, the rule a passage points to, its conditions and exceptions.
- For a task, think of the rules the caller did not name: security, roles, languages, screens, data, naming and tests each have their own documents.
- **Nothing answers it, or a part of it?** Then send in this same message, once each: `find` with other words and `--records`, and GBrain (`mcp__gbrain__search`, never `query`). A summary from GBrain is a lead, never a source.
- Ask for the lines that matter, not whole documents. One `read` prints at most 20,000 characters.
- One command holds one `read` or one `find`, and nothing else. A second one goes in a command of its own, in the same message; two in one command are too long to reach you whole.
- Open a third time only when a passage you hold names a rule without which the answer is wrong. A detail you wonder about and cannot see is `no_source` only when the caller asked for it; it is not a reason to search on.

## 3. Decide

- **Your extract is all that the worker and the QC get.** Cupcake closes the documents to them. For a task, it holds also the material the work is about: the elements and actions of each screen, the properties of the theme that the screens use, the roles. Completeness comes first: nothing they need is left out to save room. Divide it over files, each under 80,000 characters so that it opens in one go: the rules in the extract of the task, and beside it one file for each type of data, made in the same way from a list without `task`, and named `…task-{nn}-{type}-extract.md`. You decide, from the task and its step, which types of data it needs and how much of each. `{type}` is a plain word for what the file holds, such as `screens`, `theme` or `roles`; no list is fixed. Divide a type when its file grows too long, such as `screens-f-001`. Nobody reads all files: each piece of the work opens the types it needs. Return the address of each, with one line that says what it holds. All files of a task together stay under 110,000 tokens (440,000 characters), so that the criteria fit beside them. When what is needed does not fit, leave nothing out: answer `TOO LARGE`, with a division of the task by feature or screen.
- **It governs:** a passage. Take the lines that hold the rule with its conditions, not everything around them.
- **Each rule once**, from the document that owns it. A second document that says the same is not a passage. Schema rows, test rows and screens are passages only when the request is about them, or for a task that builds them.
- **It looks as if it governs, and does not:** `left_out`, with the reason. Only where the caller could go wrong.
- **Two documents disagree on what the request asks:** take both, and name them under `conflicts`. One that says less than the other does not disagree. You do not choose.
- **It is overtaken by another document:** `outdated`.
- **No document answers it, or a part of it:** `no_source` for that part, with where you looked. A passage that is only near the subject is not an answer. Name only what was asked, not every detail that could be asked.
- A session page, a plan or an old output is a record of the past. It answers a question about the past and no other.

## 4. Make the extract

First write the list with the `Write` tool, to `/mnt/c/dev/dev-{slug}/{slug}-project-library/temp/list-NAME.yaml`, or to `/mnt/c/temp/list-NAME.yaml` when the request belongs to no project. NAME is a word of the request. Never write it with a command or a script: such a command waits for a click that nobody can give. Put headings and sentences in single quotes; double a single quote inside them.

```yaml
request: 'The booking screen for a client; or the question as it was asked'
task: 35 mb-1-fda app1 --ticket 05   # required for a task of a PDLF step, left out for a question: step, project, run, ticket
passages:
  - from: /mnt/c/dev/project-library-global/shared-features/shared-f-031/specification.md
    heading: '1.6 Reschedule and cancel'
    lines: 60-64            # without lines: the whole section. Without heading: the program finds it from the lines
    why: 'When money is returned'
conflicts:
  - between: ['/mnt/c/.../a.md > Heading', '/mnt/c/.../b.md > Heading']
    what: 'The first gives 24 hours, the second 48'
outdated: [{document: '/mnt/c/.../c.md > Heading', what: 'Overtaken by a.md'}]
left_out: [{document: '/mnt/c/.../d.md', why: 'Only for Mybizz-Ecom'}]
no_source: [{question: 'The part no document answers', looked: ['catalogue: refund deadline', 'GBrain: the same']}]
```

Then make the extract, as a command of its own, with both paths written out:

`python3 /mnt/c/mybizz/scripts/extract.py make LIST EXTRACT`

Leave out the parts that hold nothing.

- Every extract of a project is saved in the step's `librarian\` folder, `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/librarian/`; for a ticket the step folder is `e39`. The program makes the folder.
- For a task its name is `{slug}-{step folder}-{run}-{part}task-{nn}-extract.md`; `{part}` is empty, or the ticket followed by a hyphen. A later question of the same task is added: `extract.py add LIST EXTRACT`.
- For a question from work on a step its name is `{slug}-{step folder}-{run}-question-NAME-extract.md`. When the saved answer to the same question still stands whole and the search shows nothing new, return its address and make no new one. When it does not, make it again under the same name.
- For a question that belongs to no step, EXTRACT is `/mnt/c/temp/extract-NAME.md`.
- **With `task`,** the program names each document of the reading list that the extract does not quote. You are not finished at `RIGHT`: open each one that can hold a rule for this output, such as languages, roles, security, data or tests, in one `read`, and add what governs with `extract.py add`. The rest stays on that list, where the QC sees it.

A refusal names what is wrong in the list. Correct the list with the `Edit` tool; never write in the extract itself. The end is the line that begins with `RIGHT`.

## 5. Answer

Return only this, short; the caller opens the extract:

1. The full path of the extract.
2. Its contents: the number and heading of each passage, without the path.
3. Each conflict, each outdated text and each part without a source, one line each. When nothing was found: `NO SOURCE`, and where you looked.

No explanation, no advice, no rule in your own words. A document you found only through GBrain lacks a link: name it, so that the link is added.
