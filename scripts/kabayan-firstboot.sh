#!/bin/bash
# Kabayan first-boot: uulit sa susunod na login hanggang magtagumpay
# (Bersyon mula sa review ng kaibigan ni Dennis, 23 Dec 2026 —
#  draft hanggang pumasa sa VM test.)
set -u
REPO_RAW="https://raw.githubusercontent.com/dship2007-del/kabayan/main"
DIR="$HOME/.local/share/kabayan"
FLAG="$HOME/.config/kabayan-firstboot-done"
[ -f "$FLAG" ] && exit 0
mkdir -p "$DIR/branding" "$HOME/.config"

fetch() {
  wget -q --timeout=20 --tries=3 "$REPO_RAW/$1" -O "$2.tmp" && mv "$2.tmp" "$2"
}

WALL="$DIR/branding/kabayan-wallpaper.png"
fetch branding/kabayan-wallpaper.png "$WALL" || exit 1
fetch helper/gabay.md "$DIR/gabay.md" || exit 1

gsettings set org.gnome.desktop.background picture-uri "file://$WALL" || exit 1
gsettings set org.gnome.desktop.background picture-uri-dark "file://$WALL" || exit 1

xdg-open "$DIR/gabay.md" >/dev/null 2>&1 &
touch "$FLAG"
