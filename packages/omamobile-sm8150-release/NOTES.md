# v0.5.7

Status: released. Created 2026-12-23T06:09:26+05:30.
Reference: op7: pacman -Q over ssh.

## What changed

Tested on the **OnePlus 7** with this set, installed through the normal update path. The 7T gets the same set after it.

- **Storage (kernel r20):** the OnePlus 7's storage runs at a speed where it no longer makes errors. Before, a full check of the disk could hang the phone. Two ways the
  storage could hang are fixed on both phones; those two fixes come from the mainline kernel and could not be provoked in a test.
- **Password:** Settings > Lock & Security > Change password. A swipe pattern is still there after a restart.
- **Keyboard:** it corrects a word only when it is almost sure, adds the apostrophe in words like "dont", and no longer leaves two spaces after a suggestion.
- **Charging:** Settings > Power & Battery > Stop charging at, with "Charge to 100 % once" for before a trip. Off until you set it.
- **Heat (7T):** charging slows down from 43 °C and stops at 45 °C until 42 °C. Tested with simulated temperatures, not with a hot battery.
- **Battery page:** the charge over a day, a week, a month or a year, how long it will last, and which apps used it. History is kept for a year.
- **Mobile data** reconnects by itself when the network ends the session.
- **Modem:** if it crashes, the phone restarts once by itself to bring calls and data back.
- **Settings** opens much faster. Fonts are picked from a preview.
- **Bubble:** left alone, it shrinks to a thin pill at the edge of the screen.
- **Updates:** updates from the phone now also bring our own shell, lock screen and apps. **From v0.5.6 this takes two updates:** the first brings the new update tool, the second the rest.
- **Skills:** a new package with a skill to send us feedback through Claude on the phone. It has to be installed once: `sudo pacman -S omamobile-skills`.

The kernel package puts the new kernel next to the old one. It doesn't write it to the phone's boot partition by itself; on our phones that was done by hand.

**Known problems**

- **Airplane mode doesn't switch off the mobile radio.** On a plane, switch the phone off. Fixed next.
- Mobile data that you switched off comes back after a restart. Fixed next.
- On the OnePlus 7, part of the memory was found overwritten with zeros around a restart, twice. The disk was checked afterwards and is sound. The cause isn't known yet.
- Don't run Android apps (Waydroid) for now.
- With two Android apps open, one fills only half the screen.
- Under a sudden heavy load, such as maps, the Battery page's "time left" is far too long for the first hour or two. Fixed next.
- At the start of a call the earpiece can stay silent. Switch the loudspeaker on once, then off.
- In Qt apps, corrections stop in a one-line box once the text is longer than the box. Your text stays as you typed it.
- After you close the keyboard with its Hide key, tapping the same field doesn't bring it back. Tap another field first.
- The phone doesn't go to sleep by itself yet, and the storage isn't encrypted.
- Emergency calls have never been tested. Don't rely on this phone for them.

### Battery stats (omamobile-battery-stats 0.2.0)

- Keeps the battery level over time, with when the screen was on, when the phone slept and when it charged: this is what the new Battery tab in the system monitor draws.
- Finer steps while the screen is on: every 5 minutes instead of 15. The last 7 days stay in full detail, the rest by the hour.
- Every charge is kept with its whole curve: level, current and voltage over time, the charger and the charge limit. `omamobile-battery charges` lists them.
- Notes what it said about time left and time to full, and `omamobile-battery accuracy` compares that with what really happened.
- Charging is no longer counted as use. The kernel sometimes says "Discharging" on the charger; the current now decides.
- History and charges survive a battery that ran flat, a full disk, and a clock that is wrong, however far. Everything is kept until it takes 50 MB; then the oldest 10 MB go. Both sizes, and how often it measures, can be changed (`omamobile-battery config`); a typo can't delete history.
- Shows how long an app used the processor with the screen off.
- New version numbering.
- Background scripts are charged for the short commands they run. Before, that time was shown as "kernel (irq, exited)".

### Crash records (omamobile-crash-forensics 0.1.1)

- New version numbering; nothing else changes from 0.1.0-3.

### OnePlus 7 (omamobile-device-guacamoleb 0.2.1)

- The restart that brings sound back can no longer repeat if the phone cannot save that it already tried. It also waits while an update is being installed, and never happens while the boot partition is damaged or half written.
- That restart no longer unloads the camera's clock driver first, which could crash the phone.
- New version numbering.

### OnePlus 7T (omamobile-device-hotdogb 0.2.1)

- New version numbering; nothing else changes from 0.1.0-14.
- New: the phone watches the battery's temperature while it charges. From 43 °C it charges slowly, at 45 °C it stops until 42 °C, and it doesn't charge a battery below 0 °C. If the temperature can't be read, it charges slowly (500 mA) and says so. While a cable is in and it charges, the phone doesn't go to sleep; the screen still turns off.

### Both phones (omamobile-device-sm8150-oneplus 0.2.1)

- New: Settings > System > Debug logging. On keeps the detailed system log (at most 2 GB); off goes back to a short log of 300 MB. It is on by default for now, because both phones are test phones.
- New: Settings > Power & Battery > Stop charging at. At 80 %, for example, the phone stops charging, runs on its battery down to 75 % and charges again. It is off (100 %) until you set it. If anything about it fails, the phone simply charges. While it charges to the limit it doesn't go to sleep; the screen can be off.
- New: Charge to 100 % once, for before a trip. The limit is back 10 minutes after you unplug.
- The phone checks the SIM once a minute instead of every 15 seconds, so it wakes up less.
- A remote (SSH) connection that has died no longer keeps the phone awake: it is dropped after about 4 minutes.
- If the modem crashes, the phone restarts once by itself to bring calls, data and Wi-Fi back. It waits for a call, for an update, and until the screen has not been touched for a minute. With a kernel older than r18 this can take up to 15 minutes. If the modem crashes again soon after, the phone tries once more an hour later, at most 4 times a day.
- The restarts that bring back Bluetooth or the modem can no longer repeat: if the phone cannot save that it already tried, it does not restart.
- They also wait while an update is being installed, and never happen while the boot partition is damaged or half written.
- When the mobile network ends the data session, the phone reconnects by itself, and keeps trying every 5 minutes until it works or you turn mobile data off. Before, mobile data could look connected and do nothing until you switched it off and on.
- New version numbering.

### Snapshots (omamobile-sm8150-snapshot 0.1.2)

- Going back to the same earlier system a second time gives a fresh copy of it. Before, the phone restarted into the first copy, with whatever had gone wrong in it since.
- New version numbering; nothing else changes from 0.1.0-2.

### Updates (omamobile-sm8150-update 0.3.3)

- Updates sent from the computer work again. Omarchy's own check had been refusing them.
- If undoing a bad update can't put the old kernel back, the phone stays on, says so, and doesn't restart into a system that may not start.
- Nothing can restart the phone while the kernel is being written.
- An update also brings our newer shell, lock screen and app fixes. Before, they had to be installed by hand.
- "Previous snapshot" in the power menu says what went wrong instead of "Nothing changed".

### Volumes (omamobile-volume 0.1.2)

- Installing it no longer warns about the permissions of a folder.
- New version numbering; nothing else changes from 0.1.0-2.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.15)

- A swipe pattern is still there after a restart. The settings used to turn it off again at every start.
- A password can be changed from Settings. The new one is tried through the lock screen's own check before it counts; if that fails, the old one is put back.
- The update sheet no longer says "Updated", or asks for a restart, when the new kernel could not be checked. It doesn't start an update when it can't take a snapshot first.
- An update from the sheet also brings our newer shell, lock screen and app fixes.

### Settings (omamobile-settings 0.2.0-25)

- Based on omamobile-settings 0.1.8: a switch for the long press that opens the context menu in Chromium browsers.
- Settings > Lock & Security > Change password: asks for the current password and the new one twice, on the full keyboard, with Show and Hide. The lock screen then opens on letters instead of the number pad. A swipe pattern keeps working.
- Fonts are picked from a preview, and a new font also reaches GTK apps.
- A row that can't be read says so instead of showing the default.
- Power & Battery has one charge limit instead of two: "Stop charging at". While the phone holds the charge on purpose, the row says so.
- Settings opens much faster: the last known values show at once and the live ones follow page by page. Before, it took about 10 seconds.
- If the settings tool doesn't work, the app shows its classic pages instead of a spinner.

### Phone shell (omamobile-shell 0.2.185-1.6)

- New: a Battery page. It shows the level over the last 24 hours, 7 days, 30 days or the year, how long the battery will last (or, on the charger, when it is full or at your charge limit), and what used the power. Tap or drag on the graph to see just that stretch. Open it from the app list ("Battery"), by tapping the battery in quick settings, or in the system monitor.
- The system monitor no longer says "Discharging" on the charger.
- With mobile data switched off, the status bar shows only the signal bars. "LTE" appears when mobile data is on.
- After Settings' Change password, the lock and the password prompts open on letters.
- The phone goes back to sleep sooner after a background job woke it.
- It doesn't fall asleep during an update, in the pause between two songs, or within 30 seconds of a remote (SSH) connection.
- Based on omamobile-shell 0.2.185: 1Password fits the screen, and a long press can open the context menu in Chromium browsers.
- The bubble no longer sits on the edge of rows and switches: left alone, it shrinks to a thin pill at the edge of the screen. Tap or drag it as before. Settings > System > Tuck the bubble into the edge turns this off.
- Tapping an app's icon twice while it starts no longer starts it twice.
- Less work in the background: the check that the on-screen keyboard is running no longer looks every second, which used battery with the screen off.
- Battery stats name the app: what an app started from the home screen uses is listed under its own name, not as "gtk-launch".

### Keyboard (squeekboard-omamobile 1.43.1-11)

- Autocorrect changes a word only when it is almost certainly a slip. Names, technical words and British spelling are left alone; other guesses are offered in the suggestion row.
- Tapping a suggestion and then Space no longer leaves two spaces, and a full stop or comma goes right after the word.
- A thumb that rolls onto the next key while pressing no longer types that one too. On Space this also put in extra spaces.
- Fast typing in Chromium and the Claude app no longer garbles the text around a correction.
- Typing long or unusual words no longer makes the keyboard lag.
- Common misspellings (recieve, seperate, teh) are always fixed.
- A word you erase and type again stays as you typed it.
- After you tap back in the text or hold BackSpace, a correction no longer touches another word.
- A space taken back with BackSpace joins the word again.
- Contractions: dont, im, thats and the like get their apostrophe. Where both spellings are words (its/it's, lets/let's, well/we'll ...) the next word decides, or the suggestion row offers the other one.
- A lone i becomes I, also in i'm, i'll, i've and i'd.
- Two new switches in Settings > System > Keyboard: Fix contractions, Capital I.
- Backspace right after puts back what was typed.
- A correction is no longer typed into the next text field, or lost, when the focus moves right after Space.

## Package versions since v0.5.6

- linux-omamobile-sm8150 7.0.0.r15-1 -> 7.0.0.r20-2  (cd packages/linux-omamobile-sm8150; K=~/mobile-os-artifacts/kernel/omamobile-7.0.0-20; ./s)
- mobile-os-prefs-karvi 0.1.0-4 -> 0.1.0-6  (makepkg in layers/user/mobile-os-prefs-karvi (Iosevka Nerd Font default monospace: depends)
- omamobile-battery-stats 0.1.0-2 -> 0.2.0-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51190997115 src=para)
- omamobile-crash-forensics 0.1.0-3 -> 0.1.1-1  (CI https://github.com/paranoidsp/omamobile-crash-forensics/actions/runs/51070204212 src=pa)
- omamobile-device-guacamoleb 0.1.0-7 -> 0.2.1-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51188451185 src=parano)
- omamobile-device-hotdogb 0.1.0-14 -> 0.2.1-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51188451185 src=parano)
- omamobile-device-sm8150-oneplus 0.1.0-36 -> 0.2.1-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51188451185 src=parano)
- omamobile-omarchy 0.1.66-1.11 -> 0.1.66-1.15  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51188451185 src=parano)
- omamobile-settings 0.2.0-23 -> 0.2.0-25  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51188451185 src=parano)
- omamobile-settings-app 0.2.0-23 -> 0.2.0-25  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51188451185 src=parano)
- omamobile-shell 0.2.182-1.25 -> 0.2.185-1.6  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51195548098 src=parano)
- added omamobile-skills 0.1.0-1
- omamobile-sm8150-snapshot 0.1.0-2 -> 0.1.2-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51083166373 src=parano)
- omamobile-sm8150-update 0.3.2-1 -> 0.3.3-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51134767658 src=parano)
- omamobile-volume 0.1.0-2 -> 0.1.2-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51085780136 src=parano)
- squeekboard-omamobile 1.43.1-9 -> 1.43.1-11  (tools/op7-native-build.sh <pkgdir> -- -f -C --noconfirm --syncdeps src=paranoidsp/omamobil)
- kernel op7: 7.0.0-sm8150-omamobile-r17 -> 7.0.0-sm8150-omamobile-r20
- kernel op7t: 7.0.0-sm8150-omamobile-r16 -> 7.0.0-sm8150-omamobile-r20

## Commits (packages without a changelog entry)

### linux-omamobile-sm8150 7.0.0.r15-1 -> 7.0.0.r20-2

- now built from paranoidsp/omamobile-sm8150-repo

### mobile-os-prefs-karvi 0.1.0-4 -> 0.1.0-6

- 7d65f98 oscar: camera unload corrupts memory via camcc (CVE-2026-93145): reboot tools leave camcc/CCI loaded; prefs-karvi 0.1.0-6 Iosevka Nerd Font default monospace + selftest check; selftest journal limit follows the 2 GB debug cap
- 69e83aa User config split by phone: capture-config sorts into common/ vs phones/<dev>/ (--to-common, --whiteout-missing, report), apply-config passes --phone and pipes the host's agent; prefs-karvi 0.1.0-5 accepts the new layout; decision doc + runbook

## Kernels

- op7: 7.0.0-sm8150-omamobile-r20 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r20 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
