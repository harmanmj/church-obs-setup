#!/usr/bin/env python3
"""Turn off popups on the Ubuntu desktop: GNOME's notification banners and the Software Updater window.

Usage: set-gnome-notifications.py   (as the person who uses OBS; no sudo)
A popup can land on top of OBS, or on a projector or the stream, mid-meeting, so these computers never show them.
- Notification banners and lock-screen notifications are turned off (gsettings). Notifications still collect in
  the list under the clock, where they can be read later. This needs the user's desktop session (D-Bus); without
  one it is skipped and says so.
- Software Updater no longer opens by itself: update-notifier, which opens it, is kept from starting at login
  (a Hidden=true copy of its autostart entry in ~/.config/autostart). Takes effect at the next login. Software
  Updater can still be opened from the app menu.
setup-obs-flatpak.sh and obs-config-update.py run it, so the popups are turned off again if someone turned them
on. (setup-obs-flatpak.sh also turns off crash-report popups, which needs sudo.) Ubuntu only: the Windows setup
doesn't do this.
"""
import os
import pathlib
import shutil
import subprocess

SCHEMA = "org.gnome.desktop.notifications"
SETTINGS = {"show-banners": "false", "show-in-lock-screen": "false"}
UPDATE_NOTIFIER = "update-notifier.desktop"

# Notification banners (needs the desktop session: without one, gsettings changes a throwaway copy and says nothing).
if not shutil.which("gsettings"):
    pass  # not GNOME
elif not os.environ.get("DBUS_SESSION_BUS_ADDRESS"):
    print("No desktop session; notification popups were not turned off (the next run from the desktop does it).")
else:
    try:
        for key, value in SETTINGS.items():
            subprocess.run(["gsettings", "set", SCHEMA, key, value], capture_output=True, timeout=20, check=True)
        print("GNOME notification popups are off.")
    except (subprocess.SubprocessError, OSError):
        print("Could not change GNOME's notification settings; notification popups were not turned off.")

# Software Updater: hide update-notifier's autostart entry for this user.
if pathlib.Path("/etc/xdg/autostart", UPDATE_NOTIFIER).exists():
    autostart = pathlib.Path.home() / ".config" / "autostart"
    entry = autostart / UPDATE_NOTIFIER
    wanted = "[Desktop Entry]\nType=Application\nName=Update Notifier\nExec=update-notifier\nHidden=true\n"
    if not entry.exists() or entry.read_text(encoding="utf-8", errors="replace") != wanted:
        autostart.mkdir(parents=True, exist_ok=True)
        entry.write_text(wanted, encoding="utf-8")
    print("Software Updater won't open by itself (from the next login).")
