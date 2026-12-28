# Changelog: separate volumes

What changes for someone using the phone, newest first. A version is what `pacman -Q` shows (without the
final `-1`). Versions up to 0.1.0-N counted builds; from here features raise the middle number, fixes the last.

## 0.1.3 (unreleased)

- In a call each press of a volume key makes a step you can hear: five levels at the earpiece, four on speakerphone, none of them louder than before. Each press is noted in the system log. In a call they work even if the sound server does not answer.

## 0.1.2 (unreleased)

- Installing it no longer warns about the permissions of a folder.

## 0.1.1 (test build)

- New version numbering; nothing else changes from 0.1.0-2.

## 0.1.0-2 (2026-12-20)

- If changing the call volume fails, the previous volume is put back.
- The volume keys no longer change the overall output level when one volume can't be set.

## 0.1.0-1 (2026-12-20)

- Media, calls, ringtone and notifications, and alarms each have their own volume. The volume keys change the one that is playing.
