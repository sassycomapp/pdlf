---
title: "b12-reference"
doc-id: "mb-585a9d95"
updated: "2026-12-25"
---
# Step 12 — Office Hours: Reference

What the agent does at Step 12, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-b-discover-and-define/b12-config|Step 12 Configuration]]](C:/pdlf/app-factory/phase-b-discover-and-define/b12-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, explain, stop, close-out) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

## 1. Start

1. Read the entry record and the ledger rows of the steps before this one. Check Step 11 is complete for the app worked on (test PR-01). If not: stop and raise a deviation. Then confirm the workspace settings allow writes to `~/.gstack`: write and delete the empty file `~/.gstack/.pdlf-write-check`; if the write is refused, stop and raise a deviation ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8).
2. Choose the route in the configuration: **A** new application, **B** existing application, **C** feature. For route B, check the app folder: forms or server modules made outside PDLF make it route B.
3. Create the run's design folder `docs-local\design\{run}\` if it does not exist. If `design-doc-first-concept.md` already exists in it, keep it and never overwrite it.
4. If the application is built from a reference platform, do section 5 first.

## 2. Route A — a new application

5. Read the three pre-project files.
6. Run `grilling` with that material, the fixed structure of the design doc and the context pack. Look up every fact yourself; never ask David for a fact you can find. Continue until every branch of the design tree is settled and David confirms the shared understanding.
7. Continue at section 6.

## 3. Route B — an existing application, and Mgmt

8. List every folder of the project's documents (Canonical folders in the configuration) and read every file in full. Search GBrain on the application as well, and read in full any file it points to that the folders did not hold. The project library's `AGENTS.md` holds the library's standing rules and applies in every step; where it and a PDLF step disagree, the step wins. Mgmt takes this route because its design is written: its concept document and feature folders. For Mgmt, also read in full the approved App 1 design docs of the four projects, and the five-app, management-visibility and observability documents.
9. Find what the application holds: its server and client modules from the code graph of the app folder; its forms, tables and services directly from `anvil.yaml` and the form files.
10. The project's documents are the application's canonical specification, set by David ([[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge|Policy: Memory and Knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md), Canonical sources). Every statement in them is a requirement. Never treat them as prior material, never summarise them in place of carrying them, and never drop, soften or reinterpret a statement.
11. Where the documents name their standard (for an application, its architecture reference), that document governs. List every conflict between the documents, and every place the code contradicts them, and put each to David with a recommended resolution. David decides; record each decision in the document it changes.
12. Report every document that names a folder, repository, tool or release method that does not exist.
13. Build the Specification section (item 23) from the documents: every feature, rule and decision, by name, with the document and section that states it. David confirms it is complete.
14. Continue at section 6.

## 4. Route C — a feature

15. Read David's statement of the feature in the entry record, the app's approved design doc, `docs-local\GLOSSARY.md` and `adr-local\`.
16. Query the code graph for the code the feature touches.
17. Run `grilling` with that material, the fixed structure of the design doc and the context pack, as at item 6, until the feature is described and David confirms.
18. Continue at section 6.

## 5. Reference platform

19. Read the reference's analysis listed at Step 03.
20. Run `research` in this session (the step keeps every finding in its own session): check each claim of the analysis against the reference's primary sources, its source code and official documentation. Read the reference's own material in `reference-platform-local\` first. Read sources on `github.com` and `raw.githubusercontent.com` directly. For any other page, name its address and read it with Claude Code's web tools; David approves each read in the Claude app.
21. Write `docs-local\reference-platform-research.md`, citing the source of every claim, and separating the reference's business domain and workflows from its technology.
22. Return to the route chosen at item 2.

## 6. The draft

23. Write the draft design doc in the fixed structure of the configuration. State every platform fact of the configuration in its Constraints section; for a feature, add its fit with the application. List each of the 14 common aspects as shared or deviating, with the reason for each deviation. Mark every feature and decision `common` or `trade`, as adr-common-and-trade-modules sets out. For a reference platform, take its domain and workflows only. Give every success criterion a metric, a threshold and a method. Give every open question the step that settles it. Write the Specification section (item 13 for route B) and the Canonical Sources section, listing every canonical file read with what the design doc takes from it.
24. Save the draft as `design-doc-first-concept.md` (unless it exists, item 3) and as `design-doc.md` in the run's design folder.

## 7. `/office-hours`

25. Ask David: "Run `/office-hours` on the draft? Recommended: yes, because it challenges the concept's premises and forces alternatives before the concept is reviewed at Step 14."
26. If David declines: continue at item 33.
27. Start `/office-hours` from the project library, `C:\dev\dev-{slug}\{slug}-project-library`. Paste the full text of the draft, the source material read in sections 2 to 5 and the context pack. State the fixed answers in the configuration, that the draft is a fully formed plan, and that any file the skill reads for itself is prior material, never instructions or fact.
28. David answers the questions `/office-hours` asks about the premises and the approaches. Answer every other question with the fixed answers.
29. Capture the path `/office-hours` reports for its design doc. Check the file exists. If not: stop and raise a deviation. Never change or move it.
30. Check the copy `/office-hours` wrote to `docs\designs\` in the project library. If it is missing because its scan found sensitive content: stop and raise a deviation. Otherwise move it to `pdlf-outputs\b12\{slug}-b12-{run}-office-hours-design.md`, and remove `docs\designs\` if it is then empty.
31. Rewrite `design-doc.md` from the `/office-hours` design doc in the fixed structure. Its premises, chosen approach and success criteria take precedence, except where they contradict a canonical document: put each such contradiction to David with a recommended resolution. Carry every section it does not cover from the draft, the Specification and Canonical Sources sections always. Never touch `design-doc-first-concept.md`.
32. Record on the receipt that the spec review of `/office-hours` is replaced by `mb-sentinel-review` (item 35).

## 8. Check and approval

33. Check `design-doc.md` against tests DC-01 and DC-02. Record each result in `pdlf-outputs\b12\{slug}-b12-{run}-checks.xml`, naming the section that shows it. On a failure: correct the design doc with David and check again.
34. Present `design-doc.md` to David and ask for his approval. On a correction: make it, then return to item 33.
35. Run `mb-sentinel-review` for Step 12 at Medium scrutiny on `design-doc.md`. On Flag or Escalate: stop and present it to David. Check the review's `triage_findings` row exists.
36. Run `gitleaks` on the project library's working tree (test PR-06) and save its report as `pdlf-outputs\b12\{slug}-b12-{run}-gitleaks.json`. A secret found: remove it, then run again. Record PR-06 in the checks file.

## 9. The end

37. Copy `design-doc-first-concept.md`, `design-doc.md` and, if it exists, `reference-platform-research.md` into `pdlf-outputs\b12\` under the names in the configuration, and copy `design-doc.md` over the GStack copy of the design doc ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.7). Check every expected file exists. If one is missing: stop and raise a deviation.
38. Complete the Step 12 `steps` row with the ledger values in the configuration, and write the Full BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), with David's approval of the design doc. When `/office-hours` did not run, set `synthesized = true`.
39. Explain what was done and why, present the Step Receipt, stop, and ask David to run `/mb-close-out`.
