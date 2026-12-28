# v1.5.1

Status: released. Created 2026-12-29T02:09:09+05:30.
Reference: op7: pacman -Q over ssh.

## What changed

Small fixes since v1.5.0: the keyboard's small "i", the Wi-Fi login notices, and a note of each volume key press.
Tried on one OnePlus 7 (no SIM card). The OnePlus 7T has not had this set.

### Fixed

- Keyboard: a small "i" before Enter or before a full stop now becomes "I" in web pages too. In a page that is slow to answer it can stay small after a swipe.

### Better

- The notices of a Wi-Fi login page are two short lines that fit the banner, and a tap on one opens Network details. Tried with a network made to look like a login page, not at a real hotel or airport.
- Each press of a volume key is noted in the system log, so that a fault in a call can be looked into.

### Known faults

- The known faults of v1.5.0 still hold.

### Phone shell (omamobile-shell 0.2.189-1.9)

- Each volume key press is noted in the system log.
- The notices of a Wi-Fi login page are two short lines that fit the banner; a tap on one opens Network details.

### Keyboard (squeekboard-omamobile 1.43.1-43)

- A small "i" before Enter or before a full stop now becomes "I" in web pages and web apps too.
  Known limit: in such a page, text written into the box by a program that does not say so, in the instant between the "i"
  and Enter, can cost the last letter of that text. Voice typing and pasting say so and are safe.

## Package versions since v1.5.0

- omamobile-shell 0.2.189-1.7 -> 0.2.189-1.9  (built by hand src=paranoidsp/omamobile@be211579:packages/omamobile-shell)
- squeekboard-omamobile 1.43.1-42 -> 1.43.1-43  (built by hand src=paranoidsp/omamobile-sm8150-repo@7972a94:packages/squeekboard-omamobile)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
