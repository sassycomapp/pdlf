---
title: "pdlf-user-manual"
updated: "2026-12-26"
doc-id: "mb-6ea8e798"
---
# PDLF User Manual

How David runs PDLF. Claude does the work. PDLF stops whenever David must do or decide something, and says exactly what.

## 1. Before a run

### A new project (once)

1. **WSL terminal:** create the project folder and its App 1 folder:
   `mkdir -p /mnt/c/dev/dev-{slug}/{slug}-app1 && git -C /mnt/c/dev/dev-{slug}/{slug}-app1 init`
2. **Claude app:** ask Claude to make the project's workspace, `Projects-<name>`, and its settings file. Approve the write.
3. **Claude Code:** in a new session in that workspace, run the governance proof test of `claude-code-reference.md`. Every check must pass.

### An existing project

1. The workspace (`Projects-CS`, `Projects-FDA`, `Projects-Ecom`, `Projects-Subs` or `Projects-Mgmt`) already exists. Nothing to do.

### Every run

1. **Windows:** copy the whole project folder, `C:\dev\dev-{slug}\`, to `C:\backup-project-master-setup\dev-{slug}-{yyyy-mm-dd}`.

## 2. How a run starts

1. **Claude app:** open the Code tab. Start a new session in the project's workspace.
2. Type `/pdlf-init`.
3. If a run is unfinished, Claude offers to continue it. Choose it.
4. Otherwise, choose one:

| What you want | Choose |
|---|---|
| A new app with no material yet | 02 |
| A new app with material already in its project library | 03 |
| A new feature in the app | 04 |
| A change or a fault in the app | 05 |
| Release App 1 into App 2 | 06 |
| Make App 3, the app each client runs | 07 |
| Make Mgmt, Mybizz's own management app | 08 |
| A new feature in Mgmt | 09 |
| A change or a fault in Mgmt | 10 |

5. **Claude app:** Claude sets the model, the effort and the accept-edits mode for the step. Where the app shows a card for this, approve it.
6. Answer Claude's questions. For a new project it asks the project's name.

To see where every step stands, open `planned-work\devlog.md` in the project library. Claude keeps it up to date; never edit it.

## 3. How a step goes

1. Claude works through the whole step and stops at its end.
2. It tells you what it did, in plain words.
3. **Claude Code:** type `/mb-close-out`.
4. **WSL terminal:** run the commit command that close-out gives. Only you commit.
5. **Claude app:** close the session. Start a new one for the next step, and type `/pdlf-init`.

Claude also stops inside a step when:

- a check still fails after one try at fixing it;
- two approved documents disagree;
- something needs your decision, such as a new table, screen or a change in what the app does;
- it cannot do the step as written;
- you must do something yourself (a command, a website, or the Anvil editor);
- it has prepared a file outside the project's own folder, such as a shared screen. Claude cannot write there. You approve the change, then run the one copy command Claude gives;
- a gate is reached.

At each of these, Claude says what it did, what stopped it and what it needs from you.

## 4. Gates

A gate is your yes or no. Nothing goes on without it.

| Gate | At step | What you approve |
|---|---|---|
| `domain-locked` | 16 | The design of the data and the words used |
| `concept-locked` | 21 | The concept |
| `screens-approved` | 26 | The screens |
| `architecture-verified` | 34 | The skeleton of the app |
| `build-verified` | 39 | Each finished ticket |
| `production-released` | 44 | The release |
| `released` | 46 | The close of the run |

1. Claude shows you what you are approving and gives you the exact command.
2. **WSL terminal:** run it. Type the `pdlf_developer` password when asked.
3. Tell Claude to continue. Claude can never pass a gate itself.

## 5. Approving the screens (Step 26)

1. Claude shows you one feature at a time, as a short plain list.
2. For each screen: what it is for, who may use it, and what the design review changed.
3. Answer for each feature. Claude has already decided the small design points, and shows them in the list.
4. You see each real screen later, in Anvil, while it is built.

## 6. Building one ticket

A ticket is one small piece of the app. One ticket runs in one session, with two stops and then the gate. Claude gives you a numbered list at each.

### Stop 1: the ticket is built

1. **Anvil and WSL terminal:** commit the app, as the list says.
2. **Anvil:** look at each form named in the list. Answer **right** or **change** for each one. The form does nothing yet: judge how it looks.
3. If any is **change**, stop there. Claude corrects the form and shows it again.
4. When all are right, give Anvil's agent the wiring task from the list.
5. Run `/review-commit`, then pull, as the list says.

### Stop 2: the ticket is tested

1. Make the one commit the list gives. It covers everything since Stop 1.
2. Sometimes, when a package changed, you also copy Anvil's security report to Claude.

### The reviews and the fix round

Claude reviews the ticket with helpers. If something must be fixed, it is fixed in one round, with one commit from you.

### The gate

1. Claude lists what was fixed, what was declined, anything added, and what to try.
2. Open again any form marked **see again**.
3. Try the feature in the browser.
4. Say yes or no. On yes, run the gate command.
5. **Claude Code:** `/mb-close-out`, commit, and close the session. The next ticket starts in a new session.

## 7. A finished product waits

When a product is built (Step 41), it waits. It can be released only when:

- Mgmt is built and has its platform (Step 49); and
- the product's App 3 is made. Choose 07 when Claude offers it.

This waiting is normal, not a fault. The four products are built first, in number order. Mgmt is built after them. Then they are released one at a time.

## 8. The first release

Claude gives each instruction at the time. These are what it asks of you:

1. **Money and accounts.** Approve and pay for Mybizz's database service and the product's server. Claude names each price first. Open the product's Hetzner project and make its key.
2. **GitHub.** Put the report token Mgmt makes into `{slug}-deploy`. Make the commit that copies the release into App 2.
3. **Mgmt.** Press **Add server**. Create the test client and name it.
4. **Test client.** Register the test Owner's second sign-in step. Make the demo app in Anvil.
5. **Releases.** Paste the release notes into Mgmt and press the buttons the list names. This includes a rehearsal release that you then roll back.
6. **Launch checks.** Do the restore and recovery drills in Mgmt and Ubicloud. Type the backup private key into Mgmt only.
7. **The gate.** Say yes or no to the release at Step 44. Then start the rollout in Mgmt.
8. **First product only.** Buy one cheap test domain and open two free Cloudflare accounts.

Before Mybizz opens for sale, after the fourth product:

- approve the price of the outside security test;
- move Paddle from its test mode to live, and make one real payment and refund it;
- open each product's registration when you want to sell. Only you open it.

## 9. A fault or a new feature

1. The app must be built (Step 41 complete). Only one run of an app can be active at a time.
2. Start a session and type `/pdlf-init`. Choose 05 (or 10 for Mgmt) for a change or fault, 04 (or 09) for a new feature.
3. Say in your own words what is wrong or wanted.
4. Claude decides with you whether it is a fault or a feature:
   - A **fault** needs no new table, screen or change in what the app does. Claude writes one ticket and goes straight to building it.
   - Anything else is a **feature**. It is designed first, from Step 12.
5. It then goes through the ticket and release as above.

## 10. If something goes wrong

1. **A block headed `FLAG`:** something failed. Copy the block into a new Claude session in PDLF. It fixes the fault in PDLF. Then tell the run's session to carry on. Never let it carry on past a flag on its own.
2. **A deviation request:** Claude cannot do a step as written. It gives options. You choose. Ask Claude which it recommends.
3. **An approval box:** the Claude app asks before a command reaches outside. Approve only if Claude said why.
4. **Anvil shows the app out of step with GitHub:** choose **Merge changes**. Never choose **Discard the remote changes**, because work from your computer would be lost.

## 11. Start a project again

1. Type `/pdlf-init` and say the project starts again as a new run.
2. Claude shows every earlier run and asks you to confirm. Nothing is deleted: the earlier runs are renamed as retired.
3. Choose 03.

## 12. Never

- Never start a PDLF session anywhere but the project's workspace.
- Never start a run from `/mnt/c/pdlf`. PDLF is only read during a run.
- Never let Claude write `.env`, or change `anvil.yaml` beyond what [[[pdlf:pdlf-library/policy-local/pol-anvil-platform|Policy: Anvil Platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) allows.
- Never start a run without the backup.
- Never run `commit-all.sh` while Claude is working.
