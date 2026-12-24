# v1.3.4

Status: released. Created 2026-12-24T18:58:09+05:30.
Reference: op7: saved pacman -Q (pacq-134c.txt).

## What changed

**New**

- **Auto-rotate works.** The tile in quick settings (it was Rotation lock and did nothing) and the row in Settings > Display do the same. On, the screen turns with the phone. Off, it stays upright; hold the phone on its side and a small button at the edge turns it once. It starts switched off. The lock screen is always upright.
- Notifications in the pull-down are grouped by app; a tap shows the older ones. The list keeps a day.
- A message can be answered from that list after its notice has gone. If the app that sent it has ended, nothing is sent; the panel says so and keeps your text.
- Do not disturb at night: it switches itself on and off at the times you choose. Off until you switch it on, in Settings > Sound & Haptics.

**Changed**

- **Alarms follow only the slider now.** On ring and vibrate they ring out loud, on silent they stay off. Do not disturb no longer keeps an alarm quiet, and its row on the Alarms page is gone.
- Do not disturb in Settings silences sound and vibration too, like the tile.

**Under the hood**

- omamobile-gnss, the package that reads the position from the phone's own receiver, is in this repository now. No update installs it, and Location stays off until you turn it on.

**Fixed**

- Lock screen: the clock could stand still when the screen came on.
- Lock screen: the keyboard no longer lies over the pattern or the number pad, and it is there whenever you type the password.
- Voice input delivers your words once, and not at all after a cancel.
- OnePlus 7: Wi-Fi saves power while the screen is dark. Answers from the phone can take up to 60 ms longer then.
- Battery history: the recorder notices within 5 seconds that the screen went on or off, so idle and in use are told apart better.
- Earphones: the battery notice stops trying when earphones keep refusing, instead of going on without end.

**After the update**

Restart the phone once.

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

One look on a OnePlus 7, with made-up messages and alarms. The earphone part has never been tried with real earphones.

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

### Battery stats (omamobile-battery-stats 0.6.2)

- The recorder looks as soon as the screen goes on or off, within 5 seconds instead of up to two minutes. So more of the time counts as clearly idle or clearly in use, and what an app takes while in use no longer counts as background.

### Both phones (omamobile-device-sm8150-oneplus 0.4.4)

- OnePlus 7: Wi-Fi saves power while the screen is dark, about 40 mA less in our measurement. Answers from the phone can take up to 60 ms longer then. If you set "Wi-Fi power saving" in Settings yourself, that counts, dark or not.
- Brings omamobile-autorotate along, the program behind the Auto-rotate tile.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.30)

- Lock screen: the keyboard never lies over the pattern or the number pad, and never folds away while you type the password.
- Notifications can be answered after their notice has left the screen (used by omamobile-shell 0.2.185-1.53).
- Lock screen: the clock never stands still. It did when the screen was lit without the lock noticing.

### Settings (omamobile-settings 0.2.0-56)

- Alarms follow only the sound mode: on ring and vibrate they ring out loud, on silent they stay off. Do not disturb never keeps them quiet; its row on the Alarms page is gone.
- Do not disturb at night: it switches itself on and off at the times you choose, every night or only some. Off until you switch it on, under Sound & Haptics.
- Do not disturb in Settings silences sound and vibration too, like the tile, and brings them back at once when you switch it off.
- Auto-rotate in Display does the same as the tile in quick settings, and shows it is off when nothing turns the screen. If it can't start, it says so. Before, it could say on and do nothing.
- What's new has the things to try in v1.3.4.

### Phone shell (omamobile-shell 0.2.185-1.53)

- Notifications in the pull-down are grouped by app: the newest on top, a tap shows the others, "Clear these" takes them all. The list keeps a day.
- A message can be answered from the list after its notice has gone (Reply). If the app that sent it has ended, nothing is sent, the panel says so and keeps your text.
- Voice input: what you say is delivered once, and not at all after you cancel.
- The Do not disturb tile and card say what alarms do in the sound mode the phone is in: Do not disturb no longer changes that.
- Auto-rotate, a quick settings tile (it was Rotation lock and did nothing on our phones). On, the screen turns with the phone. Off, it stays upright; held on its side, the phone shows a small button at the edge that turns it once. The lock screen is always upright. It starts switched off. Without omamobile-autorotate the tile says "Not installed" and can't be tapped.

## Package versions since v1.3.3

- added omamobile-autorotate 0.1.0-1
- omamobile-battery-stats 0.6.1-1 -> 0.6.2-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51574062636 src=para)
- omamobile-device-sm8150-oneplus 0.4.3-1 -> 0.4.4-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51578847972 src=parano)
- omamobile-earphones 0.1.0-1 -> 0.1.1-1  (CI built on daresso, makepkg in tools/sandbox-run src=paranoidsp/omamobile@abf3cb84:packag)
- omamobile-omarchy 0.1.66-1.28 -> 0.1.66-1.30  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51593576386 src=parano)
- omamobile-settings 0.2.0-55 -> 0.2.0-56  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51578847972 src=parano)
- omamobile-settings-app 0.2.0-55 -> 0.2.0-56  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51578847972 src=parano)
- omamobile-shell 0.2.185-1.51 -> 0.2.185-1.53  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51591700962 src=parano)

## Commits (packages without a changelog entry)

### omamobile-earphones 0.1.0-1 -> 0.1.1-1

- 0e167776 omamobile-earphones 0.1.1: give up on a channel that keeps closing, skip false starts, record only battery messages whole

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
