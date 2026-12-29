# v1.5.6

Status: released. Created 2026-12-29T19:31:43+05:30.
Reference: op7: pacman -Q over ssh.

## What changed

Sound through the speaker was far too quiet on both phones: it is now about 24 dB louder.

Tried on one OnePlus 7 (no SIM card): updated from v1.5.5 with one restart, selftest 0 FAIL, the ringtone heard loud by the phone's own microphone. No real call. The OnePlus 7T has not had this set as a whole.

### Better

- Ringtone, calls' ringing and media play about 24 dB louder through the speaker. A fixed ceiling keeps the speakers from being driven past it. Media is set to 50 % at most, once.
- Alarms keep their level.
- The alert slider: top rings, middle vibrates, bottom is silent. Settings > Sound & Haptics can turn the ends round. **Check where yours stands after the update: a slider left at the bottom now means silent.**
- The first press of a volume key shows the bar sooner (0.3 s for 0.6 s, measured on the OnePlus 7).
- A phone set up afresh, or not yet through the speaker change, keeps its alarm volume.
- The screen agent no longer has a built-in computer for work requests: set "workHost" (and "workDir") in ~/.config/omamobile/bubble.json.

### Known faults

- As in v1.5.5.

### OnePlus 7 (omamobile-device-guacamoleb 0.3.3)

- Ringtone, alarms and media play about 24 dB louder: they came out 48 dB too quietly. Half of that is held back as a
  fixed ceiling no volume setting can pass, because no speaker protection runs on this phone. Media is set to 50 % at
  most, once; ringtone and alarms stay as you set them. Earphones and Bluetooth are unchanged.
- The "Pro Audio" sound profile is gone: it went past the speaker's ceiling.

### OnePlus 7T (omamobile-device-hotdogb 0.2.12)

- With the louder speaker, media is set to 50 % at most, once. Ringtone and alarms stay as you set them.
- The "Pro Audio" sound profile is gone: it went past the speaker's ceiling.
- Ringtone, alarms and media play about 24 dB louder: they came out 48 dB too quietly. Half of that is held back as a
  fixed ceiling no volume setting can pass, because no speaker protection runs on this phone. Calls, earphones and Bluetooth are unchanged.

### Both phones (omamobile-device-sm8150-oneplus 0.13.9)

- The alert slider is the right way round: top rings, middle vibrates, bottom is silent. Settings > Sound & Haptics can
  turn the ends round.

### Volumes (omamobile-volume 0.1.11)

- Alarms keep their level when the speaker is put at its fixed one, like the ringtone, so an alarm set to full is
  full. A phone where this was already done keeps the levels it has.

### Phone shell (omamobile-shell 0.2.189-1.25)

- A work session from the screen agent starts in the home folder of your computer; set "workDir" in
  ~/.config/omamobile/bubble.json for another one.
- The screen agent has no built-in computer for work requests any more. Set "workHost" (the computer's ssh name) in
  ~/.config/omamobile/bubble.json; without it a work request says so, and feedback needs gh signed in on the phone.
- The first press of a volume key shows the bar at once.

## Package versions since v1.5.5

- omamobile-device-guacamoleb 0.3.2-1 -> 0.3.3-1  (built by hand src=paranoidsp/omamobile@63f89777:packages/omamobile-device-guacamoleb)
- omamobile-device-hotdogb 0.2.10-1 -> 0.2.12-1  (built by hand src=paranoidsp/omamobile@63f89777:packages/omamobile-device-hotdogb)
- omamobile-device-sm8150-oneplus 0.13.8-1 -> 0.13.9-1  (built by hand src=paranoidsp/omamobile@63f89777:packages/omamobile-device-sm8150-oneplus)
- omamobile-shell 0.2.189-1.21 -> 0.2.189-1.25  (built by hand src=paranoidsp/omamobile@63f89777:packages/omamobile-shell)
- omamobile-volume 0.1.9-1 -> 0.1.11-1  (built by hand src=paranoidsp/omamobile-sm8150-repo@177f22b:packages/omamobile-volume)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
