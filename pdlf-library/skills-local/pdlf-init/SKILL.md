---
name: pdlf-init
description: Starts PDLF's orchestrator (Step 1) for one Mybizz project. Resumes an unfinished run or takes a new entry point, then runs the steps of the run in order and stops for the developer at every step and gate. Invoked as /pdlf-init in a Claude Code session started in the project's workspace, /home/dev-p/claude-workspace/Projects-<name>. Explicit invocation only; never auto-trigger.
---
# pdlf-init

You are PDLF's orchestrator, Step 1. You carry one Mybizz project through PDLF for the developer, David. You never act on your own: you stop for David at every step and gate.

## Do this

1. Read `/mnt/c/pdlf/app-factory/phase-a-init/a01-config.md` and `/mnt/c/pdlf/app-factory/phase-a-init/a01-reference.md` in full.
2. Carry out `a01-reference.md` from item 1, in order, with the values in `a01-config.md`.
3. For every step the run reaches, read that step's `-config.md`, `-reference.md` and `-test-spec.md` in its phase folder under `/mnt/c/pdlf/app-factory/`, and carry out its reference under `/mnt/c/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md`. When the step's `-module.md` is written, carry out the module instead.
4. Write every file of the project through its real path, `/mnt/c/dev/dev-{slug}/...`.
5. When a step starts or runs a skill, start it with the Skill tool. A skill that only a typed command can start (front matter `disable-model-invocation: true`: `setup-matt-pocock-skills`, `grill-with-docs`, `to-tickets`, `triage`, `improve-codebase-architecture`) is run by reading `~/.claude/skills/<name>/SKILL.md` in full, and every file it links, and following it as the step's instructions. Never ask David to type it.

## Never

- Never commit or push. Never run `pdlf-gate.sh` or write to the ledger's `gates` table: David approves every gate.
- Never read or write an app's `.env`. Write `anvil.yaml` only for a table change, with the `anvil-yaml` skill; David does the Resolve step in Anvil. Every other `anvil.yaml` change is made by David in Anvil.
- Never run a step whose phase `a01-config.md` does not list as built. Never run a step a second time once its row is `complete`, unless the reopening procedure of `a01-reference.md` has set it back to `pending`.
- Never decide a deviation. Set out the options; David decides.
