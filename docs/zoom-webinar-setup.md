# Creating a Zoom Webinar for a Broadcast

This guide walks through setting up a Zoom webinar for a broadcast, such as a weekly Sacrament Meeting, using the Zoom web portal at [zoom.us](https://zoom.us).

> **One-off webinars:** Setting up a single webinar (for example, a special meeting) is almost the same. Just leave **Recurring webinar** unchecked in step 5.

## Before you start

- You need the Zoom account username (email) and password for your unit.
- **Need help with your account?** Contact the **State Technology Specialist**.
- Zoom has two web layouts: the **classic** layout and the **new experience**. You switch between them with the **Try new experience** switch at the top of the page. This guide covers both. Where the steps differ, expand the section for the layout you're using.
- In the screenshots, **red boxes** show where to click. Names, meeting IDs and links are blurred on purpose.

> **Note:** Zoom is rolling out the new web layout and will eventually replace the classic one. Screens may change.

## Steps

### 1. Sign in

1. Go to [zoom.us/signin](https://zoom.us/signin).
2. Enter the account email in the **Enter email, Zoom Mail or phone number** field and click **Next**.
3. Enter the password and sign in.

> Sign in with the regular username and password. Don't use the SSO, Apple, Google, Facebook or Microsoft buttons.

### 2. Start on the My Profile page

After you sign in, Zoom opens the **My Profile** page by default. Look at the **Try new experience** switch at the top to see which layout you're in.

<details>
<summary><b>Classic layout</b> (switch off)</summary>

![My Profile page in the classic layout](images/zoom-webinar-setup/01-my-profile-classic.png)

</details>

<details>
<summary><b>New experience</b> (switch on)</summary>

![My Profile page in the new experience](images/zoom-webinar-setup/01-my-profile-new.png)

</details>

### 3. Open Webinars

<details>
<summary><b>Classic layout</b></summary>

In the left sidebar, click **Webinars**. It's below **Meetings** and above **Webinars Plus**.

The page has **Upcoming**, **Previous** and **Webinar Templates** tabs across the top.

![Webinars page in the classic layout](images/zoom-webinar-setup/02-my-webinars-classic.png)

</details>

<details>
<summary><b>New experience</b></summary>

The new layout has no Webinars link in the left sidebar.

1. Click the **grid icon** (nine squares, labeled **Zoom Products**) in the top right.
2. Click **Webinars**.

![Zoom Products menu with Webinars highlighted](images/zoom-webinar-setup/02a-product-menu-new.png)

**Upcoming**, **Previous** and **Webinar Templates** appear in the left sidebar.

![Webinars page in the new experience](images/zoom-webinar-setup/02-my-webinars-new.png)

</details>

The page can take a while to load on a slow connection.

### 4. Click Schedule a Webinar

Click **+ Schedule a Webinar**, the blue button at the top right of the list. It's in the same place in both layouts.

This opens the **Schedule a Webinar** form. Wait for the loading spinner to finish. On a slow connection, such as a phone hotspot, this can take a minute or more.

<details>
<summary><b>Screenshot</b>: blank form (classic layout)</summary>

![Blank Schedule a Webinar form](images/zoom-webinar-setup/03-schedule-form-empty-classic.png)

</details>

### 5. Fill out the form

Use these settings. Replace anything in `<angle brackets>` with your own details.

| Setting | What to enter |
|---|---|
| **Topic** | `<Unit name> <Meeting name>`, for example `<Ward name> Sacrament Meeting` |
| **Description** | A short line about the broadcast, for example `Weekly <meeting name> broadcast of the <unit name>` |
| **Template** | None |
| **When** | The date of the first meeting, with the time set **5 minutes before the meeting starts** |
| **Duration** | The meeting length plus **5 minutes on each end** (5 minutes before and 5 minutes after). **Sacrament meetings: 1 hr 10 min.** |
| **Time Zone** | Your local time zone |
| **Recurring webinar** | ✅ Checked for a regular meeting. Leave it unchecked for a one-off. |
| ↳ **Recurrence** | How often the meeting happens, for example Weekly |
| ↳ **Repeat every** | 1 (week) |
| ↳ **Occurs on** | The day the meeting is held |
| ↳ **End date** | **By** the date of the last meeting you want covered. Zoom allows a maximum of 60 occurrences. |
| **Registration** | ☐ Unchecked |
| **Authentication** | ☐ Both options unchecked |
| **Passcode** | ☐ Unchecked |
| **Video: Host** | On |
| **Video: Panelists** | On |
| **Audio** | Both (Telephone and Computer Audio) |
| **Q&A** | ☐ Unchecked |
| **Enable Practice Session** | ✅ Checked |
| **Enable HD video for screen shared video** | ☐ Unchecked |
| **HD video quality** | ✅ Checked, set to **Full HD (1080P)** |
| **Automatically record webinar** | ☐ Unchecked |
| **Include email address in attendee report** | ☐ Unchecked |
| **Approve or block entry for users from specific countries/regions** | ✅ Checked. Only allow users from: **United States** |
| **By default, attendees can chat with** | **No one** |
| **Alternative Hosts** | Leave blank |

**Example:** for an 11:00 AM meeting every Sunday, set the start time to **10:55 AM**, the duration to **1 hr 10 min**, and the recurrence to **Weekly on Sun**, ending on the last Sunday of the year.

> **Why 5 minutes on each end?** Starting 5 minutes early gives you time to get the broadcast running before people join. Adding 5 minutes at the end leaves room if the meeting runs a little long.

<details>
<summary><b>Screenshots of the completed form</b>: classic layout</summary>

> These were taken on the webinar's **Edit** page, which shows the same fields as the Schedule form. On the Schedule form, the button at the bottom says **Schedule** instead of **Save**.

![Topic, time and recurrence settings](images/zoom-webinar-setup/03-schedule-form-1-classic.png)

![Registration, passcode, video, audio and options](images/zoom-webinar-setup/03-schedule-form-2-classic.png)

![Remaining options](images/zoom-webinar-setup/03-schedule-form-3-classic.png)

</details>

<details>
<summary><b>Screenshots of the completed form</b>: new experience</summary>

![Topic, time and recurrence settings](images/zoom-webinar-setup/03-schedule-form-1-new.png)

![Registration, passcode, video, audio and options](images/zoom-webinar-setup/03-schedule-form-2-new.png)

![Remaining options and the Schedule button](images/zoom-webinar-setup/03-schedule-form-3-new.png)

</details>

### 6. Click Schedule

Scroll to the bottom of the form and click **Schedule**.

Zoom opens the webinar's **Manage** page. Check that the **Time** line shows the right start time, the weekly schedule and the occurrence count, for example "Every week on Sun, until Dec 26, 2027, 52 occurrence(s)."

<details>
<summary><b>Classic layout</b></summary>

![Manage page for the new webinar, classic layout](images/zoom-webinar-setup/04-webinar-created-classic.png)

</details>

<details>
<summary><b>New experience</b></summary>

![Manage page for the new webinar, new experience](images/zoom-webinar-setup/04-webinar-created-new.png)

</details>

### 7. Copy the invite link and send it to unit leaders

On the webinar's **Manage** page (**Details** tab), find **Invite Link**. Click the **copy** icon next to the link.

![Invite Link with the copy icon outlined](images/zoom-webinar-setup/05-copy-invite-link-classic.png)

Send the link to your **unit leaders** so they can share it with members who will watch the broadcast.

> For a recurring webinar, the same invite link works for every occurrence. You only need to send it once.

<!-- TODO: further steps (Practice Session, Live Streaming, etc.) -->

## Troubleshooting

- **Can't sign in or don't have the password:** Contact the State Technology Specialist.
- **A page stays blank or keeps showing a spinner:** Wait or reload. A slow connection, such as a phone hotspot, can make Zoom pages take a minute or more to load.
