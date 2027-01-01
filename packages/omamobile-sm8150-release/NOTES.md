# v1.6.2

Status: released. Created 2027-01-01T20:59:59+05:30.
Reference: op7: saved pacman -Q (op7-pq-expected.txt).

## What changed

v1.6.2 is v1.6.1 with one repair: **the update from the phone's own update sheet goes through again.** It comes to the **testing** channel first; it is not stable yet.

**Why:** v1.6.1, updated from the sheet in Settings or with `omarchy update`, installed almost everything, then stopped with "changed omamobile-omarchy ... after the patch trial (tried none)", and the next restart took the phone back to the version before. Nothing was lost, but the update never arrived, however often it was tried. The fault is older than v1.6.1: any release since v1.4.0 that brought a new omamobile-omarchy but no new Omarchy met it.

**What you do:** update as always, then restart. If your phone stands at the failed v1.6.1, restart it first: it goes back by itself and asks for the PIN a second time. Then update.

**What is new beside that:**

- When the update servers are slow or can't be reached, the message says to try again in a few minutes.
- Omarchy is the same 4.6.3, file for file. Only its package number is higher (4.6.3-1.1), because the old update sheet takes the repair only together with an Omarchy that counts as new.

**If you come from v1.6.0 or older,** everything from v1.6.1 comes with it, above all the phone's own **backup**: read the notes of v1.6.1, also for what is not tried and the known limits. They hold for this release too.

**The kernel has not changed** since v1.6.0. If you come from v1.5.9 or older and follow testing, see the notes of v1.6.1 for the one command that writes it.

**How it was tried:** on one OnePlus 7, with the same program the update sheet starts, from a test channel on a computer. Once from v1.6.0, and once from v1.6.0 with the omamobile-omarchy of v1.5.9 put in first, to stand for a phone on v1.5.9. Both times the update ended well, the phone restarted, kept the update, and no service had failed. Another update straight afterwards found nothing to do. One try made seconds after a restart said the servers couldn't be reached; the next one went through.

**Not tried:** a phone that really runs v1.5.9 or older, and a OnePlus 7T with this set.

### Lock screen, menus and update sheet (omamobile-omarchy 0.1.68-1.12)

- The update sheet's update ends well when a release brings new phone patches for the same Omarchy. Before, it stopped
  after installing everything else, and the next restart took the phone back.
- When the update servers can't be reached or are slow, the message says to try again in a few minutes.

## Package versions since v1.6.1

- omamobile-omarchy 0.1.68-1.11 -> 0.1.68-1.12  (tools/cross-build.sh <pkgdir> -- -f -C --noconfirm --nocheck --nodeps src=paranoidsp/omamo)
- added omarchy 4.6.3-1.1

## Kernels

- op7: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)
- op7t: 7.3.11-sm8150-omamobile-r13 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
