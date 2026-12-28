#!/bin/bash
# Makes the six themes anew from a checkout of avela-shell, so that both always hold the same icons.
# usage: tools/update-from-shell.sh <folder of avela-shell>      needs ImageMagick 7, Python with Pillow
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd); shell=$(cd "${1:?usage: update-from-shell.sh <folder of avela-shell>}" && pwd)
[ -f "$shell/icons/build.py" ] && [ -f "$shell/color/avela-color" ] || { echo "$shell is not a checkout of avela-shell" >&2; exit 1; }
t=$(mktemp -d "$here/.build.XXXXXX"); trap 'rm -rf "${t:?}"' EXIT
mkdir "$t/home" "$t/none" "$t/themes"
from=$(git -C "$shell" log -1 --format=%H); git -C "$shell" archive "$from" icons color | tar -x -C "$t"      # what is committed, not what somebody is still working on
# folders and files as large as they are drawn
sed -i 's/STYLE=128/STYLE=192/' "$t/icons/packs.py"; grep -q 'STYLE=192' "$t/icons/packs.py" || { echo "packs.py has changed: look for STYLE" >&2; exit 1; }
export HOME="$t/home" XDG_DATA_HOME="$t/home/.local/share" XDG_CONFIG_HOME="$t/home/.config" XDG_STATE_HOME="$t/home/.local/state" XDG_CACHE_HOME="$t/home/.cache" XDG_DATA_DIRS="$t/none" XDG_RUNTIME_DIR="$t/none"
export AVELA_NO_APPLY=1 PYTHONDONTWRITEBYTECODE=1 MAGICK_THREAD_LIMIT=1 OMP_NUM_THREADS=1
nice python3 "$t/icons/build.py"
python3 "$t/icons/packed.py" "$XDG_DATA_HOME/avela/icons" normal light dark clear paper line      # the shell keeps packs that are not in use in one file each
nice python3 "$here/tools/make.py" "$XDG_DATA_HOME" "$t/color" "$t/themes"
nice python3 "$here/tools/check.py" "$t/themes"
rm -rf "${here:?}/themes"; mv "$t/themes" "$here/themes"
echo "avela-shell $from" > "$here/themes/FROM"
echo "Done. Look at the changes with git status, then run tools/pictures.py."
