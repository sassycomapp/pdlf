---
title: "adr-global-content-discovery-and-application-discipline"
doc-id: "mb-c0174316"
updated: "2026-12-29"
type: decision
tags: ["PDLF", "documents"]
aliases: ["mb-c0174316"]
---
# ADR — Canonical Sources: Discovery and Application Discipline

**Status:** Accepted

---

## Context

Every application PDLF builds is bound by two bodies of documents:

- `project-library-global`: what every Mybizz application must be.
- The project's own documents (`{slug}-project-library`): what this one application is and does, as David has stated it.

PDLF's steps and skills are how a building agent meets these documents. Two failures follow when nothing forces the agent to them:

1. **Discovery left to chance.** A step that reads only what a GBrain search happens to return misses documents the search did not rank. The agent never knows what it did not read.
2. **Canonical documents treated as optional.** An agent that regards the project's documents as prior material to check, or squeezes them into a summary, replaces David's stated specification with its own reading of it. It looks like compliance (a search ran, a document was cited) while the result never conformed to what the documents say.

## Decision

**Both bodies of documents are canonical.** They are the authority every step builds to. The binding rules are in [[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge|Policy: Memory and Knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md), Canonical sources.

**Discovery is the links, the canonical folders and GBrain, together.**

1. Each document states its links and their kind. From a step, a ticket or a feature, the reading list follows them to every document that governs the work.
2. Each step's configuration names its canonical folders. The reading list lists them from the disk as well, so that a missing link cannot hide a document. The configuration names folders, never a list of files.
3. GBrain is searched across the federated sources for what neither names. Its results are advisory pointers: the file is opened, and a document found only this way gets its link.
4. The Librarian of the Agency ([[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md)) turns the result into an extract for each task: which rule governs which item, word for word, by document and section. The job sheet of the task points to it.

**A rule is opened at the point of need.** No agent relies on what it read earlier. The section that governs an item is opened at its source before the item is begun, and again after the session's memory was cleared, as [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Reading Canonical Sources, sets out.

**Application follows read → apply, never read → paraphrase.**

1. Every statement in a canonical document is a requirement, applied as written.
2. A canonical document is never summarised in place of being carried. A step's output names the document and section it applies, and the document stays the authority.
3. A conflict between canonical documents, or between a canonical document and anything else, is a fault to correct at its source. Where the documents settle it, the agent corrects the wrong one and reports it; what they do not settle is a question of intent for David, with a recommended resolution.

**Enforcement, not just instruction.** What an agent says about its own reading is no evidence. A program compares the job sheet with the session's record, the finished work is tested and read by others against its rules, and the ledger refuses to close a task or a step without those passes.

## Consequences

- [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), substep 1 and Tasks and the Lock, carry the sequence for every step.
- Every step's configuration has a Canonical folders table, written when the step is built or rebuilt.
- Step 12 carries the project's canonical documents into the design doc by name, in its Specification and Canonical Sources sections, so every later step builds to the same documents.
- GBrain stays in every task, and a stale GBrain result can never override a file.

## Links

- **Uses:** [[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md) (where facts live); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how steps apply it).
- **Topics:** PDLF; documents.
