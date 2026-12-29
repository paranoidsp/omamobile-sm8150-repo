# v1.5.5

Status: released. Created 2026-12-29T16:17:32+05:30.
Reference: op7: pacman -Q over ssh.

## What changed

Calls ring properly, and volume answers at once.
Tried on one OnePlus 7 (no SIM card). The OnePlus 7T has not had this set.

### Better

- Volume keys and the Settings sliders answer at once, in fine steps.
- Camera: small QR codes are read.
- The pull-down closes by a swipe up on its handle.
- Battery saver keeps the text cursor still.

### Calls (tried with a made-up call on the OnePlus 7; no real call yet)

- Calls ring out loud and keep ringing, two minutes at most. The ringtone is no longer held at 70 %.
- With earphones in, the phone's own speaker should ring too (not tried).
- A volume key silences the ringing.
- In a call, each press of a volume key should move a step you can hear (not tried).

### Known faults

- As in v1.5.4.

### Volumes (omamobile-volume 0.1.9)

- The ringtone keeps its level when the speaker is put at its fixed one, so a ring set to full is full. Alarms are
  still set to 70 % of what they were.
- In a call each press of a volume key makes a step you can hear: five levels at the earpiece, four on speakerphone,
  none of them louder than before, and "Calls" is shown with the level. In a call the keys work even if the sound
  server does not answer. Each press is noted in the system log.
- Volume controls on the screen move the volume that is playing, not the speaker itself, so they stay where you put
  them. With earphones they move the earphones as before.
- The ringtone can be heard: the phone's own speaker stays at a fixed, higher level and the four volumes are all
  that is under your fingers. The first time, ringtone & notifications and alarms are set to 70 % of what they were
  (louder than before all the same); media and calls sound as before.
- With earphones connected, a call also rings on the phone itself (needs a Phone service that asks for it).
- The volume keys no longer crawl: quick presses and a held key each count, and the bar moves at once.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.68-1.9)

- The audio panel's volume slider on the phone's speaker moves the Media volume, so it stays where you put it.

### Settings (omamobile-settings 0.2.0-77)

- Sliders follow the finger in single steps and the phone changes while you drag. The value is saved once, a second
  after you let go, and a slider is no longer locked while it saves.

### Phone shell (omamobile-shell 0.2.189-1.21)

- While a call rings, a press of a volume key silences the ringtone and the vibration. The call goes on ringing.
- The pull-down's volume slider stays where you put it: on the phone's speaker it moves the volume that is playing
  (with omamobile-volume 0.1.7). With earphones it moves them as before.
- The volume keys answer at once: quick presses and a held key each count (with omamobile-volume 0.1.4).
- A swipe up on the small bar at the foot of the pull-down now closes it (it only took a tap).
- In battery saver the text cursor stays solid: in the browser and many apps it redrew the screen several times a second for as long as a box was open.

## Package versions since v1.5.4

- omacam 0.3.3-1.6 -> 0.3.3-1.7  (built by hand src=paranoidsp/omamobile@392a20e9:packages/omacam)
- omamobile-omarchy 0.1.68-1.8 -> 0.1.68-1.9  (built by hand src=paranoidsp/omamobile@50276543:packages/omamobile-omarchy)
- omamobile-settings 0.2.0-75 -> 0.2.0-77  (built by hand src=paranoidsp/omamobile@9d06ebc6:packages/omamobile-settings)
- omamobile-settings-app 0.2.0-75 -> 0.2.0-77  (built by hand src=paranoidsp/omamobile@9d06ebc6:packages/omamobile-settings)
- omamobile-shell 0.2.189-1.16 -> 0.2.189-1.21  (built by hand src=paranoidsp/omamobile@5bbab3b4:packages/omamobile-shell)
- omamobile-volume 0.1.2-1 -> 0.1.9-1  (built by hand src=paranoidsp/omamobile-sm8150-repo@420715b:packages/omamobile-volume)
- omatel-agent 0.2.4-5 -> 0.2.4-8  (built by hand src=paranoidsp/omamobile@392a20e9:packages/omatel)

## Commits (packages without a changelog entry)

### omacam 0.3.3-1.6 -> 0.3.3-1.7

- b85cf07f omacam 0.3.3-1.7: read small, turned and dim QR codes

### omatel-agent 0.2.4-5 -> 0.2.4-8

- 392a20e9 omatel-agent 0.2.4-8: every ring has an end, a second call rings once, a volume key can silence
- 287fcd26 omatel-agent 0.2.4-7: the ringtone loops until the call is taken, and rings on the phone's own speaker beside earphones

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
