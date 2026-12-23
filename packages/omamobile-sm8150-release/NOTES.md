# v1.2.1

Status: released. Created 2026-12-23T19:45:58+05:30.
Reference: op7: saved pacman -Q (op7-v121.txt).

## What changed

**New**

- **Stop or snooze an alarm without unlocking.** The lock screen shows two large buttons, Snooze and Dismiss, and stays lit while the alarm rings. Either volume key snoozes. The phone stays locked.
- **Alarms and Do not disturb.** While Do not disturb is on, alarms stay off. If you want them to ring anyway, change it in Settings > Sound & Haptics, Alarms. Changing the sound mode now says what alarms will do.
- **Missed alarms.** An alarm nobody answers for 5 minutes leaves "Missed alarm" with its time.
- **Settings > Apps** lists the apps on the phone. With an app store installed, it also shows each store app's size, who published it and what it may use. The store itself comes in a later update.

**Fixed**

- **The clock is right at once after sleep.** Before, it could show the old time for up to a minute.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

- Settings > Apps was tried on a phone without an app store. The size, publisher and permissions of store apps were only tested on a computer.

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
- A tap on a quick settings tile can do nothing, mostly just after you open quick settings. Tap it again.
- Mobile data can be very slow in some places while it says "connected". Switching it off and on helped both times we saw it.
- The storage isn't encrypted. Someone who takes the phone apart or has it for a while can read it.
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts, swipe typing.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.23)

- A ringing alarm has two big buttons on the lock screen, Snooze and Dismiss: no need to unlock. The screen stays lit while it rings. With "Hide notification text" on, the alarm's name isn't shown.

### Settings (omamobile-settings 0.2.0-32)

- New: Settings > Apps. Every app from the store with its size, who published it, whether Flathub verified them ("Not verified" in plain words) and what it may use. Open and remove from there.
- The app store shows only apps with a verified publisher. A switch on the Apps page turns that off.
- Do not disturb has its own row under Alarms: while it is on alarms stay off, unless you choose otherwise. The alert slider's silent follows the row for silent.
- An alarm nobody answers for 5 minutes leaves "Missed alarm" instead of a card whose buttons do nothing.
- A row says "Stay off" where it said "Off".

### Phone shell (omamobile-shell 0.2.185-1.17)

- The clock in the status bar, on the home screen and in quick settings is right at once after sleep. Before, it could show the old time for up to a minute.
- A volume key snoozes a ringing alarm, also on the locked phone.
- An app from the app store opens from Settings > Apps right after its install, before the next login.
- Switching the sound mode says what alarms do then: "Vibrate, alarms ring", "Silent, no alarms". Do not disturb says it too, also on its tile.

## Package versions since v1.2.0

- omamobile-omarchy 0.1.66-1.22 -> 0.1.66-1.23  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51337058267 src=parano)
- omamobile-settings 0.2.0-30 -> 0.2.0-32  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51337058267 src=parano)
- omamobile-settings-app 0.2.0-30 -> 0.2.0-32  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51337058267 src=parano)
- omamobile-shell 0.2.185-1.15 -> 0.2.185-1.17  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51337058267 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
