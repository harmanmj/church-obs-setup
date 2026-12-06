#!/usr/bin/env python3
"""Camera Power: turn the PTZ cameras on or put them in standby, from an icon in the GNOME dock (Ubuntu).

The dock icon shows each camera's power at a glance, and is kept up to date while the app runs in the
background (it starts at login). Clicking the icon opens a small window with the controls.

  camera-power.py                 open the window (starting the app if it is not running)
  camera-power.py --background    start without a window, only keeping the dock icon up to date (login)
  camera-power.py --install [--default-cameras 1|2]
                                  write the dock entry and the login entry for this user (no window, no
                                  sudo); --default-cameras is how many cameras the building has, used only
                                  when nobody has picked 1 or 2 in the window yet

The icon has one square per camera; with two cameras the left square is House Left and the right one House
Right, as seen from the pews looking at the pulpit:
  green with a power symbol      on
  red with a power symbol        standby (off)
  amber with a wheel             turning on or going into standby
  purple with a !                it didn't turn on (or go into standby) within 60 seconds of being asked, or
                                 the camera reported a power error
  white with a ?                 no answer from the camera (unplugged, off at the wall, or not on the network)
  grey with three dots           not checked yet

The cameras are asked over the network with VISCA (power inquiry 81 09 04 00 FF, on 81 01 04 00 02 FF, standby
81 01 04 00 03 FF) on TCP port 5678, as in the camera-status script this came from. Their addresses are in
cameras.json, next to this file. OBS does not need to be open.

GNOME's dock shows the icon named by the app's entry in ~/.local/share/applications, so a change of state is
shown by pointing that entry at another picture. The dock picks it up about 5 seconds later. A dock icon is a
still picture, so the wheel does not turn there; it does in the window.
"""
import hashlib
import json
import math
import os
import pathlib
import socket
import sys
import threading
import time

APP_ID = "church.obs.CameraPower"
APP_NAME = "Camera Power"
HERE = pathlib.Path(__file__).resolve().parent
CAMERAS_FILE = HERE / "cameras.json"
HOME = pathlib.Path.home()
CONFIG = pathlib.Path(os.environ.get("XDG_CONFIG_HOME") or HOME / ".config")
DATA = pathlib.Path(os.environ.get("XDG_DATA_HOME") or HOME / ".local/share")
SETTINGS = CONFIG / "church-camera-power" / "settings.json"
ICON_DIR = DATA / "church-camera-power" / "icons"
DESKTOP = DATA / "applications" / (APP_ID + ".desktop")
AUTOSTART = CONFIG / "autostart" / (APP_ID + ".desktop")

DEFAULT_PORT = 5678
TIMEOUT = 2.0  # seconds to wait for a camera's answer
POLL = 5  # seconds between checks
POLL_CHANGING = 2  # seconds between checks while a camera is turning on or off
CHANGE_LIMIT = 60  # seconds a camera may take to turn on or off before it counts as not having done it

POWER_INQ = bytes.fromhex("81090400ff")
ON, STANDBY = 0x02, 0x03
POWER_SET = {"on": bytes.fromhex("8101040002ff"), "standby": bytes.fromhex("8101040003ff")}
CODES = {ON: "on", STANDBY: "standby"}

# What each state looks like, in the icon and the window.
STATES = {
    "on": ("On", "#1f9d55"),
    "standby": ("Standby (off)", "#c0392b"),
    "starting": ("Turning on…", "#c98a00"),
    "stopping": ("Going into standby…", "#c98a00"),
    "noanswer": ("No answer", "#ffffff"),
    "error": ("Power error", "#8e44ad"),
    "unknown": ("Checking…", "#4a5260"),
    "failed": ("Didn't change", "#8e44ad"),  # not on (or not in standby) 60 seconds after the command
}


# ---------------------------------------------------------------- cameras (VISCA over TCP)

def load_cameras():
    """{1: [camera, ...], 2: [camera, ...]}; each camera a dict with name, label, host and port"""
    with open(CAMERAS_FILE, encoding="utf-8-sig") as f:
        data = json.load(f)
    out = {}
    for count, key in ((1, "one camera"), (2, "two cameras")):
        out[count] = [dict(name=c.get("name", c["host"]), label=c.get("label", ""), host=c["host"],
                           port=int(c.get("port", DEFAULT_PORT))) for c in data[key]]
    return out


def packets(sock):
    """The camera's replies, one VISCA packet (ending in FF) at a time"""
    buf = b""
    while True:
        while b"\xff" not in buf:
            chunk = sock.recv(64)
            if not chunk:
                raise ConnectionError("the camera closed the connection")
            buf += chunk
        end = buf.index(b"\xff") + 1
        packet, buf = buf[:end], buf[end:]
        if len(packet) >= 3 and packet[1] & 0xF0 == 0x60:  # y0 6z ee FF: an error
            raise ConnectionError("the camera answered with VISCA error " + packet.hex(" "))
        yield packet


def ask_power(cam):
    """"on", "standby" or "error" (the camera's answer to the power inquiry); OSError if it doesn't answer"""
    with socket.create_connection((cam["host"], cam["port"]), timeout=TIMEOUT) as sock:
        sock.settimeout(TIMEOUT)
        sock.sendall(POWER_INQ)
        for packet in packets(sock):
            if len(packet) == 4 and packet[1] == 0x50:  # y0 50 0p FF: the inquiry's answer
                return CODES.get(packet[2], "error")


def set_power(cam, target):
    """Send the camera the command to turn on or go into standby; True once it has taken the command"""
    with socket.create_connection((cam["host"], cam["port"]), timeout=TIMEOUT) as sock:
        sock.settimeout(TIMEOUT)
        sock.sendall(POWER_SET[target])
        try:
            for packet in packets(sock):
                if len(packet) == 3 and packet[1] & 0xF0 in (0x40, 0x50):  # taken (4z) or done (5z)
                    return True
        except socket.timeout:
            return False  # no acknowledgement; the next check shows whether it worked


# ---------------------------------------------------------------- settings and files

def read_count():
    try:
        return 2 if json.loads(SETTINGS.read_text())["cameras"] == 2 else 1
    except (OSError, ValueError, KeyError, TypeError):
        return 1


def write_count(count):
    SETTINGS.parent.mkdir(parents=True, exist_ok=True)
    SETTINGS.write_text(json.dumps({"cameras": count}) + "\n")


def write_atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name("." + path.name + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def desktop_entry(icon, autostart=False):
    lines = [
        "[Desktop Entry]",
        "Type=Application",
        "Name=" + APP_NAME,
        "Comment=Turn the PTZ cameras on or put them in standby, and see whether they are on",
        "Exec=python3 \"%s\"%s" % (pathlib.Path(__file__).resolve(), " --background" if autostart else ""),
        "Icon=" + str(icon),
        "Terminal=false",
        "Categories=AudioVideo;",
        "StartupNotify=false",
    ]
    if autostart:
        lines += ["NoDisplay=true", "X-GNOME-Autostart-enabled=true"]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- the icon

def power_symbol(cx, cy, r, colour, width):
    a = math.radians(40)
    x1, y1 = cx + r * math.sin(a), cy - r * math.cos(a)
    x2 = cx - r * math.sin(a)
    return ('<path d="M %.2f %.2f A %.2f %.2f 0 1 1 %.2f %.2f" fill="none" stroke="%s" stroke-width="%.2f" '
            'stroke-linecap="round"/><path d="M %.2f %.2f L %.2f %.2f" stroke="%s" stroke-width="%.2f" '
            'stroke-linecap="round"/>' % (x1, y1, r, r, x2, y1, colour, width, cx, cy - r - width / 2, cx, cy - width / 3,
                                         colour, width))


def wheel(cx, cy, r, width):
    return ('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="#ffffff" stroke-opacity="0.3" '
            'stroke-width="%.2f"/><path d="M %.2f %.2f A %.2f %.2f 0 1 1 %.2f %.2f" fill="none" stroke="#ffffff" '
            'stroke-width="%.2f" stroke-linecap="round"/>' % (cx, cy, r, width, cx, cy - r, r, r, cx - r, cy, width))


def tile(x, y, w, h, rx, state, label, big):
    """One camera's square"""
    fill = STATES[state][1]
    cx, cy = x + w / 2, y + h * (0.6 if label else 0.5)
    r = (13 if big else 8.5)
    sw = (4.5 if big else 3.5)
    ink = "#1b2433" if state == "noanswer" else "#ffffff"  # dark marks on the white "no answer" square
    out = ['<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"/>' % (x, y, w, h, rx, fill)]
    if label:
        out.append('<text x="%.2f" y="%.2f" font-family="Ubuntu, sans-serif" font-weight="bold" font-size="%g" '
                   'fill="%s" fill-opacity="0.9" text-anchor="middle">%s</text>'
                   % (cx, y + (13 if big else 15), 9 if big else 12, ink, label))
    mark = ('<text x="%.2f" y="%.2f" font-family="Ubuntu, sans-serif" font-weight="bold" font-size="%g" '
            'fill="%s" text-anchor="middle">%%s</text>' % (cx, cy + (9 if big else 7), 26 if big else 20, ink))
    if state in ("on", "standby"):
        out.append(power_symbol(cx, cy, r, ink, sw))
    elif state in ("starting", "stopping"):
        out.append(wheel(cx, cy, r, sw))
    elif state in ("failed", "error"):
        out.append(mark % "!")
    elif state == "noanswer":
        out.append(mark % "?")
    else:  # unknown
        for dx in (-1, 0, 1):
            out.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#ffffff" fill-opacity="0.8"/>'
                       % (cx + dx * (8 if big else 6), cy, 2.6 if big else 2.1))
    return "".join(out)


def icon_svg(cams, states):
    """The dock icon: one square per camera, House Left on the left"""
    if len(cams) == 1:
        body = tile(4, 4, 56, 56, 12, states[0], "CAMERA", True)
    else:
        body = tile(2, 4, 29, 56, 8, states[0], cams[0]["label"], False) + \
               tile(33, 4, 29, 56, 8, states[1], cams[1]["label"], False)
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">%s</svg>\n' % body


def icon_file(cams, states):
    """The icon's file (written the first time it is needed); one file per look, so the dock reloads it"""
    svg = icon_svg(cams, states)
    # The name includes a fingerprint of the picture, so a changed design never reuses an old file.
    path = ICON_DIR / ("%d-%s-%s.svg" % (len(cams), "-".join(states), hashlib.sha1(svg.encode()).hexdigest()[:8]))
    if not path.exists():
        write_atomic(path, svg)
    return path


def install(default_count=None):
    """Write the dock entry and the login entry; no window"""
    if default_count and not SETTINGS.exists():
        write_count(default_count)
    cams = load_cameras()[read_count()]
    icon = icon_file(cams, ["unknown"] * len(cams))
    write_atomic(DESKTOP, desktop_entry(icon))
    write_atomic(AUTOSTART, desktop_entry(icon, autostart=True))
    print("Camera Power: dock entry %s, login entry %s, %d camera%s" % (DESKTOP, AUTOSTART, len(cams),
                                                                       "" if len(cams) == 1 else "s"))


# ---------------------------------------------------------------- the app

def run_app():
    import gi
    gi.require_version("Gtk", "4.0")
    gi.require_version("Gdk", "4.0")
    from gi.repository import Gdk, Gio, GLib, Gtk

    css = Gtk.CssProvider()
    css.load_from_data(b"""
        .cam-name { font-weight: bold; font-size: 1.1em; }
        .cam-host { opacity: 0.6; font-size: 0.85em; }
        .dot { border-radius: 999px; min-width: 14px; min-height: 14px; }
        .dot-on { background: #1f9d55; }
        .dot-standby { background: #c0392b; }
        .dot-noanswer { background: #ffffff; border: 2px solid #1b2433; }
        .dot-error, .dot-failed { background: #8e44ad; }
        .dot-unknown { background: #4a5260; }
        .help { opacity: 0.75; font-size: 0.9em; }
        .problem { color: #c0392b; }
    """)

    class Camera:
        def __init__(self, cam):
            self.cam = cam
            self.reported = "unknown"  # what the camera last said: on, standby, error, noanswer, unknown
            self.target = None  # "on" or "standby" while a command is under way
            self.failed = None  # "on" or "standby": a command the camera hadn't carried out after CHANGE_LIMIT
            self.since = 0.0
            self.problem = ""

        @property
        def state(self):
            if self.target:
                return "starting" if self.target == "on" else "stopping"
            if self.failed:
                return "failed"
            return self.reported

    class App(Gtk.Application):
        def __init__(self):
            super().__init__(application_id=APP_ID, flags=Gio.ApplicationFlags.HANDLES_COMMAND_LINE)
            self.lock = threading.Lock()
            self.wake = threading.Event()
            self.window = None
            self.rows = []
            self.icon_path = None
            self.checked = None
            self.set_count(read_count(), save=False)

        # -- start up

        def do_startup(self):
            Gtk.Application.do_startup(self)
            Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(), css,
                                                      Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
            self.hold()  # keep running with no window, to keep the dock icon up to date
            self.update_icon()  # "not checked yet" until the first answers, not what was shown before
            # Actions other programs can send: gapplication action church.obs.CameraPower turn-on -1
            # (the number is the camera: 0 the first, 1 the second, -1 all of them).
            for name, target in (("turn-on", "on"), ("standby", "standby")):
                action = Gio.SimpleAction.new(name, GLib.VariantType.new("i"))
                action.connect("activate", lambda _a, n, t=target: self.command(
                    list(self.cameras) if n.get_int32() < 0 else self.cameras[n.get_int32():n.get_int32() + 1], t))
                self.add_action(action)
            threading.Thread(target=self.poll_loop, daemon=True).start()

        def do_command_line(self, command_line):
            if "--background" not in command_line.get_arguments()[1:]:
                self.activate()
            return 0

        def do_activate(self):
            if not self.window:
                self.build_window()
            self.window.present()

        # -- cameras

        def set_count(self, count, save=True):
            with self.lock:
                self.count = count
                self.cameras = [Camera(c) for c in load_cameras()[count]]
            if save:
                write_count(count)
            self.wake.set()

        def poll_loop(self):
            while True:
                with self.lock:
                    cams = list(self.cameras)
                for cam in cams:
                    try:
                        reported, problem = ask_power(cam.cam), ""
                    except (OSError, ConnectionError) as e:
                        reported, problem = "noanswer", str(e) or "timed out"
                    with self.lock:
                        cam.reported = reported
                        cam.problem = problem
                        if cam.target and reported == cam.target:
                            cam.target = None
                        elif cam.target and time.time() - cam.since > CHANGE_LIMIT:
                            cam.failed, cam.target = cam.target, None
                        elif cam.failed and reported == cam.failed:
                            cam.failed = None  # it got there in the end
                self.checked = time.strftime("%H:%M:%S")
                GLib.idle_add(self.refresh)
                changing = any(c.target for c in cams)
                self.wake.wait(POLL_CHANGING if changing else POLL)
                self.wake.clear()

        def command(self, cams, target):
            def run():
                for cam in cams:
                    try:
                        set_power(cam.cam, target)
                        with self.lock:
                            cam.target, cam.since, cam.problem, cam.failed = target, time.time(), "", None
                    except (OSError, ConnectionError) as e:
                        with self.lock:
                            cam.reported, cam.problem = "noanswer", str(e) or "timed out"
                    GLib.idle_add(self.refresh)
                self.wake.set()
            threading.Thread(target=run, daemon=True).start()

        # -- the dock icon

        def update_icon(self):
            with self.lock:
                cams = [c.cam for c in self.cameras]
                states = [c.state for c in self.cameras]
            path = icon_file(cams, states)
            if path != self.icon_path:
                self.icon_path = path
                write_atomic(DESKTOP, desktop_entry(path))

        # -- the window

        def build_window(self):
            win = Gtk.ApplicationWindow(application=self, title=APP_NAME)
            win.set_default_size(380, -1)
            win.set_hide_on_close(True)  # closing the window leaves the app running for the dock icon
            box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14)
            for side in ("top", "bottom", "start", "end"):
                getattr(box, "set_margin_" + side)(18)
            win.set_child(box)

            count_row = Gtk.Box(spacing=8)
            count_row.append(Gtk.Label(label="Cameras in this building:"))
            one = Gtk.ToggleButton(label="1")
            two = Gtk.ToggleButton(label="2", group=one)
            (two if self.count == 2 else one).set_active(True)
            one.connect("toggled", lambda b: b.get_active() and self.change_count(1))
            two.connect("toggled", lambda b: b.get_active() and self.change_count(2))
            count_row.append(one)
            count_row.append(two)
            box.append(count_row)

            self.cam_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
            box.append(self.cam_box)
            self.all_row = Gtk.Box(spacing=8, homogeneous=True)
            for label, target in (("All on", "on"), ("All standby", "standby")):
                b = Gtk.Button(label=label)
                b.connect("clicked", lambda _b, t=target: self.command(list(self.cameras), t))
                self.all_row.append(b)
            box.append(self.all_row)

            self.help = Gtk.Label(xalign=0, wrap=True, max_width_chars=44)
            self.help.add_css_class("help")
            box.append(self.help)

            # Where the cameras are on the network, for whoever is fixing a "No answer": the ones for the
            # number of cameras picked above (filled in by build_rows).
            self.notes = Gtk.Label(xalign=0, wrap=True, max_width_chars=44, selectable=True, use_markup=True)
            self.notes.add_css_class("help")
            expander = Gtk.Expander(label="Camera addresses")
            expander.set_child(self.notes)
            box.append(expander)
            self.window = win
            self.build_rows()
            self.refresh()

        def change_count(self, count):
            if count != self.count:
                self.set_count(count)
                self.build_rows()
                self.refresh()

        def build_rows(self):
            child = self.cam_box.get_first_child()
            while child:
                self.cam_box.remove(child)
                child = self.cam_box.get_first_child()
            self.rows = []
            for cam in self.cameras:
                frame = Gtk.Frame()
                inner = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
                for side in ("top", "bottom", "start", "end"):
                    getattr(inner, "set_margin_" + side)(12)
                frame.set_child(inner)
                head = Gtk.Box(spacing=8)
                name = Gtk.Label(label=cam.cam["name"], xalign=0)
                name.add_css_class("cam-name")
                host = Gtk.Label(label=cam.cam["host"], xalign=0, hexpand=True)
                host.add_css_class("cam-host")
                head.append(name)
                head.append(host)
                inner.append(head)
                status = Gtk.Box(spacing=8)
                dot = Gtk.Box(valign=Gtk.Align.CENTER)
                dot.add_css_class("dot")
                spinner = Gtk.Spinner()
                text = Gtk.Label(xalign=0)
                status.append(dot)
                status.append(spinner)
                status.append(text)
                inner.append(status)
                problem = Gtk.Label(xalign=0, wrap=True, max_width_chars=44)
                problem.add_css_class("problem")
                inner.append(problem)
                buttons = Gtk.Box(spacing=8, homogeneous=True)
                on = Gtk.Button(label="Turn on")
                off = Gtk.Button(label="Standby")
                on.connect("clicked", lambda _b, c=cam: self.command([c], "on"))
                off.connect("clicked", lambda _b, c=cam: self.command([c], "standby"))
                buttons.append(on)
                buttons.append(off)
                inner.append(buttons)
                self.cam_box.append(frame)
                self.rows.append((cam, dot, spinner, text, problem, on, off))
            self.all_row.set_visible(len(self.cameras) > 1)
            esc = GLib.markup_escape_text
            where = "Independence" if len(self.cameras) > 1 else "Alkire and Quail"
            lines = ["<b>%s</b>" % esc("%s (%s)" % ("Two cameras" if len(self.cameras) > 1 else "One camera", where))]
            lines += [esc("%s: %s" % (c.cam["name"], c.cam["host"])) for c in self.cameras]
            lines += ["", esc("Each camera must be at its address, on port %d, for this app and for OBS to reach it. "
                              "The address is set on the camera itself. This app reads it from %s; if a camera's "
                              "address changes, change it there and in OBS (the PTZ device's settings)."
                              % (self.cameras[0].cam["port"], CAMERAS_FILE))]
            self.notes.set_label("\n".join(lines))

        def refresh(self):
            self.update_icon()
            if not self.window:
                return False
            with self.lock:
                for cam, dot, spinner, text, problem, on, off in self.rows:
                    state = cam.state
                    changing = state in ("starting", "stopping")
                    for cls in list(dot.get_css_classes()):
                        if cls.startswith("dot-"):
                            dot.remove_css_class(cls)
                    dot.add_css_class("dot-" + state)
                    dot.set_visible(not changing)
                    spinner.set_visible(changing)
                    spinner.set_spinning(changing)
                    text.set_label(STATES[state][0])
                    if state == "failed":
                        now = {"on": "still on", "standby": "still in standby (off)"}.get(cam.reported,
                                                                                           "not answering")
                        did = "turn on" if cam.failed == "on" else "go into standby"
                        text.set_label("Didn't " + did)
                        problem.set_label("%s didn't %s within %d seconds. It is %s. Try again; if it still "
                                          "doesn't, check that the camera has power and is on the network."
                                          % (cam.cam["name"], did, CHANGE_LIMIT, now))
                    elif state == "noanswer":
                        problem.set_label("Can't reach %s at %s. Check that it is plugged in and on the network."
                                          % (cam.cam["name"], cam.cam["host"]))
                        problem.set_tooltip_text(cam.problem)  # the technical reason, for whoever is fixing it
                    else:
                        problem.set_label("")
                    problem.set_visible(state in ("noanswer", "failed"))
                    on.set_sensitive(not changing and cam.reported != "on")
                    off.set_sensitive(not changing and cam.reported != "standby")
            sides = " Left and right are as seen from the pews, looking at the pulpit." if self.count == 2 else ""
            self.help.set_label("A camera takes about 30 seconds to turn on.%s Checked %s." %
                                (sides, self.checked or "…"))
            return False

    return App().run(sys.argv)


def main():
    args = sys.argv[1:]
    if "--install" in args:
        count = None
        if "--default-cameras" in args:
            i = args.index("--default-cameras")
            count = int(args[i + 1]) if i + 1 < len(args) and args[i + 1] in ("1", "2") else None
            if count is None:
                sys.exit("--default-cameras needs 1 or 2")
        install(count)
        return 0
    return run_app()


if __name__ == "__main__":
    sys.exit(main())
