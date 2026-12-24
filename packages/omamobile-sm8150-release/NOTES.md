# v1.2.8

Status: released. Created 2026-12-24T09:57:50+05:30.
Reference: op7: saved pacman -Q (pacq-128-plus.txt).

## What changed

**New**

- **The app follows your finger.** It shrinks as you swipe up from the pill, and slides with the next app beside it as you slide sideways. Let go early and it springs back. A quick flick changes apps at once.
- **Delete by sliding.** Slide left from Backspace to take away whole words: they show above the keys and go when you let go. Tap Undo there to bring them back.
- **More signs on the full stop.** Hold it and slide to ! or another sign.
- **Wake-ups in History:** how often each app woke the phone, by day, week and month.

**Fixed**

- Going home and back into an app no longer holds everything up for about a third of a second.
- After Dismiss or Snooze on the lock screen, the alarm's notice no longer stays on top.
- The button for copied text no longer shows the text, which could be a password. A web address shows its site.
- A slow, small pull on the pill or the search bar could start voice input and leave the microphone on for up to a minute. Now it goes off again at once.
- History: an app known under two names, such as Chromium, is one row, and an average per day counts only the days that were recorded. Before, it could be too low.
- Battery history: one entry that can't be saved no longer blocks the ones after it, and entries held back during a fault are added later.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each change got one look on a OnePlus 7.

**Known problems**

- History can show a web app's address in entries from its first hours, recorded before v1.2.7. The notes of v1.2.7 said this never happens; for those old entries that was wrong. They stay in the phone's own file until they are old enough to be removed or you delete the history. The next update no longer shows the address.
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

### Battery stats (omamobile-battery-stats 0.5.3)

- Settings > Power & Battery > "Send history to your computer": there only when the phone's profile names a computer that fetches the history. Off, nothing leaves the phone. Apps go by name, a web page always counts as the browser.
- After a fault of the history's database nothing is missing in it any more, also when the phone was restarted meanwhile: what is only in the files is added at the next start. One row that can't be stored no longer holds up the ones after it.
- Deleting the history always stops the recorder first, also one that is about to start again after a crash.

### Settings (omamobile-settings 0.2.0-48)

- After Dismiss or Snooze on the lock screen, the alarm's notice no longer stays on top.

### Phone shell (omamobile-shell 0.2.185-1.45)

- History: how often each app woke the phone, by day, week and month, with a total of the apps shown.
- History: an app that is known under two names, such as Chromium, is one row. An average per day counts only the days that were recorded; before, it could be too low.
- Going home and back into an app no longer holds everything up for about a third of a second.
- The app follows your finger: it shrinks as you swipe up from the pill, and slides with the next app beside it as you slide sideways. Let go early and it springs back. A quick flick changes apps at once; a slow slide does so past two fifths of the screen, as on Android.
- A slow, small pull on the pill or the search bar no longer leaves the microphone on: it counted as a hold and started voice input. Moving the finger right after takes it back.

### Keyboard (squeekboard-omamobile 1.43.1-23)

- Slide left from Backspace to delete whole words. The row above the keys shows what will go; slide back to take less, lift to delete.
- Undo above the keys after Backspace took more than a few letters. It goes away with the next key, or after half a minute.
- Hold the full stop for ? and slide for ! ' - : and ". In web and mail address fields it offers .com, .org, .in and .net.
- The button for copied text no longer shows the text, which could be a password. A web address shows its site.

## Package versions since v1.2.7

- omamobile-battery-stats 0.5.1-1 -> 0.5.3-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51477057714 src=para)
- omamobile-settings 0.2.0-47 -> 0.2.0-48  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51459857540 src=parano)
- omamobile-settings-app 0.2.0-47 -> 0.2.0-48  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51459857540 src=parano)
- omamobile-shell 0.2.185-1.37 -> 0.2.185-1.45  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51491112904 src=parano)
- squeekboard-omamobile 1.43.1-22 -> 1.43.1-23  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51490193397 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
