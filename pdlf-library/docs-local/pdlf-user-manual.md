---
title: "pdlf-user-manual"
updated: "2026-12-25"
doc-id: "mb-6ea8e798"
---
# PDLF User Manual

How to operate PDLF, step by step. Each step says where it happens: **WSL terminal**, **Claude Code** (the session that runs PDLF) or **Claude** (the separate Claude session that advises David).

## 1. Before a run

### A new project (once)

1. **WSL terminal:** create the project folder and its App 1 folder, and make App 1 a Git repository:
   `mkdir -p /mnt/c/dev/dev-{slug}/{slug}-app1 && git -C /mnt/c/dev/dev-{slug}/{slug}-app1 init`
2. **Claude:** ask for the project's Claude Code workspace, `/home/dev-p/claude-workspace/Projects-<name>`, and its settings file. Claude writes the file; approve the write in the Claude app.
3. **Claude Code:** in a new session started in the workspace, run the governance proof test of `claude-code-reference.md`. Every check must pass.

### An existing project

1. The project's workspace, `Projects-CS`, `Projects-FDA`, `Projects-Ecom`, `Projects-Subs` or `Projects-Mgmt`, already exists with its settings. Nothing to do.

### Every run

1. **Windows:** back up the whole project folder, `C:\dev\dev-{slug}\`, to `C:\backup-project-master-setup\dev-{slug}-{yyyy-mm-dd}`.

## 2. Start a session

1. **Claude app:** open the Code tab and start a new session in the project's workspace, `/home/dev-p/claude-workspace/Projects-<name>`.
2. **Claude Code:** type `/pdlf-init`

## 3. Start or continue a run

1. If the project has an unfinished run, the orchestrator offers to continue it where it stopped. Choose it to continue.
2. Otherwise, choose one entry point:

| Your situation | Entry |
|---|---|
| A new project with no material yet | 02 |
| A project with existing material in its project library, never run through PDLF or starting again | 03 |
| A new feature in App 1 | 04 |
| A change to App 1 | 05 |
| Release App 1 into App 2 | 06 |
| Create App 3, the client template | 07 |
| Create Mgmt, the management app (project `mb-5-mgmt`) | 08 |
| A new feature in App 3 or App 5 | 09 |
| A change to App 3 or App 5 | 10 |

3. Answer the orchestrator's questions. For 02, 03 and Mgmt's first entry it asks the project's name and the mode (`full` or `test`).

### Start a project again

1. **Claude Code:** type `/pdlf-init` and say the project starts again as a new run.
2. The agent shows every earlier run and asks you to confirm. Nothing is deleted: the earlier runs are renamed as retired.
3. Choose entry 03.

## 4. During the run

1. The agent stops at the end of every section with a three-line report, and at the end of every step. Paste each report to Claude, and paste Claude's reply back to the agent.
2. **A gate:** the agent stops and asks you to approve it. Approve it yourself:
   **WSL terminal:** `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} {gate} {run}`
   Type the `pdlf_developer` password when asked. Then tell the agent to continue. The agent can never approve a gate.
3. **A deviation:** the agent sets out options. You decide. Ask Claude for the recommended option if unsure.
4. **Your own actions.** The agent gives exact instructions; you carry them out, then tell it you are done:
   - create an app in Anvil and connect it to GitHub as `{slug}-app{n}`;
   - in the App 3 run, create the GitHub repository `{slug}-deploy` on GitHub, never in Anvil;
   - switch on the app's Users service and add its `role` column;
   - set App 1's web address, `{slug}-app1.mybizz.live`, or Mgmt's, `mb-5-mgmt.mybizz.live`, in Anvil and Cloudflare;
   - write the app's `.env` with the command the agent gives;
   - send an app change to Anvil with the command the agent gives;
   - click **Resolve** in Anvil after the agent changes a table in `anvil.yaml`.
5. **An approval box:** if the agent needs to read a web page, the Claude app shows an approval box; writes outside the project are refused. Approve only if the agent has said why; otherwise deny and ask Claude.
6. **A flag:** when something fails, the agent stops with a block headed `FLAG`. Paste it to Claude, do what Claude gives you, and paste Claude's instruction back to the agent. Never let the agent carry on past a flag on its own. The fault is fixed in PDLF, and the run continues from the item that failed.
7. **Anvil shows the app out of sync with GitHub:** in the pop-up, choose **Merge changes**. Never choose **Discard the remote changes**: it overwrites GitHub with the editor's copy, and the work committed from the PC is lost from GitHub.

## 5. End a session

1. **Claude Code:** run `/mb-close-out`.
2. **WSL terminal:** once the agent has finished, run the commit command close-out gives. Only you commit; the agent never does.
3. **Claude app:** close the session. The next step starts in a new session (section 2), and the orchestrator resumes the run from the ledger.

## 6. Never

- Never start a PDLF session anywhere but the project's workspace.
- Never start a run from `/mnt/c/pdlf`. PDLF is only read during a run.
- Never let the agent write `.env`, or change `anvil.yaml` other than a table or the sign-in settings.
- Never start a run without the backup.
- Never run `commit-all.sh` while the agent is working.
