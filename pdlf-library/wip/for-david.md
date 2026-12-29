---
title: "for-david"
updated: "2026-12-26"
doc-id: "mb-b7b6ec0e"
type: record
aliases: ["mb-b7b6ec0e"]
---
# What only David can do

- The parts stand in the order they are needed. Do them from top to bottom.
- Parts 1 to 4 are done. Parts 5, 6 and 7 are to do.
- Part 8 is for later. Nothing in part 8 needs doing now.
- Nothing in parts 1 to 7 costs money.

## 1. Install Docker and two browser helpers

**Done on 2026-12-25.** Nothing more to do here.

**Why:** PDLF tests each release inside Docker, a free program that runs software in a sealed box. The two browser helpers let the tests use Firefox and Safari's engine.
**When:** before building session B5. About 10 minutes.

1. Open the WSL terminal.
2. Paste this command. It asks for the WSL password.

```bash
cd ~ && sudo apt-get update && sudo apt-get install -y docker.io docker-buildx && sudo usermod -aG docker "$USER"
```

3. When it has finished, paste this command.

```bash
cd ~ && sudo env "PATH=$PATH" npx -y playwright install-deps firefox webkit
```

4. Wait until no Claude session is working. Then close the Claude app and every WSL terminal.
5. Open Windows PowerShell and paste this command. It restarts WSL, so that Docker may be used.

```powershell
wsl --shutdown
```

6. Open the WSL terminal again and paste this command.

```bash
cd ~ && docker run --rm hello-world
```

7. **Success:** the text says "Hello from Docker!". Open the Claude app again.
8. If the text says anything else, copy it to Claude.

## 2. Let the ledger accept the new steps

**Done on 2026-12-26.** The ledger accepts every new step; its 10 records are unchanged in number.

**Why:** the ledger is PDLF's record of every run. It refuses a security finding from Steps 40B, 42 and 47 to 52, because those numbers are not on its list. This command adds them. It removes nothing.
**When:** any time before the last session, B28. About 2 minutes.

1. Open the WSL terminal or Windows PowerShell. This command works in both.
2. Paste this command. It asks for no password: it reads the saved one by itself.

```bash
wsl.exe bash /mnt/c/pdlf/pdlf-library/wip/ledger-new-steps.sh
```

3. **Success:** the last line is `LEDGER UPDATED`.
4. If an error appears, nothing was changed. Copy the error to Claude.

## 3. Help building session B4 once

**Done on 2026-12-25.** Nothing more to do here.

**Why:** B4 builds a small practice app and tests the sign-in on it. The practice app needs its own keys, and no Claude session may write or see keys.
**When:** when session B4 asks. About 2 minutes.

1. Open the WSL terminal and paste this command.

```bash
bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh /mnt/c/temp/pdlf-fixture/app init
```

2. Tell session B4: "keys made".
3. While B4 and B5 work, the app asks for permission to run a command outside the sandbox, or to download a test tool. Approve these requests in B4 and B5. Each request says what it is for.

## 4. Put the new AGENTS.md in place

**Done on 2026-12-26.** Nothing more to do here.

## 5. The second commit

**Done on 2026-12-26.** Nothing more to do here.

**Why:** it saves the finished PDLF in Git. The first commit, before session B27, is done.
**When:** now, once no Claude session is writing. About 5 minutes.

1. Open the WSL terminal and paste this command.

```bash
cd ~ && bash /mnt/c/mybizz/scripts/commit-all.sh "PDLF rebuild: finished and proved"
```

2. **Success:** the summary at the end shows no failure.

## 6. The gate password

**Done on 2026-12-26.** Nothing more to do here.

**Why:** you pass each gate with a password of your own, the `pdlf_developer` password. No Claude session can see it. This checks that you have it.
**When:** before the first product reaches its first gate, Step 16. About 3 minutes.

1. Look in your password manager for the password `pdlf_developer`.
2. Open the WSL terminal and paste this command. It changes nothing.

```bash
cd /mnt/c/mybizz/scripts && bash pdlf-gate.sh --check
```

3. It asks for the `pdlf_developer` password. Type the password and press Enter. Nothing shows while you type.
4. **Success:** the text says `ledger answers`. You are finished; skip steps 5 to 9.

Only if you do not have the password, or the text says `ledger does not answer`:

5. Make a new password in your password manager and save it there under the name `pdlf_developer`.
6. In the WSL terminal, paste this command. It signs in by itself with the saved password of the ledger's main user, so you never type that one.

```bash
wsl.exe bash /mnt/c/pdlf/pdlf-library/wip/new-gate-password.sh
```

7. It asks for the new password twice. Type it both times. Nothing shows while you type.
8. Do steps 2 and 3 again with the new password.
9. **Success:** the text says `ledger answers`. If it says anything else, copy the text to Claude, but never the password.

## 7. Make six empty folders in each project

**Done on 2026-12-26.** Nothing more to do here.

**Why:** Step 11 checks that every project library has a folder for each PDLF step. The six folders of the new Steps 47 to 52 are missing in all five projects, and only you make project folders.
**When:** any time before the first product enters PDLF. About 1 minute.

1. Open the WSL terminal and paste this command.

```bash
for s in mb-1-fda mb-2-subs mb-3-cs mb-4-ecom mb-5-mgmt; do mkdir -pv /mnt/c/dev/dev-$s/$s-project-library/pdlf-outputs/g{47,48,49,50,51,52}; done
```

2. **Success:** the command lists 30 new folders.

## 8. Later, when a product runs through PDLF

Nothing here needs doing now. The step gives the exact instructions when its time comes.

| When | What | Cost |
|---|---|---|
| Mgmt's Step 11 | Create one empty GitHub repository, `mb-5-mgmt-deploy` | None |
| Mgmt's Step 41 | Apply to Paddle for approval, because the approval takes time | None |
| Mgmt's Step 49 | Open the database service at Ubicloud | £116.22 a month in the budget |
| Mgmt's Step 49 | Keep the private backup key in the password manager | None |
| Each product's Step 50 | Open the product's Hetzner project and order its first server | £69.96 a month in the budget |
| First product's Step 51 | Buy one low-cost test domain, and open two free Cloudflare accounts | The price is named before the purchase |
| Before Mybizz opens for sale | Approve the price of the outside security test. The budget has no line for this test yet | The price is named before the order |

## 9. Five points Claude settled

David's rule is that every recommendation is approved. These five touch how David works or what the public can see, so they are named here. Say so if one is wrong.

1. When a new feature starts, Step 12 asks David which products will use the feature.
2. David makes his own accounts on the test copy of each app, one for each role, when its sign-in is ready. Claude's test accounts are separate and are always removed.
3. Once Mgmt is live, new versions of Mgmt are tested only on this computer, because a test must never touch the real clients' records.
4. When a release is signed, the signing service writes the names of the repository, the workflow and the version in a public log. The log holds no code and no secret. In return there is no signing key to keep or lose. Nothing is signed before the first release.
5. A product's Claude session can write only in that product's own folder. That protection stays. When a step must change a shared document, such as a shared screen, Claude prepares the file, David approves the change, and David runs one copy command that Claude gives.
