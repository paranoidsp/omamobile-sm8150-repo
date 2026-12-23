# v1.2.3

Status: released. Created 2026-12-23T22:30:23+05:30.
Reference: op7: saved pacman -Q (pacq-123.txt).

## What changed

**New**

- **Alarms page.** Set, change and switch off alarms by touch, in Settings or from the app list.
- **Share.** On a screenshot, a photo, a video or an entry of the clipboard page: copy it, or send it to a device nearby. Copy the text in a picture, or read its QR code; both happen on the phone. The place and camera details are taken out first.
- **Keyboard.** Hold a letter for its number or symbol. Swipe over the letters to type (off at first). Add a row of digits, change the key height, or type with one hand. The next word is offered above the keys, and so is an emoji for some words. Each has a switch in Settings > System > Keyboard.
- **Codes from messages.** A sign-in code that comes by SMS is offered above the keyboard for 3 minutes.
- **DNS server.** Choose one in Settings > Connectivity. For a hotel or train login page, set it back to Automatic first.
- **Agent limits,** a widget for the home screen: how much is left of the 5-hour and weekly limits of the coding agents signed in on the phone.
- **What's new,** a page in Settings: try each new feature and note how it was. Your notes stay on the phone.
- **Stop an app** from Settings > Apps.
- **OnePlus 7T:** the volume keys change the earpiece volume in a call.

**Fixed**

- A corrected word no longer lands in the next text box when an app is slow, and no letters are added on slow pages.
- Tapping the same field after the Hide key brings the keyboard back in every app.
- A touch beside the Wi-Fi password box keeps what you typed.
- A quick second tap on flashlight, rotation lock, location or NFC counts.
- The battery page counts web pages as the browser, without their addresses. A web app you haven't put in the app list can still show its address there.

**After the update, restart the phone once.**

If you come from v1.0 or older: the notes of v1.1.0 say how to start the new kernel, r21. Without those steps a restart can still damage files.

**Tested less**

Each new feature got one look at most. Not tried on a phone: a real code from a message, and the volume keys in a real call.

**Known problems**

- **Lock screen with a password:** a touch on the empty background hides the keyboard, and a tap in the box doesn't bring it back. Tap "123", then "ABC".
- Some apps, for example Files, have no Stop button on the Apps page.
- LocalSend opened from its own icon shows a black window. From Share it works.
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

### Battery stats (omamobile-battery-stats 0.4.1)

- Web pages opened as an app count as the browser, never by their address; also in what was recorded before. A web app you installed goes by its own name.

### OnePlus 7T (omamobile-device-hotdogb 0.2.5)

- The volume keys now change the earpiece volume during a call, up to about 6 dB louder than before. On the loudspeaker
  they can only make a call quieter for now.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.66-1.25)

- The clipboard page uses the whole width on an upright phone, so more of each entry can be read. The preview beside the list is only there when the phone is held sideways.

### Settings (omamobile-settings 0.2.0-40)

- Settings > System > Keyboard: the height of the keys and the one-handed keyboard can be chosen. Before, they were refused.
- New: Settings > What's new. Each feature of the release has one line, with a way to try it. You can mark it good or not good and add a note.
- New: Alarms, in Settings and as an app of its own. See when each alarm rings, add, change or turn one off, delete it with Undo.
- New: Settings > Connectivity > DNS server. Automatic as before, or Cloudflare or Google (encrypted where the network allows it) or your own server. Works on mobile data too, and your own devices stay reachable by name over Tailscale.
- Settings > Apps can stop an app that is running.

### Phone shell (omamobile-shell 0.2.185-1.24)

- Quick settings: a second tap on flashlight, rotation lock, location or NFC right after the first counts. Before, it was ignored while the first was still being carried out.
- Wi-Fi and Bluetooth pages: a touch beside the box keeps the password, code or name you typed. Before, it closed the box and the text was gone. Cancel and Back still close it.
- New: Share. On the notice of a screenshot, on each entry of the clipboard page, and in "Open with" of a photo, a video, a PDF or a text file: copy the picture to paste it in a chat, send it to one of your own computers (Tailscale) if Tailscale lets your user send files, or to a device nearby (LocalSend). Nothing is sent before you tap a receiver.
- Share on a photo or a screenshot can also copy the text in it, and read a QR code. Both happen on the phone. A code is shown first, with the name of the site its link leads to; it opens only when you tap Open link.
- Location and camera details are removed from photos and videos you share, except for your own devices. The original stays as it is.
- A sign-in code that comes by SMS is offered to the keyboard for 3 minutes; it shows once the keyboard can show it. Off: Settings > System > Keyboard > Codes from messages.
- New widget for the home screen: Agent limits. It shows how much of the 5-hour and weekly limits of Claude Code and Codex is used, and when they start over, for the ones you are signed in to on the phone. It is off until you add it and turn it on. Old numbers show their age. The numbers and the look come from Omarchy's Agents panel.

### Keyboard (squeekboard-omamobile 1.43.1-17)

- Swipe from letter to letter to type a word (off until you turn it on).
- Hold a letter for the number or symbol in its corner. The letter shows above your finger while a key is down, never in password fields.
- The row above the keys offers an emoji for words such as pizza, and the sign-in code from an SMS that just came in.
- A row of digits, lower or taller keys, and a one-handed keyboard on the left or right.
- A tap between two keys types the letter the word goes on with.
- Each has a switch in Settings > System > Keyboard.
- Autocorrect also looks at the word before. The row above the keys offers the next word. A word of yours that you typed three times is remembered, on the phone only. Two spaces make a full stop, sliding on the space bar moves the cursor, Backspace held down deletes whole words. The keyboard comes back when you tap the same field after Hide. Each has a switch in Settings > System > Keyboard, and learned words can be deleted there. Word pairs come from Tatoeba (CC BY 2.0 FR).
- A corrected word can no longer land in another text field when you move on quickly. If the app is too slow to show where you are, the word stays as you typed it.
- Backspace held down stops when its text field or the keyboard goes away.
- A correction no longer adds or removes letters when the app is slow to say what is in its text field ("wierdweird", "iI", a lost next word). If the app answers too late, the word stays as you typed it.

## Package versions since v1.2.2

- omamobile-battery-stats 0.4.0-1 -> 0.4.1-1  (CI https://github.com/paranoidsp/omamobile-battery-stats/actions/runs/51378231488 src=para)
- omamobile-device-hotdogb 0.2.4-1 -> 0.2.5-1  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51376486633 src=parano)
- omamobile-omarchy 0.1.66-1.24 -> 0.1.66-1.25  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51374202902 src=parano)
- omamobile-settings 0.2.0-35 -> 0.2.0-40  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51386497375 src=parano)
- omamobile-settings-app 0.2.0-35 -> 0.2.0-40  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51386497375 src=parano)
- omamobile-shell 0.2.185-1.20 -> 0.2.185-1.24  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51387438082 src=parano)
- squeekboard-omamobile 1.43.1-11 -> 1.43.1-17  (CI https://github.com/paranoidsp/omamobile-sm8150-repo/actions/runs/51378017595 src=parano)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r21 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
