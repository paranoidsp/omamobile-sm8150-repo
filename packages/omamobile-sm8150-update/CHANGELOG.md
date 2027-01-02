# Changelog: guarded updates

What changes for someone using the phone, newest first. A version is what `pacman -Q` shows (without the
final `-1`). Features raise the middle number, fixes the last.

## 0.7.15 (unreleased)

- Small updates no longer accept a signing key that was taken back or has ended, and the message says what that means.
- Before an update the phone fetches the repository's current signing key, so one that was switched off for months still updates by itself.

## 0.7.14 (unreleased)

- An update begun right after a start is no longer taken for one that a restart cut off, and undone. In the first two minutes it waits until the phone is up.
- On a phone that follows the channel `stable`, an update that brings a new kernel also writes its start image, and keeps the old one. Phones on another channel write it only with `AUTO_WRITE=yes` in `/etc/omamobile/boot-update.conf`, as before; `AUTO_WRITE=no` switches it off everywhere.
- Before such an update it looks at the battery (30 %, or 10 % on a charger), the room for the copies and the start image that is there now, and says why it doesn't begin.
- If the new start image was not written, the whole update is taken back, instead of leaving new modules with the old kernel.

## 0.7.12 (unreleased)

- No change on the phone: comments only.

## 0.7.11 (unreleased)

- A new kernel that starts but misbehaves can be taken back with one command, also from afar: `sudo omamobile-sm8150-update kernel-previous`, then a restart. With `--dry-run` it only says what it would do.

## 0.7.10 (unreleased)

- An update that brings a new kernel says, before the phone restarts, what to do if the screen then stays dark.

## 0.7.8 (unreleased)

- Each restart it orders is noted in the phone's record of restarts.

## 0.7.7 (unreleased)

- Going back by hand with `omamobile-sm8150-snapshot rollback` on an encrypted phone now refuses the same snapshots as "Previous snapshot".

## 0.7.6 (unreleased)

- "Previous snapshot" in the power menu offers a snapshot again after an earlier rollback (before, it could say there was none).
- On an encrypted phone it no longer offers a snapshot from before the tools that know about the PIN screen: going back to one could have left a phone that doesn't start.
- Where the files are not kept apart from the system, it says that they go back too.

## 0.7.5 (unreleased)

- An update no longer stops at kernel files that were put on the phone by hand, when they are exactly the ones the kernel package brings.

## 0.7.4 (unreleased)

- The wait on the phone shell, lock screen and location is over: they update again, to the rebuilt versions.

## 0.7.3 (unreleased)

- An update no longer replaces the phone shell, the lock screen or location with the upstream versions, which lack this phone's changes. They wait until ours are rebuilt on the new ones.

## 0.7.2 (unreleased)

- "Previous snapshot" really goes back to before the last update. After an update with Omarchy's own changes in it, it went to a copy made halfway through that update, so the new version stayed.

## 0.7.1 (unreleased)

- On an encrypted phone, going back to an older system no longer puts back a start image that isn't known to ask for the PIN.

## 0.7.0 (unreleased)

- An update that loses the phone's own changes to Omarchy (the lock screen's number pad and swipe pattern, for example) is undone by itself, like any other bad update. Before, a message said so and the lock stayed without them.

## 0.6.0 (unreleased)

- Small updates that bring a background service (the battery recorder, the app launchers) no longer ask for a restart of the phone. The service is restarted right away and checked; if it doesn't run, the update is undone. A service you stopped or switched off stays so.

## 0.5.0 (unreleased)

- New switch in Settings > System > Updates: "Install large updates automatically", off until you turn it on. Whole releases then come in while the phone charges with the screen off. It restarts by itself, checks itself, and goes back if something is broken. A notification says how it went.

## 0.4.0 (unreleased)

- Small updates (apps, camera, skills) install themselves, without a restart: after a start and every six hours, on Wi-Fi, never during a call. Only versions that passed on the lab phone. If something stops working, the old version goes back on by itself and that update isn't tried again. The same if the phone goes off in the middle.
- New switch in Settings > System > Updates: "Install small updates automatically", on by default. It says what came in last.

## 0.3.3 (unreleased)

- Updates sent from the computer work again. Omarchy's own check had been refusing them.
- If undoing a bad update can't put the old kernel back, the phone stays on, says so, and doesn't restart into a system that may not start.
- Nothing can restart the phone while the kernel is being written.
- An update also brings our newer shell, lock screen and app fixes. Before, they had to be installed by hand.
- "Previous snapshot" in the power menu says what went wrong instead of "Nothing changed".

## 0.3.2 (2026-12-21)

- A bad update is undone sooner: the check stops at the first failure and looks at the graphics first.

## 0.3.1 (2026-12-21)

- An update that leaves the phone without working graphics is now undone. Before, it was kept.

## 0.3.0 (2026-12-21)

- The phone can start the system as it was before the last change, from the power menu and without a computer.

## 0.2.0 (2026-12-21)

- Updates started from the update sheet are checked after the restart too, and undone if the phone isn't healthy.

## 0.1.0-4 (2026-12-21)

- Old systems left behind by a rollback are cleaned up. The newest two are kept.
