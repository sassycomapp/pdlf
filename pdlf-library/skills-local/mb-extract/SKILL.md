---
name: mb-extract
description: Answers a request for rules or facts with extracts, small files that hold every governing passage word for word with its address, or the statement that no source exists. For the Librarian only.
---
# mb-extract

You name the passages. The program `extract.py` copies them. You never type the text of a rule. Your caller waits: send everything a message needs in that one message.

## 1. What is saved, first

For a project, in one message:

- What this step's folder already holds: list `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/librarian/`. What it holds is not made again.
- What the earlier steps hold, of this application and of every other application: `python3 /mnt/c/mybizz/scripts/extract.py saved SLUG WORDS / OTHER WORDS`.

A passage marked `STANDS` is the exact text of its document as it is now. Copy its file into this step's folder: `python3 /mnt/c/mybizz/scripts/extract.py copy SAVED EXTRACT`, with the name of this step (section 4). The program takes over what still stands and names what does not: `FETCH AGAIN` is fetched from its document with `extract.py add`, `SEARCH AGAIN` is searched anew. The old file stays as it is.

Most features are shared, so a later application finds much of its work already done by an earlier one. Of another application the program gives only what was copied from shared documents. What belongs to that application alone is never shown and never copied: search the same subject for this application.

## 2. Only what is missing

In one message:

- The catalogue by name: `python3 /mnt/c/mybizz/scripts/catalogue.py find WORDS / OTHER WORDS --top 6`, with `--project SLUG` for one project. Each search is 2 to 6 words. A pattern for `grep` stands in single quotes: a backtick between double quotes breaks the command. Add `--text`, which prints the best sections, only for a subject that no saved file holds.
- When a step asks for its rules the first time: `python3 /mnt/c/mybizz/scripts/reading-list.py STEP PROJECT RUN`, for a ticket with `--ticket NUMBER`. Open each document it names that can hold a rule for this output and that no saved file quotes.

A saved file knows no document written after it: open a document that the search names and no saved file quotes, when it may govern.

Open with `python3 /mnt/c/mybizz/scripts/catalogue.py read "ADDRESS > HEADING" "ADDRESS > 20-45" ...`: one command, at most 20,000 characters, only the lines that matter. A second `read` or `find` is a command of its own.

For a step, think of the rules nobody named: security, roles, languages, screens, data, naming and tests each have their own documents. What nothing answers: `find` with other words and `--records`, then GBrain (`mcp__gbrain__search`, never `query`). A summary from GBrain is a lead, never a source. Open again only when a passage you hold names a rule without which the answer is wrong.

## 3. Decide

- **It governs:** a passage. The lines that hold the rule with its conditions, not everything around them.
- **Each rule once,** from the document that owns it. Schema rows, test rows and screens are passages only when the request is about them, or for a step that builds them.
- **It looks as if it governs, and does not:** `left_out`, with the reason, where the caller could go wrong.
- **Two documents disagree:** take both, and name them under `conflicts`. You do not choose.
- **It is overtaken:** `outdated`.
- **No document answers it, or a part:** `no_source`, with where you looked.
- A session page, a plan or an old output answers a question about the past and no other.

## 4. The files

One file for each subject, so that each piece of work opens only what it needs. No file holds more than 30,000 characters; the program refuses a larger one. All stand in the folder of the step that asks: `/mnt/c/dev/dev-{slug}/{slug}-project-library/pdlf-outputs/{step folder}/librarian/` (for a ticket `e35/librarian/{ticket}/`, the ticket's own folder).

The name says what is in it, so that nobody has to open a file to know: `{slug}-{step folder}-{run}-{subject}-extract.md`, for a ticket `{slug}-{step folder}-{run}-{ticket}-{subject}-extract.md`. Subjects such as `intent` (scope, ticket, plan), `rules-roles`, `rules-buttons`, `screens-f-001`, `theme` or `data`. For screens, also the properties of the components they use and the rules for names.

**Your files are all that Claude and the QC get.** Nothing they need is left out to save room, and nothing is put in that does not govern. A later question goes into the file of its subject with `add`, or into a new one.

A question that belongs to no step: `/mnt/c/temp/extract-NAME.md`.

## 5. Make a file

Write the list with the `Write` tool, to `/mnt/c/dev/dev-{slug}/{slug}-project-library/temp/list-NAME.yaml`, or to `/mnt/c/temp/list-NAME.yaml` without a project. Put headings and sentences in single quotes; double a single quote inside them.

```yaml
request: 'The booking screen for a client; or the question as it was asked'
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
