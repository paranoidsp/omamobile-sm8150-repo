# Changelog: guarded updates

What changes for someone using the phone, newest first. A version is what `pacman -Q` shows (without the
final `-1`). Features raise the middle number, fixes the last.
mobile-os `tools/release/cut` copies the entries between two releases into the release notes.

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
