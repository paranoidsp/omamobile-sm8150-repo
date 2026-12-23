# v1.2.0

Status: released. Created 2026-12-23T18:24:39+05:30.
Reference: op7: saved pacman -Q (op7-v120.txt).

## What changed

**New**

- **Tailscale tile in quick settings.** Tap it to connect or disconnect. A long press shows your devices and lets you choose an exit node. Add it with the pencil in quick settings. While it is off, your other
  devices can't reach the phone.
- **Battery page: data and wake-ups per app.** See how much each app sent and received, over Wi-Fi and mobile data, and which apps kept waking the processor while the screen was off. Only sums are kept, and
  only on the phone. Each can be switched off in Settings > Power & Battery.
- **The phone leaves a Wi-Fi that has no internet.** After a minute or two it uses mobile data, or another saved Wi-Fi that works. Such a Wi-Fi shows a warning mark in the status bar. If you don't want it to
  use mobile data for this, turn off Settings > Connectivity > Leave Wi-Fi without internet.
- **The lock screen shows how fast the phone charges,** and can hide the text of notifications (Settings > Lock & Security).

**Better**

- **Back goes back a page** in the browser and in web apps, and closes quick settings, recent apps and the app list. In a full-screen video the first swipe shows the arrow; a second one within 3 seconds leaves
  the video.
- **Recent apps** start with the app you used last, open sooner, and no longer show empty cards.
- **A swipe up from the bottom edge** also closes the Wi-Fi, Bluetooth, mobile network, system monitor, battery and update pages.
- The app list no longer stops half open. The Wi-Fi bars no longer flicker.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

- Leaving a Wi-Fi without internet: a phone noticed it after 69 to 78 seconds and showed the mark. The switch to mobile data or to another Wi-Fi was only tested on a computer.

**Known problems**

- **To stop or snooze an alarm you have to unlock the phone.** On the lock screen it has no buttons, and the screen goes dark after about 10 seconds while it rings on. Buttons there come in a later update.
- **At the start of a call the earpiece can stay silent.** Switch the loudspeaker on once, then off.
- The other person may hear an echo of themselves.
- **Do not disturb switched on in the Settings app doesn't keep alarms off** while the phone is on ring or vibrate. Use the tile or the alert slider for that. A setting for it comes in a later update.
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
- A tap on a quick settings tile can do nothing, mostly just after you open quick settings. Tap it again.
- After sleep, the clock in the status bar can show the old time for up to a minute.
- Mobile data can be very slow in some places while it says "connected". Switching it off and on helped both times we saw it.
- The storage isn't encrypted. Someone who takes the phone apart or has it for a while can read it.
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts, swipe typing.

### Battery stats (omamobile-battery-stats 0.4.0)

- Data use per app: how much each app sent and received over Wi-Fi, mobile data and the VPN (`omamobile-battery network`). Only sums; never what or with whom.
- Wake-ups per app: which apps keep taking the processor out of idle, also with the screen off (`omamobile-battery wakeups`).
- Each has a switch in Settings > Power & Battery. Nothing leaves the phone.

### Both phones (omamobile-device-sm8150-oneplus 0.4.0)

- A Wi-Fi that is connected but has no internet is noticed within about a minute (before: over five). Mobile data carries on until the Wi-Fi works again. While Wi-Fi works, this uses no mobile data.
- When Wi-Fi has no internet for a while, the phone moves to another saved network in range that has it. It stays away from the bad one for 10 minutes or more, and does not jump back and forth. A network you picked yourself is only left if it had internet and lost it; pick it again and the phone stays there.
- New: Settings > Connectivity > Leave Wi-Fi without internet, on by default. Off, the phone stays on such a Wi-Fi and does not use mobile data instead, which can cost money. Away from Wi-Fi mobile data works as always.
- On a Wi-Fi with several access points, the phone no longer wastes seconds on ones that never let it in. It still moves to a better one.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.22)

- Settings > Lock & Security > Hide notification text: the lock screen then shows which app has a message, but not the message, and no music titles. Off by default.
- While the phone charges, the lock screen shows how fast, under the date: "Charging · 1,234 mA". A slow cable or charger is seen at once.

### Phone shell (omamobile-shell 0.2.185-1.15)

- The back gesture goes back a page in the browser and in web apps. Before, it did nothing there. In a full-screen video the first swipe shows the arrow, and a second one within 3 seconds leaves the video.
- The back gesture closes quick settings, recent apps and the app list. Before, a swipe from the edge did nothing there, or went to the home screen.
- Recent apps: the app used last comes first, so the one before is always the next card. They open sooner, and a swipe glides to a card in one move.
- Recent apps opened while the keyboard is up no longer show empty cards.
- The app list no longer jumps back half open when something else opens or closes it while a finger is still on it.
- A swipe up from the bottom edge closes the Wi-Fi, Bluetooth, mobile network, system monitor, battery and update pages. Before, it did nothing, or opened recent apps over them.
- A swipe up on the notifications in the shade closes the shade.
- Battery page, new list "Data": how much each app sent and received, over Wi-Fi and mobile, the biggest first. Tap an app for its hours (days over a month, months over a year).
- Battery page, "Wake-ups": which apps woke the processor while the screen was off, with their hours, above what woke the phone from sleep.
- Both need battery stats 0.4. What wasn't measured says so; it doesn't show as zero.
- New tile in quick settings: Tailscale. Tap it to connect or disconnect; the arrow or a long press shows this phone's name, which of your devices are online, and the exit node (none unless you choose one). It never signs you in or out. While it is off, your other devices can't reach the phone, and it says so. Add it with the pencil in quick settings.
- A Wi-Fi that is connected but has no internet shows a warning mark on its bars in the status bar, also while mobile data carries on. The Wi-Fi list says "Connected, no internet", or "Connected, asks to sign in" for a hotel or train network.
- The Wi-Fi bars don't flicker any more when the signal is right between two steps.

## Package versions since v1.1.1

- omamobile-battery-stats 0.3.0-1 -> 0.4.0-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51326459536 src=para)
- omamobile-device-sm8150-oneplus 0.3.0-1 -> 0.4.0-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51331049462 src=parano)
- omamobile-omarchy 0.1.66-1.20 -> 0.1.66-1.22  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51331049462 src=parano)
- omamobile-shell 0.2.185-1.11 -> 0.2.185-1.15  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51331049462 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
