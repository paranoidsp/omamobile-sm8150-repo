# The system image for the OnePlus 7

This folder builds one file that holds the whole system for the OnePlus 7 (`guacamoleb`): Arch Linux ARM, Omarchy,
omamobile and the packages of one of our releases. It uses public downloads only, needs no password or key, and runs on
GitHub's machines, so anybody can see what went in and build it again.

**The image is not signed and not a release.** It is what a release can be made from after it has been looked at.

## On GitHub

Actions, workflow "image", "Run workflow", type the release (for example `v1.6.3`). It starts only by hand. The result is
at the bottom of the run's page for five days: the image (`.img.zst`), the start image that belongs to it (`.boot.img`),
their sha256, what the checks said, and a list of every file with its checksum. If a check finds something, the run
fails and the files have `FAILED-CHECKS` in their names: don't use those.

The build needs about 22 GB at its fullest. GitHub promises 14 GB free and usually gives far more; each step prints what is
left. systemd-nspawn's line "Attempted to remove disk file system" in the image step can be ignored.

## On your own computer

```sh
image/build                                  # everything; the result is in out/image/out
image/build root b && image/build compare a b   # install a second time from the same downloads, and compare
```

Needs Linux, `sudo`, `systemd-nspawn`, `bsdtar`, `curl`, `gpg`, `zstd`, `lz4`, `mkfs.btrfs`, Python 3.11 and about 25 GB.
An ARM computer runs it directly. On an x86 computer also install `qemu-user-static` with its binfmt entry (flag `F`);
expect two hours or more there, because everything ARM is emulated. `image/build` without a known word shows all steps
and settings. It deletes nothing: remove `out/image` yourself (with `sudo`), when no build is running.

## What happens

1. **Download and verify** (`build fetch`).
   - The Arch Linux ARM system: signature by its build key.
   - The release's list of packages, from this repository's release page. It must be the same as the one inside the
     release's own signed package. Our packages come from the same page, each with the sha256 the list names.
   - Everything else from Arch Linux ARM, Omarchy and omamobile; pacman requires a good signature on every package.
   - The keys that count are written down in `build` by their fingerprints. `inputs/lock.sha256` lists every file taken.
   - Releases before v1.6.3 are refused: their shell doesn't ask for time zone and Wi-Fi after the first start.
2. **Install** (`build root`) from those files, without any network: the packages, omamobile's changes to Omarchy, the
   services. Then everything that belongs to one machine is removed: keys, ids, logs, caches, the default user.
3. **Check** (`build check`).
   - `checks/fresh-check`: no account with a password, no login key, nothing that listens on the network, no agent or
     sender that starts by itself. Our own private names can only be looked for with a list we don't publish; the program
     says so, and we do that check on the finished image.
   - `checks/firmware-owned`: no file of the phone's maker, recognised by size and checksum.
   - `checks/no-our-ids`: no start image that looks for the storage of one particular phone.
4. **Make the image** (`build image`): a btrfs file system with the label `pmOS_root` and three parts: the system, an
   empty `/home`, and a place for snapshots. The start image is the kernel package's own, unchanged.

**The maker's files** (Wi-Fi, sound, sensors, modem) are not in the image, because nobody gave us a licence to pass them
on. The phone reads them from its own partitions. `firmware/` holds their names and checksums, so that the check can
recognise them; it holds no content of theirs.

**The same twice?** Two installs from the same downloads differ only in a few files that carry times or random numbers.
A download on another day brings newer versions of everything the release doesn't name; a file called `version.notes`
says where even a version the release names was no longer there.

## Installing it

There is no finished way for everybody yet. Don't write these files to a phone you can't afford to erase.

## Licence

MIT, like this repository. The package lists and the order of the steps come from
[omamobile](https://github.com/derekross/omamobile) (MIT): see `NOTICE`. The packages inside the image keep their own
licences.
