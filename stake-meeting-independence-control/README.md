# Stake Meeting - Independence Building - Control (archived)

Retired on 2026-12-06. It was installed by setup from `obs-configuration/stake-meeting-independence-control/` (last changed 2026-11-17) and worked with the **Stake Meeting - Independence Building** collection as the main OBS, which needs its WebSocket server on (port 4455). `thirds.html` is the page behind the **Thirds Guides** browser source. What follows is the guide as it was.

## The control laptop (Stake Meeting - Independence Building - Control)

The control laptop shows both cameras and steers them, without being plugged into them. Use it with a 1920x1080 canvas and Studio Mode.

- **Camera Monitor** is a browser source holding `monitor.html` (embedded in the collection, so there is nothing else to install). It connects to the main OBS over its WebSocket and, about 10 times a second, asks for a 960x540 picture of its **Left Camera** and **Right Camera** scenes (or **Joystick Left** and **Joystick Right** on an older collection). The cameras' video is already decoded on the main OBS, so this is quicker than pulling RTSP from the cameras. It's a stream of still pictures, not full-motion video.
- Each camera's panel is outlined **green with PREVIEW** when the main OBS has a Left (or Right) scene in Preview, and **red with LIVE** when one is in Program. The scene names are listed under the pictures. The side comes from the word "Left" or "Right" in the scene name, so preset scenes count too. Scenes with neither word (Sacrament, Blackmagic, Lower Thirds) light up neither panel.
- **Control Left Camera** and **Control Right Camera** (this collection's own two scenes) both show the Camera Monitor. Each has a hidden PTZ control source for its camera (192.168.111.246 for Left, 192.168.111.245 for Right), so the scene you select decides which camera the PTZ dock steers.

**Changing the main OBS's address.** Right-click **Camera Monitor**, choose **Properties**, and edit the **Custom CSS** box:

```css
:root { --main-obs: "192.168.108.4"; --main-obs-port: "4455"; --main-obs-password: "2ne2-14"; }
```

Keep the quotes and click **OK**. The monitor reconnects, and the line under the pictures shows the address it's using. Anything left out of the box falls back to these defaults. The password is the default the setup scripts give the main OBS (Ubuntu or Windows). A collections update puts the defaults back, so set the address again afterwards.

The camera addresses are ordinary PTZ device settings and can be changed in OBS. The scene names, picture rate (`FPS`), size and JPEG quality are at the top of the script in `monitor.html`. Changing those means re-embedding the page in the collection.

**Load on the main OBS:** about 20 pictures a second, each about 60 KB (roughly 10 Mbit/s), and about 13 ms of OBS time. Lower `FPS` to 5 if the main OBS drops frames.
