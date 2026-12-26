#!/bin/bash
# Puts the icon packs of Avela into your home folder. No root, nothing is downloaded.
# usage: ./install.sh [--set PACK] [PACK...]      packs: colour light dark glass paper line, without one all six
set -euo pipefail
here=$(cd "$(dirname "$(readlink -f "$0")")" && pwd)
. "$here/tools/packs.sh"

chosen=() use=
while [ $# -gt 0 ]; do
  case $1 in
    -h|--help) sed -n '2,3s/^# //p' "$0"; exit ;;
    --set) use=$(folder "${2:-}") || exit 1; shift 2 ;;
    *) t=$(folder "$1") || exit 1; chosen+=("$t"); shift ;;
  esac
done
if [ ${#chosen[@]} -eq 0 ]; then
  if [ -n "$use" ]; then chosen=("$use"); else chosen=("${themes[@]}"); fi
fi
[ -z "$use" ] || [[ " ${chosen[*]} " == *" $use "* ]] || chosen+=("$use")

mkdir -p "$icons"
for t in "${chosen[@]}"; do
  [ -f "$here/themes/$t/index.theme" ] || { echo "themes/$t is missing here. Please download the repository again." >&2; exit 1; }
  # first a complete copy beside it, then the swap: a break in between leaves the old one in place
  new=$icons/.$t.new
  if ours "$new"; then rm -rf "${new:?}"; fi
  [ ! -e "$new" ] || { echo "$new is in the way and not from here. Please look at it." >&2; exit 1; }
  mkdir "$new"; cp "$here/themes/$t/.avela-icons" "$new/"; cp -a "$here/themes/$t/." "$new/"
  if ours "$icons/$t"; then
    rm -rf "${icons:?}/${t:?}"
  elif [ -e "$icons/$t" ] || [ -L "$icons/$t" ]; then
    b=$backup/$t.$(date +%Y%m%d-%H%M%S); mkdir -p "$backup"; mv "$icons/$t" "$b"
    echo "A folder $t was there and is not from here. It is kept in $b"
  fi
  mv "$new" "$icons/$t"; echo "$t is in place"
done

[ -z "$use" ] || { choose "$use" && echo "$use is chosen now. Programs that are open may need a restart." || echo "I could not choose it by myself here."; }
cat <<T

To choose a pack
  KDE Plasma   System Settings > Colors & Themes > Icons
  GNOME        GNOME Tweaks > Appearance > Icons, or: gsettings set org.gnome.desktop.interface icon-theme '${use:-${chosen[0]}}'
  others       the appearance settings of your desktop
Glass and Fine line are made for a dark background. If you see old icons, log out and in.
T
