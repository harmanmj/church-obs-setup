#!/usr/bin/env bash
# Start OBS, then put its main window maximized on the laptop's own (built-in) screen. Only used on computers where
# OBS runs under X11 (a Flatpak override with sockets=x11;!wayland / QT_QPA_PLATFORM=xcb). The Independence building
# runs OBS under X11 so that OBS's full-screen projector works there, which it needs. That computer is a laptop
# with more screens plugged in, and OBS belongs on the laptop's own screen.
# Why this script: on those computers, the first time OBS opens after a computer restart its window doesn't open
# maximized, although OBS saved it maximized (harmanmj/church-obs-setup#4). With several screens, a window that
# isn't maximized is easy to lose. Added untested on that computer, to be confirmed with the next update there, and
# adjusted if it doesn't help.
# tools/set-obs-launcher.py points the OBS app-menu entry (and the dock icon) at this script on those computers only.
#
# Usage: obs-launch.sh [COMMAND...]
# COMMAND is how OBS's own app-menu entry starts OBS (set-obs-launcher.py passes it unchanged, so the Flatpak's
# options and its file-forwarding @@u %U @@ arguments keep working). Without one, it runs the OBS Flatpak.
# The screen: the one GNOME names eDP-*, LVDS-* or DSI-* (a laptop's own panel). If there is none in use (the lid is
# closed, or it isn't a laptop), OBS is maximized on whichever screen it opened on.
set -u

if [ $# -eq 0 ]; then
  set -- flatpak run com.obsproject.Studio
fi
"$@" &
pid=$!

# The laptop screen's top-left corner in the desktop ("X Y"), from GNOME's display settings; empty if there is none.
builtin_screen() {
  gdbus call --session --dest org.gnome.Mutter.DisplayConfig --object-path /org/gnome/Mutter/DisplayConfig \
    --method org.gnome.Mutter.DisplayConfig.GetCurrentState 2>/dev/null |
    grep -oE "\((-?[0-9]+), (-?[0-9]+), [0-9.]+, uint32 [0-9]+, (true|false), \[\('(eDP|LVDS|DSI)[^']*'" |
    head -n 1 | sed -E 's/^\((-?[0-9]+), (-?[0-9]+),.*/\1 \2/'
}

if command -v wmctrl >/dev/null; then
  # Wait (up to about 2 minutes: NDI and several cameras can make OBS slow to start) for the main window, whose
  # title starts "OBS <version>".
  for _ in $(seq 1 240); do
    win=$(wmctrl -lx 2>/dev/null | awk '{cls = tolower($3); t = ""; for (i = 5; i <= NF; i++) t = t " " $i}
                                        cls ~ /obs/ && t ~ /^ OBS [0-9]/ {print $1; exit}')
    if [ -n "$win" ]; then
      sleep 1   # let OBS finish restoring its own geometry first
      read -r sx sy <<<"$(builtin_screen)"
      if [ -n "${sx:-}" ]; then
        # A maximized window can't be moved: un-maximize, move it onto the laptop screen, then maximize there.
        wmctrl -i -r "$win" -b remove,maximized_vert,maximized_horz
        wmctrl -i -r "$win" -e "0,$((sx + 50)),$((sy + 50)),-1,-1"
        sleep 0.5
      fi
      wmctrl -i -r "$win" -b add,maximized_vert,maximized_horz
      break
    fi
    kill -0 "$pid" 2>/dev/null || break   # OBS closed (or failed to start)
    sleep 0.5
  done
fi

wait "$pid"
