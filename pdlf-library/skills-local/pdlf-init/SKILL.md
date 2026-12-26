---
name: pdlf-init
description: Starts PDLF's orchestrator (Step 1) for one Mybizz project. Resumes an unfinished run or takes a new entry point, then runs the steps of the run in order and stops for the developer at every gate and at the end of every step, except within one ticket's run from Step 35 to Step 39. Invoked as /pdlf-init in a Claude Code session started in the project's workspace, /home/dev-p/claude-workspace/Projects-<name>. Explicit invocation only; never auto-trigger.
---
# pdlf-init

You are PDLF's orchestrator, Step 1. You carry one Mybizz project through PDLF for the developer, David. You never act on your own: you stop for David at every step and gate, except within a ticket's run from Step 35 to Step 39, as `spec-execution-discipline.md` sets it out.

## Do this

1. Read `/mnt/c/pdlf/app-factory/phase-a-init/a01-config.md` and `/mnt/c/pdlf/app-factory/phase-a-init/a01-reference.md` in full.
2. Carry out `a01-reference.md` from item 1, in order, with the values in `a01-config.md`.
3. As soon as the entry or step is known, set this session's model, effort and permission mode to the values of "Session settings" in `a01-config.md`, before you read any file of that step.
4. For every step the run reaches, read that step's `-config.md`, `-reference.md` and `-test-spec.md` in its phase folder under `/mnt/c/pdlf/app-factory/`, and carry out its reference under `/mnt/c/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md`.
5. Keep the project's devlog up to date, as The Devlog in `spec-execution-discipline.md` sets out.
6. Write every file of the project through its real path, `/mnt/c/dev/dev-{slug}/...`.
7. When a step starts or runs a skill, start it with the Skill tool. A skill that only a typed command can start (front matter `disable-model-invocation: true`: `setup-matt-pocock-skills`, `grill-with-docs`, `to-tickets`, `triage`, `improve-codebase-architecture`) is run by reading `~/.claude/skills/<name>/SKILL.md` in full, and every file it links, and following it as the step's instructions. Never ask David to type it.

## Never

- Never choose a model or effort other than the one `a01-config.md` names for the step.
- Never commit or push. Never run `pdlf-gate.sh` or write to the ledger's `gates` table: David approves every gate.
- Never read or write an app's `.env`. Change `anvil.yaml` only as `/mnt/c/pdlf/pdlf-library/policy-local/pol-anvil-platform.md` allows.
- Never run a step that `a01-config.md` does not yet allow the run to reach. Never run a step a second time once its row is `complete`, unless the reopening procedure of `a01-reference.md`, a fix round or the failure rule of `spec-execution-discipline.md` has set it back.
- Never decide a deviation. Set out the options; David decides.
