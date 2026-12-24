# v1.2.9

Status: released. Created 2026-12-24T10:34:24+05:30.
Reference: op7: saved pacman -Q (pacq-129.txt).

## What changed

**New**

- **Your own short forms.** Set "omw" to become "On my way" in Settings > System > Keyboard > Short forms and hidden words. Backspace right after gives the short form back. Never in password fields.
- **Hide a suggestion.** Hold it above the keys and tap "Never show": it isn't offered, corrected to or swiped again. Settings can bring it back. A word the keyboard learned from you can be forgotten the same way.

**Fixed**

- History and Battery show entries from the first hours under the browser's name, without the web app's address. The numbers stay the same.

**After the update, restart the phone once.** Until then the old keyboard keeps running.

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each change got one look on a OnePlus 7.

**Known problems**

- Some apps, for example Files, have no Stop button on the Apps page.
- **At the start of a call the earpiece can stay silent.** Switch the loudspeaker on once, then off.
- The other person may hear an echo of themselves.
- An alarm rings only while the phone is on. If it is switched off, a one-time alarm still rings when the phone starts up to 15 minutes late; a daily one is skipped until the next day.
- With the slider on silent, a timer or an alarm makes no sound, and the screen stays dark.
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

### Battery stats (omamobile-battery-stats 0.5.4)

- Rows from before 0.4.1 could still show the address of a web app's window in the lists of the Battery and History pages. They count as the browser now, and an old login over SSH shows as "sshd", without addresses. Every number stays.

### Settings (omamobile-settings 0.2.0-50)

- Short forms: what a short form stands for no longer gets a capital by itself (with keyboard 1.43.1-25).
- Settings > System > Keyboard > Short forms and hidden words: add, change and delete your own short forms, and let a word you hid be suggested again. The row needs keyboard 1.43.1-24.

### Keyboard (squeekboard-omamobile 1.43.1-25)

- A tap just after the "Never show" question went away no longer types the suggestion that took its place.
- An app can ask for no automatic capital; Settings does so where you write what a short form stands for (with omamobile-settings 0.2.0-50).
- Your own short forms: "omw" and a space becomes "On my way", if you set it so in Settings > System > Keyboard > Short forms and hidden words. Backspace right after gives the short form back. In a mail address box the keyboard offers it above the keys and waits for your tap. Never in password fields.
- Hold a suggestion and tap "Never show": it is not offered, put in by autocorrect or swiped again. Settings shows the list and can bring a word back.
- A word the keyboard learned from you can be forgotten: hold it above the keys and tap "Forget".
- Both lists stay on the phone. "Forget what was learned" leaves them alone.

## Package versions since v1.2.8

- omamobile-battery-stats 0.5.3-1 -> 0.5.4-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51497578051 src=para)
- omamobile-settings 0.2.0-48 -> 0.2.0-50  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51507218377 src=parano)
- omamobile-settings-app 0.2.0-48 -> 0.2.0-50  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51507218377 src=parano)
- squeekboard-omamobile 1.43.1-23 -> 1.43.1-25  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51503025581 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
