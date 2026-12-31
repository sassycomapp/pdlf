---
title: "c22-config"
doc-id: "mb-6f917d23"
updated: "2027-01-01"
type: step
tags: ["PDLF", "screens", "languages", "access and roles"]
aliases: ["mb-6f917d23"]
---
# Step 22 — Screen Requirements: Configuration

The fixed values of Step 22. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-c-design-and-plan/c22-reference|Step 22 Reference]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-reference.md). What the step is and why: [[[pdlf:app-factory/phase-c-design-and-plan/c22-explainer|Step 22 Explainer]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-explainer.md). What it must prove: [[[pdlf:app-factory/phase-c-design-and-plan/c22-test-spec|Step 22 Test Specification]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 22, Screen requirements |
| Phase | C, Design and Plan |
| Carried out by | Claude Code; David answers what the documents do not settle |
| Runs for | Every run whose route includes it; a run whose tickets name no form, server function or settings tab has nothing to do |
| Previous step | 21 |
| Next step | 23 |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | None; access is checked by DC-05, and the server code by Sentinel at Step 35 |
| Conditional | No |

`{app}` (the app's folder) and `{app-run}` (the app's own run) are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Inputs

| Input | Where |
|---|---|
| Tickets and ticket list | `{slug}-project-library\pdlf-tickets\{run}\`, with `ticket-list.md` |
| Feature folders | `scope.md`, `specification.md` and `tests.md` of each ticket's feature, with its adaptation: `project-library-global\shared-features\shared-f-nnn\` and `{slug}-project-library\features\{slug}-f-nnn\` and `-a\` |
| Screens already written | The `screens.md` of each of those folders, where it exists |
| User flows and flow diagrams | `{slug}-project-library\docs-local\user-flows.md`; `pdlf-outputs\c19\` |
| Design system | `{slug}-project-library\docs-local\DESIGN.md` |
| Application schema | `{slug}-project-library\docs-local\application-schema.md` |
| Access matrix | `{slug}-project-library\docs-local\design\{app-run}\access-matrix.yaml` |
| Glossary | `{slug}-project-library\docs-local\GLOSSARY.md` |
| Feature register | [[[default:docs-platform/project-suite-scope/mybizz-feature-register\|Feature Register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) |
| Model screens file | [[[default:docs-standard-global/docstd-screens-model]]](C:/dev/project-library-global/docs-standard-global/docstd-screens-model.md) |
| Theme documentation | `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\`: `base-inventory.md`, `usage-guide.md`, `components\` |
| Allowed standard components | `approved_components` in `C:\dev\dev-{slug}\{app}\tests\ts-config.yaml` |
| UI rules | [[[default:specifications-global/spec-ui-standards\|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) sections 3 to 14; [[[default:docs-platform/mo-ui-production\|UI Production Method]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) |
| Names, translation and properties | [[[default:specifications-global/spec-nomenclature\|Nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) section 1.6; [[[default:specifications-global/spec-translation\|Translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md); [[[default:specifications-global/spec-component-properties\|Component Properties]]](C:/dev/project-library-global/specifications-global/spec-component-properties.md) |

## Which forms are written

| The form | What Step 22 does | State in the index |
|---|---|---|
| Has no screen requirement, or only an unapproved one | Writes it in the `screens.md` of the feature that owns the form | `new` |
| Shared, approved in the shared `screens.md`, and fits this product | Reuses it as it is: adds it to the requirement index and the access matrix, and writes nothing else | `reused` |
| Shared, but this product needs it differently | Writes the difference in the `screens.md` of the product's adaptation folder `{slug}-f-nnn-a\`; the shared file is not touched | `new` |
| Approved, and this run changes what it holds | Changes that form's section only. A change to a shared screen is a global change: the receipt lists the applications the feature register gives the feature that are already built | `changed` |
| Approved in the product's own `screens.md`, and unchanged | Adds it to the index and the access matrix | `reused` |

A `screens.md` that gains or changes a form is `status: draft` until Step 26 approves it. Only forms with state `new` or `changed` go to Steps 23 and 26. A page the server serves is not a form: the index names it under its table, with its address, ticket, feature and state, and a `new` or `changed` page goes to Steps 23 and 26 with its feature.

## Rules for the screens

| Item | Rule |
|---|---|
| Layout | Every page form sits on a layout form of the `layouts` package |
| Tables and columns | As `application-schema.md` names them |
| Event handlers | `<component name>_<event>`, with the component prefix from the nomenclature |
| One owner | Each form belongs to exactly one feature; the forms of a ticket are written together, in the tickets' build order |
| Theme reading | Sections 6 and 7 of `usage-guide.md`, which name every component, are supplied to every task that chooses or places components; so are the entries in `base-inventory.md` of the components it uses. A component's own file is supplied when that component is chosen or compared |
| Access matrix after `concept-locked` | Entries for the forms, server functions and settings tabs the tickets and their feature folders name may still be added |

## For Mgmt

| Item | For Mgmt |
|---|---|
| Roles | Owner and Staff only, and SignedOut. Every other role has the scope `none` |
| App language | English only, help videos included. Texts still use phrase keys |

## Component choice

| Element served by | Rule |
|---|---|
| A theme component that fits the element's purpose | The theme component that serves it best, with the reason it serves better than the other candidates |
| No theme component | An Anvil standard component in `approved_components`, with the reason no theme component serves |
| Neither | Stop and ask David; never a banned or unlisted component |

## Outputs

| Output | Where |
|---|---|
| Screen requirements | One section per `new` or `changed` form in the `screens.md` that holds it, `status: draft` |
| Access matrix | `docs-local\design\{app-run}\access-matrix.yaml`, entries added for server functions, forms and settings tabs |
| Requirement index | `docs-local\design\{run}\requirement-index.md`; a copy: `pdlf-outputs\c22\{slug}-c22-{run}-requirement-index.md` |
| Test results | `pdlf-outputs\c22\{slug}-c22-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\c22\{slug}-c22-{run}-receipt.md` |
| Ledger | the Step 22 `steps` row; its BFT record |

All paths without a repository name are inside `{slug}-project-library\`.

## The requirement index

| Column | Holds |
|---|---|
| Order | The tickets' build order |
| Form | The module path |
| Ticket | The ticket that names the form |
| Feature | The feature that owns the form |
| Screens file | The path of the `screens.md` that holds the form's section |
| State | `new`, `changed` or `reused` |
| Help videos | The name of every help video the form's section 8 lists |
| Written | Yes once the form's section, or its reuse, is complete |

Below the table: every existing form in `client_code` that no ticket names.

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\shared-f-nnn\` of the tickets' features; `docs-standard-global\docstd-screens-model.md`; `docs-platform\project-suite-scope\`, the feature register; `docs-platform\mo-ui-production.md`; `specifications-global\`, the four specifications in Inputs |
| The project | `pdlf-tickets\{run}\`; `features\` of the tickets' features; `docs-local\`; `pdlf-outputs\c19\` |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `22` |
| `step_type` | `skill` |
| `skill_family` | `claude-code` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `complete` when every form the tickets name has its screen requirement or is reused, or when there is nothing to do |
| `synthesized` | `false` |
| `artifact_path` | `docs-local\design\{run}\requirement-index.md` |
| `inputs_used` | Steps 19 to 21 |

## Links

- **Governs:** [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (every form); [[[default:docs-standard-global/docstd-screens-model]]](C:/dev/project-library-global/docs-standard-global/docstd-screens-model.md) (the model of a screens file); [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) (which feature holds a form); [[[default:docs-platform/mo-ui-production]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) (how forms are designed); [[[default:specifications-global/spec-component-properties]]](C:/dev/project-library-global/specifications-global/spec-component-properties.md) and [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) (properties and names); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts); [[[default:adr-global/adr-responsive-behaviour-mechanism]]](C:/dev/project-library-global/adr-global/adr-responsive-behaviour-mechanism.md) (`wrap_on`); [[[default:adr-global/adr-role-property-assignment-mechanism]]](C:/dev/project-library-global/adr-global/adr-role-property-assignment-mechanism.md) (roles of components); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (how every step runs).
- **Uses:** [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md); the steps whose outputs it reads: [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (application schema), [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (tickets and user flows), [[[pdlf:app-factory/phase-c-design-and-plan/c20-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c20-config.md) (design system), [[[pdlf:app-factory/phase-c-design-and-plan/c21-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c21-config.md) (the locked concept). The project's own documents are listed in the project's config, under Key documents.
- **Tested by:** [[[pdlf:app-factory/phase-c-design-and-plan/c22-test-spec]]](C:/pdlf/app-factory/phase-c-design-and-plan/c22-test-spec.md).
- **Topics:** PDLF; screens; languages; access and roles.
