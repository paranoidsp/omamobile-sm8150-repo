#!/bin/sh
# The very first start of a freshly flashed phone. Only in start images made for it by
# first-start/image. Without the note that seed puts on the disk, nothing happens here.
. /usr/bin/unlock-lib
[ -z "$(arg unlock.do)" ] || exit 0
d=$(arg unlock.dev); d=${d:-/dev/disk/by-partlabel/userdata}
for _ in $(seq 60); do [ -e "$d" ] && break; sleep 1; done
[ -e "$d" ] || exit 0
first-start "$(readlink -f "$d")"
udevadm trigger --type=devices --subsystem-match=block; udevadm settle -t 30
exit 0
