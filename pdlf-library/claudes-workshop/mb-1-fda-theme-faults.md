---
title: "mb-1-fda-theme-faults"
doc-id: "mb-75ac652b"
updated: "2027-01-02"
type: system
tags: ["PDLF"]
aliases: ["mb-75ac652b"]
---
# Mybizz-FDA: theme faults found by the design review

Every correction that the design review of Step 23 asks of `m3-custom-theme`. Source: `mb-1-fda-project-library/pdlf-outputs/c23/mb-1-fda-c23-app1-design-review.md` and `mb-1-fda-c23-app1-design-review-f-001-as-written.md`, where each number has its full text.

## Corrected and published (8)

| Review number | Fault | Correction in the theme |
|---|---|---|
| f-010-10 | Icon-only buttons have no name for screen readers | `label` on `IconButton`, `ToggleIconButton`, `IconButtonMenu` and `AvatarMenu` |
| f-010-30 | The rail's button has an English name in every language | `expand_label` and `collapse_label` on `NavigationRailLayout` |
| f-010-11 | Buttons are 40 px high with no larger touch area | 48 px touch area on `Button` and the icon buttons |
| f-010-9 | The menu button and drawer on narrow screens cannot be used by keyboard | A real 48 px button named by `menu_label`; the open drawer holds the focus, closes on Escape or on a click on a link, and scrolls when it is long |
| f-010-12 | An empty drawer takes 360 px | An empty navigation slot shows no drawer, no rail and no menu button |
| f-010-35 | The top app bar is hidden on wide windows | The bar shows at every width; with nothing in it and no menu button it takes no room |
| f-010-1 | Navigation labels are cut | Labels wrap in the rail and in the drawer |
| f-006-4 | Long menu rows are cut | Menu rows wrap |

The account menu (`AvatarMenu`) also opens with Enter and Space, which the review did not find.

## Corrected, not yet saved or published (15)

Tried in a browser on a copy of the theme on 2 January 2027: 88 new checks, 69 earlier checks and the demo page at two widths, all passed.

| Review number | Correction | Needed by |
|---|---|---|
| f-006-5 | Menu roles, and focus on the highlighted row | Every menu and drop-down |
| f-006-8 | Escape hides a tooltip, and it stays under the pointer | Every screen with a tooltip |
| f-006-10 | `Switch` takes a `label` | Tooltips switch |
| f-006-11 | 48 px touch area on `Switch` | Tooltips switch |
| f-006-13 | Role `app-bar-label` hides a word on a phone | Tooltips switch |
| f-006-2 | `MenuItem` takes `keep_open` | Help menu |
| f-006-6 | Rich tooltip by keyboard and by long press | Every form with a help video |
| f-006-18 | A `Dialog` grows to 640 px | Video player |
| f-010-13 | Role `footer-links` | Customer layout |
| f-010-23 | `Button` and `Link` take `sample` | Theme tab |
| f-010-24 | `Card` takes `palette`; role `palette-swatch` | Theme tab |
| f-010-26 | Role `items-wrap` | Theme tab |
| f-031-41 | `InteractiveCard` works by keyboard | Choice of a service, public booking page |
| f-001-14 | `Text` takes `live` | Every form with a result or error text |
| f-001-44 | `DatePicker` and full-screen `Dialog` in the page's language | Date pickers and full-screen dialogs |

## Links

- **Uses:** [[[pdlf:pdlf-library/claudes-workshop/mb-1-fda-build-plan]]](C:/pdlf/pdlf-library/claudes-workshop/mb-1-fda-build-plan.md) (the build plan, part A).
- **Topics:** PDLF.
