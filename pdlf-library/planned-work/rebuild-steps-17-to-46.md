---
title: "rebuild-steps-17-to-46"
updated: "2026-12-23"
doc-id: "mb-185f1562"
---
# Rebuild Steps 17 to 46

**Rebuild Steps 17 to 46, one at a time, as the `mb-3-cs` run reaches each phase.** Each rebuilt step:

- writes into the standard folders of the project, as [[[pdlf:app-factory/phase-b-discover-and-define/b11-config|Step 11 Configuration]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md) lists them and states what belongs in each, by the [[[pdlf:pdlf-library/docs-local/app-factory-docs-update-method|App Factory Docs Update Method]]](C:/pdlf/pdlf-library/docs-local/app-factory-docs-update-method.md);
- carries its own Canonical folders table ([[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md));
- checks each need against `skills-catalog.md` and [[[pdlf:pdlf-library/adr-local/skill-use-principle]]](C:/pdlf/pdlf-library/adr-local/skill-use-principle.md), with David approving any new skill;
- is checked against the two Magnus919 security skills and the GBrain results it was scoped from, before its phase is proven.
- At the end of Phase C, the trial of running a step's clean sections without a stop ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), item 5a) is judged: if a problem slipped through, item 5a returns to a stop after each section; if not, every step suite already run carries the same rule.
- **Why it waits:** each step is rebuilt only when a real run reaches it.
- **Released by:** the `mb-3-cs` run reaching each phase.
