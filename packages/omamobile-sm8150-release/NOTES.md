# v1.5.7

Status: released. Created 2026-12-30T04:46:24+05:30.
Reference: op7: saved pacman -Q (q157).

## What changed

Apps open faster, the volume keys have one clear slider, and there is a way out of every full screen.

Tried on one OnePlus 7 (no SIM card): updated from v1.5.6, then a selftest without a fault. No real call. The OnePlus 7T has not had this set as a whole. After the update's restart the phone restarted once more by itself, because Bluetooth had not started properly; that fault is older than this release.

### Better

- **Apps open faster.** First start, before and after, on a OnePlus 7: Chromium 3.7 s and 2.4 s, Files 3.0 and 1.8, Camera 3.1 and 1.4, Settings 2.6 and 1.4. For two seconds the phone runs at full speed and reads ahead what the app needed last time. Not in battery saver or with a hot battery.
- **Quick settings act at once.** Night light and Battery saver take about a quarter of a second; Battery saver took about one.
- **Volume keys:** one upright slider beside the keys, for one sound: the call's in a call, the ringtone's while a call rings, otherwise what plays. A button above it changes ring, vibrate and silent, one below it opens all volumes.
- **Full screen:** two swipes in from the edge always end it, in the browser too. A pull from the top opens quick settings over it, with a Keyboard tile. That tile takes the fourth place once, so the one that stood there (Do not disturb, unless you changed it) is now further down: pull the panel open, or move the tiles as you like.
- **Notifications can be heard:** two new short sounds, still quieter than the ringtone.
- **Dictation** no longer types made-up words when nobody spoke.
- **Video calls in the browser:** the new package `omamobile-browser-camera` starts with the front camera and lets the page turn it round. It isn't installed by the update: `sudo pacman -S omamobile-browser-camera`, then close Chromium and open it again.
- **Manual** in the app list: how to use the phone, readable without internet.
- A program of ours that leaks memory is stopped on its own, before the whole phone runs out.
- Which apps you used, and when, can be read only by you and the system.
- Buttons in the voice popup and the battery pages are larger.

### New, and off until you switch it on

- **Audio button:** tap the round button, speak, tap again, and your words go to one Claude session over the lower half of the screen. Settings > System > Screen agent > Audio button. It needs Claude Code, signed in; what you say is sent to Claude. **Not yet tried with a real session**, only with a stand-in. Until you switch it on, the round button works as before.

### Known faults

- There is no sound recorder app yet.
- In a call the volume keys move the slider, but the voice at the ear hardly changes.
- What the faster app starts cost in battery has not been measured.
- The dictation change was tried with recorded files only, not by speaking. If it leaves out quiet speech, please report it.
- The phone gets warm in a long video call (45 °C after nine minutes on a OnePlus 7).
- On the OnePlus 7T, "Previous snapshot" also takes your files back to that moment.
- The faults listed for v1.5.3 still hold.

### Battery stats (omamobile-battery-stats 0.6.8)

- The history, which says which apps were used when, is no longer readable by every program account on the phone: its folders
  are open to the system and to the owner only. Settings and the battery pages show it as before.
- The recorder takes less processor time: at each write it read its whole old text history again once that was eight days old.
  It now reads it once and then only what is new.

### Cameras in the browser (omamobile-browser-camera 0.1.1)

- Video calls in Chromium and its web apps (Zoom and others) start with the front camera, and a page's own button for
  turning the camera around works.

### Both phones (omamobile-device-sm8150-oneplus 0.13.20)

- Apps open faster: for the two seconds of a start the processor, the storage and the graphics chip run at full speed
  (with omamobile-shell 0.2.189-1.39). Not with a battery at 43 °C or more, and never faster than the heat guard allows.
- The switch that lets tests open the lock screen turns itself off an hour after its last use.
- Voice typing no longer types words it made up when the recording holds no speech.
- A background program of the system that leaks memory is now stopped on its own, at 1 GB, before it can take the rest
  of the phone with it.
- Notifications can be heard: two new short sounds, higher and much louder than before, still quieter than the ringtone.
- The volume box opens at the left edge, beside the keys (with omamobile-shell 0.2.189-1.28).

### Skills for the agents (omamobile-skills 0.3.5)

- The manual is true for v1.5.7: the volume slider, the keyboard over a full screen, the audio button (off at first) and video calls in the browser.
- New skill `omamobile-make-app`: an agent on any computer, without a phone, can build, test and package an app for Omamobile and hand over a Git repository.
- **Manual** also shows what the agents on the phone know: a link under each chapter, and one page with all their instructions.
- Agents answer "how do I ..." from the manual's own text, one chapter at a time.
- **Manual** in the app list: how to use the phone, readable without internet.

### Volumes (omamobile-volume 0.1.13)

- The volume keys change one volume at a time and stay with it until the box on the screen has gone: in a call always
  Calls, while a call rings (also when you have silenced it) the ringtone, otherwise what plays. The level shown is the
  one that is set: in a call the call's own, which used to jump between two numbers.

### Settings (omamobile-settings 0.2.0-80)

- Night light switches at once, from the tile and from Settings.
- Settings can be opened at Sound & Haptics (`omamobile-settings --page sound`), for the volume box.

### Phone shell (omamobile-shell 0.2.189-1.40)

- The audio button is off until you switch it on: Settings > System > Screen agent > Audio button. Without it a tap on
  the bubble opens the voice popup, as before.
- Apps open faster: the processor runs at full speed for the two seconds of a start (with
  omamobile-device-sm8150-oneplus 0.13.16), and a first start reads ahead the parts of the app that were used last time,
  now for every app and not only for Files.
- The Battery saver tile takes effect sooner: its parts change at once instead of one after the other. The pull-down
  reads the state of all tiles at once too.
- The audio button: tap it, speak, tap again, and the words go to one Claude session, shown over the lower half of the
  screen or as a full window.
- Back always ends a full screen, a browser's own too. A pull from the top edge opens quick settings over a full screen;
  the Keyboard tile stands in their first row, and a keyboard asked for there stays.
- The buttons in the voice popup and the battery pages are at least 56 px high.
- The volume keys show one slim upright slider for one sound: the call's in a call, the ringtone's while a call rings,
  otherwise what plays. It keeps to that sound until it has gone, goes the way of the keys and never back. Above it a
  button for ring, vibrate and silent, below it one that opens all volumes as a list. Needs omamobile-volume 0.1.13;
  with an older one the keys have Omarchy's bar.
- The volume slider in the pull-down moves the call's own volume during a call.
- A volume key shows a box beside the keys: the volume it changes, the sound mode, and a button that opens the rest (media,
  ringtone and notifications, alarms, calls, the sound mode and the way to Sound settings). In a call the call comes first.
  It goes after 3 seconds or at a touch beside it, and works on the lock screen.
- A phone without a slider for it has ring, vibrate and silent in the box at the first press.
- Silent means the same everywhere: the Sound mode tile now turns Do not disturb on with silent and off with ring and
  vibrate, as the alert slider always did.

## Package versions since v1.5.6

- omamobile-battery-stats 0.6.6-1 -> 0.6.8-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-batt)
- added omamobile-browser-camera 0.1.1-1
- omamobile-device-sm8150-oneplus 0.13.9-1 -> 0.13.20-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-settings 0.2.0-77 -> 0.2.0-80  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@8f8b)
- omamobile-settings-app 0.2.0-77 -> 0.2.0-80  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@8f8b)
- omamobile-shell 0.2.189-1.25 -> 0.2.189-1.40  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps --nodeps src=paranoi)
- omamobile-skills 0.2.0-1 -> 0.3.5-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nodeps src=paranoidsp/omamobile-skill)
- omamobile-volume 0.1.11-1 -> 0.1.13-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-sm81)
- omamobile-waydroid 0.1.20-1 -> 0.1.23-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@bbd6)

## Commits (packages without a changelog entry)

### omamobile-waydroid 0.1.20-1 -> 0.1.23-1

- bbd6ecb2 omamobile-waydroid 0.1.23: put the phone's /proc owners back once Android is up
- 1ab43cfa omamobile-waydroid 0.1.22: Android can't change who reads the phone's /proc files

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
