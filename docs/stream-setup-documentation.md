# Stream Setup Documentation

How to get a **sacrament meeting** streaming from OBS, run the stream, and end it, on Zoom or YouTube. It covers the two Sacrament scene collections. Stake meetings are set up differently and will have their own series of guides. This guide also works for utilizing the Sacrament Meeting Scene Collections to run other meetings that do not need the power of the Stake Meeting Collections

> **Draft.** Lines marked **TODO** still need the real details from someone who runs the broadcast. Lines marked **[Screenshot S#]** are where a picture goes; see the [shot list](#shot-list) at the end.

> **About the screenshots:** they were taken in the Quail Building, for one ward's meeting. Ward and meeting names, dates, addresses and passwords are blurred on purpose. Your screen will show the details for **your** ward, meeting and building: use those. **Red boxes** show what to click to take the described action.

## Before you start

You need to know two things:

- **Which building:** Alkire and Quail, or Independence (Stake Center) your are working in.
- **Where are you sending the broadcast:** Zoom or Youtube. Setting up the Zoom webinar or YouTube Live is not covered in this document. 
  - To create the Zoom webinar, see [Creating a Zoom Webinar for a Broadcast](zoom-webinar-setup.md). 
  - To create the Youtube Live, see *[Creating a Youtube Live for a Broadcast]*(Not Yet Written)

Your Building camera setup determines which  which **scene collection** OBS should be on:

- Alkire and Quail have **one mounted camera**
- Independence has **Two Mounted Cameras**

### Table of Scene Collections
| Building | Scene collection |
|---|---|
| Alkire and Quail | Sacrament - Alkire and Quail Building |
| Independence | Sacrament - Independence Building |

   >These are the sacrament Scene collections. the scene collection menu will have three additional scene collections that are used for **Stake Broadcasts**   >If you are missing a scene collection or would like to reset it to the standard collection, you can retreive it using the update only script [Update Scene Collections](<../Ubuntu Install README.md#updating-only-the-scene-collections-and-obs-configuration>) or the OBS Config Reset Button

> **Independence: left and right.** Independence has two cameras, and everything there (cameras, sources and scenes) is named **House Left** or **House Right**, or just **Left** or **Right**. These are as seen **from the pews, looking at the pulpit**.

# Before the broadcast

1. Configure and share the requested broadcast link with the Presiding Athouraty for distribution. 
2. Plan to arrive **20-30 minutes before the meeting starts**, to ensure there's time to make sure the technology is set up properly and to troubleshoot any issues you may run into without being rushed. Start the stream about **5 minutes before** the meeting starts, so people have time to join prior to the meeting beginning.

### Hardware setup

1. **Find the laptop.** It's kept in the building's AV rack closet:
   >Closet locations in each building.
   - **Quail:** the closet on the left side of the rostrum.
   - **Alkire:** the AV closet in the southwest hallway. 
   - **Independence:** Stake workroom in southwest hallway, Laptop is connected to Building Video Distribution rack.
      >In the Independence Building, the Pulpit audio needs to be on for the video rack to turn on so you can receive video signal from the cameras. Instruct whoever is presiding to not turn the pulpit off immediately after the closing prayer is completed to give the broadcast team time to end the broadcast correctly. 60 seconds is sufficent. 

2. **Power on the laptop.** It logs in by itself. *You should see:* the desktop, with the dock down the left side: Chrome, Zoom, OBS, OBS Config Reset and Camera Power.

      <img src="images/s0-desktop.png" width="700" alt="The desktop after login, with the dock down the left side">

3. **Check the cables are plugged in:**
   - **Alkire and Quail Building:** the network cable and the USB audio capture device.
      > The **Alkire** has a permanent place for the laptop in the AV Closet, so the cables should already be connected. 
         
      > The **Quail** Building is currently set up and taken down each time it is used. This may change in the future and this guide will be updated if/when that occurs.

   - **Independence:** has the network cable and USB Audio Capture Device, it also has the following: **USB3.0 Video** (the House Left camera) and the **ATEM Mini** (House Right). The cables are already plugged in: **leave them alone**. The video is only sent while the **pulpit is turned on**: turning the pulpit off shuts down the video rack, and it takes almost a minute to power back up via automatic sequence. 
      >Video is run this way due to different operational requirements in the Independence building 

      

## 1. Get OBS ready

A quick checklist. Each item ends with what you should see.

1. **Open OBS Studio.** *You should see:* one large picture in the middle. That picture is exactly what viewers will see. The picture will likely be **black** if the camera isn't on yet; step 3 fixes that. If you've already started turning the camera on, be patient. If **Camera Power** says the camera is on but there's still no picture, see [No camera picture](#no-camera-picture).

   <img src="images/Stream-Setup/s1-obs-opened.png" width="700" alt="OBS just after it opens: the picture is black because the camera is still off">

2. **Scene collection.** Verify that the correct **Scene Collection** is open. *You should see:* its name in the OBS title bar. If you need to change it, use the **Scene Collection** menu.

   <img src="images/Stream-Setup/s2-title-bar.png" width="700" alt="The OBS title bar showing the scene collection: Sacrament - Alkire and Quail Building">

   To change it, open the **Scene Collection** menu and pick the Sacrament one for your building. The one in use is ticked:

   <img src="images/Stream-Setup/s2-scene-collection-menu.png" width="380" alt="The Scene Collection menu: Sacrament - Alkire and Quail Building ticked, Sacrament - Independence Building below it">

   > ⚠ **Don't use the Stake Meeting scene collections** in this menu. They are for stake meetings only, need a more complex setup to work, and are not covered by this guide.

3. **Cameras.**

   **3A. Camera power.** Click **Camera Power** in the dock (the CAMERA icon, below OBS Config Reset). Its icon shows whether the camera is on: **red** is off, **green** is on. In the window that opens, click **Turn on**. This can be done before or after OBS is open: *Camera Power works completely independently of OBS.* It shows one or two cameras depending on how many it finds when scanning the network:
   - **Alkire and Quail:** one camera, **PTZ Camera**.

     <img src="images/Stream-Setup/cp1-camera-power-standby.png" width="360" alt="Camera Power with the camera in standby and the Turn on button"> <img src="images/cp1b-icon-off.png" width="70" alt="The Camera Power dock icon, red: off">

   - **Independence:** two cameras, **PTZ House Left** and **PTZ House Right**. Click **Turn all on**. The dock icon has two squares, **L** and **R**, as seen from the pews:
      >if one is on and one is off you can turn them on individually

     <img src="images/Stream-Setup/cp-two-standby.png" width="300" alt="Camera Power in Independence: 2 cameras found, both in standby, with Turn all on"> <img src="images/cp-two-on.png" width="300" alt="Camera Power in Independence: both cameras on, with Turn all off">

     <img src="images/Stream-Setup/cp-two-icon-off.png" width="60" alt="Two-camera dock icon, both red: off"> <img src="images/cp-two-icon-turning-on.png" width="60" alt="Two-camera dock icon, both amber: turning on"> <img src="images/cp-two-icon-on.png" width="60" alt="Two-camera dock icon, both green: on">

   While the camera starts up, the button says **Turning on…** and the icon turns **amber** with a wheel. *You should see:* after about **30 seconds**, the window says **On**, the icon turns **green**, and the camera picture appears in OBS if open. **No picture after 60 seconds?** Go to [No camera picture](#no-camera-picture) to troubleshoot

   <img src="images/Stream-Setup/cp2-camera-power-turning-on.png" width="360" alt="Camera Power while the camera is turning on"> <img src="images/cp2b-icon-turning-on.png" width="70" alt="The Camera Power dock icon, amber with a wheel: turning on">

   <img src="images/Stream-Setup/cp3-camera-power-on.png" width="360" alt="Camera Power with the camera on and the Turn off button"> <img src="images/cp3b-icon-on.png" width="70" alt="The Camera Power dock icon, green: on">

   *Another way:* in OBS's **PTZ Controls** dock, right-click the camera (**PTZ Camera**) and choose **Power On**. The same menu item says **Power Off** while the camera is on, as here. Unlike Camera Power, OBS doesn't ask before turning the camera off, so take care not to click it during a meeting.

   <img src="images/Stream-Setup/s3-ptz-right-click-menu.png" width="420" alt="The PTZ Controls dock with PTZ Camera right-clicked: Power Off at the top of the menu">

   **3B. Camera control.** OBS opens on the last scene that was used. Pick a different preset scene, such as **Pulpit - P0**, and check that the camera moves to it. Then pick **Full Room - P3** (in Independence, **Left Full Room - P3**) to set it back. *You should see:* the camera move to each preset, and end on the full room view.

   Each preset scene contains a source that tells the camera to move. This happens over the network, and this step checks that it's working. **If you see a picture but the camera doesn't move**, go to [No Camera Control](#no-camera-control) to troubleshoot.

   

4. **Sound.** Make sure the pulpit audio is turned on and the volume is right for the room. The laptop gets this sound from an output on the building's sound system, through a USB audio card, into the **USB Audio** source in each scene. *You should see:* the **USB Audio** bar in the Audio Mixer moving, and staying out of the red.

   > **USB Audio** is set to **-8.0 dB** by default. Testing showed this is loud enough to hear well, and soft enough not to peak or clip when there are loud moments. OBS also applies a series of filters to even out the sound and remove most of the noise picked up along the way.

   <img src="images/Stream-Setup/s6-audio-mixer.png" width="520" alt="The Audio Mixer: USB Audio at -8.0 dB, its bar moving in the green around -20">

5. **OBS Blade** (if you're using a phone or tablet to change scenes): connect it now. See [OBS Blade](#obs-blade-changing-scenes-from-a-phone-or-tablet).
   >Due to Currnet Wireless coverage this option is not recomended in the Quail Building

## 2. Go live

### On Zoom

OBS sends its picture to Zoom as a camera, and its sound as a microphone.

1. In OBS, click **Start Virtual Camera** (in the **Controls** dock).

   <img src="images/Stream-Setup/s7-controls-virtual-camera.png" width="420" alt="The Controls dock with Start Virtual Camera outlined">

2. Open **Zoom Workplace**. It is signed in to the unit's Zoom account. The meeting is in the list on the right of the **Home** screen: open it and start it. TODO: confirm the click (the meeting, or its **...** menu).

   <img src="images/Stream-Setup/zoom1-home.png" width="640" alt="Zoom Workplace Home screen with the ward's weekly meeting outlined in the list on the right">

   **Zoom window won't show up?** Zoom may already be running in the background. Click the **Zoom** icon in the top bar (top right of the screen) and click **Open Zoom Workplace**.

   <img src="images/Stream-Setup/zoom0-open-workplace.png" width="220" alt="Zoom's top-bar menu with Open Zoom Workplace outlined">

3. Zoom shows a preview window before the meeting starts:
   - In the **camera** list (on the right, under the picture), pick **OBS Virtual Camera**. The preview should show the same picture as OBS.
     - **OBS Virtual Camera isn't in the list?** Make sure **Start Virtual Camera** was clicked in OBS (step 1). Then close this preview window and open the meeting again from the **Home** screen: it should be there now.
   - Open the **audio** list (on the left) and check the next step's three settings.
   - Click **Start**.

   <img src="images/Stream-Setup/zoom2-preview-camera.png" width="480" alt="Zoom preview window: the camera list set to OBS Virtual Camera and the Start button outlined; the preview shows the chapel">

4. In the **audio** list (in the preview window, or the arrow next to **Audio** in the meeting), tick:
   - **Select a microphone:** **OBS Mic (for Zoom)**, picked by name (not "Same as System").
   - **Select a speaker:** the laptop's sound device (**Sound Blaster Play! 3** at Quail). **Never** pick "OBS Monitoring (not for Zoom)": that sends the meeting back into the microphone and makes a howl.
   - **Microphone modes:** **Original sound for musicians**. Without it, Zoom chops up the music. Check it at the start of every meeting.

   <img src="images/Stream-Setup/zoom3-audio-menu.png" width="340" alt="Zoom audio list with OBS Mic (for Zoom), Sound Blaster Play! 3 Analog Stereo and Original sound for musicians ticked and outlined">

5. The meeting opens as a **practice session**: only the hosts and panelists can see and hear it, and it says **You are in a practice session** at the top. Use this time to check the picture and sound. About **5 minutes before** the meeting starts, click **Start webinar** to go live.

*You should see:* the OBS picture in Zoom, **OBS Mic (for Zoom)** under **Microphone**, and **Original sound for musicians** picked. (Here the **Audio** panel is open on the right: click the arrow next to **Audio**, then **Audio settings**.)

<img src="images/Stream-Setup/zoom4-in-meeting.png" width="900" alt="Zoom meeting in a practice session showing the OBS picture of the chapel; Start webinar, the OBS Mic (for Zoom) microphone, Original sound for musicians and the End button are outlined">

### On YouTube

OBS sends the stream to YouTube itself. Nothing else needs to be open.

1. TODO: is OBS already set up with the church's YouTube stream key, or does it get set each time? (In OBS: **Settings > Stream**, **Service: YouTube - RTMPS**.)

   > **[Screenshot S13]** OBS's Settings > Stream page. (Blank out the stream key.)

2. TODO: where the YouTube live event is created, and who creates it.

   > **[Screenshot S14]** YouTube Studio, where the live event is set up. (Blank out the stream key and the account email.)

3. In OBS, click **Start Streaming** (in the **Controls** dock).

   <img src="images/Stream-Setup/s15-controls-start-streaming.png" width="420" alt="The Controls dock with Start Streaming outlined">

4. Open **YouTube Studio** (TODO: link and login) and check the stream preview there.

*You should see:* a green square and a timer at the bottom of OBS, and the stream showing in YouTube Studio. TODO: how long the delay is, and when to click "Go Live" in YouTube Studio if the event needs it.

> **[Screenshot S16]** The bottom of the OBS window while streaming: the green square and the timer.
>
> **[Screenshot S17]** YouTube Studio showing the stream preview, and the Go Live button if there is one.

## 3. Run the stream

### Changing scenes

Click a scene in the **Scenes** list. It goes **live straight away**: viewers see it as soon as you click.

A preset scene moves the camera while it is live, so **viewers see the camera move**.

<img src="images/Stream-Setup/s18-scenes-list.png" width="240" alt="The Scenes list, with Full Room - P3 picked">

### Camera Presets and Scenes
   >Preset Scenes trigger the camera to move to the preset assigned to a scene. The Independence Building has a left and a right for each scene listed. The Sacrament scene is designed to comply with the General Handbook, by not transmitting the Camera video or system audio. This scene shows a picutre of Jesus Christ with an instrumental music playlist of scarament hymns in place of the camera and microphone audio

| #Preset Number | Camera Preset Name <br> Listed in PTZ Control only | OBS Scene Name|
| :-: |:-:|:-:|
|0|Pulpit - P0|
|1|Chorister - P1|Chorister - P1|
|2|Rostrum - P2|Rostrum - P2|
|3|Full Room - P3|Full Room - P3|
|4|Piano - P4|Piano - P4|
|5|Speaker Close-up - P5|Speaker Close-up - P5|
|6|Piano and Pulpit - P6|Piano and Pulpit - P6|
|7|Organ - P7|Organ - P7|
|8|Choir - P8|Choir - P8|
|NONE|NONE|Sacrament|


<img src="images/Stream-Setup/s19-ptz-controls.png" width="420" alt="The PTZ Controls dock: the arrows, zoom, the presets and the camera">

<img src="images/Stream-Setup/s20-sacrament-scene.png" width="700" alt="The Sacrament scene: the sacrament picture with its message, and only Sacrament Music in the Audio Mixer">

### What's in a camera scene

Every camera scene has the same four sources:

- **PTZ Camera** (in Independence, **PTZ House Left** or **PTZ House Right**): greyed out with a crossed-out eye. It's hidden on purpose; leave it that way.
- **USB Audio**: the sound from the pulpit.
- **Preset - …**: moves the camera to this scene's preset when the scene goes live.
- **The camera picture** (outlined): **PTZ Camera - NDI** in Alkire and Quail (the picture comes over the network); **House Left - USB3.0 Video** or **House Right - ATEM Mini** in Independence (the picture comes through a USB capture device).

<img src="images/Stream-Setup/src-camera-scene.png" width="240" alt="Sources for an Alkire and Quail camera scene: PTZ Camera (hidden), USB Audio, Preset - Piano and Pulpit, and PTZ Camera - NDI outlined"> <img src="images/src-ind-camera-scenes.png" width="480" alt="Sources for Independence Left and Right camera scenes, with House Left - USB3.0 Video and House Right - ATEM Mini outlined">

Don't change these during a meeting. The troubleshooting below says when to open one.

### Independence: two cameras

Independence has two cameras, so **Sacrament - Independence Building** has **twice the preset scenes**: each one comes as a **Left** and a **Right** version, one for each camera (as seen from the pews). Pick the version for the camera you want: **Left Pulpit - P0** moves and shows the House Left camera, **Right Pulpit - P0** the House Right camera. **Sacrament** is not duplicated and works the same as in the other buildings.

<img src="images/Stream-Setup/ind-scenes-list.png" width="240" alt="The Independence Scenes list: Left and Right versions of every preset, P0 to P8, then Sacrament">

The **PTZ Controls** dock lists **both cameras**. The arrows, zoom and the preset list work on the **highlighted** camera only; click the other camera's name to switch. Picking a Left or Right scene also highlights its camera (that is **Auto Select Camera**, ticked in the dock's right-click menu).

<img src="images/Stream-Setup/ind-ptz-controls.png" width="480" alt="PTZ Controls in Independence: PTZ House Left with a warning sign, PTZ House Right highlighted, and the Right presets">

A **⚠** next to a camera means OBS can't reach it (here House Left, because this picture was taken at Quail, which has no House Left camera). In Independence, if you see the triangle, see [No Camera Control](#no-camera-control). **Camera Power** may also give you a clue about what's going on.

### A typical meeting

TODO: the usual order of scenes in a meeting. For example: what to be on before the meeting starts, during talks, during the sacrament, and during music.


## OBS Blade: changing scenes from a phone or tablet

**OBS Blade** is an app that changes OBS's scenes from a phone or tablet, so the person running the stream doesn't have to sit at the laptop. It connects to OBS over the network.

It runs on the **operator's own phone**. It's free; install it once:

- **iPhone or iPad:** [OBS Blade on the App Store](https://apps.apple.com/app/obs-blade/id1523915884)
- **Android:** [OBS Blade on Google Play](https://play.google.com/store/apps/details?id=com.kounex.obsBlade)

### First time: add the laptop

Do this once for each building's laptop. Your phone must already be on **Lehi** or **Liahona** Wi-Fi, and OBS must be open on the laptop.

1. **On the laptop**, in OBS, open the **Tools** menu and click **WebSocket Server Settings**, then click **Show Connect Info**. The **WebSocket Connect Info** window shows the laptop's address (**Server IP**), the **Server Password** and a **Connect QR** code. (They are blurred in these pictures because they hold the password.)

   <img src="images/Stream-Setup/blade0a-tools-menu.png" width="220" alt="OBS Tools menu with WebSocket Server Settings outlined"> <img src="images/blade0b-websocket-settings.png" width="420" alt="WebSocket Server Settings with the Show Connect Info button outlined">

   <img src="images/Stream-Setup/blade0c-connect-info.png" width="320" alt="WebSocket Connect Info window with the Connect QR outlined; the address, password and QR code are blurred">

2. **On your phone**, open OBS Blade and add the laptop one of two ways:
   - **Scan the QR code (easiest):** under **Quick Connect**, tap the **QR code** button, tap **Scan**, and point the phone at the **Connect QR** on the laptop screen. The address and password come from the code, so there's nothing to type.

     <img src="images/Stream-Setup/blade1-quick-connect.png" width="300" alt="OBS Blade Quick Connect with the QR code tab picked and the Scan button outlined">

   - **Autodiscover:** tap the **antenna** button. OBS Blade looks for OBS on the Wi-Fi and lists the laptop's address; check it matches **Server IP** in the Connect Info window and tap it. When it asks for the password, type the **Server Password** shown in the Connect Info window.

     <img src="images/Stream-Setup/blade1b-autodiscover.png" width="300" alt="OBS Blade Autodiscover with the antenna tab picked and the found laptop address outlined (address blurred)">

3. OBS Blade connects and asks for a name. Type the building name (for example **Quail Broadcast**) and tap **Save**. Next time, it is in **Saved Connections**.

   <img src="images/Stream-Setup/blade2-save-connection.png" width="300" alt="OBS Blade Save Connection box with Quail Broadcast typed in and the Save button outlined">

4. **On the laptop**, close the **WebSocket Connect Info** window and **Cancel** the settings window. They show the password, so don't leave them on screen. Don't click **Generate Password**: that would disconnect every phone already set up.

### Connect it (once per meeting)

1. Make sure OBS is open on the laptop.
2. Put your phone on the building's **Lehi** or **Liahona** Wi-Fi.
   > ⚠ **Quail:** the Wi-Fi doesn't reach the chapel **reliably**, so OBS Blade isn't a stable option there yet. Change scenes on the laptop instead.
3. Open **OBS Blade**. Under **Saved Connections**, find the one for this laptop (for example **Quail Broadcast**). When it says **Online**, tap **Connect**. (Swipe sideways if there is more than one saved connection.)

   <img src="images/Stream-Setup/blade3-connect.png" width="300" alt="OBS Blade home screen: the Quail Broadcast saved connection shows Online, with the Connect button outlined">

   If there is no saved connection for this laptop, add one first: see [First time: add the laptop](#first-time-add-the-laptop).

*You should see:* OBS Blade's **Dashboard**, with a button for each scene in OBS on the laptop.

### Use it

- Tap a scene to put it live. This works just like clicking it in OBS: it goes live straight away, and a preset scene moves the camera on air.
- The live scene has a **red outline** (here **Rostrum - P2**).
- Scroll down and open **Current OBS scene preview** to see what's going out, without walking to the laptop.
- **YouTube only:** OBS Blade can also **start and stop the stream**, the same as **Start Streaming** and **Stop Streaming** in OBS. (On Zoom it doesn't apply: Zoom uses the virtual camera, which is started on the laptop.) TODO: screenshot of the start/stop control, taken in a YouTube building.

<img src="images/Stream-Setup/blade4-scenes.png" width="300" alt="OBS Blade Dashboard: a button for each scene, Pulpit - P0 to Choir - P8 and Sacrament, with Rostrum - P2 outlined in red as the live scene"> <img src="images/blade5-preview.png" width="300" alt="OBS Blade Dashboard scrolled down: Piano and Pulpit - P6 live, and the Current OBS scene preview showing the chapel">

### If OBS Blade won't connect

- Check that OBS is open on the laptop.
- Check that your phone is on **Lehi** or **Liahona** Wi-Fi, not on mobile data. In Quail, the Wi-Fi is weak; see the note under [Connect it](#connect-it-once-per-meeting).
- Check the laptop's address in the saved connection against **Server IP** in OBS (**Tools > WebSocket Server Settings > Show Connect Info**). If it has changed, add the laptop again (see [First time: add the laptop](#first-time-add-the-laptop)).
- If it still won't connect, change scenes on the laptop itself. The stream doesn't depend on OBS Blade.

## 4. End the stream

End the meeting after the closing prayer is over. 

- **Zoom:**
  1. Click **End** (bottom right of the meeting), then **always** click **End webinar for all**. Never pick **Leave webinar**: that leaves the webinar running without you.

     <img src="images/Stream-Setup/zoom5-end-for-all.png" width="560" alt="Zoom's End choices: End webinar for all (outlined) and Leave webinar, with Cancel below">

  2. In OBS, click **Stop Virtual Camera**.
  3. Quit Zoom: click the **Zoom** icon in the top bar (top right of the screen) and click **Exit**. (Closing the window leaves Zoom running in the background.)

     <img src="images/Stream-Setup/zoom6-exit.png" width="220" alt="Zoom's top-bar menu with Exit outlined at the bottom">

- **YouTube:** click **Stop Streaming** in OBS. TODO: whether anything also needs to be done in YouTube Studio.

> **[Screenshot S25]** YouTube Studio after the stream ends, if anything needs doing there.

### Turn off the cameras

1. **Close OBS first.** Camera Power won't turn a camera off while OBS is open, because the stream would lose its picture. If you try, it says so:

   <img src="images/Stream-Setup/cp5-close-obs-first.png" width="480" alt="Close OBS first: OBS is open, so PTZ Camera can't be turned off from here">

2. **Click Camera Power in the dock**, then **Turn off** (in Independence, **Turn all off**). It asks first; click **Turn off** again:

   <img src="images/Stream-Setup/cp4-turn-off-confirm.png" width="480" alt="Turn off PTZ Camera? Cancel or Turn off">

3. The window says **Going into standby…** for a few seconds, then **Standby (off)**, and the dock icon turns **red**.

   <img src="images/Stream-Setup/cp6-camera-power-turning-off.png" width="360" alt="Camera Power while the camera goes into standby"> <img src="images/cp1b-icon-off.png" width="70" alt="The Camera Power dock icon, red: off">

TODO: putting away the equipment, shutting down the laptop.

## If something goes wrong

| Problem | What to do |
|---|---|
| Zoom hears nothing | In OBS, open **Edit > Advanced Audio Properties**. **USB Audio** must have **Audio Monitoring: Enable** ticked; so must **Sacrament Music**, which only shows while the Sacrament scene is picked (or untick **Active Sources Only**). Then check that Zoom's microphone is **OBS Mic (for Zoom)**. |
| A tone or howl in Zoom | Zoom's speaker is set to "OBS Monitoring (not for Zoom)". Change it to the laptop's sound device (**Sound Blaster Play! 3** at Quail). |
| The Zoom window won't open | Zoom is probably running in the background. Click the **Zoom** icon in the top bar (top right) and click **Open Zoom Workplace**. See [On Zoom](#on-zoom), step 2. |
| Zoom shows no picture, or the wrong camera | Check that **Start Virtual Camera** was clicked in OBS, and that Zoom's camera is **OBS Virtual Camera**. |
| **OBS Virtual Camera** isn't in Zoom's camera list | Click **Start Virtual Camera** in OBS, close Zoom's join (preview) window, then open the meeting again. It should be in the list now. |
| The music sounds choppy in Zoom | Pick **Original sound for musicians** in Zoom's audio list (the arrow next to **Audio**). |
| YouTube shows nothing | TODO |
| A camera picture is black | See [No camera picture](#no-camera-picture), below. |
| A camera doesn't move when you pick a preset scene | See [No Camera Control](#no-camera-control), below. |
| OBS Blade won't connect | See [If OBS Blade won't connect](#if-obs-blade-wont-connect). |
| A scene or dock is missing, or OBS looks different | **Not during a stream.** Afterwards, close OBS and run the configuration update. See [Resetting the OBS configuration to the defaults](../README.md#resetting-the-obs-configuration-to-the-defaults). |

<img src="images/Stream-Setup/s26-advanced-audio-properties.png" width="700" alt="Advanced Audio Properties: USB Audio at -8.0 dB with Audio Monitoring Enable ticked">

### No camera picture

Use this when the camera picture hasn't appeared **60 seconds** after turning the camera on. Work down the list:

1. **Check Camera Power.** If it doesn't say **On**, click **Turn on** again and wait another 30 seconds. (Or, in the **PTZ Controls** dock, right-click the camera and choose **Power On**.)
2. **Check the laptop's network cable.** The laptop steers the cameras over the network.
3. **Alkire and Quail:** the camera's picture also comes over the network (NDI), so the network cable carries both. If the picture is still black, double-click **PTZ Camera - NDI** in the Sources list (see [What's in a camera scene](#whats-in-a-camera-scene)). **Source name** should show the camera, **UHD CAMERA (NDI HX3, …)**. If it's blank or shows something else, pick the camera from that list and click **OK**. Otherwise click **Cancel**.

   <img src="images/Stream-Setup/ndi-source-properties.png" width="520" alt="Properties for PTZ Camera - NDI: the chapel picture, and Source name set to UHD CAMERA (NDI HX3, address blurred), outlined">
4. **Independence:**
   - **Is the pulpit turned on?** The pulpit powers the video rack. If it was off, turn it on and wait about a minute for the rack to start up.
   - **Are both USB video capture devices plugged in** to the laptop?
   - If a picture is still black, double-click its source in OBS (**House Left - USB3.0 Video** or **House Right - ATEM Mini**) and pick its **Device**.

     > **[Screenshot S5]** A capture source's properties, with the Device list open.
5. TODO: what to do if none of these work.

TODO: who to contact when something isn't working.

### No Camera Control

Use this when you have a picture, but the camera doesn't move when you pick a preset scene. Work down the list:

TODO: the checklist (to be drafted, then tried at the church).

## Shot list

*Remove this section once the pictures are in.* Press **Shift+Print Screen** on the laptop for the whole screen; each picture is cropped and highlighted afterwards. OBS Blade shots are taken on the phone or tablet itself. **Where** says when a shot can be taken:

- **VM:** now, on the test VM. It's only OBS or Zoom settings, with nothing live.
- **Sunday:** at Quail, with the real cameras, microphone and meeting.
- **Independence:** only possible in the Independence building.

| # | Shot | Section | Where |
|---|---|---|---|
| S0 | The desktop after login, with the dock | Before the broadcast 2 | **Done** (`s0-desktop.png`) |
| S1 | OBS window just opened | 1.1 | **Done** (`s1-obs-opened.png`) |
| S2 | Scene collection in the OBS title bar, and the menu | 1.2 | **Done** (`s2-title-bar.png`, `s2-scene-collection-menu.png`) |
| S3 | PTZ Controls right-click menu (Power On / Power Off) | 1.3A another way | **Done** (`s3-ptz-right-click-menu.png`) |
| CP1 | Camera Power window: standby, Turn on | 1.3A | **Done** (`cp1-camera-power-standby.png`) |
| CP2 | Camera Power window: Turning on… | 1.3A | **Done** (`cp2-camera-power-turning-on.png`) |
| CP3 | Camera Power window: On, green dock icon | 1.3A | **Done** (`cp3-camera-power-on.png`) |
| CP4 | Turn-off confirmation | 4 | **Done** (`cp4-turn-off-confirm.png`) |
| CP5 | Close OBS first | 4 | **Done** (`cp5-close-obs-first.png`) |
| CP6 | Camera Power: going into standby | 4 | **Done** (`cp6-camera-power-turning-off.png`) |
| S4 | Back on Full Room - P3 after the camera check | 1.3b | **Done** (`s4-full-room.png`) |
| S5 | Capture source properties, Device list open | No camera picture | Independence (Alkire/Quail NDI version **Done**: `ndi-source-properties.png`) |
| S28 | Sources list of a camera scene | 3 | **Done** (`src-camera-scene.png`, `src-ind-camera-scenes.png`) |
| S6 | Audio Mixer, USB Audio at a good level | 1.4 | **Done** (`s6-audio-mixer.png`) |
| S7 | Controls dock: Start Virtual Camera | Zoom 1 | **Done** (`s7-controls-virtual-camera.png`) |
| S8 | Finding and joining the meeting | Zoom 2 | **Done** (`zoom1-home.png`) |
| S9 | Zoom camera menu: OBS Virtual Camera | Zoom 3 | **Done** (`zoom2-preview-camera.png`) |
| S10 | Zoom audio settings: Microphone and Speaker | Zoom 4 | **Done** (`zoom3-audio-menu.png`) |
| S11 | Original sound for musicians: on | Zoom 5 | **Done** (`zoom3-audio-menu.png`, `zoom4-in-meeting.png`) |
| S12 | Zoom showing the OBS picture | Zoom check | **Done** (`zoom4-in-meeting.png`) |
| S13 | OBS Settings > Stream | YouTube 1 | Sunday |
| S14 | YouTube Studio: live event setup | YouTube 2 | Sunday |
| S15 | Controls dock: Start Streaming | YouTube 3 | **Done** (`s15-controls-start-streaming.png`) |
| S16 | OBS status bar while streaming | YouTube check | Sunday |
| S17 | YouTube Studio: stream preview and Go Live | YouTube check | Sunday |
| S18 | Scenes list, a scene picked and live | 3 | **Done** (`s18-scenes-list.png`) |
| S19 | PTZ Controls dock | 3 | **Done** (`s19-ptz-controls.png`) |
| IND1 | Independence Scenes list (Left / Right) | 3 | **Done** (`ind-scenes-list.png`) |
| IND2 | Independence PTZ Controls (two cameras) | 3 | **Done** (`ind-ptz-controls.png`) |
| CP7 | Camera Power, two cameras: standby, on, icons | 1.3A | **Done** (`cp-two-*.png`) |
| S20 | Sacrament scene live | 3 | **Done** (`s20-sacrament-scene.png`) |
| S22 | OBS Blade: connection screen | OBS Blade | **Done** (`blade1`-`blade3`) |
| S23 | OBS Blade: scene buttons | OBS Blade | **Done** (`blade4-scenes.png`, `blade5-preview.png`) |
| S27 | OBS Blade: start / stop the stream (YouTube) | OBS Blade | YouTube building (phone) |
| S24 | Zoom Leave or End | 4 | **Done** (`zoom5-end-for-all.png`, `zoom6-exit.png`) |
| S25 | YouTube Studio after the stream | 4 | Sunday |
| S26 | Advanced Audio Properties | Troubleshooting | **Done** (`s26-advanced-audio-properties.png`) |
