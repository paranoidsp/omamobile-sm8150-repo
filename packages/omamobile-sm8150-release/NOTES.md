# v1.6.3

Status: released. Created 2027-01-02T00:32:32+05:30.
Reference: op7: saved pacman -Q (op7-pq-expected.txt).

## What changed

v1.6.3 brings small improvements, and it is the first release meant to become **stable**. It comes to the **testing** channel first; it is not stable yet.

**What you notice:**

- **All in one:** Wi-Fi, mobile network and battery can be one round sign at the top right, with the percentage and the watts to its left. Settings > Display > Status bar > "Wi-Fi, mobile and battery"; its size is a slider below. Nothing changes until you choose it.
- **Keyboard:** you can choose how long a letter is held before its number or symbol shows, from 0.2 to 0.42 seconds: Settings > Keyboard > "Hold a key for its symbol after". It stays at 0.42 unless you change it.
- **Settings:** a setting says at the top where it belongs, and after a search, Back leads to the page it is on, then to your search. Your words as you typed them are found first.
- **An update that was undone says so,** once: that the phone went back, why, and what to do. Only a phone that goes back to this release or a newer one can say it.
- **The picture while the phone starts is Omarchy's** now. It comes with the kernel's start image, so you see it only after that has been written (below).
- **While the phone restarts or turns off** it shows a picture again.
- **A newly installed, encrypted phone** asks for your name, time zone and Wi-Fi by itself at the first login.
- **OnePlus 7:** the speaker at your ear is no longer asked for its loud mode, which needs a protection program we don't have. Nothing sounds different.

**What you do:** update as always, then restart. This also works from v1.5.9, v1.6.0, v1.6.1 and v1.6.2. If your phone stands at a failed v1.6.1, restart it first.

**The kernel** is the same Linux 7.3 as in v1.6.0, with new start files. On a phone that follows **stable** the update writes them by itself. **On any other channel, testing included, it does not:** after the update and the restart, run `sudo omamobile-sm8150-boot-update write --force` in a terminal, wait for "read back OK" (don't restart if it says anything else), and restart. Keep the charger in and don't force the phone off while it writes. If you don't do it, everything else works and the old start picture stays. If you come from v1.5.9 or older, do it: you still run the old kernel.

**Going back, OnePlus 7:** "Previous snapshot" is safe, it restarts the phone. If you put back only the package `omamobile-device-guacamoleb` (0.3.4 or older) by hand, restart before any sound plays: until then the speaker at your ear can go into its loud mode, without protection.

**If a OnePlus 7 no longer starts:** a repair for a computer with Linux is attached, `omamobile-repair-oneplus-7.tar.gz`, with [a guide](https://github.com/paranoidsp/omamobile-sm8150-repo/blob/main/docs/repair-oneplus-7.md). It writes the phone's start image again and leaves your files alone. It has repaired one real OnePlus 7, on the computer it was written on, whose start image we had broken on purpose; nobody has used it from another computer yet, and it is not for the OnePlus 7T.

**Known:** use "Restart now" on the update's sheet. If you restart another way, the sheet can come back for half an hour and ask once more; the restart is done then, close it with its X.

**For those who look closely:** the page now says how to check a package and where every part comes from. The kernel package and the keyboard hold the texts of their licences, and the Phone service lists the libraries built into it. No package names a folder of the computer it was built on. Omarchy is the same 4.6.3, file for file, under a higher package number (4.6.3-1.2).

**If you come from v1.6.0 or older,** the phone's own **backup** comes with this update: read the notes of v1.6.1, also for what is not tried. Those limits hold here too.

**How it was tried:** before publishing, on one OnePlus 7 with an encrypted disk, with the update's own start button. Once as a phone on testing, with the Omarchy and the phone patches of v1.5.9 put back in; then back to v1.6.2 with "Previous snapshot"; once as a phone on stable. On stable the update wrote the start image by itself, kept a copy of the old one, and filled in the phone's own Bluetooth address. Each time the phone restarted, took its PIN at the first try, and kept the update. Four restarts went down without the crash that left the screen dark, and in one of them we read the picture back from the phone's screen memory. After a sleep the lock opens to its PIN page, and a sentence typed on the keyboard arrives whole. The phone's self-test found no fault.

It was tried at night, so only at 10 % volume: there the speaker at the bottom was heard by the phone's microphone; the one at your ear was too quiet for it. Its amplifier runs with the values it had before. Wi-Fi off and on again took up to 8.4 seconds until a page loaded; we want 8.

**Not tried:** a OnePlus 7T with this set. Loud sound, ringtone and alarm with this set. Mobile data: the phone had no SIM. The questions for time zone and Wi-Fi on a newly installed phone. No real call was made with it. Emergency calls are untested: don't rely on this phone for one.

### OnePlus 7 (omamobile-device-guacamoleb 0.3.5)

- Nothing sounds different. The phone's sound setting no longer asks for the loud mode of the speaker at your ear. That
  mode needs a protection program we don't have, so it should never be asked for.

### Both phones (omamobile-device-sm8150-oneplus 0.13.32)

- While the phone restarts or powers off, the screen shows Omarchy's picture. Before, the program that draws it crashed.

### Skills for the agents (omamobile-skills 0.3.16)

- The manual is true for v1.6.3: the all-in-one sign and its size, how long a key is held for its symbol, a setting's path and search in Settings, and the notice after an update that was undone.
- It says where the phone maker's own files come from: your own phone's storage, never a download.
- Agents know the new status bar choice, the hold time and how to tell that an update went back.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.68-1.13)

- After an update that was undone, the phone can say so: that it went back to the version before, why, and what to do.

### Settings (omamobile-settings 0.2.0-97)

- Searching in Settings: a setting with your words as you typed them now comes first, above those that only have
  each word somewhere.
- A setting's own page says at the top where it belongs, for example "Keyboard > Typing". A tap on either part opens
  that page at this setting, which is marked for a moment.
- Found a setting by searching? One step back now shows the page it is on, with the settings beside it. The next step
  back returns to your search, with its words and results still there.
- Vibration, Hotspot name and password, the keyboard's words and version, Change password and Delete history show
  where they belong as well.
- Keyboard: "Hold a key for its symbol after" lets you choose how long a key is held before its number or symbol shows,
  from 0.2 to 0.42 seconds (0.42 as before, unless you change it). A box under it is there to try it. Needs
  squeekboard-omamobile 1.43.1-44.108 or newer.

### Phone shell (omamobile-shell 0.2.189-1.62)

- After an update that was undone, the update sheet says so once, on the unlocked screen: why, and what to do. Not at
  night between 03:30 and 08:00.
- All in one: the round sign's size is a slider now, from 50 to 100 %: Settings > Display > Status bar > "All in one: size".
- A phone installed encrypted opens its setup by itself at the first login, once: name and email, time zone, Wi-Fi.
  Other phones see nothing new.
- All in one: the round sign can be smaller, Settings > Display > Status bar > "All in one: size" (full, 90, 80 or 70 %).
- All in one: the round sign is at the far right, the percentage and the watts left of it, centred over each other.
- All in one: Wi-Fi, mobile network and battery as one round sign at the top right, with the percentage and the watts beside
  it. The ring around it is the battery level, red when low; a bolt before the percentage means charging. Tap the ring for
  Wi-Fi and mobile data, tap the figures for the battery. Choose it under Settings > Display > Status bar > "Wi-Fi, mobile
  and battery": two icons (as before), one sign, or all in one. The switch "One sign for Wi-Fi and mobile" is now this
  choice; if you had it on, you still have one sign.

### Keyboard (squeekboard-omamobile 1.43.1-44.109)

- The package holds the texts of its licences: the keyboard's own and those of its word lists. Nothing else changed.
- Settings > Keyboard > Hold a key for its symbol after: choose 0.2, 0.25, 0.3, 0.35 or 0.42 seconds (0.42 as before).
  It counts for letters, for the extra keys of the terminal and for the full stop's signs, at once. The menu of a held
  comma, the long Backspace and holding a suggestion take as long as they did. Needs omamobile-settings 0.2.0-95 or
  newer for the box to try it in.
- A letter you rest on longer than that gives its signs, also with swipe typing on: start the slide sooner.

## Package versions since v1.6.2

- linux-omamobile-sm8150 7.3.11.r13-6 -> 7.3.11.r13-7  (built by hand src=paranoidsp/omamobile-sm8150-repo@a638cfc9:packages/linux-omamobile-sm815)
- omamobile-device-guacamoleb 0.3.4-1 -> 0.3.5-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-device-sm8150-oneplus 0.13.31-1 -> 0.13.32-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@d783)
- omamobile-omarchy 0.1.68-1.12 -> 0.1.68-1.13  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-settings 0.2.0-94 -> 0.2.0-97  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@6d51)
- omamobile-settings-app 0.2.0-94 -> 0.2.0-97  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@6d51)
- omamobile-shell 0.2.189-1.56 -> 0.2.189-1.62  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@6d51)
- omamobile-skills 0.3.13-1 -> 0.3.16-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm src=paranoidsp/omamobile-skills@a216275)
- omarchy 4.6.3-1.1 -> 4.6.3-1.2  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nodeps, Omarchy's signed package pack)
- omatel-agent 0.2.4-8 -> 0.2.4-9  (tools/cross-build.sh <pkgdir> src=paranoidsp/omamobile@1e67ac24:packages/omatel)
- squeekboard-omamobile 1.43.1-44.106 -> 1.43.1-44.109  (tools/cross-build.sh <pkgdir> src=paranoidsp/omamobile-sm8150-repo@19d26e4a:packages/squee)

## Commits (packages without a changelog entry)

### linux-omamobile-sm8150 7.3.11.r13-6 -> 7.3.11.r13-7

- a638cfc linux-omamobile-sm8150 7.3.11.r13-7: Omarchy's picture while the phone starts
- c2a0500 linux-omamobile-sm8150: rebuild the start files from kept packages when the mirrors have dropped them
- 46772bf Start image: Omarchy's picture instead of postmarketOS's logo
- dfd7b31 linux-omamobile-sm8150: make the start images from public parts, with the PIN screen at a pinned commit
- 462f66c linux-omamobile-sm8150: the notices for the PIN screen and its font
- fffcf13 linux-omamobile-sm8150: the licences of the start ramdisk's programs in the package
- c64fc18 linux-omamobile-sm8150: the packages the PIN screen adds to the start ramdisk
- 036d241 linux-omamobile-sm8150: where the base of the start ramdisk comes from, and a script that makes it again

### omarchy 4.6.3-1.1 -> 4.6.3-1.2

- 26a60b2 omarchy 4.6.3-1.2: the same files, packed again in a clean build folder

### omatel-agent 0.2.4-8 -> 0.2.4-9

- 1e67ac24 omatel-agent 0.2.4-9: the package lists the crates linked into it, with licence and source

## Kernels

- op7: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)
- op7t: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).

## Check what you install

- **The signing key** has the fingerprint `E065FED6CE97AF66775842F96D63C6F492C98CA7`. It is in the repository: [omamobile-sm8150.asc](https://github.com/paranoidsp/omamobile-sm8150-repo/blob/main/omamobile-sm8150.asc). Your phone checks every package against it by itself.
- **Check one package yourself:** download it and the file of the same name with `.sig`, then

  ```sh
  curl -fsSL https://raw.githubusercontent.com/paranoidsp/omamobile-sm8150-repo/main/omamobile-sm8150.asc | gpg --import
  gpg --verify omamobile-settings-0.2.0-97-any.pkg.tar.zst.sig omamobile-settings-0.2.0-97-any.pkg.tar.zst
  ```

  It must say "Good signature" and show the fingerprint above. That the key is "not certified" only means that you have not signed it yourself.
- **Where each part comes from:** `v1.6.3.toml`, attached below, names for each package its version and the public source with its commit, and for the files attached here the sha256. For example `omamobile-settings` 0.2.0-97: `source = "paranoidsp/omamobile@6d51180b:packages/omamobile-settings"`, which is [this folder](https://github.com/paranoidsp/omamobile/tree/6d51180b/packages/omamobile-settings).
- **The start image** in the kernel package also holds programs of Alpine Linux and postmarketOS. The source of those under the GPL and LGPL is `omamobile-v1.6.3-initramfs-sources.tar`, attached below; its README says what is in it. Packages those projects' servers no longer have are in `omamobile-v1.6.3-start-file-inputs.tar`. Built again from them, the start files are the same file by file; the packed image is not the same byte for byte.
- **Licences:** each package names its own (`pacman -Qi NAME` on the phone). The text is in `/usr/share/licenses/NAME`, or, where a package has none there, in its source. Omarchy's package has no text of its own: it is under the MIT licence, [here](https://github.com/omacom/omarchy/blob/v4.6.3/LICENSE).
