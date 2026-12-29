# v1.5.3

Status: released. Created 2026-12-29T10:58:56+05:30.
Reference: op7: pacman -Q over ssh.

## What changed

Files opens faster, a keyboard fix, and the phone now keeps its own record of restarts.
Tried on one OnePlus 7 (no SIM card). The OnePlus 7T has not had this set.

### Better

- Files opens about a second faster from cold (about 3 s on a OnePlus 7): what it loaded last time is read ahead as it starts. Chromium is not faster. Nothing is read ahead in battery saver.

### Fixed

- Keyboard: when a page hangs for a moment after Space and you tap another box, the correction no longer lands there or deletes that box's letters. On a page slower than a tenth of a second, the word now stays as typed.
- The pull-down no longer shows a charger wattage on these phones: it was far too low. The battery's own watts stay.

### Behind the scenes

- The phone records who ordered a restart (you, a guard, the updater, our tools), so that only restarts nobody asked for count against a release. Restarting from the menu and from a Restart button was tried; the guards' entries were not.
- The system log is limited by its size, up to 2 GB, not by a number of files.
- Prepared for a newer kernel; nothing changes on the present one.

### Known faults

- A power off by holding the power key can't be recorded: it counts as an unexplained restart.
- If the sound processor crashes while no sound is playing, the phone can restart. Fixed only in the newer kernel.
- Keyboard: on a slow page a small "i" can stay small after a swipe.
- The faults listed for v1.5.0 still hold.

### OnePlus 7 (omamobile-device-guacamoleb 0.3.2)

- A restart because of a missing sound card is noted in the phone's record of restarts.

### Both phones (omamobile-device-sm8150-oneplus 0.13.8)

- A restart you ask for is now really noted: the note was written after the place it belongs in had been closed.
- A restart or power off you ask for from the menu is noted in the phone's record of restarts.
- The phone keeps its own record of restarts it ordered itself, and the system log keeps by size, so that a day with many restarts no longer pushes out older history.
- Ready for kernel 7.3: the graphics chip goes to sleep as early there as on kernel 7.0. Nothing changes on 7.0.

### Updates (omamobile-sm8150-update 0.7.8)

- Each restart it orders is noted in the phone's record of restarts.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.68-1.8)

- A restart or power off from the phone's menu or a Restart button is noted as asked for by you, so that only restarts nobody asked for count as faults.

### Phone shell (omamobile-shell 0.2.189-1.12)

- The OnePlus 7 and 7T no longer show a charger wattage in the pull-down: their charger's reading is not a current and was far too low. The battery's own watts stay.
- Apps open sooner from cold: what an app loaded last time is read ahead as it starts. On a OnePlus 7 from cold, Files opened in 3.1 s instead of 4.0 s. The lists stay on the phone and name program files only; nothing is read ahead in battery saver.

### Keyboard (squeekboard-omamobile 1.43.1-44)

- When a page hangs for a moment after Space and you tap another box, the correction no longer lands there (it could
  delete that box's letters). The price: on a page slower than a tenth of a second, the word stays as typed.

## Package versions since v1.5.2

- omamobile-device-guacamoleb 0.3.1-1 -> 0.3.2-1  (built by hand src=paranoidsp/omamobile@e9cbe5aa:packages/omamobile-device-guacamoleb)
- omamobile-device-sm8150-oneplus 0.13.3-1 -> 0.13.8-1  (built by hand src=paranoidsp/omamobile@86d017f9:packages/omamobile-device-sm8150-oneplus)
- omamobile-omarchy 0.1.68-1.7 -> 0.1.68-1.8  (built by hand src=paranoidsp/omamobile@e9cbe5aa:packages/omamobile-omarchy)
- omamobile-shell 0.2.189-1.10 -> 0.2.189-1.12  (built by hand src=paranoidsp/omamobile@e9cbe5aa:packages/omamobile-shell)
- omamobile-sm8150-update 0.7.7-1 -> 0.7.8-1  (built by hand src=paranoidsp/omamobile-sm8150-repo@cfadbf0:packages/omamobile-sm8150-updat)
- squeekboard-omamobile 1.43.1-43 -> 1.43.1-44  (built by hand src=paranoidsp/omamobile-sm8150-repo@cfadbf0:packages/squeekboard-omamobile)

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
