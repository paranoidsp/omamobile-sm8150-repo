# Repair a OnePlus 7 that no longer starts

**For the OnePlus 7 only** (not the 7 Pro, not the 7T) that already runs this system. Your files stay where they are: the repair writes one small part of the phone, the one that starts it (the "start image"), and nothing else.

**How far this has been tried:** the repair, with the files of this download, has been done on a real OnePlus 7 by the people who wrote it. The steps below were also followed on Ubuntu, Fedora and Arch against an imitation phone. **Nobody has yet tried it over a USB cable on another computer.** No warranty.

## Is this your problem?

- The screen stays dark after you press Power, for 3 minutes or more.
- The phone shows the first picture again and again (it restarts by itself).
- It shows a message that the current image is destroyed, or goes to a mostly black screen with **FASTBOOT** on it by itself.

First try once: hold **Power and Volume Up** for 15 seconds, then let the phone start. If it asks for your PIN, this guide is not for you: your start image works.

**Never wipe the phone, never lock it, and never choose anything in the phone's menus that says erase, recovery or lock.** If Android or Android's setup screen appears, tap nothing and hold Power until the phone is off: setting Android up can erase your files.

## What you need

- A computer that runs **Linux**, with internet. **Windows and macOS do not work**, and neither does Linux inside a virtual machine or WSL (not tried). A Linux started from a USB stick should do (not tried).
- A USB cable that carries data.
- These programs. One line installs them:

  | Your Linux | Command |
  |---|---|
  | Ubuntu, Debian | `sudo apt update && sudo apt install fastboot android-sdk-platform-tools-common python3 gpg zstd` |
  | Fedora | `sudo dnf install android-tools python3 gnupg2 zstd` |
  | Arch | `sudo pacman -S android-tools android-udev python gnupg zstd` |

- **A live system** (Linux started from a USB stick) keeps everything in memory and has little room; the repair needs about 250 MB. If the tool says the disk is full, run it as `./repair.py start-image --release v1.6.3 --out /tmp/repair-copy --cache /tmp/repair-cache` (a new `--out` folder each time), and don't shut the computer down until the phone works.
- A phone battery that is not nearly empty. If the phone has been dark for long, charge it on a wall charger for 30 minutes first.

Unplug other phones from the computer.

## 1. Get the repair files

```
curl -LO https://github.com/paranoidsp/omamobile-sm8150-repo/releases/download/v1.6.3/omamobile-repair-oneplus-7.tar.gz
curl -LO https://github.com/paranoidsp/omamobile-sm8150-repo/releases/download/v1.6.3/omamobile-repair-oneplus-7.tar.gz.sha256
sha256sum -c omamobile-repair-oneplus-7.tar.gz.sha256
tar -xzf omamobile-repair-oneplus-7.tar.gz
cd omamobile-repair
```

(No `curl`? Open the two addresses in a browser and run the last three lines in the folder they were saved to.)

*You see:* `omamobile-repair-oneplus-7.tar.gz: OK`. Do everything below in this folder. The source of the programs in the download is in the file `SOURCE` there.

## 2. Put the phone into Fastboot Mode

1. Unplug the cable.
2. Hold **Volume Up, Volume Down and Power** together until **FASTBOOT** shows. This can take 15 seconds or more.
3. Plug the cable into the computer.

*You see:* a mostly black screen with **FASTBOOT** on it.

Unplug first: with the cable plugged in, the volume keys can put the phone into a different mode where the screen stays black and `fastboot` does not see it. If that happens, unplug, hold **Power and Volume Up** for 15 seconds, and start again. If other instructions name only two keys (Power and one volume key) and that does not work on your phone, use all three.

Check: `fastboot devices` prints one line ending in `fastboot`.

- It prints nothing: try another cable or USB port.
- It says `no permissions`, or prints something only with `sudo fastboot devices`: your user may not use the phone over USB. Unplug the cable and plug it in again. If that does not help, put `sudo` in front of the command in step 3.

## 3. Run the repair

```
./repair.py start-image --release v1.6.3
```

`--release` names the release whose start image is written. Give the one your phone runs, if you know it. If it is a different one, the phone starts, but Wi-Fi may be missing until the next update.

It downloads the start image of that release (about 90 MB) and checks it, then starts a small helper system in the phone's memory, keeps a copy of the old start image on your computer, writes the new one and reads it back. It takes a few minutes. **Do not unplug the cable until the command has ended.**

The computer talks to the helper system over a network that appears on the USB cable. Ordinary desktop systems set it up by themselves (NetworkManager). If yours does not, give the new network interface the address `172.16.42.2/24` while the tool waits. A VPN that takes all traffic may be in the way: turn it off.

## 4. What it says at the end

| It says | What to do |
|---|---|
| **DONE** | The phone restarts. Type your PIN. Once it works, install updates as usual. |
| **ALREADY GOOD** | Nothing was written: the start image is not what is wrong. **Stop and ask.** |
| **REFUSED:** and a sentence | Nothing was written. The sentence says what to change (a missing program, charge, unplug the other phone, check the cable). Then run it again. |
| **FAILED:** and a sentence | Read the sentence and do what it says. |

## When to stop and ask

- The tool says the phone no longer starts from slot b, or has given up on slot b. **Do not change the slot yourself.**
- The tool says that the signature of the files is not good.
- It says DONE, but the screen stays dark for 3 minutes, or your PIN is accepted and the system does not start.
- The same FAILED twice.

Ask at <https://github.com/paranoidsp/omamobile-sm8150-repo/issues>: write what you saw and the tool's last lines. Keep the folder the tool names (under `mobile-os-repair` in your home folder, or root's if you used `sudo`) until the phone works again, and **attach nothing from it**.

## A system that starts but misbehaves

That is not a broken start image. Start the phone, type your PIN, then hold Power and choose **System > Previous snapshot** (the row shows only when there is something to go back to). The saved system states are on the encrypted storage, so no computer can reach them without your PIN.
