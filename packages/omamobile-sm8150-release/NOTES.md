# v1.5.4

Status: released. Created 2026-12-29T13:11:25+05:30.
Reference: op7: pacman -Q over ssh.

## What changed

Keyboard fixes and brighter night shots.
Tried on one OnePlus 7 (no SIM card). The OnePlus 7T has not had this set.

### Better

- Camera: Night and HDR bursts in a dark place should come out as bright as the preview. Not yet seen in the dark.
- Keyboard: Mic and Mini are harder to hit by accident.
- Apps read ahead at start: nothing is read ahead for Chromium or other very large apps, which did not gain from it.

### Fixed

- Keyboard: no word bar on password fields.
- Keyboard: after Hide, a tap on the field brings it back.
- Keyboard: a held backspace less often deletes a letter in the next field. Not fully fixed.

### Known faults

- As in v1.5.3.

### Phone shell (omamobile-shell 0.2.189-1.16)

- No read-ahead for an app where it does not help: Chromium, or any app that loads more than 256 MB.
- After the keyboard's Hide key, a tap on the launcher's search, the Wi-Fi password or a reply field brings it back.
- Read-ahead at app start now also covers an app closed again within ten seconds (Chromium had no list). Measured faster on a phone so far: Files only.

### Keyboard (squeekboard-omamobile 1.43.1-44.101)

- No empty suggestion bar above the keys on the lock screen and in password prompts.
- If the cursor jumps to another box while BackSpace is held, the deleting stops there. Rarely one letter still goes
  before the keyboard hears of the jump.
- A tap that lands a little above a top-row letter now types the letter. Before, it could start voice typing or
  switch to the one-row keyboard.

## Package versions since v1.5.3

- omacam 0.3.3-1.5 -> 0.3.3-1.6  (built by hand src=paranoidsp/omamobile@e7fefdb1:packages/omacam)
- omamobile-shell 0.2.189-1.12 -> 0.2.189-1.16  (built by hand src=paranoidsp/omamobile@3e5f081a:packages/omamobile-shell)
- squeekboard-omamobile 1.43.1-44 -> 1.43.1-44.101  (built by hand src=paranoidsp/omamobile-sm8150-repo@e6ac6ce:packages/squeekboard-omamobile)

## Commits (packages without a changelog entry)

### omacam 0.3.3-1.5 -> 0.3.3-1.6

- e7fefdb1 omacam 0.3.3-1.6: Night and HDR as bright as the preview in a dark place

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
