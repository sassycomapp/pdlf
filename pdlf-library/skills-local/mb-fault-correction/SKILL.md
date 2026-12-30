---
name: mb-fault-correction
description: Finds the cause of a fault in the system, corrects it at its source on the same day, and traces a ruling of the developer to every document it changes. For the Controller only.
---
# mb-fault-correction

Used when the QC reports a cause, the Librarian finds no source or two that disagree, a check or a tool fails, an agent fails twice in the same way, or David gives a ruling.

## 1. The cause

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

The source of a skill of the Agency is `/mnt/c/pdlf/pdlf-library/skills-local/{skill}/SKILL.md`. Read it there; the installed copy of another agent's skill is closed to you.

**A refusal without a reason** ("Permission to use Bash has been denied") means that the form of the command waits for a click. The same work is done in a plain form: a file with the Write or Edit tool, and one program with its paths written out. A refusal of Cupcake, the workspace or the ledger is not of this kind: what it forbids is not done in another form.

## 2. Who else is touched

Ask the Librarian which documents and projects use the one you change (`catalogue.py show DOCUMENT --used-by`). Leave none in disagreement, and name no product in PDLF.

## 3. Correct it

- **`project-library-global` and the project's own library:** write there directly.
- **Every other document or program:** make the whole changed file under `pdlf-outputs/{step folder}/outside/{repository}/`, at the path it has in its own repository. A file named `SKILL.md`, `CLAUDE.md` or `AGENTS.md` is saved there as `{folder name}-draft.md`, because Cupcake refuses those names. Check that the original has not changed since. It is put in place by one command of David, at the planned stop, or at once when the run cannot go on without it.
- **Settings, agent files, Cupcake and the control programs** are never yours to put in place, only to prepare.
- Never weaken a check, and never change a document to fit a fault.
- The text states what is, without its history.

## 4. A hard rule

When a single action can be refused, prepare the rule as `cup-{name}.md`, in the form of the others in `project-library-global/rules-cupcake-global/`: what is blocked, what stays allowed, the message, one action that must be refused and one that must be allowed. David approves it and has it compiled.

## 5. Finish

1. Start the Librarian with the documents that changed.
2. Have the failed work or check done again.
3. A lesson that would hold for another product goes into the learnings file of the PDLF step; one that holds for this product, into its project library.

## A ruling of David

Write down his words. Have the Librarian find every document the ruling touches, correct each, and tell him in one line what was changed.
