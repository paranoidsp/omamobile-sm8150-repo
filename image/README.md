# The system image for the OnePlus 7

This folder builds everything one needs to install the system on a OnePlus 7 (`guacamoleb`): the image of the whole system
(Arch Linux ARM, Omarchy, omamobile and the packages of one of our releases), the files that start it, and the installer. It uses public downloads only, needs no password or key, and runs on
GitHub's machines, so anybody can see what went in and build it again.

**The result is not signed and not a release.** It is what a release can be made from after it has been looked at. The
installer refuses it until then: it wants the release key's signature on the list of files.

## On GitHub

Actions, workflow "image", "Run workflow", type the release (for example `v1.6.3`). It starts only by hand. The result is
at the bottom of the run's page for five days: the folder `install-a` that one installs from, what the checks said, and a
list of every file in the system with its checksum. If a check finds something, the run fails and there is no such folder.
GitHub's archive forgets which files are programs: `chmod +x install back-to-android reader-sh seed tools/nv-backup`.

The build needs about 24 GB at its fullest. GitHub promises 14 GB free and usually gives far more; each step prints what is
left. systemd-nspawn's line "Attempted to remove disk file system" in the image step can be ignored.

## On your own computer

```sh
image/build                                  # everything; the result is out/image/out/install-a
image/build root b && image/build compare a b   # install a second time from the same downloads, and compare
```

Needs Linux, `sudo`, `systemd-nspawn`, `bsdtar`, `curl`, `gpg`, `zstd`, `lz4`, `mkfs.btrfs`, Python 3.11,
`cpio`, `clang`, `lld`, `dtc` and about 30 GB.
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
   empty `/home`, and a place for snapshots. Beside it lies the kernel package's start image, unchanged.
5. **Make the installer's folder** (`build kit`).
   - The start image gets the first start (`first-start/`): on a phone that was just installed it asks for a PIN, shows a
     recovery code, encrypts the storage and copies the system into it. A phone in use it leaves alone.
   - `reader/` makes a small system from the same start image. The installer starts it in the phone's memory to look at the
     phone and to copy its radio calibration before anything is written.
   - `installer/` is the installer itself, and `back-to-android`. Beside them go the licences of what the start images hold.
   - `checks/public-check`: the start image takes no answers and no key from a computer, only from the person at the screen.
     `checks/firmware-owned` looks into both start images too.
   - `omamobile-guacamoleb.sha256` lists the four files the phone gets. An image over 2 GB is cut into parts for it.

**The maker's files** (Wi-Fi, sound, sensors, modem) are not in the image, because nobody gave us a licence to pass them
on. The phone reads them from its own partitions. `firmware/` holds their names and checksums, so that the check can
recognise them; it holds no content of theirs.

**The same twice?** Two installs from the same downloads differ only in a few files that carry times or random numbers.
A download on another day brings newer versions of everything the release doesn't name; a file called `version.notes`
says where even a version the release names was no longer there.

## Installing it

`./install` in the folder looks at everything and writes nothing; `./install --write` erases the phone and installs. It
needs the list's signature (`omamobile-guacamoleb.sha256.sig`), which only a release has. There is no finished way for
everybody yet: don't use this on a phone you can't afford to erase.

## Licence

MIT, like this repository. The package lists and the order of the steps come from
[omamobile](https://github.com/derekross/omamobile) (MIT), and so does `installer/tools/nv-backup`: see `NOTICE`. The packages inside the image keep their own
licences.
