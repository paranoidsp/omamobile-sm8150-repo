# v1.2.2

Status: released. Created 2026-12-23T21:24:03+05:30.
Reference: op7: saved pacman -Q (pacq-122.txt).

## What changed

**New**

- **Screen recording is safer and easier to stop.** While it records, a red chip in the status bar shows the time; tap it to stop. Record the whole screen or an area you draw, with the phone's sound, your voice, both or neither.
- **A forgotten recording ends by itself** and is kept: when the screen goes off, when the phone is locked, after 30 minutes, at 2 GB, or when less than 1 GB is free.
- **Your PIN is never in a recording.** Locking the phone ends it, and the lock screen shows no pressed key until it has ended.

**Fixed**

- **Quick settings tiles do what you tap,** also right after opening. Before, a tap in the first moment could be undone.
- **Small grey text in Settings can be read** in every theme.
- An alarm whose file got damaged still rings. Before, it stayed silent.
- The battery page keeps asking for data use and wake-ups per app when one try fails.
- Recent apps give the memory of old pictures back: about 40 MB with ten windows, measured on a computer.
- The Tailscale tile shows "Turning off…" and "Connecting…" long enough to read.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

- Screen recording on a phone: starting, stopping and locking were tried. The sound in a recording, and that no pressed PIN key shows while one is still ending, were only tested on a computer.

**Known problems**

- **At the start of a call the earpiece can stay silent.** Switch the loudspeaker on once, then off.
- The other person may hear an echo of themselves.
- An alarm rings only while the phone is on. If it is switched off, a one-time alarm still rings when the phone starts up to 15 minutes late; a daily one is skipped until the next day.
- The phone doesn't go to sleep by itself yet; only the screen turns off. Plan on charging every day.
- The phone can restart by itself now and then.
- Don't run Android apps (Waydroid) for now.
- In some apps, if the app hangs while you tap another word and press space, a correction can replace the wrong word. Turning autocorrect off avoids it.
- If an app is slow and you tap another text box right after typing a word, the corrected word can land in the second box. Turning autocorrect off avoids it.
- On a slow web page, a correction can add letters when the same word comes twice. Turning autocorrect off avoids it; a fix is coming.
- In Qt apps, corrections stop in a one-line box once the text is longer than the box. Your text stays as you typed it.
- In apps other than Settings, tapping the same field after the Hide key may not bring the keyboard back. Tap another field first.
- Moving from Wi-Fi to mobile data can take up to a minute.
- Flashlight, rotation lock, location and NFC ignore a second tap while the first is still being carried out. Wait a moment, then tap again.
- Mobile data can be very slow in some places while it says "connected". Switching it off and on helped both times we saw it.
- The storage isn't encrypted. Someone who takes the phone apart or has it for a while can read it.
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts, swipe typing.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.24)

- The lock screen ends a screen recording at once, and shows no pressed key, pattern line or keyboard until it has ended, so that no PIN is in a video.

### Settings (omamobile-settings 0.2.0-35)

- An alarm whose file got damaged still rings, as a plain alarm. Before, its timer was removed and it stayed silent. `mobile-os alarm list` shows it as damaged, with the command that deletes it.
- Small text in Settings can be read in every theme.

### Phone shell (omamobile-shell 0.2.185-1.20)

- Screen recording: a red chip with the time in the status bar while it records; a tap on it stops. Record the whole screen or an area you draw, with the phone's sound, your voice, both or none.
- A recording now ends by itself, and is kept, when the screen goes off, when the phone is locked, after 30 minutes, at 2 GB, or when less than 1 GB is free. Before, a forgotten one ran until the storage was full.
- The PIN you type on the lock screen is never in a recording: the lock ends it, and shows no pressed key until it has ended. A recording that ends late loses its last seconds.
- Over a full-screen app, which hides the status bar, a small red dot at the top right says that the screen is recorded.
- A tile in quick settings does what the tap says, also right after opening. Before, a tap in the first moment could be undone, and the next one did nothing.
- The Tailscale tile shows "Turning off…" and "Connecting…" long enough to read. Once it is on again, the old "Tailscale is off" notices go.
- The battery page keeps asking for data use and wake-ups per app when one try fails. Before, it said "not measured" until the page was opened again.
- Recent apps give the memory of old pictures back: about 40 MB with ten windows.

## Package versions since v1.2.1

- omamobile-omarchy 0.1.66-1.23 -> 0.1.66-1.24  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51360558701 src=parano)
- omamobile-settings 0.2.0-32 -> 0.2.0-35  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51367049465 src=parano)
- omamobile-settings-app 0.2.0-32 -> 0.2.0-35  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51367049465 src=parano)
- omamobile-shell 0.2.185-1.17 -> 0.2.185-1.20  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51367049465 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
