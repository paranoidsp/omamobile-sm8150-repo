# v1.3.1

Status: released. Created 2026-12-24T13:33:02+05:30.
Reference: op7: saved pacman -Q (pacq-131.txt).

## What changed

**Fixed**

- If you say "feedback" and lock the phone while voice input is still listening, Claude Code no longer opens behind the lock. Your words are kept on the phone, and a notice says so.
- The Battery page's idle number is now really idle. It was up to about twice too high, because moments of use counted as screen off.

**New**

- Battery page: below the idle number stands how long a full battery lasts, idle and at your average. Each part in the list says whether its number is measured, our estimate or the maker's figure.

**After the update**

The idle number and the spoken feedback fix work at once. The new lines on the Battery page need the shell to start again; a restart of the phone does that too.

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each change got one look on a OnePlus 7.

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

### Battery stats (omamobile-battery-stats 0.6.1)

- The idle number no longer contains time in which the screen went on or off. It came out about twice too high that way. Such time still counts for the average. From rows recorded before this version only the ones with the screen off nearly all the time count as idle.
- How long a full battery would last is also there for the average.

### Settings (omamobile-settings 0.2.0-54)

- What's new has the thing to try in v1.3.1.

### Phone shell (omamobile-shell 0.2.185-1.50)

- Battery page: below the idle number stands how long a full battery lasts, idle and at your average (with battery recorder 0.6.1).
- Battery page: each part in the list says whether its number is measured, our estimate or the maker's figure.
- If you say "feedback" and the phone is locked before the words are ready, Claude Code no longer opens behind the lock. The words are kept, and a notice says so.

## Package versions since v1.3.0

- omamobile-battery-stats 0.6.0-1 -> 0.6.1-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51536134599 src=para)
- omamobile-settings 0.2.0-53 -> 0.2.0-54  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51534804369 src=parano)
- omamobile-settings-app 0.2.0-53 -> 0.2.0-54  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51534804369 src=parano)
- omamobile-shell 0.2.185-1.49 -> 0.2.185-1.50  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51534804369 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
