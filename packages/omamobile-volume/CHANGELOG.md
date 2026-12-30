# Changelog: separate volumes

What changes for someone using the phone, newest first. A version is what `pacman -Q` shows (without the
final `-1`). Versions up to 0.1.0-N counted builds; from here features raise the middle number, fixes the last.

## 0.1.14 (unreleased)

- In a call each press of the volume keys can be heard, on the earpiece and on the loudspeaker (with 7T support 0.2.13).
- A call on a Bluetooth headset: the keys and the slider change the headset's own volume. Before, they changed nothing there.

## 0.1.13 (unreleased)

- The volume keys change one volume at a time and stay with it until the box on the screen has gone: in a call always
  Calls, while a call rings (also when you have silenced it) the ringtone, otherwise what plays. The level shown is the
  one that is set: in a call the call's own, which used to jump between two numbers.

## 0.1.11 (unreleased)

- Alarms keep their level when the speaker is put at its fixed one, like the ringtone, so an alarm set to full is
  full. A phone where this was already done keeps the levels it has.

## 0.1.9 (unreleased)

- The ringtone keeps its level when the speaker is put at its fixed one, so a ring set to full is full. Alarms are
  still set to 70 % of what they were.

## 0.1.8 (unreleased)

- In a call each press of a volume key makes a step you can hear: five levels at the earpiece, four on speakerphone,
  none of them louder than before, and "Calls" is shown with the level. In a call the keys work even if the sound
  server does not answer. Each press is noted in the system log.

## 0.1.7 (unreleased)

- Volume controls on the screen move the volume that is playing, not the speaker itself, so they stay where you put
  them. With earphones they move the earphones as before.

## 0.1.6 (unreleased)

- The ringtone can be heard: the phone's own speaker stays at a fixed, higher level and the four volumes are all
  that is under your fingers. The first time, ringtone & notifications and alarms are set to 70 % of what they were
  (louder than before all the same); media and calls sound as before.
- With earphones connected, a call also rings on the phone itself (needs a Phone service that asks for it).

## 0.1.4 (unreleased)

- The volume keys no longer crawl: quick presses and a held key each count, and the bar moves at once.

## 0.1.2 (unreleased)

- Installing it no longer warns about the permissions of a folder.

## 0.1.1 (test build)

- New version numbering; nothing else changes from 0.1.0-2.

## 0.1.0-2 (2026-12-20)

- If changing the call volume fails, the previous volume is put back.
- The volume keys no longer change the overall output level when one volume can't be set.

## 0.1.0-1 (2026-12-20)

- Media, calls, ringtone and notifications, and alarms each have their own volume. The volume keys change the one that is playing.
