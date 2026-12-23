# v1.2.4

Status: released. Created 2026-12-23T23:01:56+05:30.
Reference: op7: saved pacman -Q (pacq-124.txt).

## What changed

**New**

- **Keyboard menu.** Hold the comma key: size of the keys, one hand left or right, a row of digits, swipe typing, and the keyboard's settings. A short tap still types a comma. It doesn't open in password boxes or on the lock screen.
- **Extra tall keys,** a fourth size.
- **Wi-Fi login pages.** When a Wi-Fi in a hotel, a train or a café needs a login, a notice says so and a tap opens the page. If you chose a DNS server in Settings, set it back to Automatic first.

**Fixed**

- LocalSend and other apps of its kind no longer open as a black window.
- What's new has an icon of its own.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each new feature got one look on a OnePlus 7. The Wi-Fi login page was tried with a made-up login page, not in a real hotel or train.

**Known problems**

- **Lock screen with a password:** a touch on the empty background hides the keyboard, and a tap in the box doesn't bring it back. Tap "123", then "ABC".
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
- In Qt apps, Backspace after a swiped word takes away one letter, not the word.
- In Qt apps, corrections stop in a one-line box once the text is longer than the box. Your text stays as you typed it.
- Moving from Wi-Fi to mobile data can take up to a minute.
- Mobile data can be very slow in some places while it says "connected". Switching it off and on helped both times we saw it.
- The storage isn't encrypted. Someone who takes the phone apart or has it for a while can read it.
- The battery percentage is an estimate and can jump.
- Emergency calls have never been tested. **Don't rely on this phone for them.**
- Not there yet: Bluetooth calls, fingerprint, MMS and group texts.

### Settings (omamobile-settings 0.2.0-42)

- `omamobile-settings --page keyboard` opens the keyboard's settings and nothing else. The menu of a held comma key uses it.
- What's new has a sparkle as its icon, not a lock.

### Phone shell (omamobile-shell 0.2.185-1.26)

- LocalSend and other Flutter apps no longer open as a black window. It counts after a restart.
- New: when a Wi-Fi needs a login (hotel, train, café), a notice says so, and a tap opens the login page. Before, the page never appeared while mobile data was on, and some networks hid it because of Tailscale. During the login, mobile data and Tailscale's name service are off; both come back by themselves, also after a failed try or a restart, unless you turned mobile data off yourself. The notice also opens the login page from the notification list; an old one, tapped when the Wi-Fi already works, changes nothing.

### Keyboard (squeekboard-omamobile 1.43.1-19)

- Hold the comma key for a small menu: the size of the keys, one-handed left or right, the row of digits, swiping, and the keyboard's settings. A short tap still types a comma. In password fields and on the lock screen holding it does nothing.
- A fourth size, extra tall. A new size or the row of digits shows at once.

## Package versions since v1.2.3

- omamobile-settings 0.2.0-40 -> 0.2.0-42  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51391888039 src=parano)
- omamobile-settings-app 0.2.0-40 -> 0.2.0-42  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51391888039 src=parano)
- omamobile-shell 0.2.185-1.24 -> 0.2.185-1.26  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51391888039 src=parano)
- squeekboard-omamobile 1.43.1-17 -> 1.43.1-19  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51384454475 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
