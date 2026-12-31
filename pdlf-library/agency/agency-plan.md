---
title: "agency-plan"
updated: "2027-01-01"
doc-id: "mb-98f1270e"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-98f1270e"]
---
# Agency: Plan

What the Agency must achieve, and the rules of its design. Where the work on it stands: [[[pdlf:pdlf-library/agency/agency-devlog]]](C:/pdlf/pdlf-library/agency/agency-devlog.md).

## The mandate

The developer's mandate, which every part of this plan serves:

> My vision is to establish an industrial-grade, fully integrated data management and data access system in which information is systematically organised, interconnected and made readily discoverable through comprehensive linking, mapping, indexing and metadata tagging. The objective is to enable any agent, whenever it requires a specification, policy, standard, procedure, reference document or any other form of information, to identify and retrieve the exact information it needs, directly from its authoritative source and at the point of need. This must be a live, on-demand data access model rather than one that depends on agents reading, retaining and attempting to recall information from their working memory. Memory-dependent access is inherently limited, inefficient and unreliable. The system must instead provide agents with a continuously accessible, structured and navigable knowledge environment in which the right information can be located and retrieved when required, without depending on what an agent happens to remember.

What the mandate requires of the system:

| Requirement | What it means here |
|---|---|
| One authoritative source | Each fact has one home. Everything else points to that home |
| Permanent identity | Every document is known by its `doc-id`, whatever its name or folder |
| Links that say what they mean | A link states its kind, so that an agent knows what a document is to the task |
| Topics from one fixed list | Every document on a subject carries the same word for it |
| Exact retrieval | An agent opens the section that holds the rule, not a whole library |
| At the point of need | The rule is opened at its source when the work that needs it begins |
| A rebuildable index | GBrain and every map are built by script from the files, and can be built again at any time |
| Known effect of a change | For any shared item, the map shows every project and document that uses it |

## Objective

Reached when all of these are true:

1. For any PDLF step, the Librarian supplies every rule that governs it, word for word, with its address.
2. Claude does each step whole, and no step is divided among workers.
3. The evidence comes from the record and from tests of the finished work, never from an agent's own statement.
4. The QC alone locks a step, and the ledger refuses every other close.
5. The developer is asked about intent, direction and approvals only.
6. The five applications are built with it.

## Rules of the design

- **Find, do not remember.** No work depends on what an agent read earlier. The rule is opened when it is needed.
- **The hub comes first.** `project-library-global` and the shared resources are the canonical hub. A project starts from the hub and records only its variations. The hub never depends on a project.
- **Reach, not number.** The knowledge graph is complete when every document is counted and every step's governing documents can be reached. A link that leads no one to anything useful is not added.
- **Programs write what the files already state.** An agent judges only what the files do not state.
- **The lock fails closed.** Where the check cannot run, the step stays open.
- **Correct the fault and its cause.** An error is corrected, and so is whatever let it through.
- **A ruling reaches the system.** When the developer gives a ruling, every canonical document it touches is found and corrected.
- **Learnings have two homes.** A learning that would hold for a different product belongs to the PDLF step. A learning that holds for one product belongs to that project's library.
- **No record without a use.** A record is kept only where a later step, a check or a person uses it.
- **PDLF takes any project.** The steps, the agents and the maps name no product.
- **GBrain is the index, never the source.** GBrain itself is not changed or upgraded.

## Use of resources

1. No test that starts agents begins without the developer's word on its cost.
2. An agent runs on the lightest model that does its work well.
3. All work on the Agency happens in one session at a time.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md); [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md); [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md); [[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md); [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md) (links and topics); [[[mybizz-os-docs:os-reference-docs/docmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/docmap.md); [[[mybizz-os-docs:os-reference-docs/sysmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/sysmap.md).
- **Topics:** PDLF; documents.
