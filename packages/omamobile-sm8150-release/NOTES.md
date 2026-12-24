# v1.3.2

Status: released. Created 2026-12-24T14:16:27+05:30.
Reference: op7: saved pacman -Q (pacq-132.txt).

## What changed

**New**

- Batteries, a widget for the home screen: a ring for the phone and one for each Bluetooth device near it that reports its battery. A device that is gone keeps its last value, faint, for a day.
- Earphones: when AirPods, OnePlus or OPPO earphones connect or their case opens, a notice says how full left, right and case are, and one warning comes at 20 percent. The Bluetooth panel shows the same numbers. Other earphones show the one number they report.

**Fixed**

- Sleep now: when the phone can't sleep, the reason now shows with Do not disturb on too.

**After the update**

The widget and the Bluetooth panel need the shell to start again, and the earphone notice starts with your next login; a restart of the phone does both.

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each change got one look on a OnePlus 7. The earphone part has never been tried with real earphones.

**Known problems**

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

### Settings (omamobile-settings 0.2.0-55)

- What's new has the thing to try in v1.3.2.

### Phone shell (omamobile-shell 0.2.185-1.51)

- Batteries, a widget for the home screen: the phone's battery and that of connected Bluetooth devices.
- Bluetooth panel: AirPods, OnePlus and OPPO earphones show left, right and case (with omamobile-earphones 0.1.0). Not tried with real earphones yet.
- Sleep now: if the phone can't sleep, the reason shows with Do not disturb on too.

## Package versions since v1.3.1

- added omamobile-earphones 0.1.0-1
- omamobile-settings 0.2.0-54 -> 0.2.0-55  (tools/op7-native-build.sh <pkgdir> -- -f -C --noconfirm --syncdeps --nocheck src=paranoids)
- omamobile-settings-app 0.2.0-54 -> 0.2.0-55  (tools/op7-native-build.sh packages/omamobile-settings src=paranoidsp/omamobile@ab0b85ae355)
- omamobile-shell 0.2.185-1.50 -> 0.2.185-1.51  (CI built on daresso, makepkg in tools/sandbox-run src=paranoidsp/omamobile@ab0b85ae:packag)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
