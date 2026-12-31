<!-- SPDX-License-Identifier: MIT -->
# omamobile-sm8150-update

An update the phone keeps only if it comes back healthy.

    sudo omamobile-sm8150-update run [--ignore PKG]  # pacman -Syu (tools/fleet update)
    sudo omamobile-sm8150-update run --files DIR     # pacman -U DIR/*.pkg.tar.zst (a release archive, a drill)
    sudo omamobile-sm8150-update begin               # around someone else's update (the shell's update
    sudo omamobile-sm8150-update commit --rc N       #   sheet: omamobile-omarchy calls /usr/lib/omamobile/update-guard)
    omamobile-sm8150-update status [--json]          # pending update and history

`begin` and `commit` give the same protection to Omarchy's own update (its pacman guard, conflict handler and
migrations run unchanged between them): `begin` takes the baseline, the boot_b copy and the snapshot;
`commit` drops the snapshot when nothing changed, leaves the update pending for the next boot's health check
when it did, and marks it for rollback at the next boot when the update failed after changing packages. A
`begin` that never gets its `commit` (the update died, the phone lost power) is rolled back at the next boot.

`run` records a baseline (failed units, sound card, GPU render node and whether Hyprland renders on it, sshd, Hyprland), copies
`boot_b`, takes a read-only btrfs snapshot `/.snapshots/update-<UTC>`, runs
pacman and reboots. At the next boot `omamobile-sm8150-update-verify.service`
runs the health gate against that baseline:

- pass: the update is kept, `qbootctl -m` marks the slot successful, old
  update snapshots beyond the newest 3 are pruned;
- fail (a newly failed unit, a lost sound card, GPU render node, GPU rendering, sshd or Hyprland, a failing
  `/usr/lib/omamobile/update-health.d/*` check, a boot that never finishes),
  pacman failing half-way, a boot during the upgrade, or 3 boots without a
  verdict: `boot_b` is restored from the copy if it changed, a writable copy of
  the snapshot becomes the default subvolume (`omamobile-sm8150-snapshot
  rollback`) and the phone reboots. The boot after a rollback only records its
  health; it never rolls back again.

Units that fail at some boots whatever an update changed are listed in
`/usr/lib/omamobile/update-health-ignore.d/*.conf` (each with its open
regression) or `/etc/omamobile/update-health-ignore`; they are reported, not
counted.

State lives in `/.snapshots/omamobile-update` (the `@snapshots` subvolume, so a
rollback keeps it), including the journal of a boot that was rolled back
(`/var/log` is part of `/` and goes back with it).

After a rollback the previous root subvolume stays on disk as a recovery
anchor and is recorded in `/.snapshots/omamobile-update/retired-roots`. After a
**kept** verdict (never after a failed one) every recorded old root except the
newest `OMAMOBILE_UPDATE_KEEP_ROOTS` (default 2) is deleted. Only recorded roots
with a top-level `@omamobile*` or `@rollback-*` name are candidates, and never
the root in use, so `@home`, `@state`, `@snapshots` and subvolumes other tools
made are never touched.

Offline tests: `test/all`. `test/drill-broken` is the never-published package
used for the rollback drill.

## The kernel before this one

    sudo omamobile-sm8150-update kernel-previous --dry-run   # every check, nothing written; exit 1 = it would refuse
    sudo omamobile-sm8150-update kernel-previous             # writes boot_b, then restart by hand
    sudo omamobile-sm8150-update kernel-previous --undo      # the installed kernel package's image again

For a new kernel that starts but misbehaves. Only the kernel goes back; the
system and the newer kernel package stay. `omamobile-sm8150-boot-update` (the
kernel package) kept the old boot_b and its modules and does the write.

## Boot the previous snapshot from the phone (R13a)

    omamobile-sm8150-update previous [--json]          # what boot-previous would go back to
    sudo omamobile-sm8150-update boot-previous [--yes] [--no-reboot]
    omamobile-boot-previous [available|status]         # the power menu's System > "Boot previous snapshot"

Recovery without the host. `boot-previous` makes a writable copy of the newest
`update-*` / `pacman-*` snapshot the default root and reboots. When the root in
use is itself such a copy (`@rollback-<snapshot>`), it picks the newest snapshot
older than that one, so each use goes one step further back. When the snapshot
is an update's and that update's `boot_b` copy differs from `boot_b`, `boot_b`
is restored first (a kernel that came with the update goes back with its
modules). An update that is still pending is rolled back the usual way.
On an encrypted root (`/dev/mapper/*`) a snapshot is only offered when its updater is 0.7.1 and its kernel package r21-3 or newer
and its kept `boot_b` copy has the PIN screen. Where `/home` is part of the root, `previous --json` says `files_go_back` and the
notice and the question say so. `omamobile-sm8150-snapshot rollback` by hand asks the same (`omamobile-sm8150-update usable NAME`) and refuses with exit 3;
`--without-pin-screen` does it all the same. `test/previous-btrfs` tries all of this on made-up btrfs disks.
It is recorded like a rollback (`mode=boot-previous`, `state=rolled-back`, a
baseline), so the next boot's verify only records health. The root it leaves
goes to `retired-roots`.

`omamobile-boot-previous` (as the user) runs `/usr/lib/omamobile/boot-previous`
through pkexec. The polkit action `org.omamobile.recover.boot-previous` is
`auth_admin`, so it asks for the password and never accepts the pattern. The
helper takes no arguments. omamobile-shell adds the menu row, gated on
`omamobile-boot-previous available`.
