#!/usr/bin/env bash
# Puts the corrected pdlf-task.py and pdlf-devlog.py in place, so that the step progress log and the devlog know a group of
# tickets. Run by the developer, never by an agent:
#   bash /mnt/c/pdlf/pdlf-library/claudes-workshop/group-views/install-group-views.sh
# Both are checked before either is written. A program that is neither the one the correction was made from, nor the corrected
# one, is left as it is. Safe to run again.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCRIPTS="${SCRIPTS:-/mnt/c/mybizz/scripts}"
NAMES=(pdlf-task.py pdlf-devlog.py)
declare -A OLD=(
  [pdlf-task.py]=feaa4cb4e70cdc65748888c313631f888fe70366b720afdb40d6a669be5e121f
  [pdlf-devlog.py]=ae32d2f2051159d7fccc2f59d9a60c86ce0719c853b8ae9e21f2073b2a4ed00a)
declare -A NEW=(
  [pdlf-task.py]=98d40b7dcf83dc57be89e0bec40cdcce8fcaf0d2e4dae23a76d736845667db34
  [pdlf-devlog.py]=466328bf43e46b91f2df4bb1f7a75c106339978ae32d2e65335eceb2c7940007)
sum() { sha256sum "$1" 2>/dev/null | cut -d' ' -f1; }

for name in "${NAMES[@]}"; do
  [ "$(sum "$HERE/$name")" = "${NEW[$name]}" ] || { echo "STOP: the corrected $name is not the one that was tested. Nothing was changed. Paste this to Claude."; exit 1; }
  now="$(sum "$SCRIPTS/$name")"
  [ "$now" = "${OLD[$name]}" ] || [ "$now" = "${NEW[$name]}" ] || { echo "STOP: the installed $name was changed since the correction was made. Nothing was changed. Paste this to Claude."; exit 1; }
done

KEEP="$(mktemp -d)" && cp "${NAMES[@]/#/$SCRIPTS/}" "$KEEP/" || { echo "STOP: the old programs could not be kept. Nothing was changed. Paste this to Claude."; exit 1; }
for name in "${NAMES[@]}"; do
  if cp "$HERE/$name" "$SCRIPTS/$name" && [ "$(sum "$SCRIPTS/$name")" = "${NEW[$name]}" ]; then
    echo "   in place  $name"
  else
    for old in "${NAMES[@]}"; do cp "$KEEP/$old" "$SCRIPTS/$old"; done
    echo "   FAILED    $name. The old programs were put back. Paste this to Claude."; exit 1
  fi
done
rm -r "$KEEP"
echo "ALL IN PLACE"
