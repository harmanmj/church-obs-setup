# Archived OBS scene collections

Scene collections that are no longer installed by the setup, kept here so they can be looked at or brought back.
This branch holds only these collections; the current ones are in `obs-configuration/` on `main`.
The tag `archive-scene-collections` points here too, so they stay even if this branch is deleted.

To use one again: in OBS, **Scene Collection > Import**, pick the `.json` file, then pick the cameras, microphone
and NDI sources on its sources (they depend on the computer). File paths are filled in for the church computers
(user `broadcast`: the sacrament graphic and playlist in `/home/broadcast/Documents/sacrament/`, the notch filter
plugins in `/home/broadcast/.vst/`), and the microphone is set to the computer's default input, so pick the USB
Audio device on the "USB Audio" source. To bring one back into `obs-configuration/` for setup to install, change
those back to the `@HOME@` and `@AUDIO_DEVICE@` placeholders the current collections use.

| Folder | What it was for | Last changed |
|---|---|---|
| `primary-program/` | Primary Program in a one-camera building, with FreeShow lower thirds over NDI and a Program Final - P9 scene (see its README) | 2026-11-07 |
| `stake-conference/` | Stake Conference, mainly at Independence (two cameras), with FreeShow lower thirds over NDI (see its README) | 2026-11-06 |
| `single-camera/` | The general one-camera collection (Alkire and Quail) that Primary Program was based on | 2026-11-06 |
| `dual-camera/` | The general two-camera collection (Independence) that Stake Conference was based on | 2026-11-06 |
| `alkire-and-quail/` | The Alkire and Quail collection before the November split into Sacrament and Stake Meeting collections | 2026-11-15 |
| `independence-building/` | The Independence collection before the November split (see its README) | 2026-11-15 |
| `stake-meeting-independence-control/` | The Independence control laptop: watched and steered both cameras from the main OBS over its WebSocket; retired 2026-12-06 (see its README) | 2026-11-17 |

They were retired when `main` moved to the five current collections (Sacrament and Stake Meeting for each
building, plus the Independence control collection) in November 2026.
