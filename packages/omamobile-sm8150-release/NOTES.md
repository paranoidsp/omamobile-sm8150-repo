# v1.1.1

Status: released. Created 2026-12-23T16:24:57+05:30.
Reference: op7: saved pacman -Q (op7-v111.txt).

## What changed

**Fixed: alarms and vibration**

- **Alarms keep ringing until you answer them.** In v1.1.0 an alarm stopped by itself after a few seconds, without a sound, when Do not disturb was on or an app filled the screen. Now it rings for up to
  5 minutes, lights the screen, and has the Alarms volume whatever the ringer's is. Only Dismiss or Snooze ends it: if you swipe it away, it comes back.
- **Alarms follow the sound mode:** on vibrate they ring out loud, on silent they stay off. Both can be changed in Settings > Sound & Haptics, Alarms. The Do not disturb tile and the lowest position of the
  alert slider switch the phone to silent, so alarms stay off there too.
- **Vibration no longer stops for good.** A notification that came while the phone was busy could switch it off for calls and messages too, until the next restart.
- **Snooze works however long the alarm has been ringing.** Before, it could be lost after a minute and a half, and the alarm didn't ring again. It also works more than once, and for a daily alarm.

**After the update, restart the phone once.** The new vibration and the alarms' permission are only read when it starts.

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Known problems**

- **To stop or snooze an alarm you have to unlock the phone.** On the lock screen it has no buttons, and the screen goes dark after about 10 seconds while it rings on. Buttons there are planned for v1.2.
- **At the start of a call the earpiece can stay silent.** Switch the loudspeaker on once, then off.
- The other person may hear an echo of themselves.
- **Do not disturb switched on in the Settings app doesn't keep alarms off** while the phone is on ring or vibrate. Use the tile or the alert slider for that. A setting for it comes in v1.2.
- If nobody answers an alarm for 5 minutes, it goes quiet but its card stays, and the buttons on it then do nothing.
- An alarm rings only while the phone is on. If it is switched off, a one-time alarm still rings when the phone starts up to 15 minutes late; a daily one is skipped until the next day.
- The phone doesn't go to sleep by itself yet; only the screen turns off. Plan on charging every day.
- The phone can restart by itself now and then.
- Don't run Android apps (Waydroid) for now.
- In some apps, if the app hangs while you tap another word and press space, a correction can replace the wrong word. Turning autocorrect off avoids it.
- On a slow web page, a correction can add letters when the same word comes twice. Turning autocorrect off avoids it; a fix is coming.
- In Qt apps, corrections stop in a one-line box once the text is longer than the box. Your text stays as you typed it.
- In apps other than Settings, tapping the same field after the Hide key may not bring the keyboard back. Tap another field first.
- Moving from Wi-Fi to mobile data can take up to a minute.
- Mobile data can be very slow in some places while it says "connected". Switching it off and on helped both times we saw it.
- The storage isn't encrypted. Someone who takes the phone apart or has it for a while can read it.
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts, swipe typing.

### OnePlus 7 (omamobile-device-guacamoleb 0.2.2)

- A notification that comes while the phone is busy no longer switches vibration off for good (feedbackd's timer fault); it is two short buzzes closer together.

### OnePlus 7T (omamobile-device-hotdogb 0.2.4)

- A notification that comes while the phone is busy no longer switches vibration off for good (feedbackd's timer fault); it is two short buzzes closer together.

### Settings (omamobile-settings 0.2.0-30)

- Snooze also works on an alarm that has rung for more than a minute and a half. Before, that snooze could be lost, and the alarm didn't ring again.
- An alarm no longer goes quiet after a few seconds while Do not disturb is on or an app is in full screen. Only Dismiss or Snooze ends it: swiped away, or after a restart of the shell, it keeps ringing and comes back, for up to 5 minutes.
- Vibration no longer stops for good after a notification that came while the phone was busy. It then stayed off for calls and messages too, until the next restart. A notification is now two short buzzes closer together.
- Alarms: on vibrate they ring out loud, on silent they stay off. Both can be changed under Sound & Haptics, Alarms. They have the Alarms volume, whatever the ringer's is.
- Alarms ring until you dismiss them and light the screen. One set for a time probably showed only its banner before, without a sound. Snooze works a second time, and for daily alarms. The alarm command `mobile-os` now comes with this package.

## Package versions since v1.1.0

- omamobile-device-guacamoleb 0.2.1-1 -> 0.2.2-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51291684990 src=parano)
- omamobile-device-hotdogb 0.2.3-1 -> 0.2.4-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51291684990 src=parano)
- omamobile-settings 0.2.0-27 -> 0.2.0-30  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51306186289 src=parano)
- omamobile-settings-app 0.2.0-27 -> 0.2.0-30  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51306186289 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
