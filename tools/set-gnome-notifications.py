#!/usr/bin/env python3
"""Turn off GNOME's popup notifications (Ubuntu): no banners on screen and none on the lock screen.

Usage: set-gnome-notifications.py   (as the person who uses OBS, in their desktop session; no sudo)
A popup can land on top of OBS, or on a projector or the stream, mid-meeting, so these computers never show them.
Notifications still collect in the list under the clock, where they can be read later. Needs the user's session
(D-Bus); without one it does nothing and says so. setup-obs-flatpak.sh and obs-config-update.py run it, so the
popups are turned off again if someone turned them on. Ubuntu only: the Windows setup doesn't do this.
"""
import shutil
import subprocess
import sys

SCHEMA = "org.gnome.desktop.notifications"
SETTINGS = {"show-banners": "false", "show-in-lock-screen": "false"}

if not shutil.which("gsettings"):
    sys.exit(0)  # not GNOME
try:
    for key, value in SETTINGS.items():
        subprocess.run(["gsettings", "set", SCHEMA, key, value], capture_output=True, timeout=20, check=True)
except (subprocess.SubprocessError, OSError):
    print("Could not change GNOME's notification settings (no desktop session?); popups were not turned off.")
    sys.exit(0)
print("GNOME popup notifications are off.")
