# Changelog: system snapshots

What changes for someone using the phone, newest first. A version is what `pacman -Q` shows (without the
final `-1`). Features raise the middle number, fixes the last.
mobile-os `tools/release/cut` copies the entries between two releases into the release notes.

## 0.1.5

- No change on the phone: built again.

## 0.1.4 (unreleased)

- Going back to an earlier system keeps your Wi-Fi networks, Bluetooth pairings, battery history, unlock pattern, password and VPN logins as they are now. Before, they went back too: new networks were gone, and old passwords worked again.
- If the phone loses power while going back, it starts the system it had.

## 0.1.3 (unreleased)

- On an encrypted phone, `rollback` refuses a snapshot from before the PIN screen and says why (`--without-pin-screen` to do it all the same).

## 0.1.2 (unreleased)

- Going back to the same earlier system a second time gives a fresh copy of it. Before, the phone restarted into the first copy, with whatever had gone wrong in it since.

## 0.1.1 (unreleased)

- New version numbering; nothing else changes from 0.1.0-2.

## 0.1.0-2 (2026-12-21)

- After going back to an earlier system, installing and updating work again. Before, a leftover lock made pacman refuse everything.

## 0.1.0-1 (2026-12-19)

- A snapshot of the system is taken before every install or update. The newest five are kept, and the phone can go back to any of them.
