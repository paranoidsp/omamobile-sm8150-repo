# [omamobile-sm8150]: a pacman repository for omamobile on the OnePlus 7 and 7T

Signed pacman repository for phones running [omamobile](https://github.com/derekross/omamobile)
(Arch Linux ARM + Omarchy) on the Snapdragon 855 (SM8150) OnePlus 7 (`guacamoleb`) and OnePlus 7T (`hotdogb`).
It sits next to upstream's `[omamobile]` repository and carries what upstream does not: the packages in this
repository's `packages/`, the SM8150 device packages and changes to omamobile's own packages, built from
[paranoidsp/omamobile](https://github.com/paranoidsp/omamobile), plus a few generic packages that live in
their own repositories ([omamobile-crash-forensics](https://github.com/paranoidsp/omamobile-crash-forensics),
[omamobile-battery-stats](https://github.com/paranoidsp/omamobile-battery-stats),
[omamobile-skills](https://github.com/paranoidsp/omamobile-skills)).

Work in progress, for our own two phones. Use at your own risk.

## Channels

Each channel is a GitHub Release of this repository whose assets are the repository files:

| channel | Server line | what is in it |
|---|---|---|
| `testing` | `https://github.com/paranoidsp/omamobile-sm8150-repo/releases/download/testing` | every build lands here first |
| `stable` | `https://github.com/paranoidsp/omamobile-sm8150-repo/releases/download/stable` | the same signed files, promoted after the conformance suite passes on both phones |

## Enabling it on a phone

```sh
# 1. the key: fingerprint E065FED6CE97AF66775842F96D63C6F492C98CA7
curl -fsSLO https://github.com/paranoidsp/omamobile-sm8150-repo/releases/download/testing/omamobile-sm8150-keyring-20261219-1-any.pkg.tar.zst
sha256sum omamobile-sm8150-keyring-20261219-1-any.pkg.tar.zst   # compare with SHA256SUMS in the release / the README of the source repo
sudo pacman -U omamobile-sm8150-keyring-20261219-1-any.pkg.tar.zst
# 2. one Include line in /etc/pacman.conf, right above [omamobile]
sudo omamobile-sm8150-repo-enable
sudo pacman -Sy
```

The repository order becomes `[omamobile-sm8150]`, `[omamobile]`, `[omarchy]`, Arch Linux ARM. Ours comes first,
so our builds of the packages upstream has too (the shell, the Phone app, ...) are the ones a phone updates, and
upstream's never replace them. A newer upstream version reaches the phones when ours is rebuilt on it.

## Packages from this source tree

Our own, for these phones (versions X.Y.Z; features raise Y, fixes raise Z; each has a `CHANGELOG.md`):

- `omamobile-sm8150-keyring`: the signing key, the `[omamobile-sm8150]` section (`/etc/pacman.d/omamobile-sm8150.conf`),
  the mirrorlist (picks the channel) and `omamobile-sm8150-repo-enable`.
- `omamobile-sm8150-snapshot`: a read-only btrfs snapshot of `/` before every pacman transaction (newest 5 kept),
  and `omamobile-sm8150-snapshot rollback <name>` to boot one again.
- `omamobile-sm8150-update`: update, restart, health check, then keep the update or undo it.
- `omamobile-sm8150-release`: which system release the phone runs.
- `omamobile-volume`: separate volumes for media, calls, ringtone and alarms.
- `omamobile-browser-camera`: video calls in the browser start with the front camera.

Other projects with our patches (upstream's version plus our build number):

- `linux-omamobile-sm8150`: the kernel, from [linux-sm8150-oneplus](https://github.com/paranoidsp/linux-sm8150-oneplus).
- `squeekboard-omamobile`: the on-screen keyboard, from [squeekboard](https://github.com/paranoidsp/squeekboard),
  branch `omamobile-1.43.1`.
- `modemmanager`, `mesa` (adds the Adreno drivers), `aquamarine` (Arch's recipe, rebuilt for libdisplay-info 0.4).

CI (`.github/workflows/sm8150-packages.yml`) builds these and the fork's packages for aarch64, unsigned. Signing and
publishing happen off CI, with `tools/repo-publish.sh` in the (private) mobile-os project.

## Signing key

`E065FED6CE97AF66775842F96D63C6F492C98CA7` (ed25519, expires 2029-12-18), also in `omamobile-sm8150.asc`.

License: MIT.
