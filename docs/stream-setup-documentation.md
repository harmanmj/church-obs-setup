# Stream Setup Documentation

How to get a meeting streaming from OBS, run the stream, and end it. This works on Zoom or YouTube.

> **Draft.** Lines marked **TODO** still need the real details from someone who runs the broadcast. Lines marked **[Screenshot S#]** are where a picture goes; see the [shot list](#shot-list) at the end.

## Before you start

You need to know three things:

- **Which building:** Alkire and Quail, or Independence (Stake Center).
- **Which meeting:** almost always a **sacrament meeting**. The Stake Meeting collections are only for specific stake meetings.
- **Where it's going:** Zoom or YouTube. Setting up the YouTube event is not covered in this document. To create the Zoom webinar, see [Creating a Zoom Webinar for a Broadcast](zoom-webinar-setup.md).

The building and the meeting decide which **scene collection** OBS should be on:

| Building | Sacrament meeting (almost always) | Stake meeting <br>(Only for Stake Conference or other Stake Specific Meeting) |
|---|---|---|
| Alkire and Quail | Sacrament - Alkire and Quail Building | Stake Meeting - Alkire and Quail Building |
| Independence | Sacrament - Independence Building | Stake Meeting - Independence Building (plus the [control laptop](#stake-broadcasts-in-independence-the-control-laptop)) |

> **Independence: left and right.** Independence has two cameras, and everything there (cameras, sources and scenes) is named **House Left** or **House Right**, or just **Left** or **Right**. These are as seen **from the pews, looking at the pulpit**.

## Before the broadcast

Plan to be there **20-30 minutes before** the meeting starts, so there's time to make sure everything is set up properly. It is best practice to start the stream ~ 5 minutes before the meeting start time to allow people to join and any last minute connection troubleshooting or delay in getting things underway.

1. **Find the laptop.** It's kept in the building's AV closet:
   - **Quail:** the closet on the left side of the rostrum.
   - **Alkire:** the AV closet in the southwest hallway.
   - **Independence:** Stake workroom in southwest hallway, connected to Building Video Distribution rack.
2. **Start the laptop.** It logs in by itself. *You should see:* the desktop, with the dock down the left side: Chrome, Zoom, OBS, OBS Config Reset and Camera Power.

   <img src="images/s0-desktop.png" width="700" alt="The desktop after login, with the dock down the left side">
3. **Check the cables are plugged in:**
   - **All buildings:** the network cable and the USB audio capture device.
   - **Independence:** also both USB video capture devices: **USB3.0 Video** (the House Left camera) and the **ATEM Mini** (House Right). Note the video will only be sent when the pulpit is turned on. Turning the pulpit off shuts down the video rack and it takes almost a minute to fully power sequence on. All cables are already plugged in **LEAVE THEM ALONE**
      The Alkire Building has a permenent location of rhte laptop so cables will already be connected. The quail building currently is setup and taken down each week. This may change in the future

## 1. Get OBS ready

A quick checklist. Each item ends with what you should see.

1. **Open OBS Studio.** *You should see:* one large picture in the middle. That picture is exactly what viewers will see. Note: the picture will likely be black if the camera(s) are not turned on. We will fix that in a future step.

   <img src="images/s1-obs-opened.png" width="700" alt="OBS just after it opens: the picture is black because the camera is still off">

2. **Scene collection.** Verify that the correct **Scene Collection** is open. *You should see:* its name in the OBS title bar. If you need to change it, use the **Scene Collection** menu.

   <img src="images/s2-title-bar.png" width="700" alt="The OBS title bar showing the scene collection: Sacrament - Alkire and Quail Building">

3. **Cameras.**

   **3A. Camera power.** Click **Camera Power** in the dock (the CAMERA icon, below OBS Config Reset). Its icon shows whether the camera is on: **red** is off, **green** is on. In the window that opens, click **Turn on**. Thic can be done before OBS is open as wit works comepletely independently of OBS:
   - **Alkire and Quail:** one camera, **PTZ Camera**.
   - **Independence:** two cameras, **PTZ House Left** and **PTZ House Right**. Click **Turn all on**.
      The plugin will select the appropriate option depending on how many cameras it finds on the network 
   <img src="images/cp1-camera-power-standby.png" width="360" alt="Camera Power with the camera in standby and the Turn on button"> <img src="images/cp1b-icon-off.png" width="70" alt="The Camera Power dock icon, red: off">

   While the camera starts up, the button says **Turning on…** and the icon turns **amber** with a wheel. *You should see:* after about **30 seconds**, the window says **On**, the icon turns **green**, and the camera picture appears in OBS. **No picture after 60 seconds?** Go to [No camera picture](#no-camera-picture).

   <img src="images/cp2-camera-power-turning-on.png" width="360" alt="Camera Power while the camera is turning on"> <img src="images/cp2b-icon-turning-on.png" width="70" alt="The Camera Power dock icon, amber with a wheel: turning on">

   <img src="images/cp3-camera-power-on.png" width="360" alt="Camera Power with the camera on and the Turn off button"> <img src="images/cp3b-icon-on.png" width="70" alt="The Camera Power dock icon, green: on">

   *Another way:* in OBS's **PTZ Controls** dock, right-click the camera (**PTZ Camera**) and choose **Power On**. The same menu item says **Power Off** while the camera is on, as here. Unlike Camera Power, OBS doesn't ask before turning the camera off, so take care not to click it during a meeting.

   <img src="images/s3-ptz-right-click-menu.png" width="420" alt="The PTZ Controls dock with PTZ Camera right-clicked: Power Off at the top of the menu">

   **3B. Camera control.** OBS opens on the last scene that was used. Pick a different preset scene, such as **Pulpit - P0**, and check that the camera moves to it. Then pick **Full Room - P3** (in Independence, **Left Full Room - P3**) to set it back. *You should see:* the camera move to each preset, and end on the full room view. Each
      Each scene contains a source that triggers the camera to move. This is controlled over the network and we want to verify that this is working. **If this is not working and you see a picture** go to [No Camera Control](#no-camera-control)

   <img src="images/s4-full-room.png" width="700" alt="OBS on Full Room - P3, with the chapel in the picture">

4. **Sound.** Make sure the pulpit audio is turned on and that the volume is set appropriately for in the room. The computer receives this audio through an output and brings it in via a USB audio card to a audio cpature source embeded in each scene *You should see:* the **USB Audio** bar in the Audio Mixer moving, and staying out of the red. 
   >By default this is set to -8.0 db which after testing has been shown to be the right combination of loud enough to be well heard and soft enough to not to have peaking and clipping. OBS also applies a series of filters to temper the audio and remove most of the intorduced noise

   > **[Screenshot S6]** The Audio Mixer, with the USB Audio bar moving at a good level.
   >**

5. **OBS Blade** (if you're using a phone or tablet to change scenes): connect it now. See [OBS Blade](#obs-blade-changing-scenes-from-a-phone-or-tablet).

## 2. Go live

### On Zoom

OBS sends its picture to Zoom as a camera, and its sound as a microphone.

1. In OBS, click **Start Virtual Camera** (in the **Controls** dock).

   <img src="images/s7-controls-dock.png" width="420" alt="The Controls dock: Start Streaming, Start Recording, Start Virtual Camera">

2. Open **Zoom** and join the meeting. TODO: where the meeting link and login are kept.

   > **[Screenshot S8]** Where to find and join the meeting. (Blank out the meeting ID and passcode.)

3. In Zoom, pick the camera **OBS Virtual Camera**.

   > **[Screenshot S9]** Zoom's camera menu (the arrow next to **Start Video** or **Stop Video**), with OBS Virtual Camera ticked.

4. In Zoom's audio settings:
   - **Microphone:** **OBS Mic (for Zoom)**, picked by name (not "Same as System").
   - **Speaker:** the laptop's speakers or headphones. **Never** pick "OBS Monitoring (not for Zoom)": that sends the meeting back into the microphone and makes a howl.

   > **[Screenshot S10]** Zoom's audio settings, with the Microphone and Speaker set correctly.

5. At the top left of the meeting, turn on **Original sound for musicians**. Without it, Zoom chops up the music. Check it at the start of every meeting.

   > **[Screenshot S11]** The top left of the Zoom meeting, with Original sound for musicians turned on.

*You should see:* Zoom showing the same picture as OBS, and Zoom's microphone level moving when someone speaks.

> **[Screenshot S12]** Zoom showing the OBS picture, beside OBS.

### On YouTube

OBS sends the stream to YouTube itself. Nothing else needs to be open.

1. TODO: is OBS already set up with the church's YouTube stream key, or does it get set each time? (In OBS: **Settings > Stream**, **Service: YouTube - RTMPS**.)

   > **[Screenshot S13]** OBS's Settings > Stream page. (Blank out the stream key.)

2. TODO: where the YouTube live event is created, and who creates it.

   > **[Screenshot S14]** YouTube Studio, where the live event is set up. (Blank out the stream key and the account email.)

3. In OBS, click **Start Streaming** (in the **Controls** dock).

   <img src="images/s7-controls-dock.png" width="420" alt="The Controls dock: Start Streaming, Start Recording, Start Virtual Camera">

4. Open **YouTube Studio** (TODO: link and login) and check the stream preview there.

*You should see:* a green square and a timer at the bottom of OBS, and the stream showing in YouTube Studio. TODO: how long the delay is, and when to click "Go Live" in YouTube Studio if the event needs it.

> **[Screenshot S16]** The bottom of the OBS window while streaming: the green square and the timer.
>
> **[Screenshot S17]** YouTube Studio showing the stream preview, and the Go Live button if there is one.

## 3. Run the stream

### Changing scenes

Click a scene in the **Scenes** list. It goes **live straight away**: viewers see it as soon as you click.

A preset scene moves the camera while it is live, so **viewers see the camera move**. TODO: how to keep this from being distracting (for example, waiting for a pause, or which presets are close enough together to move smoothly).

<img src="images/s18-scenes-list.png" width="240" alt="The Scenes list, with Full Room - P3 picked">

### The scenes

- **Preset scenes** move the camera to a saved shot: **Pulpit - P0**, **Chorister - P1**, **Rostrum - P2**, **Full Room - P3**, **Piano - P4**, **Speaker Close-up - P5**, **Piano and Pulpit - P6**, **Organ - P7**, **Choir - P8**. In Independence, each one comes in a **Left** and a **Right** version, one for each camera.
- **Camera** scenes (stake broadcasts only) leave the camera where it is, so you can steer it with the **PTZ Controls** dock.
- **Sacrament** shows the sacrament picture with music, and turns the microphone off. Changing back to any camera scene turns the microphone on again.
- **Blackmagic** (Independence stake broadcast only) shows whatever the ATEM Mini is switched to, such as the rostrum HDMI or video from the work room.
- **Lower Thirds** scenes (stake broadcasts only) show lyrics and speaker names from FreeShow. They need the **Downstream Keyer** dock (open it from the **Docks** menu). TODO: whether these are used, and how.

<img src="images/s19-ptz-controls.png" width="420" alt="The PTZ Controls dock: the arrows, zoom, the presets and the camera">

> **[Screenshot S20]** The Sacrament scene live.

### A typical meeting

TODO: the usual order of scenes in a meeting. For example: what to be on before the meeting starts, during talks, during the sacrament, and during music.

### Stake broadcasts in Independence: the control laptop

A second laptop shows both cameras from the main OBS and steers them, so one person can run the cameras while another runs the main OBS.

- Open OBS on the control laptop. Its scene collection is **Stake Meeting - Independence Building - Control**.
- **Camera Monitor** shows both cameras. The camera that is live has a **red LIVE** outline. (A green PREVIEW outline only appears if the main OBS has Studio Mode turned on.)
- Pick **Control Left Camera** or **Control Right Camera** to choose which camera the **PTZ Controls** dock steers.
- If the pictures don't show up, the control laptop can't reach the main OBS. TODO: what to check. (The main OBS's address is set in Camera Monitor's properties. See the [OBS configuration guide](../obs-configuration/README.md#the-control-laptop-stake-meeting---independence-building---control).)

> **[Screenshot S21]** *(Independence)* The control laptop's OBS, with the LIVE outline showing.

## OBS Blade: changing scenes from a phone or tablet

**OBS Blade** is an app that changes OBS's scenes from a phone or tablet, so the person running the stream doesn't have to sit at the laptop. It connects to OBS over the network.

TODO: which phone or tablet is used (a church device, or the operator's own), and whether it's used every week or only sometimes.

### Connect it (once per meeting)

1. Make sure OBS is open on the laptop.
2. Put the phone or tablet on the same network as the laptop. TODO: which Wi-Fi network.
3. Open **OBS Blade** and pick the saved connection for this laptop. TODO: the saved connection's name.
   - If there is no saved connection, add one: the address is the laptop's address on the network (TODO: each laptop's address), the port is **4455**, and the password is the OBS WebSocket password (TODO: where it's kept).

> **[Screenshot S22]** OBS Blade's connection screen, with the saved connection. (Blank out the password.)

*You should see:* OBS Blade showing the same scene list as OBS on the laptop.

### Use it

- Tap a scene to put it live. This works just like clicking it in OBS: it goes live straight away, and a preset scene moves the camera on air.
- TODO: anything else it's used for (for example, the audio level, or Start and Stop Streaming).

> **[Screenshot S23]** OBS Blade's scene buttons, with the live scene highlighted.

### If OBS Blade won't connect

- Check that OBS is open on the laptop.
- Check that the phone or tablet is on the right Wi-Fi (TODO: name).
- Check the laptop's address in the saved connection. TODO: how to find the laptop's address if it has changed.
- If it still won't connect, change scenes on the laptop itself. The stream doesn't depend on OBS Blade.

## 4. End the stream

TODO: when to end (for example, after the closing prayer), and what to show before ending.

- **Zoom:** leave the meeting (TODO: or end it for everyone?), then click **Stop Virtual Camera** in OBS.
- **YouTube:** click **Stop Streaming** in OBS. TODO: whether anything also needs to be done in YouTube Studio.

> **[Screenshot S24]** Zoom's Leave or End button, and the choice it offers.
>
> **[Screenshot S25]** YouTube Studio after the stream ends, if anything needs doing there.

### Turn off the cameras

1. **Close OBS first.** Camera Power won't turn a camera off while OBS is open, because the stream would lose its picture. If you try, it says so:

   <img src="images/cp5-close-obs-first.png" width="480" alt="Close OBS first: OBS is open, so PTZ Camera can't be turned off from here">

2. **Click Camera Power in the dock**, then **Turn off** (in Independence, **Turn all off**). It asks first; click **Turn off** again:

   <img src="images/cp4-turn-off-confirm.png" width="480" alt="Turn off PTZ Camera? Cancel or Turn off">

3. The window says **Going into standby…** for a few seconds, then **Standby (off)**, and the dock icon turns **red**.

   <img src="images/cp6-camera-power-turning-off.png" width="360" alt="Camera Power while the camera goes into standby"> <img src="images/cp1b-icon-off.png" width="70" alt="The Camera Power dock icon, red: off">

TODO: putting away the equipment, shutting down the laptop.

## If something goes wrong

| Problem | What to do |
|---|---|
| Zoom hears nothing | In OBS, open **Edit > Advanced Audio Properties**. **USB Audio** and **Sacrament Music** must both say **Monitor and Output**. Then check that Zoom's microphone is **OBS Mic (for Zoom)**. |
| A tone or howl in Zoom | Zoom's speaker is set to "OBS Monitoring (not for Zoom)". Change it to the laptop's speakers or headphones. |
| Zoom shows no picture, or the wrong camera | Check that **Start Virtual Camera** was clicked in OBS, and that Zoom's camera is **OBS Virtual Camera**. |
| The music sounds choppy in Zoom | Turn on **Original sound for musicians** at the top left of the meeting. |
| YouTube shows nothing | TODO |
| A camera picture is black | See [No camera picture](#no-camera-picture), below. |
| A camera doesn't move when you pick a preset scene | Check that the camera is on and on the network. TODO: more steps. |
| OBS Blade won't connect | See [If OBS Blade won't connect](#if-obs-blade-wont-connect). |
| A scene or dock is missing, or OBS looks different | **Not during a stream.** Afterwards, close OBS and run the configuration update. See [Resetting the OBS configuration to the defaults](../README.md#resetting-the-obs-configuration-to-the-defaults). |

> **[Screenshot S26]** Edit > Advanced Audio Properties, with Monitor and Output showing for USB Audio and Sacrament Music.

### No camera picture

Use this when the camera picture hasn't appeared **60 seconds** after **Power on**. Work down the list:

1. **Power on again.** In the **PTZ Controls** dock, right-click the camera and choose **Power on** once more, then wait another 30 seconds.
2. **Check the laptop's network cable.** The laptop steers the cameras over the network.
3. **Alkire and Quail:** the camera's picture also comes over the network, so the network cable carries both. TODO: anything else to check.
4. **Independence:**
   - **Is the pulpit turned on?** The pulpit powers the video rack. If it was off, turn it on and wait about a minute for the rack to start up.
   - **Are both USB video capture devices plugged in** to the laptop?
   - If a picture is still black, double-click its source in OBS (**House Left - USB3.0 Video** or **House Right - ATEM Mini**) and pick its **Device**.

     > **[Screenshot S5]** A capture source's properties, with the Device list open.
5. TODO: what to do if none of these work.

TODO: who to contact when something isn't working.

### No Camera Control
   use this when you have a picture but no control. Work down the list:

## Shot list

*Remove this section once the pictures are in.* Press **Shift+Print Screen** on the laptop for the whole screen; each picture is cropped and highlighted afterwards. OBS Blade shots are taken on the phone or tablet itself. **Where** says when a shot can be taken:

- **VM:** now, on the test VM. It's only OBS or Zoom settings, with nothing live.
- **Sunday:** at Quail, with the real cameras, microphone and meeting.
- **Independence:** only possible in the Independence building.

| # | Shot | Section | Where |
|---|---|---|---|
| S0 | The desktop after login, with the dock | Before the broadcast 2 | **Done** (`s0-desktop.png`) |
| S1 | OBS window just opened | 1.1 | **Done** (`s1-obs-opened.png`) |
| S2 | Scene collection in the OBS title bar | 1.2 | **Done** (`s2-title-bar.png`) |
| S3 | PTZ Controls right-click menu (Power On / Power Off) | 1.3A another way | **Done** (`s3-ptz-right-click-menu.png`) |
| CP1 | Camera Power window: standby, Turn on | 1.3A | **Done** (`cp1-camera-power-standby.png`) |
| CP2 | Camera Power window: Turning on… | 1.3A | **Done** (`cp2-camera-power-turning-on.png`) |
| CP3 | Camera Power window: On, green dock icon | 1.3A | **Done** (`cp3-camera-power-on.png`) |
| CP4 | Turn-off confirmation | 4 | **Done** (`cp4-turn-off-confirm.png`) |
| CP5 | Close OBS first | 4 | **Done** (`cp5-close-obs-first.png`) |
| CP6 | Camera Power: going into standby | 4 | **Done** (`cp6-camera-power-turning-off.png`) |
| S4 | Back on Full Room - P3 after the camera check | 1.3b | **Done** (`s4-full-room.png`) |
| S5 | Capture source properties, Device list open | No camera picture | Independence |
| S6 | Audio Mixer, USB Audio at a good level | 1.4 | Sunday |
| S7 | Controls dock: Start Virtual Camera | Zoom 1 | **Done** (`s7-controls-dock.png`) |
| S8 | Finding and joining the meeting | Zoom 2 | Sunday |
| S9 | Zoom camera menu: OBS Virtual Camera | Zoom 3 | VM |
| S10 | Zoom audio settings: Microphone and Speaker | Zoom 4 | VM |
| S11 | Original sound for musicians: on | Zoom 5 | Sunday |
| S12 | Zoom showing the OBS picture | Zoom check | Sunday |
| S13 | OBS Settings > Stream | YouTube 1 | Sunday |
| S14 | YouTube Studio: live event setup | YouTube 2 | Sunday |
| S15 | Controls dock: Start Streaming | YouTube 3 | **Done** (`s7-controls-dock.png`) |
| S16 | OBS status bar while streaming | YouTube check | Sunday |
| S17 | YouTube Studio: stream preview and Go Live | YouTube check | Sunday |
| S18 | Scenes list, a scene picked and live | 3 | **Done** (`s18-scenes-list.png`) |
| S19 | PTZ Controls dock | 3 | **Done** (`s19-ptz-controls.png`) |
| S20 | Sacrament scene live | 3 | VM |
| S21 | Control laptop's OBS with the LIVE outline | 3 | Independence |
| S22 | OBS Blade: connection screen | OBS Blade | Sunday (phone or tablet) |
| S23 | OBS Blade: scene buttons | OBS Blade | Sunday (phone or tablet) |
| S24 | Zoom Leave or End | 4 | Sunday |
| S25 | YouTube Studio after the stream | 4 | Sunday |
| S26 | Advanced Audio Properties | Troubleshooting | VM |
