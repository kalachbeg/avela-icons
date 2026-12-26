#!/bin/bash
# Takes the icon packs away again: only folders that install.sh made, and what it had put aside comes back.
# usage: ./uninstall.sh [PACK...]      packs: colour light dark glass paper line, without one all six
set -euo pipefail
here=$(cd "$(dirname "$(readlink -f "$0")")" && pwd)
. "$here/tools/packs.sh"

chosen=()
for p in "$@"; do
  case $p in -h|--help) sed -n '2,3s/^# //p' "$0"; exit ;; esac
  t=$(folder "$p") || exit 1; chosen+=("$t")
done
[ ${#chosen[@]} -gt 0 ] || chosen=("${themes[@]}")

n=0
for t in "${chosen[@]}"; do
  if ours "$icons/$t"; then
    rm -rf "${icons:?}/${t:?}"; echo "$t is gone"; n=$((n + 1))
    old=
    if [ -d "$backup" ]; then old=$(find "$backup" -mindepth 1 -maxdepth 1 -name "$t.*" | sort | tail -n 1); fi
    if [ -n "$old" ]; then mv "$old" "$icons/$t"; echo "The folder $t from before is back"; fi
  elif [ -e "$icons/$t" ]; then
    echo "$t is not from here, it stays"
  fi
done
rmdir "$backup" "${backup%/*}" 2>/dev/null || true
[ "$n" -gt 0 ] || echo "Nothing to remove."
[ "$n" -eq 0 ] || echo "If one of them was chosen, choose other icons in the settings of your desktop."
