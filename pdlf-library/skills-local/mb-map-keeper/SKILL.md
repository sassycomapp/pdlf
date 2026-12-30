---
name: mb-map-keeper
description: Keeps docmap.md, the map of the folders, and sysmap.md, the map of what each PDLF step uses, true to the disk. For the Librarian only.
---
# mb-map-keeper

Both maps are in `/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/`. A program builds each one from the disk. Run both without `--write` first, in one message; that changes nothing.

| Map | Program | Your part |
|---|---|---|
| `docmap.md`: where every folder is | `python3 /mnt/c/mybizz/scripts/build-docmap.py`, then with `--write` | Replace each `(new — add a description)` with what the folder or file holds, in a few words. Open it first |
| `sysmap.md`: what each PDLF step uses | `python3 /mnt/c/mybizz/scripts/build-sysmap.py`, then with `--write` | None. A wrong line is corrected in the step's configuration, its links or `skills-catalog.md`, and the map is built again |

1. Bring both level after a folder, a step, a skill or a program was added, moved or removed, and at every planned stop.
2. Run both again without `--write`. `build-sysmap.py` must say `up to date`, and `docmap.md` must hold no `(new — add a description)`.
3. A project's workspace may not write these maps. Then run both without `--write`, and give the Controller what they report, for the planned stop.

Answer with what changed in each map, one line each.
