#!/bin/bash
# Kabayan first-boot setup — DRAFT, 23 Dec 2026, UNTESTED.
# Runs ONCE at the user's first login (installed by autoinstall.yaml
# late-commands). Applies Kabayan branding and defaults, installs the
# extra app, and opens the Tagalog guide. Then it removes its own
# autostart entry so it never runs again.
#
# Design rules (Dennis, 23 Dec 2026):
#   - SSH and Tailscale are OFF by default. They are offered here as an
#     opt-in, with a plain explanation, never switched on silently.
#   - Nothing is sent anywhere. This script only changes this PC.

set -u
REPO_RAW="https://raw.githubusercontent.com/dship2007-del/kabayan/main"
FLAG="$HOME/.config/kabayan-firstboot-done"
[ -f "$FLAG" ] && exit 0
mkdir -p "$(dirname "$FLAG")" "$HOME/.local/share/kabayan"

# 1. Branding: wallpaper + logo -------------------------------------
mkdir -p "$HOME/.local/share/kabayan/branding"
curl -fsSL "$REPO_RAW/branding/kabayan-wallpaper.png" \
  -o "$HOME/.local/share/kabayan/branding/kabayan-wallpaper.png" || true
if [ -f "$HOME/.local/share/kabayan/branding/kabayan-wallpaper.png" ]; then
  gsettings set org.gnome.desktop.background picture-uri \
    "file://$HOME/.local/share/kabayan/branding/kabayan-wallpaper.png" || true
  gsettings set org.gnome.desktop.background picture-uri-dark \
    "file://$HOME/.local/share/kabayan/branding/kabayan-wallpaper.png" || true
fi

# 2. Extra app: Thunderbird ------------------------------------------
# TODO (test): on Ubuntu 26.04 Thunderbird is a snap; confirm the
# in-first-boot install path works, or move this to the helper as a
# one-click button instead of an automatic install.
if ! command -v thunderbird >/dev/null 2>&1; then
  (sudo -n apt-get update && sudo -n apt-get install -y thunderbird) \
    >>"$HOME/.local/share/kabayan/install.log" 2>&1 || true
fi

# 3. Useful shortcuts for Pinoy in Australia --------------------------
# TODO: desktop/bookmark shortcuts — myGov, Centrelink (Services
# Australia), Filipino Aussie Tambayan. Delivered as Firefox bookmarks
# or desktop .url files; decide during the test install.

# 4. Opt-in remote access (DEFAULT: NO) --------------------------------
# TODO (helper GUI): ask in Tagalog/English —
#   "Gusto mo bang buksan ang remote access (SSH/Tailscale)?
#    Kailangan lang ito kung may tutulong sa iyo nang malayuan.
#    Kung hindi mo ito kilala, piliin ang HINDI."
# Only on an explicit YES: install/enable openssh-server and tailscale.
# Until the GUI exists, this script does NOTHING about remote access.

# 5. Open the Tagalog guide -------------------------------------------
curl -fsSL "$REPO_RAW/helper/gabay.md" \
  -o "$HOME/.local/share/kabayan/gabay.md" || true
[ -f "$HOME/.local/share/kabayan/gabay.md" ] && \
  xdg-open "$HOME/.local/share/kabayan/gabay.md" >/dev/null 2>&1 || true

# Done: mark and self-disable -----------------------------------------
touch "$FLAG"
rm -f "$HOME/.config/autostart/kabayan-firstboot.desktop"
exit 0
