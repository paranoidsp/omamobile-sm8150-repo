# v1.0.0

Status: released. Created 2026-12-23T10:01:30+05:30.
Reference: op7t: pacman -Q over ssh.

## What changed

The first release meant for carrying: an OnePlus 7T, or a OnePlus 7 without a SIM, as a second device. It's a Linux computer in the shape of a phone, with
calls and texts. It isn't a replacement for your only phone.

**What it does**

- **Calls and texts** over LTE on the 7T.
- **Internet** over Wi-Fi and mobile data, and a hotspot.
- **The full Linux desktop, shaped for touch:** an app list, quick settings, notifications, terminals, browsers and the usual Arch packages.
- **Keyboard and dictation:** suggestions and autocorrect, with ordinary slang left alone. Dictation writes into any text field.
- **Lock:** a PIN or a password, and a swipe pattern if you like. After a restart it asks for the password. You can change the password in Settings.
- **Settings:** display, sound, network, battery, lock and updates in one app. Most changes can be undone.
- **Battery:** charging can stop at a level you choose, with "Charge to 100 % once" for before a trip.
- **Heat:** the 7T charges slowly from 43 °C and stops at 45 °C.
- **Battery page:** a graph of the charge and which apps used it.
- **Camera:** photos from the back and front cameras.
- **Updates** take a snapshot first and check the phone after the restart. If something is broken, the phone goes back by itself. "Previous snapshot" in the power
  menu does the same by hand.
- **Small updates** install themselves on Wi-Fi, without a restart. A switch in Settings turns that off.

**Changed most since v0.5.6**

- The OnePlus 7's storage runs at a speed where it no longer makes errors, and two ways the storage could hang are fixed on both phones.
- The swipe pattern and changed settings are still there after a restart.
- Mobile data reconnects by itself when the network drops it.
- **Airplane mode** switches the mobile radio off, and it stays off after a restart. A real call right after it hasn't been tried yet. Use the button in quick settings. In Settings, tap "Keep" within 15 seconds, or it goes back by itself and the radio is on again.
- Mobile data that you switched off stays off after a restart.
- If the modem crashes, the phone restarts once by itself to bring calls and data back.

**Known problems**

- **At the start of a call the earpiece can stay silent.** Switch the loudspeaker on once, then off.
- The other person may hear an echo of themselves.
- **Switch airplane mode on with the quick settings tile.** The switch in Settings asks "Keep?" and goes back by itself after 15 seconds without a tap.
- The phone doesn't go to sleep by itself yet; only the screen turns off. Plan on charging every day.
- The phone can restart by itself now and then.
- **On the OnePlus 7, part of the memory was found overwritten with zeros during a restart, twice**, both times on older kernels and after more than an hour
  and a half of use. The phone then hung and restarted. The disk was checked after the second time and is sound. We don't know the cause. With this release's
  kernel plus extra checks, 20 restarts in a row, minutes after a start, were clean. One restart after two hours of use, Android included, was clean too. The fault may be
  gone or just rare. It was never seen on the 7T.
- Don't run Android apps (Waydroid) for now. The second time, Android was running.
- In Qt apps, corrections stop in a one-line box once the text is longer than the box. Your text stays as you typed it.
- After you close the keyboard with its Hide key, tapping the same field doesn't bring it back. Tap another field first.
- On the 7T, notices about a hot battery can pile up in the notification list.
- Moving from Wi-Fi to mobile data can take up to a minute.
- The storage isn't encrypted. Someone who takes the phone apart or has it for a while can read it.
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts, swipe typing.

### Battery stats (omamobile-battery-stats 0.2.1)

- Time left follows a sudden heavy load, such as maps after a quiet day, within half an hour instead of several hours. Before, it could promise more than twice the time that was left.

### OnePlus 7T (omamobile-device-hotdogb 0.2.2)

- After airplane mode the phone checks that VoLTE calls work again, and repairs it if not.

### Both phones (omamobile-device-sm8150-oneplus 0.2.2)

- The parts of the flash that hold the modem's calibration (IMEI), the bootloaders and Android are read-only while the phone runs, so a wrong command can't erase them. Active after the next restart.
- Airplane mode lasts over a restart: the phone starts without sending anything on the mobile network. Calls and texts work again up to a minute after you turn it off.
- Mobile data that you switched off stays off after a restart. Before, it came back.

### Updates (omamobile-sm8150-update 0.4.0)

- Small updates (apps, camera, skills) install themselves, without a restart: after a start and every six hours, on Wi-Fi, never during a call. Only versions that passed on the lab phone. If something stops working, the old version goes back on by itself and that update isn't tried again. The same if the phone goes off in the middle.
- New switch in Settings > System > Updates: "Install small updates automatically", on by default. It says what came in last.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.17)

- The phone no longer looks for updates by itself while on mobile data or a metered Wi-Fi. After each restart that loaded about 12 MB. Looking for updates by hand still works anywhere.

### Phone shell (omamobile-shell 0.2.185-1.8)

- Android apps always fill the screen, also with a second one open. Before, the app was then drawn in the top half. Tapping an Android app opens it even while Android's own home screen is open.
- Airplane mode now also turns off the mobile radio on the OnePlus 7 and 7T. Before, the tile said "on" while calls, texts and data went on. During a call it can't be turned on. Wi-Fi or Bluetooth can be turned on again while it is on.

## Package versions since v0.5.7

- omamobile-battery-stats 0.2.0-1 -> 0.2.1-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51227821957 src=para)
- omamobile-device-hotdogb 0.2.1-1 -> 0.2.2-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51232174031 src=parano)
- omamobile-device-sm8150-oneplus 0.2.1-1 -> 0.2.2-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51232174031 src=parano)
- omamobile-omarchy 0.1.66-1.15 -> 0.1.66-1.17  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51232174031 src=parano)
- omamobile-settings 0.2.0-25 -> 0.2.0-26  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51232174031 src=parano)
- omamobile-settings-app 0.2.0-25 -> 0.2.0-26  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51232174031 src=parano)
- omamobile-shell 0.2.185-1.6 -> 0.2.185-1.8  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51232174031 src=parano)
- omamobile-sm8150-update 0.3.3-1 -> 0.4.0-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51215924973 src=parano)
- omatel-agent 0.2.4-3 -> 0.2.4-4  (sm8150-packages CI (fork_ref elrond test branch, packages/omatel identical to main 646309a)

## Commits (packages without a changelog entry)

### omamobile-settings 0.2.0-25 -> 0.2.0-26

- 71fd3948 Airplane mode turns off the modem's radio; mobile data off lasts over a restart

### omamobile-settings-app 0.2.0-25 -> 0.2.0-26

- 71fd3948 Airplane mode turns off the modem's radio; mobile data off lasts over a restart

### omatel-agent 0.2.4-3 -> 0.2.4-4

- changed between 72d653d8 and 646309a3, which are on different histories

## Kernels

- op7: 7.0.0-sm8150-omamobile-r20 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r20 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
