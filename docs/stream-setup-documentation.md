# Stream Setup Documentation

How to get a meeting streaming from OBS, run the stream, and end it. This works on Zoom or YouTube.

> **Draft.** Lines marked **TODO** still need the real details from someone who runs the broadcast. Lines marked **[Screenshot S#]** are where a picture goes; see the [shot list](#shot-list) at the end.

## Before you start

You need to know three things:

- **Which building:** Alkire and Quail, or Independence (Stake Center).
- **Which meeting:** a weekly sacrament meeting, or a stake broadcast.
- **Where it's going:** Zoom or YouTube.

The building and the meeting decide which **scene collection** OBS should be on:

| Building | Weekly sacrament meeting | Stake broadcast |
|---|---|---|
| Alkire and Quail | Sacrament - Alkire and Quail Building | Stake Meeting - Alkire and Quail Building |
| Independence | Sacrament - Independence Building | Stake Meeting - Independence Building (plus the [control laptop](#stake-broadcasts-in-independence-the-control-laptop)) |

Start about **TODO** minutes before the meeting.

## 1. Get OBS ready

A quick checklist. Each item ends with what you should see.

1. **Equipment.** TODO: what to plug in and how to turn on the cameras. In **Independence**, plug in both capture devices from the video rack: **USB3.0 Video** is the House Left camera and the **ATEM Mini** is House Right.
2. **Log in** to the laptop (TODO: which user) and open **OBS Studio**. *You should see:* one large picture in the middle. That picture is exactly what viewers will see.

   > **[Screenshot S1]** The whole OBS window just after it opens.

3. **Scene collection.** Open the **Scene Collection** menu and make sure the right one from the table above is ticked. *You should see:* its name in the OBS title bar.

   > **[Screenshot S2]** The Scene Collection menu open, with the right collection ticked.

4. **Cameras.** Pick **Full Room - P3** (in Independence, **Left Full Room - P3**). *You should see:* the camera move to its full room view, in the main picture. In Independence, if a picture is black, double-click its source (**House Left - USB3.0 Video** or **House Right - ATEM Mini**) and pick its **Device**.

   > **[Screenshot S3]** Full Room - P3 picked in the Scenes list, with the room in the main picture.
   >
   > **[Screenshot S4]** *(Independence)* A capture source's properties, with the Device list open.

5. **Sound.** Ask someone to speak at the pulpit. *You should see:* the **USB Audio** bar in the Audio Mixer moving, and staying out of the red. TODO: what level to aim for.

   > **[Screenshot S5]** The Audio Mixer, with the USB Audio bar moving at a good level.

6. **OBS Blade** (if you're using a phone or tablet to change scenes): connect it now. See [OBS Blade](#obs-blade-changing-scenes-from-a-phone-or-tablet).

## 2. Go live

### On Zoom

OBS sends its picture to Zoom as a camera, and its sound as a microphone.

1. In OBS, click **Start Virtual Camera** (in the **Controls** dock).

   > **[Screenshot S6]** The Controls dock, with Start Virtual Camera highlighted.

2. Open **Zoom** and join the meeting. TODO: where the meeting link and login are kept.

   > **[Screenshot S7]** Where to find and join the meeting. (Blank out the meeting ID and passcode.)

3. In Zoom, pick the camera **OBS Virtual Camera**.

   > **[Screenshot S8]** Zoom's camera menu (the arrow next to **Start Video** or **Stop Video**), with OBS Virtual Camera ticked.

4. In Zoom's audio settings:
   - **Microphone:** **OBS Mic (for Zoom)**, picked by name (not "Same as System").
   - **Speaker:** the laptop's speakers or headphones. **Never** pick "OBS Monitoring (not for Zoom)": that sends the meeting back into the microphone and makes a howl.

   > **[Screenshot S9]** Zoom's audio settings, with the Microphone and Speaker set correctly.

5. At the top left of the meeting, turn on **Original sound for musicians**. Without it, Zoom chops up the music. Check it at the start of every meeting.

   > **[Screenshot S10]** The top left of the Zoom meeting, with Original sound for musicians turned on.

*You should see:* Zoom showing the same picture as OBS, and Zoom's microphone level moving when someone speaks.

> **[Screenshot S11]** Zoom showing the OBS picture, beside OBS.

### On YouTube

OBS sends the stream to YouTube itself. Nothing else needs to be open.

1. TODO: is OBS already set up with the church's YouTube stream key, or does it get set each time? (In OBS: **Settings > Stream**, **Service: YouTube - RTMPS**.)

   > **[Screenshot S12]** OBS's Settings > Stream page. (Blank out the stream key.)

2. TODO: where the YouTube live event is created, and who creates it.

   > **[Screenshot S13]** YouTube Studio, where the live event is set up. (Blank out the stream key and the account email.)

3. In OBS, click **Start Streaming** (in the **Controls** dock).

   > **[Screenshot S14]** The Controls dock, with Start Streaming highlighted.

4. Open **YouTube Studio** (TODO: link and login) and check the stream preview there.

*You should see:* a green square and a timer at the bottom of OBS, and the stream showing in YouTube Studio. TODO: how long the delay is, and when to click "Go Live" in YouTube Studio if the event needs it.

> **[Screenshot S15]** The bottom of the OBS window while streaming: the green square and the timer.
>
> **[Screenshot S16]** YouTube Studio showing the stream preview, and the Go Live button if there is one.

## 3. Run the stream

### Changing scenes

Click a scene in the **Scenes** list. It goes **live straight away**: viewers see it as soon as you click.

A preset scene moves the camera while it is live, so **viewers see the camera move**. TODO: how to keep this from being distracting (for example, waiting for a pause, or which presets are close enough together to move smoothly).

> **[Screenshot S17]** The Scenes list, with a scene picked and showing in the main picture.

### The scenes

- **Preset scenes** move the camera to a saved shot: **Pulpit - P0**, **Chorister - P1**, **Rostrum - P2**, **Full Room - P3**, **Piano - P4**, **Speaker Close-up - P5**, **Piano and Pulpit - P6**, **Organ - P7**, **Choir - P8**. In Independence, each one comes in a **Left** and a **Right** version, one for each camera.
- **Camera** scenes (stake broadcasts only) leave the camera where it is, so you can steer it with the **PTZ Controls** dock.
- **Sacrament** shows the sacrament picture with music, and turns the microphone off. Changing back to any camera scene turns the microphone on again.
- **Blackmagic** (Independence stake broadcast only) shows whatever the ATEM Mini is switched to, such as the rostrum HDMI or video from the work room.
- **Lower Thirds** scenes (stake broadcasts only) show lyrics and speaker names from FreeShow. They need the **Downstream Keyer** dock (open it from the **Docks** menu). TODO: whether these are used, and how.

> **[Screenshot S18]** The PTZ Controls dock.
>
> **[Screenshot S19]** The Sacrament scene live.

### A typical meeting

TODO: the usual order of scenes in a meeting. For example: what to be on before the meeting starts, during talks, during the sacrament, and during music.

### Stake broadcasts in Independence: the control laptop

A second laptop shows both cameras from the main OBS and steers them, so one person can run the cameras while another runs the main OBS.

- Open OBS on the control laptop. Its scene collection is **Stake Meeting - Independence Building - Control**.
- **Camera Monitor** shows both cameras. The camera that is live has a **red LIVE** outline. (A green PREVIEW outline only appears if the main OBS has Studio Mode turned on.)
- Pick **Control Left Camera** or **Control Right Camera** to choose which camera the **PTZ Controls** dock steers.
- If the pictures don't show up, the control laptop can't reach the main OBS. TODO: what to check. (The main OBS's address is set in Camera Monitor's properties. See the [OBS configuration guide](../obs-configuration/README.md#the-control-laptop-stake-meeting---independence-building---control).)

> **[Screenshot S20]** *(Independence)* The control laptop's OBS, with the LIVE outline showing.

## OBS Blade: changing scenes from a phone or tablet

**OBS Blade** is an app that changes OBS's scenes from a phone or tablet, so the person running the stream doesn't have to sit at the laptop. It connects to OBS over the network.

TODO: which phone or tablet is used (a church device, or the operator's own), and whether it's used every week or only sometimes.

### Connect it (once per meeting)

1. Make sure OBS is open on the laptop.
2. Put the phone or tablet on the same network as the laptop. TODO: which Wi-Fi network.
3. Open **OBS Blade** and pick the saved connection for this laptop. TODO: the saved connection's name.
   - If there is no saved connection, add one: the address is the laptop's address on the network (TODO: each laptop's address), the port is **4455**, and the password is the OBS WebSocket password (TODO: where it's kept).

> **[Screenshot S21]** OBS Blade's connection screen, with the saved connection. (Blank out the password.)

*You should see:* OBS Blade showing the same scene list as OBS on the laptop.

### Use it

- Tap a scene to put it live. This works just like clicking it in OBS: it goes live straight away, and a preset scene moves the camera on air.
- TODO: anything else it's used for (for example, the audio level, or Start and Stop Streaming).

> **[Screenshot S22]** OBS Blade's scene buttons, with the live scene highlighted.

### If OBS Blade won't connect

- Check that OBS is open on the laptop.
- Check that the phone or tablet is on the right Wi-Fi (TODO: name).
- Check the laptop's address in the saved connection. TODO: how to find the laptop's address if it has changed.
- If it still won't connect, change scenes on the laptop itself. The stream doesn't depend on OBS Blade.

## 4. End the stream

TODO: when to end (for example, after the closing prayer), and what to show before ending.

- **Zoom:** leave the meeting (TODO: or end it for everyone?), then click **Stop Virtual Camera** in OBS.
- **YouTube:** click **Stop Streaming** in OBS. TODO: whether anything also needs to be done in YouTube Studio.

> **[Screenshot S23]** Zoom's Leave or End button, and the choice it offers.
>
> **[Screenshot S24]** YouTube Studio after the stream ends, if anything needs doing there.

Then close OBS. TODO: turning off the cameras, putting away the equipment, shutting down the laptop.

## If something goes wrong

| Problem | What to do |
|---|---|
| Zoom hears nothing | In OBS, open **Edit > Advanced Audio Properties**. **USB Audio** and **Sacrament Music** must both say **Monitor and Output**. Then check that Zoom's microphone is **OBS Mic (for Zoom)**. |
| A tone or howl in Zoom | Zoom's speaker is set to "OBS Monitoring (not for Zoom)". Change it to the laptop's speakers or headphones. |
| Zoom shows no picture, or the wrong camera | Check that **Start Virtual Camera** was clicked in OBS, and that Zoom's camera is **OBS Virtual Camera**. |
| The music sounds choppy in Zoom | Turn on **Original sound for musicians** at the top left of the meeting. |
| YouTube shows nothing | TODO |
| A camera picture is black (Independence) | Check that its capture device is plugged in. Then double-click its source in OBS and pick its **Device**. |
| A camera doesn't move when you pick a preset scene | Check that the camera is on and on the network. TODO: more steps. |
| OBS Blade won't connect | See [If OBS Blade won't connect](#if-obs-blade-wont-connect). |
| A scene or dock is missing, or OBS looks different | **Not during a stream.** Afterwards, close OBS and run the configuration update. See [Resetting the OBS configuration to the defaults](../README.md#resetting-the-obs-configuration-to-the-defaults). |

> **[Screenshot S25]** Edit > Advanced Audio Properties, with Monitor and Output showing for USB Audio and Sacrament Music.

TODO: who to contact when something isn't working.

## Shot list

*Remove this section once the pictures are in.* Press **Shift+Print Screen** on the laptop for the whole screen; each picture is cropped and highlighted afterwards. OBS Blade shots are taken on the phone or tablet itself. **Where** says when a shot can be taken:

- **VM:** now, on the test VM. It's only OBS or Zoom settings, with nothing live.
- **Sunday:** at Quail, with the real cameras, microphone and meeting.
- **Independence:** only possible in the Independence building.

| # | Shot | Section | Where |
|---|---|---|---|
| S1 | OBS window just opened | 1.2 | VM |
| S2 | Scene Collection menu open, right one ticked | 1.3 | VM |
| S3 | Full Room - P3 picked, room in the main picture | 1.4 | Sunday |
| S4 | Capture source properties, Device list open | 1.4 | Independence |
| S5 | Audio Mixer, USB Audio at a good level | 1.5 | Sunday |
| S6 | Controls dock: Start Virtual Camera | Zoom 1 | VM |
| S7 | Finding and joining the meeting | Zoom 2 | Sunday |
| S8 | Zoom camera menu: OBS Virtual Camera | Zoom 3 | VM |
| S9 | Zoom audio settings: Microphone and Speaker | Zoom 4 | VM |
| S10 | Original sound for musicians: on | Zoom 5 | Sunday |
| S11 | Zoom showing the OBS picture | Zoom check | Sunday |
| S12 | OBS Settings > Stream | YouTube 1 | Sunday |
| S13 | YouTube Studio: live event setup | YouTube 2 | Sunday |
| S14 | Controls dock: Start Streaming | YouTube 3 | VM |
| S15 | OBS status bar while streaming | YouTube check | Sunday |
| S16 | YouTube Studio: stream preview and Go Live | YouTube check | Sunday |
| S17 | Scenes list, a scene picked and live | 3 | VM |
| S18 | PTZ Controls dock | 3 | VM |
| S19 | Sacrament scene live | 3 | VM |
| S20 | Control laptop's OBS with the LIVE outline | 3 | Independence |
| S21 | OBS Blade: connection screen | OBS Blade | Sunday (phone or tablet) |
| S22 | OBS Blade: scene buttons | OBS Blade | Sunday (phone or tablet) |
| S23 | Zoom Leave or End | 4 | Sunday |
| S24 | YouTube Studio after the stream | 4 | Sunday |
| S25 | Advanced Audio Properties | Troubleshooting | VM |
