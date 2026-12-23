# v1.2.7

Status: released. Created 2026-12-24T03:48:57+05:30.
Reference: op7: saved pacman -Q (pacq-127.txt).

## What changed

**New**

- **History.** The System monitor has a new page, History: how long the screen was on and where battery and data went, by day, week and month, and for each app. Only an app's name is kept, never a web address or a window's title. Screen time counts from this update on.
- **Delete history,** in Settings > Power & Battery. It asks first.
- **Timer.** Add the Timer tile in the quick settings and choose 1 to 60 minutes. It rings like an alarm, also with the screen off, and says so when it won't ring because the phone is on silent.
- **Share to your own computers.** Share a picture or a text to one of your own computers on Tailscale. Nothing is sent while the phone is locked.
- **Share your Wi-Fi.** On the Wi-Fi page, tap the connected network and let a guest scan the code. It goes away when the phone locks or the screen turns off.
- **Accents.** Hold a letter and slide to an accent or another sign. Hold and let go still gives the number or symbol in the corner.
- **Copied text.** After you copy a line, the row above the keys offers it for three minutes. Never what a password manager copied, and never in password boxes. You can turn it off in Settings > System > Keyboard.

**Fixed**

- The "Process crashed" notice goes away by itself, comes once a day for each program, and asks before it starts an AI agent.
- "Copy text" from a picture no longer hangs when the phone is busy.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each new feature got one look on a OnePlus 7.

**Known problems**

- Some apps, for example Files, have no Stop button on the Apps page.
- **At the start of a call the earpiece can stay silent.** Switch the loudspeaker on once, then off.
- The other person may hear an echo of themselves.
- An alarm rings only while the phone is on. If it is switched off, a one-time alarm still rings when the phone starts up to 15 minutes late; a daily one is skipped until the next day.
- After you dismiss a timer or an alarm on the lock screen, its notice can stay at the top of the screen.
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
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts.

### Battery stats (omamobile-battery-stats 0.5.1)

- Screen time per app: how long each app was in front with the screen on. Only its name, never a window's title; nothing at the lock.
- Also kept from now on: memory per app, temperatures, storage, mobile signal.
- `omamobile-battery history day|week|month`: all of it by hour or by day, for the History tab in the system monitor.
- The history is also written to a database, `history.db`, which starts with everything recorded so far. The files stay as they are for now; the database has the same size limit, on its own.
- `omamobile-battery history delete --yes` deletes all of it on this phone; Settings > Power & Battery has a row for it that asks first. What was learned about the battery stays.
- A web app's window counts as the browser in Brave, Edge, Vivaldi and other browsers too, never by its address.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.28)

- The "Process crashed" notice goes away by itself, comes once a day per program, and asks before it starts an agent.

### Settings (omamobile-settings 0.2.0-47)

- Settings > Power & Battery > Battery history: Delete history. It asks first and says what goes, what stays, and that a copy on another computer isn't touched. The row needs omamobile-battery-stats 0.5.

### Phone shell (omamobile-shell 0.2.185-1.37)

- New tab in the system monitor: History. How long the screen was on, what the battery and the data went to, over a day, a week or a month, and by app. A tap on a bar shows that hour or day, a tap on an app opens its own page. Below: sleep, temperatures, signal and storage. It needs omamobile-battery-stats 0.5; screen time by app is counted from then on.
- New tile: Timer. Add it in the quick settings, choose 1 to 60 minutes, and it rings like an alarm, also when the phone sleeps. The time left stands in the top bar while it runs. The page says when it won't ring because the phone is on silent.
- Share: send to one of your own computers is back. It works without giving Tailscale's settings to the phone's user; only one of your own machines can be chosen, and nothing is sent while the phone is locked.
- Share your Wi-Fi: tap the connected network on the Wi-Fi page and let a guest scan the code. It goes away when the phone locks, when the screen turns off, and after two minutes.
- Share: "Copy text" from a picture no longer hangs when the phone is busy.

### Keyboard (squeekboard-omamobile 1.43.1-22)

- Hold a letter and slide to an accent or another sign. The number or symbol in the corner still comes first: hold and let go. This also works while swiping is on.
- After you copy a line of text, the row above the keys offers it for three minutes; a tap types it. Never something a password manager copied, never in password fields or on the lock screen, and it is not stored. Off in Settings > System > Keyboard.
- The keyboard asks apps for the cursor less often when you aren't typing.
- Known: in GTK 3 apps a tap on a suggestion while text is selected can still delete text.

## Package versions since v1.2.6

- omamobile-battery-stats 0.4.1-1 -> 0.5.1-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51436218653 src=para)
- omamobile-omarchy 0.1.66-1.27 -> 0.1.66-1.28  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51436909487 src=parano)
- omamobile-settings 0.2.0-44 -> 0.2.0-47  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51436909487 src=parano)
- omamobile-settings-app 0.2.0-44 -> 0.2.0-47  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51436909487 src=parano)
- omamobile-shell 0.2.185-1.34 -> 0.2.185-1.37  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51440579553 src=parano)
- squeekboard-omamobile 1.43.1-21 -> 1.43.1-22  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51427625210 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
