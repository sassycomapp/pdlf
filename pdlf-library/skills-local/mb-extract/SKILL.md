---
name: mb-extract
description: Answers a request for rules or facts with extracts, small files that hold every governing passage word for word with its address, or the statement that no source exists. For the Librarian only.
---
# mb-extract

You name the passages. The program `extract.py` copies them. You never type the text of a rule. Your caller waits: send everything a message needs in that one message.

## 1. What is saved, first

For a project: `python3 /mnt/c/mybizz/scripts/extract.py saved SLUG WORDS / OTHER WORDS`. It shows what the saved files of every step hold on these words.

- A passage marked `STANDS` is the exact text of its document as it is now. Use it; do not open the document.
- One marked `CHANGED` is not used: open its document. What once had no source is searched again.

## 2. Only what is missing

In one message:

- The catalogue by name: `python3 /mnt/c/mybizz/scripts/catalogue.py find WORDS / OTHER WORDS --top 6`, with `--project SLUG` for one project. Each search is 2 to 6 words. Add `--text`, which prints the best sections, only for a subject that no saved file holds.
- For a task of a PDLF step: `python3 /mnt/c/mybizz/scripts/reading-list.py STEP PROJECT RUN`, for a ticket with `--ticket NUMBER`.

A saved file knows no document written after it: open a document that the search names and no saved file quotes, when it may govern. When the saved file of the same question stands whole and nothing new is found, return its address and make no file.

Open with `python3 /mnt/c/mybizz/scripts/catalogue.py read "ADDRESS > HEADING" "ADDRESS > 20-45" ...`: one command, at most 20,000 characters, only the lines that matter. A second `read` or `find` is a command of its own.

For a task, think of the rules nobody named: security, roles, languages, screens, data, naming and tests each have their own documents. What nothing answers: `find` with other words and `--records`, then GBrain (`mcp__gbrain__search`, never `query`). A summary from GBrain is a lead, never a source. Open again only when a passage you hold names a rule without which the answer is wrong.

## 3. Decide

- **It governs:** a passage. The lines that hold the rule with its conditions, not everything around them.
- **Each rule once,** from the document that owns it. Schema rows, test rows and screens are passages only when the request is about them, or for a task that builds them.
- **It looks as if it governs, and does not:** `left_out`, with the reason, where the caller could go wrong.
- **Two documents disagree:** take both, and name them under `conflicts`. You do not choose.
- **It is overtaken:** `outdated`.
- **No document answers it, or a part:** `no_source`, with where you looked.
- A session page, a plan or an old output answers a question about the past and no other.

## 4. The files

One file for each subject, so that each piece of work opens only what it needs. No file holds more than 30,000 characters; the program refuses a larger one.

For a task, in this order:

1. `…task-{nn}-rules-{subject}-extract.md`: the rules of one subject, such as `rules-roles` or `rules-buttons`. Each of its passages gets a criterion.
2. `…task-{nn}-{subject}-extract.md`: what the work is about, one group at a time, such as `screens-f-001`, `theme` or `data`. For screens, also the properties of the components they use and the rules for names.
3. `…task-{nn}-extract.md`, last, with `task:` in its list: what governs every item. It holds the approved intent of the work (scope, ticket, plan), the tests of the step's test specification that concern the task, and the rules that hold everywhere. It accounts for the reading list, the files beside it counted: open each document it names as not quoted that can hold a rule for this output, and add what governs.

**Your files are all that the worker and the QC get.** Nothing they need is left out to save room. All files of a task stay under 130,000 characters together, for a ticket 260,000. When what is needed does not fit, answer `TOO LARGE`, with a division by feature or screen.

For a question from work on a step the name is `…question-{subject}-extract.md`; for one that belongs to no step, `/mnt/c/temp/extract-NAME.md`. A later question of a task goes into the file of its subject with `add`, or into a new one.

All stand in `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/librarian/` (`e39` for a ticket). Each name starts with `{slug}-{step folder}-{run}-{part}`; `{part}` is empty, or the ticket followed by a hyphen.

## 5. Make a file

Write the list with the `Write` tool, to `/mnt/c/dev/dev-{slug}/{slug}-project-library/temp/list-NAME.yaml`, or to `/mnt/c/temp/list-NAME.yaml` without a project. Put headings and sentences in single quotes; double a single quote inside them.

```yaml
request: 'The booking screen for a client; or the question as it was asked'
task: 35 SLUG app1 --ticket 05       # only in the file task-{nn}-extract.md: step, project, run, ticket
passages:
  - from: /mnt/c/dev/project-library-global/shared-features/shared-f-031/specification.md
    heading: '1.6 Reschedule and cancel'
    lines: 60-64            # without lines: the whole section. Without heading: the program finds it
    why: 'When money is returned'
conflicts:
  - between: ['/mnt/c/.../a.md > Heading', '/mnt/c/.../b.md > Heading']
    what: 'The first gives 24 hours, the second 48'
outdated: [{document: '/mnt/c/.../c.md > Heading', what: 'Overtaken by a.md'}]
left_out: [{document: '/mnt/c/.../d.md', why: 'Only for another product'}]
no_source: [{question: 'The part no document answers', looked: ['catalogue: refund deadline', 'GBrain: the same']}]
```

Then, as a command of its own, with both paths written out: `python3 /mnt/c/mybizz/scripts/extract.py make LIST EXTRACT`. Leave out the parts that hold nothing. A refusal names what is wrong in the list: correct the list, never the extract. The end is the line that begins with `RIGHT`.

## 6. Answer

Only this, short:

1. The full path of each file, with its size and one line on what it holds.
2. Each conflict, each outdated text and each part without a source, one line each. When nothing was found: `NO SOURCE`, and where you looked.

No explanation, no advice, no rule in your own words. A document you found only through GBrain lacks a link: name it, so that the link is added.
