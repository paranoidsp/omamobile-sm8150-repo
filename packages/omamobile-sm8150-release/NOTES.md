# v1.3.3

Status: released. Created 2026-12-24T16:13:00+05:30.
Reference: op7: saved pacman -Q (pacq-133.txt).

## What changed

**New**

- Camera: the pictures are now processed on the graphics chip. The preview is about twice as smooth, photos have less noise and lighter corners, and video in 1080p records about 23 pictures a second instead of 15.
- Camera: HDR and Night really merge several pictures now (8 and 12).
- Camera: point it at a QR code and a button offers to open the link, join the Wi-Fi or copy the text. Nothing happens without a tap.

**Under the hood**

- Preparation for Location by satellite. **Location stays off until you turn it on**, and it does nothing yet with this release alone: the package that reads the position, omamobile-gnss, isn't in this repository yet. When it is, positions come from the phone's own receiver only; nearby Wi-Fi networks, mobile cells and addresses are not sent to any location service. The old GPS service, which never gave a position, is gone.

**After the update**

Restart the phone, or sign out and in: apps that were already running keep the old way of processing pictures.

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

One look on a OnePlus 7, indoors: both cameras, a photo, HDR and Night, a video with sound, and a video call page in the browser. Not tried: a OnePlus 7T, a QR code in front of the camera (only with made-up codes on a computer), daylight, a real video call with another person.

If the camera shows no picture after this update, the way back is one line, `LIBCAMERA_SOFTISP_MODE=cpu`, in a file `~/.config/environment.d/90-camera.conf`, then a restart. Please tell us.

**Known problems**

- The camera doesn't focus by itself yet; that needs a newer kernel. Things close to the phone stay blurred.
- Night pictures come out darker than the preview, and HDR shows some grain.
- Some apps, for example Files, have no Stop button on the Apps page.
- **At the start of a call the earpiece can stay silent.** Switch the loudspeaker on once, then off.
- The other person may hear an echo of themselves.
- An alarm rings only while the phone is on. If it is switched off, a one-time alarm still rings when the phone starts up to 15 minutes late; a daily one is skipped until the next day.
- With the slider on silent, a timer or an alarm makes no sound, and the screen stays dark.
- OnePlus 7T: a sleep, by Sleep now or Suspend, can end in a restart. What was saved stays.
- The phone doesn't go to sleep by itself yet; only the screen turns off. Plan on charging every day.
- The phone can restart by itself now and then.
- Don't run Android apps (Waydroid) for now.
- In some apps, if the app hangs while you tap another word and press space, a correction can replace the wrong word. Turning autocorrect off avoids it.
- If you tap another text box in the same moment as Space, the corrected word can land in the second box.
- In some older apps (GTK 3), a double tap on a word and then a tap in the row above the keys can delete letters or the word.
- In Qt apps, Backspace after a swiped word takes away one letter, not the word.
- In Qt apps, corrections stop in a one-line box once the text is longer than the box. Your text stays as you typed it.
- Moving from Wi-Fi to mobile data can take up to a minute.
- Mobile data can be very slow in some places while it says "connected". Switching it off and on helped both times we saw it.
- The storage isn't encrypted. Someone who takes the phone apart or has it for a while can read it.
- Going back by hand with "Previous snapshot" doesn't check the saved copy of the start partition first. If that copy is damaged, which is rare, the phone may need a computer to start again. The automatic undo after a failed update isn't affected. A later update fixes this.
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts.

### Both phones (omamobile-device-sm8150-oneplus 0.4.3)

- Photos have less noise and colour noise, sharper edges and lighter corners, and the camera preview is about twice as smooth. The pictures are now processed on the graphics chip.
- New: Location can get a position from the phone's own GPS, once omamobile-gnss is installed and Location is on. It is off until you turn it on. The first position needs open sky. The old GPS service, which could never give a position, is gone.
- Location uses satellites only. No list of nearby Wi-Fi networks, no mobile cell and no address lookup goes to a location service.

## Package versions since v1.3.2

- gst-plugin-libcamera 0.7.2-4.26 -> 0.7.2-4.27  (tools/op7-native-build.sh <pkgdir> -- -f -C --noconfirm --syncdeps src=paranoidsp/omamobil)
- libcamera 0.7.2-4.26 -> 0.7.2-4.27  (tools/op7-native-build.sh <pkgdir> -- -f -C --noconfirm --syncdeps src=paranoidsp/omamobil)
- libcamera-ipa 0.7.2-4.26 -> 0.7.2-4.27  (tools/op7-native-build.sh <pkgdir> -- -f -C --noconfirm --syncdeps src=paranoidsp/omamobil)
- libcamera-tools 0.7.2-4.26 -> 0.7.2-4.27  (tools/op7-native-build.sh <pkgdir> -- -f -C --noconfirm --syncdeps src=paranoidsp/omamobil)
- omacam 0.3.3-1.1 -> 0.3.3-1.4  (tools/op7-native-build.sh <pkgdir> -- -f -C --noconfirm --syncdeps src=paranoidsp/omamobil)
- omamobile-device-sm8150-oneplus 0.4.1-1 -> 0.4.3-1  (CI built on daresso, makepkg in tools/sandbox-run src=paranoidsp/omamobile@dd97a954:packag)
- python-libcamera 0.7.2-4.26 -> 0.7.2-4.27  (tools/op7-native-build.sh <pkgdir> -- -f -C --noconfirm --syncdeps src=paranoidsp/omamobil)

## Commits (packages without a changelog entry)

### gst-plugin-libcamera 0.7.2-4.26 -> 0.7.2-4.27

- changed between cb04a50e and c484fb58, which are on different histories

### libcamera 0.7.2-4.26 -> 0.7.2-4.27

- changed between cb04a50e and c484fb58, which are on different histories

### libcamera-ipa 0.7.2-4.26 -> 0.7.2-4.27

- changed between cb04a50e and c484fb58, which are on different histories

### libcamera-tools 0.7.2-4.26 -> 0.7.2-4.27

- changed between cb04a50e and c484fb58, which are on different histories

### omacam 0.3.3-1.1 -> 0.3.3-1.4

- changed between fd0f57a8 and 28a0c732, which are on different histories

### python-libcamera 0.7.2-4.26 -> 0.7.2-4.27

- changed between cb04a50e and c484fb58, which are on different histories

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
