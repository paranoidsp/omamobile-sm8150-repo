# v1.6.0

Status: released. Created 2027-01-01T10:58:18+05:30.
Reference: op7: saved pacman -Q (op7-pq-expected.txt).

## What changed

The first release meant to be fit for somebody who doesn't know us. Omamobile is Arch Linux with the Omarchy desktop on the OnePlus 7 and 7T. This release comes to the **testing** channel first; it is a candidate for **stable**, not stable yet.

**What you notice:**

- **Settings** has a page for vibration, four alarm sounds to choose from, and two new times: when the screen turns off and when the phone locks. Switches react at once.
- **Report a problem** is on the first page of Settings: write what went wrong and get a report to read and change, then copy it, save it, or open the project's issue page with it filled in. Private details are taken out (names of people in your own text can remain). Nothing is sent by itself. The bell alarm is a little louder.
- **Stay awake** ends by itself after an hour (you can choose another time). The **Battery** page shows 6 hours to 7 days, and everything on it is for the stretch you chose. One status sign for Wi-Fi and mobile is there if you want it.
- **Keyboard:** in the terminal it corrects what you type to Claude Code, and in the address bar it corrects a search. Both can be switched off.
- **Updates:** an update started right after the phone came up is no longer undone by mistake. An install cut off by a power cut is reported, and later updates work again.
- **Battery:** for two weeks the phone notes why the battery drains (no names of networks, places or people). Switch: Settings > Power & Battery > "Find what drains the battery".
- **Detailed system logs are off** unless you switch them on: Settings > System > Debug logging.
- **Nothing of ours in it:** remote login (SSH) is off on a newly set up phone, health snapshots are off until you switch them on, and spoken feedback goes nowhere unless you name a place for it.

**The kernel** is still Linux 7.3, in a new build that names nobody's computer and nobody's phone storage. On a phone that follows **stable**, the update writes it by itself (with at least 30 % battery, or 10 % on a charger). **On any other channel, testing included, the phone keeps running its old kernel** until you switch: update, restart, then run `sudo omamobile-sm8150-boot-update write --force` in a terminal, wait for "read back OK" (don't restart if it says anything else), and restart. An encrypted phone asks for your PIN as before. Keep the charger in and don't force the phone off while it writes.

**If something is wrong with the new kernel** (sound, Wi-Fi): `sudo omamobile-sm8150-update kernel-previous`, then restart. Your files and apps stay. **If the screen stays dark for 3 minutes:** hold Power and Volume Up for 15 seconds. If it is still dark, **don't wipe anything**; you need a computer with `fastboot` and the start image from the previous release.

**How it was tried:** one OnePlus 7 without a SIM card, storage encrypted, went from v1.5.9 to this set with its own updater and passed its self-test. **This set has not run on a OnePlus 7T, and no real call was made with it.** Don't rely on this phone for an emergency call.

**Known limits:**

- Emergency calls are untested. Calls, texts and mobile data were not tried with this set.
- The two things that can't be undone by the phone: power lost in the very middle of writing a new kernel, and a new kernel that never gets as far as the system. Both need a computer.
- On the OnePlus 7T automatic sleep is off unless you switch it on, and data that arrives over mobile data while it sleeps is lost.
- The manual inside this release still says that on the OnePlus 7T "Previous snapshot" also takes your files back. It keeps them, as on the OnePlus 7.
- A phone whose system logs were detailed needs the Debug logging switch once after this update, before its next restart, to keep them that way.
- There is no sound recorder app yet. Wi-Fi can be slow to come back after a drop. The phone gets warm in a long video call.

### Battery stats (omamobile-battery-stats 0.8.4)

- The README no longer points to a repository nobody else can open.
- For two weeks the recorder also notes why the battery drains: the time the phone was awake with its screen off, by the
  reason it did not sleep; what woke it; sleeps that failed, with the driver; how long the chip reached its deepest states;
  the parts that stayed powered; screen time by brightness, the connection used, Wi-Fi power saving, the kind of mobile
  network and the processor's clocks. No names of networks, places or people. Settings > Power & Battery > "Find what
  drains the battery" switches it off, and after two weeks it ends by itself.
- `omamobile-battery timeline` has the measured watts in every step, with the screen on, off and asleep, so that the Battery
  page can show them for any stretch you choose, not only since the last charge.
- Steps of an hour follow the clock of the time zone, also where it is half an hour off: no hour belongs to two days.

### Crash records (omamobile-crash-forensics 0.1.5)

- The README and the SM8150 profile no longer point to a repository nobody else can open.

### OnePlus 7 (omamobile-device-guacamoleb 0.3.4)

- Vibration is smooth and much stronger: the motor ran at 150 Hz and now runs at 235 Hz, where it swings best. If it is too
  strong for you now, set it lower in Settings (Sound & Haptics > Vibration).
- The alarm and calls buzz evenly from the start, without a slow swell.

### OnePlus 7T (omamobile-device-hotdogb 0.2.14)

- The alarm and calls buzz evenly from the start. The slow swell they had stopped and restarted the motor about ten times in
  every buzz, which grated.

### Both phones (omamobile-device-sm8150-oneplus 0.13.29)

- Detailed system logs are off unless you switch them on: Settings > System > Debug logging. The journal keeps up to 300 MB
  instead of 2 GB. A phone whose logs were detailed needs the switch once after this update, before its next restart.
- The notice about an install that was cut off no longer comes back once that install has run through. It begins with the
  command to run.
- After a power cut just after an install, later updates no longer fail with "unable to lock database" (from the next
  start on).
- An install that was cut off in the middle is reported after the start, with the command to run again.

### Phone health and user settings sync (omamobile-fleet-agent 0.4.14)

- Examples in the programs' help name a made-up phone.
- On a newly set up phone the health snapshots are off until you switch them on. A phone that already had them keeps them.

### Skills for the agents (omamobile-skills 0.3.11)

- Feedback goes to the repository the phone is set up for (`/etc/omamobile/feedback.conf`), and nowhere if none is named.
- The manual says how to switch on remote login, which is off on a new phone.

### Snapshots (omamobile-sm8150-snapshot 0.1.5)

- No change on the phone: built again.

### Updates (omamobile-sm8150-update 0.7.14)

- An update begun right after a start is no longer taken for one that a restart cut off, and undone. In the first two minutes it waits until the phone is up.
- On a phone that follows the channel `stable`, an update that brings a new kernel also writes its start image, and keeps the old one. Phones on another channel write it only with `AUTO_WRITE=yes` in `/etc/omamobile/boot-update.conf`, as before; `AUTO_WRITE=no` switches it off everywhere.
- Before such an update it looks at the battery (30 %, or 10 % on a charger), the room for the copies and the start image that is there now, and says why it doesn't begin.
- If the new start image was not written, the whole update is taken back, instead of leaving new modules with the old kernel.
- No change on the phone: comments only.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.68-1.10)

- The screen turns off after the time you set, and the phone can lock later. A tap wakes it until then and reaches no
  app. Before, the lock screen stayed lit for 10 seconds after the phone locked itself.

### Settings (omamobile-settings 0.2.0-91)

- Report a problem (on the first page of Settings): write what went wrong and get a report to read and change, with the
  versions, the failed services and the end of their logs. Numbers, addresses, network names and your serial number are
  taken out, also from what you wrote; names of people in running text can remain. Copy it, save it as a file, or open
  the project's issue page with it filled in. Nothing is sent by itself.
- Sound & Haptics has a page Vibration: for the alarm, a call, a notification and a key press you set how strong and how
  long it buzzes, the pause, and whether it starts softly. "Try" plays that one alone, "Back to our values" undoes your
  changes to it.
- The alarm and calls no longer buzz with a slow swell, which could grate: each buzz starts at once.
- Messages, email and notifications all buzz the same way: twice, 0.1 s each.
- Four alarm sounds to choose from (Sound & Haptics > Alarm sound), a tap plays each: the beeps, a warmer one, a bell and a
  soft one. The beeps stay until you choose another.
- A power cut right after a change no longer damages the history of changes, and a history damaged earlier repairs
  itself at the next start.
- Each change takes about a tenth of a second less. Comes together with the alarm sound of 0.2.0-83.
- Changing settings is quick: a switch moves and works at once, and you can go on to the next one while it is set. Changes
  made within five seconds are saved together. A ring at the top shows the seconds, a tick that they are saved.
- Recent changes: of changes saved together, each can be undone alone.
- The alarm has a louder sound of its own: short high beeps, soft at first and at full level after 10 seconds.
  If it can't be played, the old alarm sound plays.
- Two new times: Display > "Turn the screen off after" (15 s to 10 min) and Lock & Security > "Lock after" (when the
  screen turns off, or 30 s to 15 min later). Search for timeout, screen or lock.
- New command `omamobile-report`: `collect` shows what a fault report would say, `clean` takes private things out of
  any text. It only prints: nothing is saved or sent. It can miss a name it has never heard of, so read it before you share it.

### Phone shell (omamobile-shell 0.2.189-1.56)

- Stay awake ends by itself: a tap on its tile is on for 1 hour (Settings > Power & Battery > "Stay awake ends after":
  30 min, 1 hour, 4 hours, or until you turn it off). The tile and the status bar show the time left. On the cable the time
  stands still.
- The battery history can say why the phone did not sleep also while the screen is off and not yet locked.
- Battery: choose 6 h, 12 h, 24 h, 3 days or 7 days; a month and a year are gone. The phone remembers your choice.
- Battery: everything below the graph is for the stretch you choose on it, the measured watts too: idle, average, by state, and
  the best and worst hour. They were always those since the last charge. Needs battery stats 0.7.2; with older ones the watts
  are left out.
- Settings > Display > Status bar > "One sign for Wi-Fi and mobile" (off by default): the Wi-Fi sign with the mobile signal as
  four dots under it, in place of the two signs. A cross says there is no mobile network, also while Wi-Fi is fine; "4G" shows
  only while mobile data carries the internet. A tap opens one card with both, each with its switch.
- Audio button: the pill at the edge is wider and easier to hit: 28 instead of 18, and a finger just beside it counts too.
- Audio button: the conversation lasts an hour after the last use, as meant. It ended after ten minutes, since even a new
  one counted as nearly "long". An update of the shell no longer ends it either.
- With "Lock after" set later than the screen turning off, the power button or a double tap wakes the phone without a
  password until it locks.
- Audio button: a long speech is sent by itself. It stayed in the agent's line, and everything said after it waited for good.
- Audio button: what is said while the agent works is shown in the panel and goes in as one message, not one by one.
- Audio button: one button to talk. The round one at the edge goes away while the panel is open.
- Spoken feedback is filed to the repository the phone is set up for (`/etc/omamobile/feedback.conf`). A phone with none
  says so and sends nothing.

### Keyboard (squeekboard-omamobile 1.43.1-44.106)

- A few entries of the word list changed. Names and words the keyboard learned from you are kept.
- In ordinary text boxes nothing is different from before 44.104. There, the "i" before a quick Enter and the capital at
  the start of a box opened from the terminal could go wrong.
- In the terminal, what you type at Claude Code's prompt is corrected as in a message: typing slips, capitals, don't and
  I. Backspace right after takes it back. The shell, vim, ssh and every other program get what you type, and so do
  lines that begin with / ! or #, and paths, file names, options and anything with a digit.
- In the address bar, a search is corrected too: from the first space on. A single word and every address stay as typed.
- Settings > Keyboard > Correct in the terminal and address bar turns both off.
- Known limits: only in the terminal foot, also inside tmux. In Claude Code's vim mode the letters of commands count
  as text: turn the switch off there. The first word after you empty the prompt with a long Backspace is not corrected.
- More words and names are known, so they are left as typed.

## Package versions since v1.5.9

- linux-omamobile-sm8150 7.3.11.r13-4 -> 7.3.11.r13-6  (built by hand src=paranoidsp/omamobile-sm8150-repo@3f8c7f20:packages/linux-omamobile-sm815)
- omamobile-apps 0.2.4-2.2 -> 0.2.6-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nodeps --nodeps src=paranoidsp/omamob)
- omamobile-autorotate 0.1.0-2 -> 0.1.0-3  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps --nodeps src=paranoi)
- omamobile-battery-stats 0.6.9-1 -> 0.8.4-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-batt)
- omamobile-crash-forensics 0.1.4-1 -> 0.1.5-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-cras)
- omamobile-device-guacamoleb 0.3.3-1 -> 0.3.4-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-device-hotdogb 0.2.13-1 -> 0.2.14-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-device-sm8150-oneplus 0.13.24-1 -> 0.13.29-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps --nodeps src=paranoi)
- omamobile-earphones 0.1.1-1 -> 0.1.2-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-firstboot 0.1.9-1.1 -> 0.1.9-1.3  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-fleet-agent 0.4.10-1 -> 0.4.14-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-flee)
- omamobile-omarchy 0.1.68-1.9 -> 0.1.68-1.10  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps --nodeps src=paranoi)
- omamobile-settings 0.2.0-80 -> 0.2.0-91  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@7424)
- omamobile-settings-app 0.2.0-80 -> 0.2.0-91  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@7424)
- omamobile-shell 0.2.189-1.42 -> 0.2.189-1.56  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-skills 0.3.9-1 -> 0.3.11-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-skil)
- omamobile-sm8150-keyring 20261228-1 -> 20261229-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-sm8150-snapshot 0.1.4-1 -> 0.1.5-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/53093405371 src=parano)
- omamobile-sm8150-update 0.7.11-1 -> 0.7.14-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/53070505500 src=parano)
- squeekboard-omamobile 1.43.1-44.102 -> 1.43.1-44.106  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/53083176849 src=parano)

## Commits (packages without a changelog entry)

### linux-omamobile-sm8150 7.3.11.r13-4 -> 7.3.11.r13-6

- 3f8c7f2 linux-omamobile-sm8150 7.3.11.r13-6: ip6t_rt as a module
- f539410 boot-update, update: a phone on the channel stable writes its kernel by itself
- cddf5ee linux-omamobile-sm8150: boot images name no phone's storage (7.3.11.r13-5)
- 21657ae word list and texts: nothing of the maintainers' computers (squeekboard 44.103, update 0.7.12)

### omamobile-apps 0.2.4-2.2 -> 0.2.6-1

- changed between 4d122c90 and ba06f18c, which are on different histories

### omamobile-autorotate 0.1.0-2 -> 0.1.0-3

- 74244299 omamobile-autorotate 0.1.0-3, omamobile-earphones 0.1.2: numbers only, to build them again

### omamobile-earphones 0.1.1-1 -> 0.1.2-1

- 74244299 omamobile-autorotate 0.1.0-3, omamobile-earphones 0.1.2: numbers only, to build them again

### omamobile-firstboot 0.1.9-1.1 -> 0.1.9-1.3

- 92548eb5 omamobile-firstboot 0.1.9-1.3, omamobile-shell 1.44: numbers only
- 54e64e5d omamobile-firstboot 0.1.9-1.2: SSH stays off unless the owner switches it on

### omamobile-sm8150-keyring 20261228-1 -> 20261229-1

- e961c60 omamobile-sm8150-keyring 20261229, -snapshot 0.1.5: numbers only, to build them again

## Kernels

- op7: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)
- op7t: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
