# v1.6.1

Status: released. Created 2027-01-01T17:32:37+05:30.
Reference: op7: saved pacman -Q (op7-pq-expected.txt).

## What changed

Omamobile is Arch Linux with the Omarchy desktop on the OnePlus 7 and 7T. This release is mainly about one thing: **the phone can back itself up.** It comes to the **testing** channel first; it is not stable yet.

**What you notice:**

- **Backup** is on the first page of Settings. Choose a USB stick, a shared folder or a cloud, write down the backup code you are shown, and once a day, while it charges, the phone saves your settings and files there. They are encrypted before they leave the phone. You can bring back one file, your settings or everything, also onto another phone. **It is off until you set it up.**
- **The code matters:** without it and without the phone nobody can read the backup, and nobody can help.
- **Not in the backup:** the system, the apps themselves (they are listed, and offered again), what Android apps saved, Wi-Fi passwords, and sign-ins and keys unless you switch them on.
- **A cloud** needs one sign-in first, in a terminal (`rclone config`).
- **The update is bigger:** it brings the backup programs with it, about 160 MB installed.
- **Profiles:** a tap on a profile now opens a page that shows what is in it and what a switch would change. Nothing switches until you press the button there. A newly set up phone has no profiles.
- **If the desktop keeps ending** right after it starts, the screen now says so in plain words, instead of staying dark. The phone tries once more by itself.
- **OnePlus 7:** the speakers' settings are read from the phone itself, and if a file of the phone's maker is missing, the phone says what will not work.
- A restart no longer records the power profile service as failed.

**The kernel has not changed** since v1.6.0. On a phone that follows **stable** the update writes the kernel's start image by itself. **On any other channel, testing included, it does not:** if you come from v1.5.9 or older and have not done it yet, update, restart, run `sudo omamobile-sm8150-boot-update write --force` in a terminal, wait for "read back OK" (don't restart if it says anything else), and restart. Keep the charger in and don't force the phone off while it writes.

**How it was tried:** this set ran on one OnePlus 7. It came from v1.6.0 through the phone's own updater, from a test channel on a computer: the phone restarted, the update was kept, and the self-test had no failures. The Backup page was used by touch with made-up files (the typing was done by a tool): setting up, one backup, bringing one file back. A longer run with two made-up users backed up about 1.2 GB, brought everything back through a restart and found every file the same. The page of a profile showed what a switch would change, and nothing switched. With the desktop made to end on purpose, the phone stopped after five tries, and the screen said so in words once the log lines on it were turned down.

**Not tried:**

- A real cloud. A real USB stick. Bringing a backup onto a freshly installed phone. **Don't let this backup be your only copy of anything yet.**
- A OnePlus 7T with this set, and no real call was made with it. Emergency calls are untested: don't rely on this phone for one.

**Known limits:**

- The backup runs only while the phone is awake and charging.
- With debug logging switched on, log lines cover the words the screen shows when the desktop keeps ending.
- On the OnePlus 7T automatic sleep is off unless you switch it on, and data that arrives over mobile data while it sleeps is lost.
- There is no sound recorder app yet. Wi-Fi can be slow to come back after a drop. The phone gets warm in a long video call.

### Both phones (omamobile-device-sm8150-oneplus 0.13.31)

- The phone's own backup comes with the update (omamobile-backup with restic, and rclone for clouds: about 160 MB installed). It is
  off until you set it up in Settings.
- OnePlus 7: the speakers' settings file is read from the phone itself, so a fresh install has sound without copying it
  there first.
- If a file of the phone's maker is missing, the phone starts anyway and says on the screen what will not work.

### Phone health and user settings sync (omamobile-fleet-agent 0.4.15)

- `omamobile-profile describe NAME` says what a profile does besides settings (test unlock, system files, files in your
  home, whether switching asks for your password). It changes nothing. Settings shows it on a profile's page.

### Skills for the agents (omamobile-skills 0.3.13)

- The manual has a chapter on the phone's own backup and one on profiles, and says what the screen means when the desktop does not start.
- Agents know the backup, a profile's page and the guard for a desktop that keeps ending.
- The manual is true for v1.6.0: reporting a problem from Settings, the vibration page and four alarm sounds, screen-off and lock times, Stay awake ending by itself, the Battery page, correction in the terminal and the address bar, debug logging, remote login, and how a new kernel reaches a phone on `stable` and on `testing`.
- The manual no longer assumes that every phone is encrypted, and no longer names a switch that public phones don't have.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.68-1.11)

- A restart no longer records the power profile service as failed.

### Settings (omamobile-settings 0.2.0-94)

- Profiles: a tap on a profile opens a page and switches nothing. It shows every setting the profile holds, grouped as in
  Settings, with a lock sign on those it pins, and where this phone's own value wins. For a profile that isn't active it
  starts with what would change, old value and new. Below: what it does besides settings (test unlock, SSH rules, its own
  files, whether it asks for your password). "Switch to ..." at the bottom of the page is what switches. A tap on a
  setting opens that setting. The part besides settings needs omamobile-fleet-agent 0.4.15 or newer.
- Backup (on the first page of Settings, where omamobile-backup is installed): choose a place, get a backup code once, see
  when the last backup was, back up now, bring back one file, the settings or everything, also onto a new phone.

## Package versions since v1.6.0

- added omamobile-backup 0.1.4-1
- omamobile-device-sm8150-oneplus 0.13.29-1 -> 0.13.31-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-firstboot 0.1.9-1.3 -> 0.1.9-1.5  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm src=paranoidsp/omamobile@e8caebe9:packa)
- omamobile-fleet-agent 0.4.14-1 -> 0.4.15-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-flee)
- omamobile-omarchy 0.1.68-1.10 -> 0.1.68-1.11  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-settings 0.2.0-91 -> 0.2.0-94  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@f651)
- omamobile-settings-app 0.2.0-91 -> 0.2.0-94  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@f651)
- omamobile-skills 0.3.11-1 -> 0.3.13-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm src=paranoidsp/omamobile-skills@ec78402)

## Commits (packages without a changelog entry)

### omamobile-firstboot 0.1.9-1.3 -> 0.1.9-1.5

- d1446562 omamobile-firstboot 0.1.9-1.5: a desktop session that ends is tried again, and after five ends the screen says so

## Kernels

- op7: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)
- op7t: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
