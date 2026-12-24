# v1.3.0

Status: released. Created 2026-12-24T11:53:08+05:30.
Reference: op7: saved pacman -Q (pacq-130.txt).

## What changed

**New**

- **How many watts the phone takes,** at the top of the Battery page: idle, on average and now. Below that by state, with the screen on, off or asleep, and day by day. It is measured at the battery, without the time on the cable, and says so when there isn't enough data yet.
- **A green sign while an app uses the microphone or a camera,** after the clock, also over fullscreen apps and on the lock screen. Tap it in the bar to see which app.
- **Say "feedback".** Say it to the voice button on the home screen, and Claude Code opens with your words, ready to send as feedback. In an app the words are typed as always, and a button offers it. Claude Code must be your default agent and signed in; otherwise the words are kept on the phone.
- **Sleep now:** a tile for quick settings (add it with Edit) and an entry in the menu of the held power key. The phone sleeps until you wake it. Alarms wake it. Calls and texts should too, but we haven't tried that with this button. Chat messages wait until it next wakes: it does so by itself for a moment, at least every 75 minutes. If it can't sleep, it says why. It is there on the OnePlus 7. On the OnePlus 7T it is off, because a sleep can still end in a restart there; Settings > Power & Battery > Sleep now button switches it on.

**Fixed**

- The phone never goes to sleep any more without a clock that wakes it again.
- What Wi-Fi, mobile data, Bluetooth and sound take from the battery counts again. It was nearly always zero.
- OnePlus 7T: what the phone takes while awake and idle was counted far too low. New time is counted right.

**Changed**

- Where Sleep now is on, it takes the place of Suspend in the menu of the held power key, because Suspend skips the phone's own checks.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each change got one look on a OnePlus 7. On the OnePlus 7T nobody has tried them yet.

**Known problems**

- If you say "feedback" and lock the phone while voice input is still listening, Claude Code can open behind the lock. Nothing shows on the lock screen. The next update keeps the words instead.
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

### Battery stats (omamobile-battery-stats 0.6.0)

- `omamobile-battery power`: how many watts the phone takes, as the battery's gauge measured it: idle (screen off), on average since the last charge, now, and with the screen on, off or asleep; also by day, and the best and worst idle hour. For the Battery page. Time on the cable doesn't count, and where too little was measured it says so instead of a number.
- What sleep takes is measured now, with the gauge's counter.
- Wi-Fi, mobile data, Bluetooth and sound count again: the parts stayed at zero when the recorder had started before them, which was nearly always.
- OnePlus 7T: "awake, doing nothing" counts what the phone really takes (210 mA), not the 8 mA of the maker's table. Only new time counts so. The data says for each part whether its number is measured, estimated or the maker's.

### OnePlus 7 (omamobile-device-guacamoleb 0.3.0)

- Sleep now, in quick settings and the menu of the held power key (with omamobile-shell 0.2.185-1.47).
- Sleep when the screen is off is no longer switched on by itself on a new installation. A phone that has it on keeps it.

### Both phones (omamobile-device-sm8150-oneplus 0.4.1)

- The phone never goes to sleep without a wake clock of 75 minutes at most. If that can't be set, it stays awake.
- While it charges through the cable, the phone stays awake.

### Settings (omamobile-settings 0.2.0-53)

- New: Settings > Power & Battery > Sleep now button. It shows or hides the tile and the power menu entry. Off on the OnePlus 7T, where a sleep can still end in a restart.
- What's new has the things to try in v1.2.9 and v1.3.0.
- Sleep when the screen is off says in plain words what wakes the phone and what keeps it awake.

### Phone shell (omamobile-shell 0.2.185-1.49)

- Battery page: how many watts the phone takes. On top: idle, on average since the last charge, and now. Below: with the screen on, off or asleep, and for how long; a line over the days, where a tap shows that day and the release it ran; how long a full battery would last at the idle draw; the best and the worst idle hour. All of it measured at the battery, time on the cable left out; it says so when there isn't enough yet. It needs omamobile-battery-stats 0.6.
- A green sign after the clock while an app uses the microphone or a camera, also over a fullscreen app and on the lock screen. A tap in the bar says which app.
- Say "feedback" to the voice button on the home screen and Claude Code opens with your words and the feedback skill. In an app the words are typed as always, and a button offers it.
- Sleep now, a quick settings tile (add it with Edit) and in the menu of the held power key. It locks the phone and lets it sleep until you wake it; if it can't, it says why. There on the OnePlus 7; on the 7T it is off until you switch it on in Settings > Power & Battery (omamobile-settings 0.2.0-53). Where it is on, it takes the place of Suspend, which skips the phone's own checks.
- With sleep switched on, a download or an alarm within two minutes keeps the phone awake.
- An alarm lights the screen of a phone that was asleep.

## Package versions since v1.2.9

- omamobile-battery-stats 0.5.4-1 -> 0.6.0-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51521712700 src=para)
- omamobile-device-guacamoleb 0.2.2-1 -> 0.3.0-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51521020868 src=parano)
- omamobile-device-sm8150-oneplus 0.4.0-1 -> 0.4.1-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51521020868 src=parano)
- omamobile-settings 0.2.0-50 -> 0.2.0-53  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51523900580 src=parano)
- omamobile-settings-app 0.2.0-50 -> 0.2.0-53  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51523900580 src=parano)
- omamobile-shell 0.2.185-1.45 -> 0.2.185-1.49  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51523900580 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
