# v1.5.9

Status: released. Created 2026-12-31T11:25:21+05:30.
Reference: op7: saved pacman -Q (op7-pq-release.txt).

## What changed

A new kernel (7.3), the screen wakes about twice as fast, and a crash of the modem no longer restarts the whole phone.

Tried on one OnePlus 7 (no SIM card, encrypted): updated from v1.5.8 on the old kernel, switched to the new kernel by hand, back to the old one and forward again, then a selftest and the test suite. No real call.

**OnePlus 7T:** tried on one phone with a SIM card: the new kernel, 20 automatic sleeps and an hour and a half of longer ones without a restart, a text that woke it, mobile data, a selftest, and its storage encrypted. No real call yet with this release.

### The new kernel: read this first

The update installs kernel 7.3, but **your phone goes on running the old one** until you switch. When you have some minutes, with the battery charged and the phone beside you:

1. Update as usual and let the phone restart.
2. In a terminal: `sudo omamobile-sm8150-boot-update write --force`, and wait for "read back OK". Don't restart if it says anything else.
3. Restart. An encrypted phone asks for your PIN as before.

**What changes:**

- If the audio processor crashes, the phone stays up (before, it restarted). The speaker then needs a restart of the phone.
- A crashed sensor processor no longer blocks the phone.
- The PIN screen of an encrypted OnePlus 7T shows up (it stayed dark before).
- On the OnePlus 7T it stops the restarts while asleep: none in about 70 sleeps, before about one in 18.

**If the new kernel starts but something is wrong** (sound, Wi-Fi, calls): `sudo omamobile-sm8150-update kernel-previous`, then restart. Your files and apps stay.

**If the screen stays dark for 3 minutes:** hold Power and Volume Up for 15 seconds. If it is still dark, **don't wipe anything**. You need a computer with `fastboot`: take `boot.img` for your phone (`guacamoleb` is the OnePlus 7, `hotdogb` the 7T) out of the old kernel package (`linux-omamobile-sm8150-7.0.0.r23-3`, in release v1.5.8, under `usr/share/omamobile/sm8150/`), pull the cable, hold both volume keys and Power until FASTBOOT shows, plug in, and run `fastboot boot boot.img`. That starts the old kernel once; then run the `kernel-previous` command above. Don't pick anything else in the fastboot menu and don't change the slot. This rescue has not been tried with this release.

### Also better

- **The screen wakes** about twice as fast after the power key (from the restart after the update on).
- **A modem crash** (it also takes Wi-Fi with it) restarts only the modem; the phone restarts only if that doesn't help.
- **Battery stats** can say how much the recorder itself uses: `omamobile-battery cost`.

### Known faults

- Automatic sleep is off on the OnePlus 7T unless you switch it on (on the OnePlus 7 it is on). On the 7T, data that arrives over mobile data while it sleeps is lost.
- There is no sound recorder app yet.
- Wi-Fi can be slow to come back after a drop.
- The phone gets warm in a long video call.
- On the OnePlus 7T, "Previous snapshot" also takes your files back to that moment, unless its storage is encrypted.
- The faults listed for v1.5.3 still hold.

### Battery stats (omamobile-battery-stats 0.6.9)

- `omamobile-battery cost` says how much processor time the recorder itself took in the last 24 hours, with the screen on
  and off and by release, and fails above 0.4 % of one core with the screen on. Each recorded row names the release.

### Both phones (omamobile-device-sm8150-oneplus 0.13.24)

- With omamobile-shell 0.2.189-1.42 a dark screen lights as soon as you press the power key, no longer when you let it go
  (from the next start on).
- A modem crash (it also takes Wi-Fi with it) now restarts only the modem. The phone restarts only if that does not help.

### Skills for the agents (omamobile-skills 0.3.9)

- The manual is true for v1.5.9: how to switch to the new kernel and back, and what happens when the modem crashes.

### Updates (omamobile-sm8150-update 0.7.11)

- A new kernel that starts but misbehaves can be taken back with one command, also from afar: `sudo omamobile-sm8150-update kernel-previous`, then a restart. With `--dry-run` it only says what it would do.

### Phone shell (omamobile-shell 0.2.189-1.42)

- The picture is there about twice as fast after the power key. The display is switched on as the key goes down (with
  omamobile-device-sm8150-oneplus 0.13.24), and it fades in over 0.1 s instead of 0.24 s. Double tap to wake and the wake
  from sleep switch the display on first too.

## Package versions since v1.5.8

- linux-omamobile-sm8150 7.0.0.r23-3 -> 7.3.11.r13-4  (built by hand src=paranoidsp/omamobile-sm8150-repo@6b06121f:packages/linux-omamobile-sm815)
- omamobile-battery-stats 0.6.8-1 -> 0.6.9-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-batt)
- omamobile-device-sm8150-oneplus 0.13.22-1 -> 0.13.24-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps --nodeps src=paranoi)
- omamobile-shell 0.2.189-1.40 -> 0.2.189-1.42  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps --nodeps src=paranoi)
- omamobile-skills 0.3.8-1 -> 0.3.9-1  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck src=paranoidsp/omamobile-skil)
- omamobile-sm8150-update 0.7.10-1 -> 0.7.11-1  (host makepkg -f -d (arch=any) src=paranoidsp/omamobile-sm8150-repo@f2cc15390ac23a0c5a3a3e1)
- kernel op7: 7.0.0-sm8150-omamobile-r23 -> 7.3.11-sm8150-omamobile-r13
- kernel op7t: 7.0.0-sm8150-omamobile-r23 -> 7.3.11-sm8150-omamobile-r13

## Kernels

- op7: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)
- op7t: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
