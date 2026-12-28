# v1.4.0

Status: released. Created 2026-12-28T18:38:05+05:30.
Reference: op7: pacman -Q over ssh.

## What changed

Omarchy 4.6, a newer kernel, encrypted storage on the OnePlus 7, much less battery use with the screen off, and many fixes since v1.3.4.
Tried on one OnePlus 7. The OnePlus 7T has not had this whole set yet. Two things still wait for a try by a person: a start of the
encrypted phone with its recovery code, and a real call over a Bluetooth headset.

### New

- **Omarchy 4.6.** The same phone underneath, a newer Omarchy on top.
- **A newer kernel (r23)** on both phones: less power when the graphics chip is idle, the alert slider without constant checking, and the link a Bluetooth headset needs in a call.
- **Encrypted storage** with a PIN at start, so far on one OnePlus 7. Turning it on needs a computer and our tools; an update does not do it. A phone that isn't encrypted starts as before. On the encrypted phone an update and going back both worked, and files saved after the update stayed. The recovery code was accepted by the disk when it was set; a start with it has not been tried.
- **Bluetooth headset calls** (off until you switch them on), with a Bluetooth button in the call. Not yet tried in a real call: the call link passed only a lab test on a OnePlus 7, with a computer as the headset.
- Notification history: pull down and tap History to read the last 24 hours again.
- Home screen folders, and letters at the edge of the app list to jump through it.
- Battery saver does more, goes on by itself at 20 %, and can let apps wait while the screen is off.
- Settings: keyboard on the first page, font size in steps, hotspot name and password, version and changes of each part.
- Night light with a time of day; Stay awake shows how long it still lasts.
- Receive files and text from your own devices over Tailscale (off until you switch it on).
- Timers, directions and questions by voice (off until you switch it on).
- Find my phone rings loud whatever the sound settings say.

### Better

- **Battery.** Much less work while the screen is off.
- When memory runs out, calls, messages, alarms and the keyboard are closed last.
- With Bluetooth earphones on, a recording or voice typing uses the phone's microphone and music keeps playing in full quality.
- In a call at the ear the screen and touch go off and come back afterwards (not yet tried in a real call).
- Keyboard: a capital after Enter in web pages, one tap on a suggestion replaces the word, and every sign from a held letter arrives.
- Automatic brightness follows the maker's curve. The phone starts sooner. Mobile data takes over quickly when Wi-Fi drops.
- The OnePlus 7 goes to sleep by itself; the 7T still does not.

### Fixed

- The lock screen tells the system it is locked, so Messages hides its text then.
- A reply typed into a popup is no longer lost when the app has ended; a lost-phone message shows even with Do not disturb on.
- "Previous snapshot" goes back to before the whole update, also after you have gone back once before.
- The update to Omarchy 4.6 keeps installed agent tools working, keeps your icons and adds no launchers for tools you don't have.
- The screen no longer crashes now and then right after a start.
- Store apps show in the app list without a new login; a slow network no longer makes the update check fail.
- System files that had come to belong to the user belong to the system again.

### Known faults, and what is not tried

- At the start of a call the earpiece can stay silent: switch the loudspeaker on once, then off. The other person may hear an echo.
- The volume keys in a call have not been tried in a real call.
- The OnePlus 7T is not encrypted. On it, going back also takes back files saved since the update: copy them off first.
- Location from the phone's own GPS needs the package `omamobile-gnss` and is off until switched on; no position outdoors is confirmed.
- Sharp pictures of far things are not confirmed.
- Some apps have no Stop button on the Apps page. The phone can restart by itself now and then. An alarm rings only while the phone is on.
- Android apps are experimental. Emergency calls have never been tested: don't rely on this phone for them.
- Not there yet: fingerprint, MMS and group texts.

### The way back

An update that comes up broken goes back by itself. By hand: the power menu, System, **Boot previous snapshot**, right after the update.

### Mobile OS CLI and agent tools (mobile-os-tools 0.1.0)

- First package for the layer 5 tools (`common-overlay.txt`): `mobile-os` CLI, `mobile-os-change`, `mobile-os-msgstore` (`msgstore.py`), `agent-board`, legacy `mobile-os-pattern` helpers, and their systemd units.
- `mobile-os-msgstore.service` is enabled by default for desktop users; `mobile-os-inhibitd.service` is shipped disabled (superseded by `omamobile-call-watch` and `omamobile-sleepd`).

### Battery stats (omamobile-battery-stats 0.6.5)

- Nothing changes on the phone: a tidy-up in the battery notices that the checks asked for.
- The battery notices are taken off the screen and the lock screen once the fault is gone (they stayed there before). Each fault has its own title.
- A desktop notice appears when the battery level or voltage can't be read, when the battery temperature can't be read (or the charger falls back to slow charging without a temperature), or when the phone keeps charging past its charge limit while plugged in. Notices wait through quiet hours (03:30 to 08:00), repeat at most once an hour, and are dismissed when the condition clears.

### Crash records (omamobile-crash-forensics 0.1.2)

- While the graphics chip is asleep (screen off), checks the kernel log and samples sensors every 15 s instead of waking on every unrelated log line, and flushes matched non-fault lines on the normal sync interval. Instant logging stays active whenever the graphics chip is awake or a fault window is open.

### OnePlus 7 (omamobile-device-guacamoleb 0.3.1)

- Automatic sleep when the screen is off behind the lock is on by default on the OnePlus 7 (the user setup enables it once; turning it off in Settings keeps it off). The OnePlus 7T keeps it off.

### OnePlus 7T (omamobile-device-hotdogb 0.2.10)

- The sound driver's helper is loaded early by this package. Before, a file copied to the phone by hand did that.
- The call and SMS log no longer wakes every few seconds. Uses less power.
- The battery temperature guard also runs on the next kernel, which has a guard of its own, until that one is proven on this phone.
- A temperature sensor that hangs is noticed in every state of the charger, except when the battery is full or charging is paused.
- Charging no longer stays slow for hours after the battery was empty. The battery's temperature sensor is now trusted on its own readings; the phone's other gauge, which never sees the temperature, has no say any more.

### Both phones (omamobile-device-sm8150-oneplus 0.13.0)

- Reading mode and the setting for voice typing that starts only when needed now come with this package. Before, they were copied to a phone by hand, so an update left the old copy behind and the other phone had none.
- With the screen dark the phone looks less often for a new SIM and for a Wi-Fi without internet (every 3 minutes, not every minute). Uses less power.
- With Bluetooth earphones on, a recording or voice typing uses the phone's own microphone, and the music keeps playing in full quality. Before, the music dropped to call quality and the recording was silent.
- In a call at the ear the screen and touch go off, and come back when the phone leaves it (not yet tried in a call).
- The graphics chip sleeps 20 ms after it falls idle, on kernels that have the fix for it.
- The phone no longer waits for mobile data before it counts as started, and the modem is ready sooner.
- `handover gone` (before removing or downgrading the device package) still takes out the handover rules, settings, and service even if another switch holds the lock past the wait timeout.
- When handover was switched off and a downgrade fails partway before a restart, `handover-was-off` now keeps `handover get`, the dispatcher script, and `wifi-rejoin.service` off until `handover on` or `handover off` runs.
- Lower `mobileos-cell` `gsm.mtu` and `ipv6.mtu` from `1496` to `1492` to match the 8-byte QMAP + MAP_CKSUMV4 header overhead on `qmapmux0.0@rmnet_ipa0` (kernel rejects `1493+` with `EINVAL`), eliminating the NetworkManager MTU warning every 30 seconds.
- Mobile data profiles (`mobileos-cell`) set `gsm.mtu 1496` and `ipv6.mtu 1496` to match the 4-byte QMAP header overhead over `rmnet_ipa0`, and existing profiles are updated on boot, stopping the NetworkManager MTU `EINVAL` warning logged every 30 seconds.
- Leaving "Network and console" USB mode stops the serial console cleanly without stalling systemd for ~15 s or printing a false stop error (`TTYReset=no` on `omamobile-sm8150-usb-console.service`).
- Combined release: includes the Omarchy 4.6 settings (`0.12.0`) and mobile data quiescing across suspend (`0.11.2`).
- The phone's own settings for the login screen and the screen scale also work with Omarchy 4.6.
- Mobile data (`mobileos-cell`) is stopped across suspend and restored after wake so the modem data link does not keep waking the phone while it sleeps; VoLTE IMS and ModemManager stay up. NetworkManager device autoconnect is temporarily disabled while asleep so it does not reconnect before wake.
- Reminders come on time while the phone sleeps, in airplane mode too: they wake it, as alarms do. Before, a reminder was late by as long as the phone had slept. Reminders set before the update keep the old way.
- Automatic brightness gets the maker's own curve for this screen, about half as bright indoors. It is used from Settings 0.2.0-68 on.
- With Wi-Fi and mobile data both off, as in airplane mode, the phone no longer wakes every hour while it sleeps. Alarms and timers wake it as always, and it wakes at least every 6 hours. With either of them on it stays hourly.
- The volume keys no longer wake the phone from sleep. The power key and alarms do. While it is awake (music, a call) they work as before.
- A notice when the battery is weaker than its level says: "Battery is weaker than shown, charge soon". The phone can go dark at a shown 20 or 30 % when a short load pulls the voltage of an old battery down. It comes when that was seen twice within ten minutes, also on a cable that gives less than the phone uses, at most once an hour. The battery saver goes on with it, unless you switched that off.
- OnePlus 7T: the quick change to mobile data is off until you switch it on ("Quick change to mobile data" under Connectivity). An update leaves your choice alone.
- If the program behind Wi-Fi power saving is killed, the saving goes off at once and the program starts again after 2 seconds (before: 30). If it keeps failing, it gives up and the saving stays off.
- OnePlus 7, a trial: Wi-Fi also saves power while the screen is on, when nothing has used the network for about three seconds; about 59 of 297 mA in our measurement. It stops with the first traffic. A single message after a pause can arrive about 0.1 s later. Only on 5 GHz.
- New switch for it: "Save Wi-Fi power with the screen on" under Connectivity (advanced). On on the OnePlus 7, off on the 7T. It leaves the saving with a dark screen alone.
- Wi-Fi power saving goes off as soon as a phone call begins, also over Wi-Fi calling, and while the phone is a hotspot. It stays off if the modem service restarts during the call.
- Fixed: when the program behind it was stopped, Wi-Fi power saving could stay on.
- The quick change to mobile data can be switched off: "Quick change to mobile data" under Connectivity, or `omamobile-set set connectivity.handover false` in a terminal. It works at once, without internet and without a restart, and stays off after one. What is running over mobile data at that moment is ended.
- It works right after the update, without connecting to Wi-Fi again or a restart, and it goes completely when the package is removed or replaced by an older one. Switched off, it stays off when a newer version comes back.
- When Wi-Fi drops out for a moment or changes the access point, new connections use mobile data within about a second, and stay there until Wi-Fi really passes data again. Before, apps hung for some seconds. What is already running stays on the link it began on. With a VPN on, nothing changes: new connections wait for Wi-Fi inside it.
- A transfer that began on mobile data during such a drop doesn't stay there: once Wi-Fi has answered steadily for a minute, it is ended. So an app may lose a connection once; most begin again by themselves, now over Wi-Fi, but a download without a way to continue may have to be started again. What you or an app put on mobile data on purpose stays, and so do calls, messages and ssh sessions.
- When Wi-Fi is turned off or left for good, open connections end at once, over IPv6 too, so apps reconnect right away instead of waiting.
- After a restart the lock screen comes sooner: 32 s in our measurement on a OnePlus 7, before about 60 s. The firmware is linked in one go, and signing in no longer waits for the sensors.
- `omamobile-sm8150-debug-log set on` and `set off` also reach the system services that are already running. Before, those kept their old log level until the next restart.

### Phone health and user settings sync (omamobile-fleet-agent 0.4.8)

- On a slow connection the check for updates no longer shows up as a failed service; the last count is kept.
- A lost-phone lock message now shows on the lock screen even with Do not disturb turned on.
- Stopping Find my phone removes its card from the lock screen instead of leaving old ones behind.
- Ringing a lost phone is loud whatever the alert slider, Do not disturb and the volumes say, and it comes from the
  phone's own speaker even with earphones connected. The buttons on the lock screen, a Stop button on the notification
  and the volume keys end it.

### Skills for the agents (omamobile-skills 0.2.0)

- All default agent skills now come from `omamobile-skills`: `mobile-os-feedback`, `omamobile-settings` (moved out of `omamobile-settings` 0.2.0-69), and `omamobile-phone` (portable diagnostics and safe troubleshooting for every Omamobile phone).
- A user's own skill of the same name always wins and is never overwritten by `omamobile-skills-link`.
- Text only: no executable scripts or root helpers are shipped in this package.

### Snapshots (omamobile-sm8150-snapshot 0.1.3)

- On an encrypted phone, `rollback` refuses a snapshot from before the PIN screen and says why (`--without-pin-screen` to do it all the same).

### Updates (omamobile-sm8150-update 0.7.7)

- Going back by hand with `omamobile-sm8150-snapshot rollback` on an encrypted phone now refuses the same snapshots as "Previous snapshot".
- "Previous snapshot" in the power menu offers a snapshot again after an earlier rollback (before, it could say there was none).
- On an encrypted phone it no longer offers a snapshot from before the tools that know about the PIN screen: going back to one could have left a phone that doesn't start.
- Where the files are not kept apart from the system, it says that they go back too.
- An update no longer stops at kernel files that were put on the phone by hand, when they are exactly the ones the kernel package brings.
- The wait on the phone shell, lock screen and location is over: they update again, to the rebuilt versions.
- An update no longer replaces the phone shell, the lock screen or location with the upstream versions, which lack this phone's changes. They wait until ours are rebuilt on the new ones.
- "Previous snapshot" really goes back to before the last update. After an update with Omarchy's own changes in it, it went to a copy made halfway through that update, so the new version stayed.
- On an encrypted phone, going back to an older system no longer puts back a start image that isn't known to ask for the PIN.
- An update that loses the phone's own changes to Omarchy (the lock screen's number pad and swipe pattern, for example) is undone by itself, like any other bad update. Before, a message said so and the lock stayed without them.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.68-1.6)

- On a phone still on Omarchy 4.5, the update no longer says that some phone patches were not applied. The one in question, keeping a reply typed into a popup, is for Omarchy 4.6 only.
- When memory runs out, the phone closes the app that uses it up, not the browser you left open, and the screen keeps answering. Calls, messages, alarms and the keyboard are left alone.
- The phone shell no longer writes a detailed log of everything it hears, hundreds of lines a minute. Less processor with the screen off, and less memory on a phone that runs for days.
- The phone shell no longer crashes now and then right after a start: on Omarchy 4.6 it took its icons through a part of KDE that has that fault. It takes them as it did before; apps are not changed.
- The update to Omarchy 4.6 keeps the tools that were installed (Claude Code, Codex, gh, Node) working, adds no launchers for agents the phone does not have, and leaves the icons as they were.
- Rebased onto upstream `omamobile-omarchy` 0.1.68: adds the `20-usb-gadget.network.d/10-omamobile.conf` drop-in (`RequiredForOnline=no`) so an unplugged `usb0` does not block `systemd-timesyncd` over Wi-Fi (0.1.67), and reports a failed update check as `"updates not checked"` / `checked: false` instead of `"0 package(s) to update"` (0.1.68). Keeps the Omarchy 4.6 port and all local patches through `89a9ba87`.
- The lock screen waits longer between tries, five at most, when the on-screen keyboard closes by itself.
- The lock screen reports its locked state to `logind` (`SetLockedHint`) on lock, unlock, and after the startup stranded-lock check finishes (deferring the initial sync so a shell crash on a locked phone never reports unlocked). Messages (`omatel-agent`) already reads `LockedHint` and hides sender names, message text, and inline replies while locked unless lock-screen details are enabled.
- `omamobile-update` pins `omarchy`, `omarchy-dev`, and `omamobile-omarchy` to the exact versions tested by the patch trial (`--ignore` during `pacman -Syu`, then `-U` of the cached tried package files; refuses `guard ours` if the device repository changed version after the trial).
- The lock screen reuses the launcher's single `omamobile-osk-watch` process through `DrawerLinkClient.qml` (falling back after a 15 s grace timer or immediately if the launcher link is unavailable), avoiding a second watcher process while locked or on cold boot.
- An update whose Omarchy comes from the phone's own repository tries that one, not the older one of another repository.
- The phone can move to Omarchy 4.6.2 or 4.6.3: every change of ours is ported to it, and the version that is installed decides which set is used.
- Swap stays at half the memory. Omarchy 4.6 sets it to all of it on machines up to 16 GB.
- The system log keeps up to 1 GB. Omarchy 4.6 keeps 100 MB, a few days on a phone.
- A phone that hangs still restarts by itself. Omarchy 4.6 switches off what notices the hang.
- No hidden browser runs all day. Omarchy 4.6 starts one at login so that it opens faster.
- The phone keeps its login (SDDM), and what it needs for that now comes with this package. Omarchy 4.6 logs in with greetd.
- Omarchy's changes for a computer are held during an update: its new file manager, extra apps, AI tools and a microphone panel in the bar.
- Lock screen while charging: the watts too, as "Charging · 1,234 mA · 5.1 W".
- Settings shows these changes: System information > Version and changes.
- When one of our changes doesn't fit an Omarchy, only that one is left out, and a notice says which. The lock screen keeps its pattern and number pad. Before, a new series was left out as a whole.
- An update that brings another Omarchy is tried first, before anything is installed. If the lock screen's parts wouldn't fit, the update waits and says so. The same for the updater's own parts and the graphics settings.
- An update that was cut off while the phone's changes were made says so and makes them once more, instead of "Updated".
- Pasting from the clipboard page tells the keyboard, so that it doesn't correct a word at that moment and take a pasted letter with it (needs keyboard 1.43.1-38).
- Lock screen on its side: "No new notifications" no longer lies over the line about the fingerprint sensor. It shows only where it fits.
- After a restart the lock screen comes about 15 seconds sooner: it no longer waits for the modem.

### Settings (omamobile-settings 0.2.0-70)

- The `omamobile-settings` agent skill moved into the low-risk `omamobile-skills` package so all default skills update from one package. `omamobile-settings` keeps `omamobile-skills-link` to link packaged skills into agent directories without overwriting a user's own skills.
- Connectivity > Hotspot name and password: change what others see and type. The present ones stay until you save new ones. The password shows only when you tap Show, and is never copied or logged. If the hotspot is on, it says who gets cut off first; if it doesn't start with the new ones, the old ones come back.
- Version and changes marks what the last update brought, and says when that was.
- Automatic brightness on the OnePlus 7 and 7T follows the maker's own curve. Indoors the screen is about half as bright as before and takes less power; in the sun it is as bright as before. If you had taught it a brightness by hand, everything stays as it is. What you set with the slider now stays also in the dark and in the sun, until the light changes. Automatic brightness that is off isn't touched.
- Night light, now with settings of its own in Display: how warm, and how much darker, also below the lowest brightness of the screen. "Every evening" switches it on and off at the times you choose; switched off by hand, it stays off until the next evening.
- System information > Version and changes: which version of the shell, the lock screen, Settings and the keyboard is on the phone, and what each version changed.
- "Reset to default" does what it says also when the phone has another value than Settings recorded, as Touch vibration after the update. The button is there then too. Before, nothing happened.
- Keyboard > Vibrate on key press is about the keyboard only. Back, holding an icon and the lock pattern have a switch and a strength of their own: Sound & Haptics > Touch vibration. It starts as the key press switch was, so nothing begins to buzz that was quiet. Needs keyboard 1.43.1-38.
- Several updates in a row no longer take every setting back to an older state.
- A change made right before Settings is closed is kept. Before, it was lost when the app was closed within half a second, or while it was still being saved. The same goes for alarms, apps, words and notes.
- While you tap minus or plus the page stands still; Settings takes the new size a moment after the last tap. The line below shows it at once.
- Settings itself follows the font size, at once. Its text said so before, but only the size in the theme counted.
- At a large font size nothing hangs over the edge any more: buttons go under each other, and a long value takes two lines.
- Coming back to Settings from another app costs a tenth of the processor time it did, and less memory. The values shown stay as they were until the new ones are read; one that takes over a second is marked.
- Keyboard is an entry of its own on the first page of Settings, with everything about it: vibration, height, one-handed, language, swiping, corrections, words and version. It was at the bottom of System.
- New switch: Keyboard > Vibrate on key press. The strength keeps its value while it is off; a strength of 0 from before counts as off.
- The strength of a key press can be felt over the whole range: a weaker one is also shorter, a stronger one longer. Between 50 and 100 % nothing changed before.
- Font size is at the top of Display now, with minus and plus in single steps from 9 to 18 and a line that shows the size. Before, it was "Text size" further down, with four sizes. It changes the home screen, the bar, quick settings, the lock screen, Settings and most apps at once. Chromium and web apps keep their own size for now.
- Terminal font size, below it: the same as the font size, as before, or a size of its own in half steps. A size you wrote in foot.ini yourself is shown there and stays when you change the font size. A terminal that is open keeps its size; the next one you open has the new one.
- Choosing the default in Settings also works when something else had been set outside Settings. Before, nothing happened. `omamobile-set list` shows what the phone has now.
- Search in Settings finds both by "font", "text", "size", "letters", "zoom" or "terminal", and takes several words in any order.
- System > Keyboard > Version and changes: which keyboard is on the phone, and what each version changed (with keyboard 1.43.1-34).
- Auto-brightness keeps to the battery saver's limit. Move the brightness by hand meanwhile and that is the limit until the saver ends; what auto-brightness has learned from you stays as it was.

### Phone shell (omamobile-shell 0.2.189-1.5)

- When memory runs out, the keyboard is closed last, so it is there to type with.
- The program for the screen at the ear sleeps between calls (before, it woke five times a second and used battery). In a call the proximity sensor wakes it.
- In a call at the ear the screen and touch go off and come back when the phone leaves it (not yet tried in a call).
- A Bluetooth button on the in-call card while a connected headset can take the call.
- Rebased onto upstream `omamobile-shell` 0.2.189: update sheet shows `"Couldn't check for updates"` when `checked: false` (0.2.186); Mobile data tile reports `"Connecting"` or `"No APN"` without an active bearer (0.2.187); weather widget shows reading age from 40 min and hides readings past 3 h or for another place (0.2.188); Mobile network page distinguishes failed status reads from missing modem software and retries every 3 s (0.2.189). Keeps the ModemManager tile path and all local changes through `1bdc8f01`.
- With the voice button out, a swipe from the side over it goes Back instead of moving the button.
- Chromium is read into memory in the background when the launcher starts it, only with 1 GiB or more free.
- Back goes to an open Omarchy menu, picker or password prompt (`omarchy-polkit`, `pinentry`, `askpass`, `gcr-prompter`, `walker`, etc.) before closing an underlying shell page or the app list; the on-screen keyboard still dismisses first.
- Over a fullscreen video, a first Back swipe while a foreign menu or password prompt is open sends Back to the prompt immediately instead of pausing for a second swipe.
- Opening recent apps (`omamobile.switcher`) is blocked from the home pill, dock swipe and IPC `open()` while a foreign password prompt or in-shell Wi-Fi password / Bluetooth PIN/passkey sheet is active.
- Also map Back's over-sheet edge strips above `omarchy-keyboard-panel`.
- Raise the `oskWatchGrace` startup delay from 5 s to 15 s in the fingerprint and keyboard plugins so cold boots that load the launcher around 8 s after `quickshell` starts do not spawn duplicate `omamobile-osk-watch` processes.
- Keep user and system Flatpak export directories in `XDG_DATA_DIRS` from session start (`environment.d/50-omamobile-flatpak.conf`) and pre-create both `exports/share/applications` folders (`tmpfiles.d`, `user-tmpfiles.d`, `omamobile-setup-user`) so Quickshell's `DesktopEntries` watches them from startup and store apps appear and disappear immediately without a new login.
- Check the `omamobile-sleep` toggle file and backlight `bl_power` directly in bash in `omamobile-sleepd` instead of forking `omarchy-toggle-enabled` and a subshell on every poll, and lengthen the idle poll to 60 s (`OMAMOBILE_SLEEP_OFF_POLL`) when auto-sleep is disabled while still waking immediately on `USR1`/`USR2`.
- Wait 5 s for the launcher's shared link before starting a fallback `omamobile-osk-watch` in the fingerprint and keyboard plugins (falling back immediately if the link fails to load), preventing a duplicate watcher process at shell startup.
- Combined release: includes the Omarchy 4.6 fixes (`0.2.185-1.80`) and the quiet-sleep and polling fixes.
- Reduced idle polling while dark-awake (`omamobile-cell-watch` and screenrecord idle fallback timer at 60 s) and combined duplicate `nmcli` calls in `tile-state.sh`.
- Share the launcher's single `omamobile-osk-watch` process across plugins instead of spawning duplicates.
- Create the screenrecord state directory before `Bar.qml`'s `FileView` watches it (and via `user-tmpfiles.d`), so the first recording indicator appears immediately.
- A new phone gets the right screen scale on Omarchy 4.6 too, whose settings file no longer has a line for it.
- Omarchy's own dock is off, as the phone has one. Omarchy 4.6 would show it on every empty screen.
- A swipe up from the bottom no longer closes the Wi-Fi or Bluetooth page while a password is typed or a device is being paired.
- Stay awake's page: a tap on "30 more minutes" also counts when the page has only just opened. Before, right after the phone or its screen program had started, that first tap could be lost.
- Stay awake's page no longer says 31 minutes for a few seconds when you choose 30.
- The Hotspot tile uses the name and password saved in Settings.
- After an unlock with an app open the keyboard no longer covers the strip with the pill.
- The Night light tile uses the warmth and dimming chosen in Settings > Display > Night light.
- Stay awake shows in the status bar: how long it still lasts when you gave it an end (hold its tile), else only the cup. A tap there gives 30 minutes more, no end, off, or sleep now.
- Stay awake with an end also ends after a restart of the phone. Before, it stayed on for good.
- The Night light tile stays on while the screen is still darkened, as after switching off in Omarchy's menu; a tap takes that away too.
- Notification history: pull down and tap "History" to read notifications of the last 24 hours again, also the ones you swiped away or cleared, by accident too. Sign-in codes are not kept. "Clear history" deletes it for good. Settings > Sound & Haptics > Notifications: 24 hours, 3 or 7 days, or off, which deletes it.
- Settings > Display > Status bar: the battery as a circle with the level, the watts and a charging sign inside, each if you want it; 24 or 12 hours; and which signs are shown. The look stays as it was until you change it.
- Tile "Reading": a program `reading-mode` (not in this package; without it the tile says "Not installed") is switched on and off with a tap. Its offline kind, with airplane mode, is only on the page behind the chevron.
- Tile "Sleep on power": whether the power key, and 30 s dark and locked, puts the phone to sleep. "Sleep now" is still one sleep.
- The Dictation tile stays usable where voice typing is only started on demand.
- Airplane mode off no longer switches Wi-Fi and Bluetooth on when both were off before.
- The battery saver keeps its slower processor when the cable goes out and in again within three seconds.
- Recent apps: a card has the shape of its window. Beside the keyboard a window is shorter, and its picture stood small in a tall card with empty room around it; the pictures are also taken again when the keyboard goes.
- Home screen: icons and widgets stay as they are when you come home. The page was laid out for the app's screen first and then again, so icons changed size and loaded anew each time.
- Settings > System > Keyboard > "Codes from messages" can be switched off. Before, the switch was refused.
- A keyboard sign at the right end of the strip with the pill, over an app: a tap brings the on-screen keyboard back or hides it. Also in a terminal, which never asks for it again.
- Airplane mode, and reading mode without a connection, let Tailscale wait too. It comes back with the radios.
- The update sheet says when some phone patches were left out, and that the lock screen is complete.
- Voice typing tells the keyboard before it writes, so that a correction at that moment no longer takes a letter of what you said (needs keyboard 1.43.1-38).
- Quick settings: a tile's name is no longer cut at a large font size ("Blu…"). It takes two lines, and a long word gets a little smaller. The same goes for the tiles while you arrange them and for the heading of the notifications.
- The battery saver also goes on above its level when the phone finds the battery weaker than shown (OnePlus 7 and 7T). Switched off by hand after that, it stays off until the phone was on the cable; the notice still comes. That notice stays until you swipe it away or tap "Turn saver off".
- Battery saver: apps no longer wait while the screen is off, unless you switch that on (Settings > Power & Battery > Battery saver). With it on, chat messages in web apps arrive late, only when the screen lights.
- Battery saver: animations go off with it whoever starts it, and come back when it ends. Before, they could stay off for good; Settings > Display > Animations switches them on again.
- Back closes the share sheet.
- Receive from your devices, a new switch in Settings (System, Sharing), off at first. Files that your own devices send with Tailscale go to Downloads, with a notification that opens them. A text comes as a notification with Copy, and is not saved. Nothing opens by itself, and the lock screen shows neither names nor text. What doesn't fit waits until there is room. Files are loaded on mobile data too.
- Back closes an open folder on the home screen, and leaves edit mode and a second page. Before, the home screen took Omarchy's hidden dock and the floating voice button for something open over it and left Back alone.
- App drawer: letters at the right edge. Touch one or slide along them, and the list jumps there. Only letters that have apps are shown, # is for the rest. They appear from 20 apps on, and not while you search.
- Home screen: folders. Hold an app and drop it on the middle of another, in one movement. A tap opens the folder; in it, hold an app to move it or drag it out to the page, and tap the name to change it. With one app left, the folder is that app again. Each change can be undone for five seconds. On its side the phone opens folders but doesn't change them.
- Home screen: before the first folder is saved, the layout is kept as `home.json.before-folders`. An older shell doesn't know folders and drops them from what it saves; the apps stay installed.
- Home screen: with a full disk, a layout file this version can't read in full is no longer replaced without a copy. If the file disappears while the shell runs, the home screen keeps its layout instead of starting over with the default one.
- `omamobile-home add-folder NAME APP...` adds a folder to the home screen and changes nothing else on it. `--google` makes one of the Google apps that are installed; with `--move` those standing on a page go into it, one Undo for all, and the layout is kept as `home.json.before-move` first.
- Apps open about a tenth of a second sooner.
- Status bar: under the battery's percentage stands its power. −1.9W: the phone takes that out of the battery. +7.4W: that much really goes into it.
- Status bar: the network's speed, down over up, while more than 5 kB a second pass. Not during a call, a recording or a timer, which need the room.
- Quick settings: both below the clock, on the cable also what the charger gives. Settings > Display > Status bar switches the two in the bar off.
- Battery saver does more than slow the processor: brightness up to 40 %, the dark theme, no animations; automatic updates, indexing and the weather pause.
- With it on, apps wait while the screen is off and locked, and go on when it lights: messages in web apps arrive then. Never waiting: calls, texts, alarms, the terminal and what runs in it, remote access, maps and music. While sound plays, the microphone, location or a download runs, or on the cable, no app waits.
- It goes on by itself at 20 % and says so, with "Turn off" in the notice; off again at 80 % on the cable. Switched on by hand, it stays until you switch it off. Off puts everything back as it was, but what you changed meanwhile stays. The pull-down says when it's on. Settings > Power & Battery > Battery saver has the level and the parts.
- Voice agent, off by default (`{"on": true}` in `~/.config/omamobile/voice-agent.json`): ask by the voice button and read the answer in the voice bar as it comes; a tap or a new sentence cuts it off. A sentence no rule on the phone knows goes to Claude only after a tap on "Ask Claude"; with asking Claude switched off on this phone nothing is sent. Anything that reaches others or opens something waits for a tap. On a locked phone it only sets timers, alarms, volume, sound mode, brightness and night light.
- Timers by voice: set one, stop it, ask what is left. It is the one timer of quick settings, so a new one takes the place of the running one.
- "Directions to ..." opens the place in Maps, after a tap.
- Quick settings slides down without stuttering, from the second opening on.
- Turning Wi-Fi, mobile data or Bluetooth off by voice waits for a tap.
- Searches in the background by voice, off by default: each one needs a tap, reads the web and nothing else, stops after ten minutes, at most ten a day.

### Keyboard (squeekboard-omamobile 1.43.1-41)

- In some apps, with Swipe to type on, a sign from a held letter came only every other time when one followed another. Now every one comes.
- A letter typed right after Enter gets its capital in web pages and apps built on them. Before, it stayed small unless you waited a moment.
- More typing slips are mended, and code, commands and British spellings are left alone.
- Swipe typing works in the terminal too, when Swipe to type is on. The next word gets its space by itself, and Backspace right after a swipe takes the whole word back. Tapping, held signs, Esc, Tab, Ctrl and Alt are as before.
- With swiping on, a letter in the terminal repeats when you slide up from it and rest there for a moment. With swiping off it repeats at once, as before.
- The key Mini above the letters changes to a small keyboard: one low row with a large Mic key, Backspace, space and Enter, in the terminal also Esc and ^C. The key at its left end brings all keys back. The choice is remembered. Password, PIN and number fields always get the full keyboard.
- The large Mic key says "Wait" until voice typing really listens, then "Listening". "Voice is off" means that nothing came of the press.
- Everything new in 1.43.1-38.1 is here.
- Voice typing and pasting tell the keyboard, and it corrects nothing until a second after. Before, a correction made at that moment could take a letter of the text that came in. A paste from a web page's own menu is not covered yet.
- Pressing a key vibrates on a signal of its own, apart from the rest of the phone.
- There is no -36 and no -37.
- After the phone was turned on its side and back, the keyboard could stay as low as it is on its side, and the height chosen did nothing. It now follows the way the screen is up.
- Words with a letter left out are corrected far more often: "becuse", "shoud", "adress".
- The words offered next look at the last two words, not only one, and fit more often.
- In apps, a lone "i" also becomes "I" before Enter, and before a full stop after words like "do" and "than". "i.e." stays as it is. Web pages are as before: there an "i" before Enter or a full stop stays small.
- Settings > System > Keyboard > Version and changes shows which keyboard is on the phone and what each version changed (with omamobile-settings 0.2.0-59).
In the terminal:
- The row above the letters is new: a large Esc at the edge, Tab, Ctrl, Alt, : / { | and up and down. Slide sideways from a key for more: : has $ * % ^, / has ? \ ~ `, { has } [ ], | has = < >, Tab has Shift+Tab, Ctrl has ^C ^R ^D ^U ^W ^Z. The small keys beside a and l are " and -.
- Left and right: slide on the space bar. With that switched off in Settings they are behind Shift, on the page >_.
- Ctrl and Alt are for the next key and then go off. Two quick taps keep them on, shown by a line under the name; another tap ends it. They also go off when you change to another window.
- Holding a letter for its sign now types only the sign. Before, the letter came first and was taken back, which vim took for commands: holding d for $ deleted a letter.
- To repeat a letter (h j k l x w b in vim), press it, slide up and stay there. It stops by itself after 100 times, letters that do not move the cursor after 40.
- The bottom row is the same in every text field: ?123, one key, space, full stop, Enter. The one key is the comma, / where a web address goes, @ where an e-mail address goes. Hold it for the settings. The / between space and full stop is gone.
- Web addresses, e-mail addresses and the terminal have the same pages of signs and the same signs on held letters as everywhere else.
- Terminal: Esc, Tab, Ctrl, Alt, |, ~, / and the arrows stay on top. The function keys (>_) are now in the top row behind Shift.
- Words from the last text no longer stay above the keys on the lock screen or in a password field. They go as soon as you leave the text.
- Held letters give their signs in the same places as Android's keyboard: @ # $ _ & - + ( ) on the second row, * " ' : ; ! ? on the third. The other signs and accents come when you slide.
- The pages ?123, =\< and 1234 have their keys where Android has them. A sign held there offers its relatives: $ has the rupee, euro, pound, cent and yen. Let go without sliding and it stays as it is.
- The globe key is gone from these pages. To change the language, hold the comma and open Settings.
- One Backspace after an "I" no longer keeps every later "i" in that text box small.
- After two fingers had touched the keyboard and an app together, a letter could turn into its symbol by itself, or a full stop get lost. Fixed.
- Autocorrect leaves names of people and programs alone, changes nothing into a rude word, and the bar offers more of what may have been meant.
- A word above the keys needed two taps, and the key after it was lost, from the moment two fingers had touched the keyboard and an app together until the keyboard was restarted. Every tap now counts where the finger is.
- A word you swiped or picked above the keys is never changed by the space or full stop after it.
- Autocorrect mends many more slips: a neighbouring key also when it was hit in the middle, a missing or extra letter, a lost space. It knows 37,000 more rare words, so it leaves those alone. Backspace right after a correction brings your word back.
- The words above the keys and the menu of the comma key could stop reacting to taps until the keyboard was restarted, while the letters went on working. They now react to any finger.
- While you swipe a word, a line in the theme's colour follows your finger.
- "i" and "im" typed just before a swiped word become "I" and "I'm".

## Package versions since v1.3.4

- 81voltd 1.2.0.r8.g4192511-1 -> 1.2.0.r8.g4192511-2  (built by hand src=paranoidsp/omamobile@9eac3583:packages/81voltd)
- linux-omamobile-sm8150 7.0.0.r21-2 -> 7.0.0.r23-3  (built by hand src=paranoidsp/omamobile-sm8150-repo@b5ebf9d8:packages/linux-omamobile-sm815)
- added mobile-os-tools 0.1.0-1
- omacam 0.3.3-1.4 -> 0.3.3-1.5  (built by hand src=paranoidsp/omamobile@50cab1da:packages/omacam)
- omamobile-autorotate 0.1.0-1 -> 0.1.0-2  (built by hand src=paranoidsp/omamobile@34618d23:packages/omamobile-autorotate)
- omamobile-battery-stats 0.6.2-1 -> 0.6.5-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-crash-forensics 0.1.1-1 -> 0.1.2-1  (built by hand src=paranoidsp/omamobile-crash-forensics@7b054d7:.)
- omamobile-device-guacamoleb 0.3.0-1 -> 0.3.1-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nodeps src=paranoidsp/omamobile@351e0)
- omamobile-device-hotdogb 0.2.5-1 -> 0.2.10-1  (built by hand src=paranoidsp/omamobile@51a83f74:packages/omamobile-device-hotdogb)
- omamobile-device-sm8150-oneplus 0.4.4-1 -> 0.13.0-1  (built by hand src=paranoidsp/omamobile@51a83f74:packages/omamobile-device-sm8150-oneplus)
- added omamobile-firstboot 0.1.9-1.1
- omamobile-fleet-agent 0.4.5-1 -> 0.4.8-1  (built by hand src=paranoidsp/omamobile-fleet-agent@758a7cd:.)
- added omamobile-gnss 0.2.14-1.1
- omamobile-omarchy 0.1.66-1.30 -> 0.1.68-1.6  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-settings 0.2.0-56 -> 0.2.0-70  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@585d)
- omamobile-settings-app 0.2.0-56 -> 0.2.0-70  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@585d)
- omamobile-shell 0.2.185-1.53 -> 0.2.189-1.5  (built by hand src=paranoidsp/omamobile@80d672b0:packages/omamobile-shell)
- omamobile-skills 0.1.0-1 -> 0.2.0-1  (built by hand src=paranoidsp/omamobile-skills@2b503bcc)
- omamobile-sm8150-keyring 20261219-1 -> 20261228-1  (built by hand src=paranoidsp/omamobile-sm8150-repo@ed00598:packages/omamobile-sm8150-keyri)
- omamobile-sm8150-snapshot 0.1.2-1 -> 0.1.3-1  (built by hand src=paranoidsp/omamobile-sm8150-repo@5ec499c:packages/omamobile-sm8150-snaps)
- omamobile-sm8150-update 0.6.0-1 -> 0.7.7-1  (built by hand src=paranoidsp/omamobile-sm8150-repo@5ec499c:packages/omamobile-sm8150-updat)
- added omamobile-waydroid 0.1.20-1
- added omaphone 0.2.3-2
- squeekboard-omamobile 1.43.1-25 -> 1.43.1-41  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm src=paranoidsp/omamobile-sm8150-repo@a8)
- kernel op7: 7.0.0-sm8150-omamobile-r21 -> 7.0.0-sm8150-omamobile-r23
- kernel op7t: 7.0.0-sm8150-omamobile-r21 -> 7.0.0-sm8150-omamobile-r23

Upstream omamobile (recorded, not ours):
- omarchy 4.5.0-3 -> 4.6.3-1
- omarchy-settings 4.5.0-3 -> 4.6.3-1

## Commits (packages without a changelog entry)

### 81voltd 1.2.0.r8.g4192511-1 -> 1.2.0.r8.g4192511-2

- changed between 74b87b63 and 9eac3583, which are on different histories

### linux-omamobile-sm8150 7.0.0.r21-2 -> 7.0.0.r23-3

- fd5ede0 linux-omamobile-sm8150: on an encrypted phone write only start images that can ask for the PIN

### omacam 0.3.3-1.4 -> 0.3.3-1.5

- 50cab1da omacam 0.3.3-1.5: flash for photos, a light for videos, a changelog

### omamobile-autorotate 0.1.0-1 -> 0.1.0-2

- 34618d23 omamobile-autorotate: the lock screen is upright too, not stretched

### omamobile-sm8150-keyring 20261219-1 -> 20261228-1

- ed00598 omamobile-sm8150-keyring 20261228: our repository before [omamobile], so plain updates reach our builds

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
