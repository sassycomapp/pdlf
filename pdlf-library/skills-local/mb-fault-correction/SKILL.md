---
name: mb-fault-correction
description: Finds the cause of a fault in the system, corrects it at its source, at once or at the next planned stop, and traces a ruling of the developer to every document it changes. For the Controller only.
---
# mb-fault-correction

Used when the QC reports a cause, the Librarian finds no source or two that disagree, a check or a tool fails, an agent fails twice in the same way, or David gives a ruling.

## 1. When

A fault that stops the task or threatens security is corrected at once. Any other is written as one line in `planned-work/system-faults.md` of the project library (what failed, where, the cause as far as known), and the work goes on. At the next planned stop, before it is held, correct each line and take it off the list.

A ruling of David and a rule missing from the task under way are not faults that wait. A missing link, topic or search word is added when the task is closed: a document that the open task was given is changed only when the task would be wrong without it.

## 2. The cause

Ask what would have stopped this fault. The answer is one of these:

| Cause | Corrected by |
|---|---|
| No document states the rule | You write it in the document that owns the subject. What decides intent goes to David first |
| Two documents disagree | The order of authority decides. You correct the wrong one |
| The rule was there and was not found | The Librarian adds the link, the topic or the search word |
| An instruction misled the agent | You correct the skill, the step's document or the scope |
| A program could have found it | You prepare the check, with a test that fails without it |
| An agent did what it must never do | A Cupcake rule, below |

One fact has one home. Correct it there; everything else points to it. Remove a rule that no longer serves its purpose, rather than adding an exception.

**A refusal without a reason** ("Permission to use Bash has been denied") means that the form of the command waits for a click. The same work is done in a plain form: a file with the Write or Edit tool, and one program with its paths written out. A refusal of Cupcake, the workspace or the ledger is not of this kind.

## 3. Correct it

First have the Librarian name which documents and projects use the one you change (`catalogue.py show DOCUMENT --used-by`), and leave none in disagreement.

- **`project-library-global`, the project's own library, and a document of PDLF or Mybizz-OS:** correct it at its source. A correction of PDLF or Mybizz-OS is right for all five applications, and no project's name or facts go into it.
- **A skill, agent file, program, setting, `CLAUDE.md` or `AGENTS.md`:** make the whole changed file under `pdlf-outputs/{step folder}/outside/{repository}/`, at the path it has in its own repository; one named `SKILL.md`, `CLAUDE.md` or `AGENTS.md` is saved there as `{folder name}-draft.md`. A skill's source is `/mnt/c/pdlf/pdlf-library/skills-local/{skill}/SKILL.md`. David puts it in place with one command, at the planned stop, or at once when the run cannot go on without it.
- Never weaken a check, and never change a document to fit a fault. The text states what is, without its history.

## 4. A hard rule

When a single action can be refused, prepare the rule as `cup-{name}.md`, in the form of the others in `project-library-global/rules-cupcake-global/`: what is blocked, what stays allowed, the message, one action that must be refused and one that must be allowed. David approves it and has it compiled.

## 5. Finish

1. Start the Librarian with the documents that changed.
2. Have the failed work or check done again.
3. A lesson that would hold for another product goes into the learnings file of the PDLF step; one that holds for this product, into its project library.

## A ruling of David

Write down his words. Have the Librarian find every document the ruling touches, correct each, and tell him in one line what was changed.
