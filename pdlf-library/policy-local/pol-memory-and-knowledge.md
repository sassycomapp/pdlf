---
title: "pol-memory-and-knowledge"
doc-id: "mb-d07a9e52"
updated: "2027-01-01"
type: policy
tags: ["PDLF", "documents"]
aliases: ["mb-d07a9e52"]
---
# PDLF Policy — Memory and Knowledge

**Binding.** The agent must comply at every step.

---

## What

### Three homes for knowledge

Each fact lives in exactly one place:

| Home | Holds |
|---|---|
| `C:\pdlf\pdlf-library` | How PDLF works. |
| `project-library-global` | What a good application is: standards, specifications and decisions that apply to every application, Anvil knowledge included. Project-agnostic. |
| The project's own documents: `{slug}-project-library` (`docs-local`, `docs-standard-local`, `policy-local`, `adr-local`) | What is true of that one application only. |

### Canonical sources

`project-library-global` and the project's own documents are canonical. They are the authority every step builds to, never material to consult when it seems useful.

| Canonical source | Authority for |
|---|---|
| `project-library-global`, every folder | What every Mybizz application must be |
| The project's documents: `{slug}-project-library` `docs-local`, `docs-standard-local`, `policy-local` and `adr-local` | What this application is and does |

1. **Opened at the source.** Every canonical document that governs a piece of work is opened at its source when that work begins, never recalled. In a project, the Librarian finds them, from the earlier steps, the catalogue, the links and GBrain, and puts an exact copy of what governs in the step's `librarian` folder; reading the copy is reading the source. How, is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Reading Canonical Sources.
2. **Requirements, not prior material.** Every statement in a canonical document is a requirement. The agent never treats a canonical document as background, a suggestion or prior material to check; never summarises it in place of carrying it; and never drops, softens or reinterprets a statement in it. What Mybizz wants is David's decision, written in that document.
3. **A conflict is a fault to correct.** Two canonical documents that disagree are corrected at their source, in the same step: by the document the project names as its standard (for an application, its architecture reference), and by the rules they rest on. The correction is reported to David in one line. What the documents do not settle is a question of intent, put to David with a recommended resolution. The agent never resolves a conflict silently.
4. **Canonical first.** Where a canonical document and a skill, a GBrain result, an earlier output or the agent's own judgement disagree, the canonical document is followed.
5. **Carried into every skill.** Every skill invocation carries the rules in the step's `librarian` folder, beside the context pack, as [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) section 2 sets out.
6. **Proven.** The session's record shows what was opened, how much and when. The ledger refuses to close work whose rules were not opened, or that breaks them. A list of files read is no proof.

A project library's `AGENTS.md` holds the library's standing rules and applies in every step; where it and a PDLF step disagree, the step wins.

### GBrain: advisory, searched by the Librarian

In a project workspace only the Librarian searches, as [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Reading Canonical Sources, sets out. For every task the Librarian looks first in the project's saved Librarian files, `pdlf-outputs\{step}\librarian\` of every step, then in the catalogue, then in GBrain with `search`. Searching changes nothing. GBrain is advisory: it points to files and shows related lessons; the file is the truth. The sequence is always:

1. The Librarian searches.
2. The results are pointers to files, never the content.
3. The Librarian opens the actual files, together with the canonical documents rule 1 requires.
4. The Librarian supplies what governs, word for word, and the agent with the task applies it.

Where a GBrain result differs from the file it points to, the file is followed and the difference is reported, so GBrain is synced at the next save.

The search covers the federated documentation sources (one search covers the project library `{slug}-project-library`, `default`, which is `project-library-global`, and `pdlf`). A step that needs Anvil knowledge also names `anvil-agent-references-code`. Application code is never a GBrain source; the agent reads it directly from the app folder.

A claim of compliance that cannot be checked is not compliance (rule 6). The reasoning is in [[[pdlf:pdlf-library/adr-local/global-content-discovery-and-application-discipline|ADR: Global Content Discovery and Application Discipline]]](C:/pdlf/pdlf-library/adr-local/global-content-discovery-and-application-discipline.md).

### Writing to memory

New knowledge enters GBrain only at a planned stop, by the rules of `mb-close-out` and `mb-submit-memory`, with David's approval. No step writes to GBrain directly or sends facts by itself. `pdlf-commit.sh` and David's `commit-all` bring GBrain level with the saved documents.

### Learning

Each lesson is written once, into the source the next build will read:

- a lesson about Anvil, or about what a good application is, goes into `project-library-global`;
- a lesson about how PDLF works is recorded in the `-learnings.md` of the step concerned, and the rule, specification or step file it changes is corrected;
- a lesson about one application goes into that application's `docs-local`.

A lesson that belongs to one application never goes into `project-library-global`.

### Self-healing

When a step fails, or David corrects something, the source that caused the problem is corrected, as [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Failure and Flag Rules and Writing Outside the Project's Folder, set out: at once where the fault stops the task or threatens security, and otherwise at the next planned stop. The correction names the lesson and its home (`project-library-global`, the PDLF step, rule or specification concerned, or the application's `docs-local`). A question of intent goes to David first. The fact is recorded in GBrain through `mb-submit-memory` at the planned stop, with David's approval.

### Other projects

1. A GBrain result from another project is labelled with its project.
2. Lessons from other projects are welcome as advice.
3. Decisions from other projects are not transferred; the agent asks David before applying one.

### Records each build keeps

- **The ledger** (database `pdlf`) records every step, gate, deviation and thinking checkpoint. It is how the orchestrator enforces order and how a build resumes.
- **The Step Receipt** for each step is produced from the ledger row that step wrote and saved under the name set in [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 4. It is never written separately.

No other log is kept. A record nobody reads is not kept.

---

## Why

David cannot personally verify what the agent knows or assumes. The canonical documents are where David has stated what every application, and this application, must be; an agent that treats them as optional material builds something else. GBrain gives every session the same memory; the search-read-apply sequence makes sure that memory is used from its real source, not from a snippet or a guess. Writing each lesson into the source the next build reads is what stops PDLF making the same mistake twice.

---

## Where

Every step. The execution sequence is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md).

## Links

- **Uses:** [[[pdlf:pdlf-library/adr-local/global-content-discovery-and-application-discipline]]](C:/pdlf/pdlf-library/adr-local/global-content-discovery-and-application-discipline.md) (the decision); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (copying outputs); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (step sequence).
- **Topics:** PDLF; documents.
