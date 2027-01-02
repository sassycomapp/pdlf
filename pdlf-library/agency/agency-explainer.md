---
title: "agency-explainer"
updated: "2027-01-02"
doc-id: "mb-fc7b152a"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-fc7b152a"]
---
# Agency: Explainer

## What it is

The Agency is what stands round Claude while it carries out a PDLF run: a Librarian that supplies the rules, a QC that inspects the finished work, Cupcake, which refuses forbidden actions, and the lock in the ledger, which refuses to close a step that the QC has not passed. Claude, the session the developer opens, does the work itself, a whole step at a time.

It answers two facts. Mybizz keeps its rules in a few thousand linked documents, of which an agent's memory holds a small part and loses it when it fills. And an agent that did the work reports it finished when it is not.

## How it works

1. Claude does the step with the skill that PDLF names for it. It saves its work section by section, so that it can go on from the file.
2. What it must know stands in the step's own `librarian` folder. What is missing there, it asks of the Librarian.
3. The Librarian looks first in what it saved for the earlier steps, of this application and of every other application, and copies what still holds. Only the rest is fetched anew, word for word, from the source.
4. When the step is finished, a program looks whether the evidence is there.
5. A fresh QC compares the work with what was specified, and lists the faults.
6. Claude corrects them, and a QC looks at the corrections.
7. The QC locks the step. The next one begins.

The order in full is in [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md).

## Three safety nets

| Net | Its question |
|---|---|
| The test suite | Does it work? |
| Sentinel | Is it safe? |
| QC | Is it what was specified? |

Each keeps to its own question, so that nothing is checked twice.

## Why it works this way

- **One mind for a whole step.** The parts of a step hang together. A step cut into tasks for several workers needs papers to pass the work on, and costs more than the work itself.
- **One folder, for Claude and the QC alike.** Both work from the same rules, and neither searches the libraries.
- **What was found once is used again.** A program says at once whether a saved text still equals its source.
- **Claude never closes its own step.** Its word is a claim. The lock takes only the word of a QC that did not do the work.
- **Two looks, not an endless circle.** Where faults are left after the corrections, more rounds do not help. The developer hears it and decides.
- **The controls stand outside the agents.** An instruction can be ignored; a refusal cannot. Cupcake judges one action at the moment it is tried; the lock judges a record; what neither can judge belongs to the QC.
- **A control that fails stops the work,** so that a broken control is noticed at once. Only the developer can release a step by hand, and the release is recorded with its reason.
- **It names no product.** The same agents and programs serve every project.

## What it does not prove

It proves that the tests hold and that someone who did not do the work has compared it with its rules. Whether the sense is right rests on that look. It protects against mistakes and shortcuts, not against an attack.

## What has to happen

- The developer gives intent and approvals, and runs the commands that change the controls. No agent changes the controls that govern it.
- Every document keeps its links and topics, because the Librarian finds rules through them.
- A rule that blocks right work is corrected at its source, and is then compiled, tested and installed again.
- A change of an agent, a skill, a rule or a program is made at its source and installed. An installed copy is never edited.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md) (intent and design); [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md); [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md); [[[pdlf:pdlf-library/adr-local/global-content-discovery-and-application-discipline]]](C:/pdlf/pdlf-library/adr-local/global-content-discovery-and-application-discipline.md) (the fault it answers); [[[mybizz-os-docs:os-reference-docs/documentation-linking-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/documentation-linking-explainer.md).
- **Topics:** PDLF; documents.
