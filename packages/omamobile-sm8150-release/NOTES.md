# v1.2.5

Status: released. Created 2026-12-24T01:06:04+05:30.
Reference: op7: saved pacman -Q (pacq-125.txt).

## What changed

**New**

- **Switch apps with a slide.** Slide right along the strip at the bottom to go to the app you used before, again for the one before that, and left to come forward.
- **Notifications from the home screen.** Swipe down anywhere on it.
- **A short vibration** when a gesture takes hold.
- **Tap a word to correct it.** Tap a word you wrote, and the row above the keys offers what it was meant to be; a tap there replaces the whole word. It doesn't work in some older apps (GTK 3).

**Fixed**

- On the lock screen with a password, a tap in the box brings the keyboard back.
- If you select a word with a double tap and then tap a word in the row above the keys, your text is no longer deleted: the row stays empty while something is selected.
- A note you write on What's new can't be read by other programs while it is saved.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each new feature got one look on a OnePlus 7.

**Known problems**

- Some apps, for example Files, have no Stop button on the Apps page.
- Share offers your own computers (Tailscale) only if Tailscale lets your user send files; on a new phone it doesn't.
- **At the start of a call the earpiece can stay silent.** Switch the loudspeaker on once, then off.
- The other person may hear an echo of themselves.
- An alarm rings only while the phone is on. If it is switched off, a one-time alarm still rings when the phone starts up to 15 minutes late; a daily one is skipped until the next day.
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
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.27)

- Lock screen: a tap in the password box, or beside it, always brings the keyboard up.

### Settings (omamobile-settings 0.2.0-44)

- A note on What's new can't be read by other programs while it is saved.

### Phone shell (omamobile-shell 0.2.185-1.30)

- Slide sideways along the pill at the bottom to change apps: to the right the app you used before, again for the one before that, to the left forward again. On the home screen a slide to the right on the search bar opens the last app.
- Swipe down anywhere on the home screen for the notifications and quick settings. A widget that scrolls keeps its own swipe.
- A short vibration says when a gesture takes hold: changing apps, recent apps, and the notifications from the home screen. The back gesture already had it.

### Keyboard (squeekboard-omamobile 1.43.1-21)

- Tap a word you wrote and the row above the keys offers what it was meant to be; a tap there replaces the whole word. Not in GTK 3 apps, which don't tell the keyboard about the tap.
- While text is selected the row above the keys stays empty. Before, a tap there could delete words next to the selection.

## Package versions since v1.2.4

- omamobile-omarchy 0.1.66-1.25 -> 0.1.66-1.27  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51413796182 src=parano)
- omamobile-settings 0.2.0-42 -> 0.2.0-44  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51417800378 src=parano)
- omamobile-settings-app 0.2.0-42 -> 0.2.0-44  (built by hand src=paranoidsp/omamobile@894bcce7eea2947df085fa368e022747cd139ccd:packages/o)
- omamobile-shell 0.2.185-1.26 -> 0.2.185-1.30  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51417800378 src=parano)
- squeekboard-omamobile 1.43.1-19 -> 1.43.1-21  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51417615182 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
