# v1.1.0

Status: released. Created 2026-12-23T13:50:33+05:30.
Reference: op7: saved pacman -Q (op7-without-omamobile-waydroid.txt).

## What changed

**Fixed: a restart could damage files (kernel r21)**

- When the modem stopped, at every restart and on both phones, a small part of memory was cleared while Linux was still using it. In rare cases that could damage files. That memory is now kept apart.
  In our test, 484 pages were cleared with the old kernel and none with the new one. We ran the test once on each.
- **The update doesn't start the new kernel by itself.** Until you do these steps you still have the fault:
  1. Install the update as usual. Save your work first: its restart still runs the old kernel.
  2. In a terminal: `sudo omamobile-sm8150-boot-update write --force`
  3. Save your work again and restart. `uname -r` then ends in `r21`.

**Settings that stay**

- **Airplane mode switched in Settings stays on.** It no longer goes back by itself after 15 seconds.
- A theme, font, power profile or window layout that you choose outside Settings is still there after a restart, and Settings shows it.
- If the desktop fails to start three times and the phone goes back to its last good settings, airplane mode, Wi-Fi, mobile data and location stay as they are.

**New**

- **USB connection** in Settings > Connectivity: network, network and a text login, or charging only. After a restart it is always network again.
- **Battery page:** "time left" and "time to full" learn from your own charges and use. The phone looks every two days, and only takes new values that would have been better.
- **Large updates by themselves**, while the phone charges with the screen off. **Off until you turn it on** in Settings > System > Updates.
- Small updates can now bring a background service without asking for a restart.

**Fixed**

- After you close the keyboard with its Hide key in Settings, tapping the same field brings it back.
- On the 7T, a new notice about a hot battery replaces the last one.
- On the lock screen, the line about entering your password no longer runs across the clock.

**Tested less than v1.0**

These parts were tested on a computer but not on a phone: going back to the last good settings after three failed starts,
large updates by themselves, and restarting a background service after a small update.

**Known problems**

- **At the start of a call the earpiece can stay silent.** Switch the loudspeaker on once, then off.
- The other person may hear an echo of themselves.
- The phone doesn't go to sleep by itself yet; only the screen turns off. Plan on charging every day.
- The phone can restart by itself now and then.
- **Set to "vibrate", the phone may not vibrate, not even for a call.** Seen on the OnePlus 7; the cause isn't proven. Leave the phone on "ring" if you need to notice calls.
- Don't run Android apps (Waydroid) for now.
- In some apps, if the app hangs while you tap another word and press space, a correction can replace the wrong word. Turning autocorrect off avoids it.
- In Qt apps, corrections stop in a one-line box once the text is longer than the box. Your text stays as you typed it.
- In apps other than Settings, tapping the same field after the Hide key may not bring the keyboard back. Tap another field first.
- Moving from Wi-Fi to mobile data can take up to a minute.
- Mobile data can be very slow in some places while it says "connected". Switching it off and on helped both times we saw it.
- The storage isn't encrypted. Someone who takes the phone apart or has it for a while can read it.
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts, swipe typing.

### Battery stats (omamobile-battery-stats 0.3.0)

- Time left and time to full learn from this phone: how much its battery really holds, how fast it takes the last part of a charge, and how you usually use it. It looks every two days, on the phone itself. New values are only used if they would have been better on charges and days it did not learn from; otherwise the old ones stay.
- `omamobile-battery tune --dry-run` shows what it would change and how far off the estimates are; `sudo omamobile-battery tune --reset` starts again.
- A raised history limit with a typo in it no longer falls back to 50 MB and deletes the rest.

### OnePlus 7T (omamobile-device-hotdogb 0.2.3)

- The phone log no longer counts mobile data that was turned off by hand as a failure.
- A new battery temperature notice takes the place of the last one, so they no longer pile up on the screen.

### Both phones (omamobile-device-sm8150-oneplus 0.3.0)

- New: Settings > Connectivity > USB connection. Network is how the phone always starts. Network and console adds a text login over the cable that asks for your password. Charging only shows the computer nothing.
- After every restart it is Network again. Charging only is refused when the cable is the only way to reach the phone, and ends by itself when Wi-Fi and Tailscale are both gone for 3 minutes.

### Updates (omamobile-sm8150-update 0.6.0)

- Small updates that bring a background service (the battery recorder, the app launchers) no longer ask for a restart of the phone. The service is restarted right away and checked; if it doesn't run, the update is undone. A service you stopped or switched off stays so.
- New switch in Settings > System > Updates: "Install large updates automatically", off until you turn it on. Whole releases then come in while the phone charges with the screen off. It restarts by itself, checks itself, and goes back if something is broken. A notification says how it went.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.20)

- On the lock screen, "Enter your password once after a restart" no longer runs across the clock.

### Settings (omamobile-settings 0.2.0-27)

- Airplane mode switched in Settings stays: it no longer goes back by itself after 15 seconds without a tap on Keep.
- When the phone goes back to its last good settings after three bad starts, airplane mode, Wi-Fi, mobile data, location and the like stay as they are.
- A theme or font chosen in Omarchy's own menu, or with the dark theme tile, stays after a restart, and Settings shows it.
- The same for the power profile (battery saver tile, power card) and the window layout.
- Choosing in Settings what a tile had switched away from works at the first tap.
- After the keyboard's Hide key, tapping the same text field brings the keyboard back.

### Phone shell (omamobile-shell 0.2.185-1.11)

- Battery page: time to full and time left use what the phone has learned from its own charges and use (with battery stats 0.3).
- Battery page: a tap inside a chosen stretch shows everything again.

## Package versions since v1.0.0

- linux-omamobile-sm8150 7.0.0.r20-2 -> 7.0.0.r21-2  (K=~/mobile-os-artifacts/kernel/omamobile-7.0.0-21; cd packages/linux-omamobile-sm8150; ./s)
- omamobile-battery-stats 0.2.1-1 -> 0.3.0-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51267476401 src=para)
- omamobile-device-hotdogb 0.2.2-1 -> 0.2.3-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51259789384 src=parano)
- omamobile-device-sm8150-oneplus 0.2.2-1 -> 0.3.0-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51259789384 src=parano)
- omamobile-omarchy 0.1.66-1.17 -> 0.1.66-1.20  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51259789384 src=parano)
- omamobile-settings 0.2.0-26 -> 0.2.0-27  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51259789384 src=parano)
- omamobile-settings-app 0.2.0-26 -> 0.2.0-27  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51259789384 src=parano)
- omamobile-shell 0.2.185-1.8 -> 0.2.185-1.11  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51259789384 src=parano)
- omamobile-sm8150-update 0.4.0-1 -> 0.6.0-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51267465254 src=parano)
- kernel op7: 7.0.0-sm8150-omamobile-r20 -> 7.0.0-sm8150-omamobile-r21
- kernel op7t: 7.0.0-sm8150-omamobile-r20 -> 7.0.0-sm8150-omamobile-r21

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
