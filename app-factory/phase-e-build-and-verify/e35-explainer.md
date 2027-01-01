---
title: "e35-explainer"
doc-id: "mb-7febe5a3"
updated: "2027-01-01"
type: step
aliases: ["mb-7febe5a3"]
---
# Step 35 — Build Tickets: Explainer

## What it is

Step 35 builds one ticket of an application completely: the code, the screens, the connections between them, the tests, the reviews and the corrections. It runs once for every ticket, in build order, and each run is named by the ticket's number and name. The same step serves every application, every new feature and every correction.

## How it works

One Claude takes the ticket through 30 numbered activities, from top to bottom:

| Activities | What happens |
|---|---|
| 1 and 2 | The ticket's documents are checked against each other, and the access rules are confirmed |
| 3 to 6 | The server code is built test-first, then the forms, then the connections between them |
| 7 to 13 | The ticket is tested more widely, its code is tidied, the whole test suite runs, and changed packages are checked |
| 14 to 17 | The code is reviewed for faults and for security, and everything found is corrected |
| 18 to 22 | The screens are looked at and used in a real browser, as every kind of user, and their speed is measured |
| 23 to 27 | Everything found is corrected, the last checks run, and the QC inspects and locks the ticket |
| 28 to 30 | David tries the features of the whole group in the browser and approves them at one gate |

About six tickets form a group. Activities 28 to 30 are held once for the whole group. David may approve all of it or leave out a ticket, which is then corrected and offered again. At the group with the sign-in ticket he also gets the list for making his own accounts.

## Why it works this way

- **One step, one opening, one closing.** The ticket is opened, recorded, inspected and locked once.
- **The code is reviewed before the browser is opened.** The screens are then tried on code that has already been corrected.
- **One pass in the browser.** The look, the use and the speed of a screen are checked while it is open.
- **Only what changed is looked at again.** A correction is tested where it was made, and the whole suite runs once more at the end.
- **Checked by someone else.** The security review and the inspection are done by the QC, which did not build the ticket.
- **A group, not a ticket.** About six tickets that belong together give David something whole to try, and a wrong pattern is still seen before it spreads far.

## What has to happen

- David copies Anvil's package report, only when the package check runs.
- David decides what is put to him.
- David tries the work of the group in the browser and answers yes, no, or yes except a ticket.
- On yes, David runs the one gate command the agent gives him.
