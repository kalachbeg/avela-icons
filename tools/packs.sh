# What install.sh and uninstall.sh share.
data=${XDG_DATA_HOME:-${HOME:?}/.local/share}; [ "${data:0:1}" = / ] || { echo "XDG_DATA_HOME has to be a full path" >&2; exit 1; }
icons=$data/icons; backup=$data/avela-icons/before
themes=(Avela-Colour Avela-Light Avela-Dark Avela-Glass Avela-Paper Avela-Line)

folder() {      # the folder of a pack, whichever way its name is written
  case ${1,,} in
    colour|color|colourful|avela|avela-colour) echo Avela-Colour ;;
    light|avela-light) echo Avela-Light ;;
    dark|avela-dark) echo Avela-Dark ;;
    glass|clear|avela-glass) echo Avela-Glass ;;
    paper|avela-paper) echo Avela-Paper ;;
    line|avela-line) echo Avela-Line ;;
    *) echo "There is no pack '$1'. The packs: colour light dark glass paper line" >&2; return 1 ;;
  esac
}

ours() {        # a folder that install.sh made: a real one, with our mark in it
  [ -d "$1" ] && [ ! -L "$1" ] && [ -f "$1/.avela-icons" ] && [ "$(head -n 1 "$1/.avela-icons")" = avela-icons ]
}

choose() {      # tell the desktop that is running
  local p
  case ${XDG_CURRENT_DESKTOP:-} in
    *KDE*)
      for p in /usr/lib/plasma-changeicons /usr/libexec/plasma-changeicons /usr/lib/*/libexec/plasma-changeicons /usr/lib/libexec/plasma-changeicons; do
        if [ -x "$p" ]; then "$p" "$1" >/dev/null 2>&1; return; fi
      done
      kwriteconfig6 --file kdeglobals --group Icons --key Theme "$1" 2>/dev/null ;;
    *XFCE*) xfconf-query -c xsettings -p /Net/IconThemeName -s "$1" ;;
    *Cinnamon*|*CINNAMON*) gsettings set org.cinnamon.desktop.interface icon-theme "$1" ;;
    *MATE*) gsettings set org.mate.interface icon-theme "$1" ;;
    *GNOME*|*Unity*|*Budgie*|*Pantheon*) gsettings set org.gnome.desktop.interface icon-theme "$1" ;;
    *) return 1 ;;
  esac
}
