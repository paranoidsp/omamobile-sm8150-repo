# v1.2.6

Status: released. Created 2026-12-24T01:59:45+05:30.
Reference: op7: saved pacman -Q (pacq-126.txt).

## What changed

**Fixed**

- The keyboard goes away when you swipe home from an app such as the terminal. Before, it stayed up on the home screen and pushed the icons up. When you go back to the app, it is there again.
- The slide along the bottom strip reaches every open app, also two that share a screen.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each fix got one look on a OnePlus 7.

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

### Phone shell (omamobile-shell 0.2.185-1.34)

- The keyboard goes away when you swipe home from an app that keeps its text field, such as the terminal. Before, it stayed up on the home screen and pushed the icons up. Back in the app, it is there again.
- The slide along the pill counts every open app, also two that share a screen. Before, the second of them was skipped.

## Package versions since v1.2.5

- omamobile-shell 0.2.185-1.30 -> 0.2.185-1.34  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51429275958 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
