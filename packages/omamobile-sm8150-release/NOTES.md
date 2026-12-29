# v1.5.2

Status: released. Created 2026-12-29T08:58:49+05:30.
Reference: op7: pacman -Q over ssh.

## What changed

Find my phone shows one Stop and rings until it is pressed, the file indexer is off, and two Wi-Fi and home screen fixes.
Tried on one OnePlus 7 (no SIM card). The OnePlus 7T has not had this set.

### Fixed

- While Find my phone rings, the lock screen shows one button, Stop. Before, it looked like an alarm, with Dismiss and "Snooze 5 min".
- Find my phone rings until Stop is pressed (a day at most) and the phone stays awake meanwhile; a volume key no longer ends it.
- A router that turned the phone away from 2.4 GHz at first is asked again after a few seconds, when the 5 GHz link is weak.
- Each profile keeps its own home screen across switches.

### Better

- The file indexer is off: it used battery and storage for a search that Files does without it, and a damaged index left a failed service behind.

### Known faults

- The known faults of v1.5.0 still hold.

### Both phones (omamobile-device-sm8150-oneplus 0.13.3)

- The file indexer is off: it used battery and storage for a search that Files does without it, and a damaged index left a failed service behind.
- Some Wi-Fi routers turn a phone away from 2.4 GHz at first. On a weak 5 GHz link the phone now asks again after a few seconds, instead of staying there for up to half an hour.

### Phone health and user settings sync (omamobile-fleet-agent 0.4.10)

- Find my phone rings until Stop is pressed (a day at most), and the phone stays awake while it rings. Before, it stopped by itself after 30 seconds.
- Each settings profile keeps its own home screen: pinned apps and pages are put away when a profile is left and come back with it.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.68-1.7)

- While Find my phone rings, the lock screen shows one button, Stop. Before, it looked like an alarm, with Dismiss and "Snooze 5 min".

### Phone shell (omamobile-shell 0.2.189-1.10)

- Find my phone: a volume key no longer ends the ringing. It rings until Stop is pressed.

## Package versions since v1.5.1

- omamobile-device-sm8150-oneplus 0.13.1-1 -> 0.13.3-1  (built by hand src=paranoidsp/omamobile@f6c122d7:packages/omamobile-device-sm8150-oneplus)
- omamobile-fleet-agent 0.4.8-1 -> 0.4.10-1  (built by hand src=paranoidsp/omamobile-fleet-agent@ac207af:.)
- omamobile-omarchy 0.1.68-1.6 -> 0.1.68-1.7  (built by hand src=paranoidsp/omamobile@f6c122d7:packages/omamobile-omarchy)
- omamobile-shell 0.2.189-1.9 -> 0.2.189-1.10  (built by hand src=paranoidsp/omamobile@f6c122d7:packages/omamobile-shell)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
