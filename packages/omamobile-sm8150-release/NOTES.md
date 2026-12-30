# v1.5.8

Status: released. Created 2026-12-30T17:05:50+05:30.
Reference: op7: saved pacman -Q (op7-pq-release.txt).

## What changed

Wi-Fi is back sooner, going back to an earlier system keeps your networks and passwords, and on a OnePlus 7T the volume keys can be heard in a call.

Tried on one OnePlus 7 (no SIM card): updated from v1.5.7, then a selftest without a fault and the test suite. That phone ran a newer kernel which is not part of this release, so the set has not been tried with the released kernel. No real call. The OnePlus 7T has not had this set.

### Better

- **Wi-Fi** is back a few seconds sooner after you switch it on or wake the phone.
- **Going back to an earlier system** keeps your Wi-Fi networks, Bluetooth pairings, battery history, unlock pattern, password and VPN logins as they are now. If the phone loses power while going back, it starts the system it had.
- **Calls on a OnePlus 7T:** each press of a volume key can be heard, on the earpiece and the loudspeaker. The level you had set keeps its loudness, so its number is higher. With a Bluetooth headset the keys change the headset's own volume.
- **Esc on the keyboard:** on the ?123 view, where the letters have Mic.
- **Google Meet** links open Meet in the browser instead of the Play Store, if `omamobile-browser-camera` is installed.
- **New kernel:** before the phone restarts, the update says what to do if the screen then stays dark.
- **Android apps:** Android's start no longer leaves a low-level system log open to every program.

### Known faults

- There is no sound recorder app yet.
- Scrolling a web page now and then stutters.
- Wi-Fi can still be slow to come back when the internet line itself stalls.
- The phone gets warm in a long video call.
- On the OnePlus 7T, "Previous snapshot" also takes your files back to that moment.
- The faults listed for v1.5.3 still hold.

### Cameras in the browser (omamobile-browser-camera 0.2.1)

- A Google Meet link opens Meet in the browser instead of sending you to the Play Store. Only Meet is told the browser
  is a desktop one; every other site still sees a phone.

### OnePlus 7T (omamobile-device-hotdogb 0.2.13)

- In a call each press of the volume keys changes the voice by about 4 dB, on the earpiece and on the loudspeaker. Before it
  was about 2 dB, and the quietest was hardly quieter than the loudest. The loudest is as loud as before.
- The level you had set keeps its loudness, so its number is higher now.

### Both phones (omamobile-device-sm8150-oneplus 0.13.22)

- Wi-Fi is back about 3 seconds sooner after switching it on or waking the phone. The first question for an address often got
  lost and was repeated only 2 seconds later; now it is repeated at once.
- On a weak 5 GHz link the phone still asks the router for 2.4 GHz, but 15 seconds after joining, no longer while the first page loads.
- An update starts these Wi-Fi changes at once, without a restart of the phone.

### Skills for the agents (omamobile-skills 0.3.8)

- The manual is true for v1.5.8: call volume, Esc on the ?123 view, Google Meet links, what to do if a new kernel stays dark, and what going back keeps.
- The app-building skill is corrected after its first real app: sound that obeys the media volume, pictures that don't hang on background work, dark dialogs, packaging before a repository is published, and new notes on background work, the microphone, notification buttons, sharing and long lists.

### Snapshots (omamobile-sm8150-snapshot 0.1.4)

- Going back to an earlier system keeps your Wi-Fi networks, Bluetooth pairings, battery history, unlock pattern, password and VPN logins as they are now. Before, they went back too: new networks were gone, and old passwords worked again.
- If the phone loses power while going back, it starts the system it had.

### Updates (omamobile-sm8150-update 0.7.10)

- An update that brings a new kernel says, before the phone restarts, what to do if the screen then stays dark.

### Volumes (omamobile-volume 0.1.14)

- In a call each press of the volume keys can be heard, on the earpiece and on the loudspeaker (with 7T support 0.2.13).
- A call on a Bluetooth headset: the keys and the slider change the headset's own volume. Before, they changed nothing there.

### Keyboard (squeekboard-omamobile 1.43.1-44.102)

- The ?123 keys have Esc at the top left, where the letters have Mic (to leave a full screen, close a menu).

## Package versions since v1.5.7

- omamobile-browser-camera 0.1.1-1 -> 0.2.1-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm src=paranoidsp/omamobile-sm8150-repo@14)
- omamobile-device-hotdogb 0.2.12-1 -> 0.2.13-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-device-sm8150-oneplus 0.13.20-1 -> 0.13.22-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- omamobile-skills 0.3.5-1 -> 0.3.8-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-skil)
- omamobile-sm8150-snapshot 0.1.3-1 -> 0.1.4-1  (cross-build (elladan) src=paranoidsp/omamobile-sm8150-repo@e9c226b9:packages/omamobile-sm8)
- omamobile-sm8150-update 0.7.8-1 -> 0.7.10-1  (cross-build (merry) src=paranoidsp/omamobile-sm8150-repo@23868e8e:packages/omamobile-sm815)
- omamobile-volume 0.1.13-1 -> 0.1.14-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-sm81)
- omamobile-waydroid 0.1.23-1 -> 0.1.24-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile@0a64)
- squeekboard-omamobile 1.43.1-44.101 -> 1.43.1-44.102  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm src=paranoidsp/omamobile-sm8150-repo@18)

## Commits (packages without a changelog entry)

### omamobile-waydroid 0.1.23-1 -> 0.1.24-1

- 8277ef12 omamobile-waydroid 0.1.24: kernel tracing closed again after Android started
- ba5df568 omamobile-waydroid: close kernel tracing again after Android started

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
