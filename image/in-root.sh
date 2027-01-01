#!/bin/bash
# SPDX-License-Identifier: MIT
# Runs inside the aarch64 root (systemd-nspawn), started by build. /img is a copy of this folder, /in the inputs.
# The steps follow omamobile's rootfs/build-inside (MIT, see NOTICE), rewritten for the SM8150 packages.
#   in-root.sh resolve   with network: sync databases, resolve the package set, download it into /in
#   in-root.sh install   without network: install from /in, then settle the system
set -euo pipefail
export LC_ALL=C
say() { printf '==> %s\n' "$*"; }
die() { printf 'in-root: %s\n' "$*" >&2; exit 1; }
names() { sed -e 's/#.*//' -e 's/[[:space:]]//g' "$@" | sed '/^$/d'; }
CONF=/etc/pacman.conf

setup_pacman() {   # pacman.conf of the image, without what only works on the installed phone
	install -m644 /img/pacman.conf $CONF
	sed -i -e 's/^CheckSpace/#CheckSpace/' -e '/^XferCommand/d' -e '/^DisableDownloadTimeout/d' $CONF   # a stalled download must end, not hang
	sed -i 's/^\[options\]/[options]\nDisableSandbox/' $CONF
	printf 'Server = %s/$arch/$repo\n' "$ALARM_MIRROR" > /etc/pacman.d/mirrorlist.build
	sed -i 's,^Include = /etc/pacman.d/mirrorlist$,Include = /etc/pacman.d/mirrorlist.build,' $CONF
	# omamobile's mirrorlist file comes with the device package: its server is written out here instead
	sed -i 's,^Include = /etc/pacman.d/omamobile-mirrorlist$,Server = https://pkgs.omamobile.org/stable/$arch,' $CONF
	# pacman fails on an Include that matches nothing: our channel's section only once its keyring package is in
	[[ -f /etc/pacman.d/omamobile-sm8150.conf ]] || sed -i '/^Include = .*omamobile-sm8150/d' $CONF
}

keyrings() {
	pacman-key --init >/dev/null 2>&1
	pacman-key --populate archlinuxarm >/dev/null 2>&1
	local f k
	# signatures were checked by the host; copied without them, since pacman doesn't know the keys yet
	mkdir -p /tmp/keyring
	cp /in/keyring/*.pkg.tar.zst /tmp/keyring/
	for f in /tmp/keyring/*.pkg.tar.zst; do pacman -U --noconfirm "$f"; done
	setup_pacman
	for k in omarchy omamobile omamobile-sm8150; do pacman-key --populate "$k" >/dev/null 2>&1 || die "no keyring $k"; done
	# the release's own assets, not the moving channel: this is the build's input
	printf 'Server = %s\n' "$RELEASE_URL" > /etc/pacman.d/omamobile-sm8150-mirrorlist
}

drop_tarball_extras() {
	local drop; mapfile -t drop < <(pacman -Qq | grep -E '^(linux-aarch64|linux-firmware.*|ex-vi-compat)$' || true)
	((${#drop[@]} == 0)) || pacman -Rdd --noconfirm "${drop[@]}" >/dev/null
}

# SHELL_MIN (build): the first shell that asks for time zone and Wi-Fi by itself after the first start
need_shell() { [[ -n $1 && $(vercmp "$1" "$SHELL_MIN") -ge 0 ]] || die "omamobile-shell ${1:-(none)} is too old: the image needs $SHELL_MIN or newer, build from a newer release"; }

P() { pacman --cachedir /in/cache --noconfirm "$@"; }

resolve() {
	setup_pacman; keyrings
	pacman -Sy
	drop_tarball_extras
	cp /var/lib/pacman/sync/*.db /var/lib/pacman/sync/*.db.sig /in/sync/   # our channel's database must be signed
	cp /in/keyring/*.pkg.tar.* /in/cache/   # the install is offline
	# 1. packages.txt, the release's names, Omarchy's lists, the tarball's own packages
	P -Sw --nodeps --nodeps omarchy/omarchy >/dev/null
	mkdir -p /tmp/lists
	local op L
	op=/in/cache/omarchy-$(awk '$2=="omarchy" {print $3}' /in/release.rows)-aarch64.pkg.tar.zst
	[[ -f $op ]] || die "$op: not the omarchy the release names"
	bsdtar -xf "$op" -C /tmp/lists 'usr/share/omarchy/install/*.packages'
	L=/tmp/lists/usr/share/omarchy/install
	{ names "$L/omarchy-base.packages"; [[ ! -f $L/omarchy-aarch64.packages ]] || names "$L/omarchy-aarch64.packages"; } > /tmp/omarchy.all
	[[ ! -f $L/omarchy-x86_64-only.packages ]] || { grep -vxF -f <(names "$L/omarchy-x86_64-only.packages") /tmp/omarchy.all > /tmp/omarchy.f; mv /tmp/omarchy.f /tmp/omarchy.all; }
	{ names /img/packages.txt; cat /tmp/omarchy.all; pacman -Qq; } > /tmp/want.1
	names /img/packages.skip > /tmp/skip
	# skip, keep one target per name (a repo/name pin wins over the bare name), and leave the release's names to it
	awk 'FILENAME=="/tmp/skip" {skip[$1]=1; next}
	     FILENAME=="/in/release.rows" {released[$2]=1; next}
	     {n=$0; sub(/^.*\//,"",n); if (n in skip || n in released) next
	      if (!(n in want)) {order[++count]=n; want[n]=$0} else if ($0 ~ /\//) want[n]=$0}
	     END {for (i=1; i<=count; i++) print want[order[i]]}' /tmp/skip /in/release.rows /tmp/want.1 > /tmp/want.3
	# 2. the release's versions: our channel's by name, the others from the repository that has exactly that version
	pacman -Sl > /tmp/sl
	: > /in/extra.list; : > /in/version.notes
	local group name ver repo got arch url file pin
	while read -r group name ver; do
		if [[ $group == ours ]]; then echo "omamobile-sm8150/$name" >> /tmp/want.3; continue; fi
		repo=$(awk -v n="$name" -v v="$ver" '$2==n && $3==v {print $1; exit}' /tmp/sl)
		if [[ -n $repo ]]; then echo "$repo/$name" >> /tmp/want.3; continue; fi
		# not to be had at the release's version: packages.txt's pin, if it has one, else the bare name
		pin=$(grep -m1 -E "^[a-z]+/${name}\$" < <(names /img/packages.txt) || true)
		echo "${pin:-$name}" >> /tmp/want.3
		got=
		for arch in aarch64 any; do   # pruned from the database but perhaps still served beside it
			file=$name-$ver-$arch.pkg.tar.zst
			url=https://pkgs.omamobile.org/stable/aarch64/$file
			if curl -fsSL --connect-timeout 15 -o "/in/extra/$file" "$url" 2>/dev/null && curl -fsSL --connect-timeout 15 -o "/in/extra/$file.sig" "$url.sig" &&
			   pacman-key --verify "/in/extra/$file.sig" >/dev/null 2>&1; then got=$file; break; fi
		done
		if [[ -n $got ]]; then
			echo "$got" >> /in/extra.list
			echo "$name $ver: no longer in a database, fetched by file name, signature good" >> /in/version.notes
		else
			echo "$name: the release has $ver, not available any more, took $(awk -v n="$name" -v r="${pin%/*}" '$2==n && (r=="" || $1==r) {print $3 " from " $1; exit}' /tmp/sl)" >> /in/version.notes
		fi
	done < /in/release.rows
	# 3. drop names that are not built for aarch64 (one by one), then fetch the set together
	local n try want
	: > /in/want; : > /in/absent
	pacman -Slq > /tmp/known   # pacman under emulation takes seconds to start: ask only about names no database has
	while read -r n; do
		if [[ $n == */* ]] || grep -qxF -- "$n" /tmp/known || P -Sp -dd --print-format %n "$n" >/dev/null 2>&1; then echo "$n" >> /in/want; else echo "$n" >> /in/absent; fi
	done < /tmp/want.3
	say "$(wc -l < /in/want) names; in no repository: $(tr '\n' ' ' < /in/absent)"
	mapfile -t want < /in/want
	for try in 1 2 3; do
		rm -f /var/lib/pacman/db.lck   # this root is the build's alone
		if P -Suw > /tmp/dl.log 2>&1 && P -Sw --needed --ask=4 "${want[@]}" >> /tmp/dl.log 2>&1; then break; fi
		((try < 3)) || { tail -30 /tmp/dl.log; die "download failed"; }
		say "download attempt $try failed, again"; sleep 10
	done
	cat /in/version.notes
}

install_all() {
	setup_pacman; keyrings
	# fetch required every signature and the host has checked each file's sha256 since (inputs/lock.sha256);
	# checking the signatures again under emulation took half an hour. The image's own pacman.conf asks for them.
	sed -i -e 's/^SigLevel.*/SigLevel = Never/' -e 's/^LocalFileSigLevel.*/LocalFileSigLevel = Never/' $CONF
	cp /in/sync/* /var/lib/pacman/sync/
	drop_tarball_extras
	local want extra group name ver
	mapfile -t want < /in/want
	# The given newer packages come first, as a repository of their own, so that they are installed and not upgraded to:
	# an upgrade keeps things on for phones that had them (the health timers), a new system starts without.
	local -A swap=(); local newer=(/replace/*.pkg.tar.zst) f info i n=0
	if [[ -e ${newer[0]} ]]; then
		say "in place of the release's: ${newer[*]##*/}"
		for f in "${newer[@]}"; do
			info=$(bsdtar -xOf "$f" .PKGINFO); name=$(sed -n 's/^pkgname = //p' <<<"$info")
			grep -q "^ours $name " /in/release.rows || die "$f: the release has no such package"
			swap[$name]=$(sed -n 's/^pkgver = //p' <<<"$info")
		done
		install -d /tmp/given; cp "${newer[@]}" /tmp/given/; repo-add -q /tmp/given/given.db.tar.gz /tmp/given/*.pkg.tar.zst
		sed -i 's,^\[omamobile\]$,[given]\nServer = file:///tmp/given\n\n&,' $CONF; grep -n '^\[' $CONF
		cp /tmp/given/given.db /var/lib/pacman/sync/given.db
		for i in "${!want[@]}"; do
			name=${want[i]#omamobile-sm8150/}
			[[ -z ${swap[$name]:-} ]] || { want[i]=given/$name; n=$((n+1)); }
		done
		((n == ${#swap[@]})) || die "only $n of the ${#swap[@]} given packages are in the list of names to install"
	fi
	need_shell "${swap[omamobile-shell]:-$(awk '$2=="omamobile-shell" {print $3}' /in/release.rows)}"
	say "upgrade the tarball's packages"; P -Su
	say "install ${#want[@]} names"; P -S --needed --ask=4 --overwrite 'usr/share/pacman/keyrings/*' "${want[@]}"
	mapfile -t extra < <(sed 's,^,/in/extra/,' /in/extra.list)
	((${#extra[@]} == 0)) || P -U --ask=4 "${extra[@]}"
	while read -r group name ver; do
		[[ $group != ours || -n ${swap[$name]:-} ]] || [[ $(pacman -Q "$name" | cut -d' ' -f2) == "$ver" ]] || die "$name: $(pacman -Q "$name") installed, the release has $ver"
	done < /in/release.rows

	if ((${#swap[@]})); then
		rm -rf /tmp/given /var/lib/pacman/sync/given.*
		for name in "${!swap[@]}"; do
			[[ $(pacman -Q "$name" | cut -d' ' -f2) == "${swap[$name]}" ]] || die "$name: $(pacman -Q "$name") installed, not the given ${swap[$name]}"
		done
		install -d /usr/share/omamobile-image
		(cd /replace && sha256sum ./*.pkg.tar.zst) > /usr/share/omamobile-image/replaced.txt
	fi

	say "Omarchy patches and lock screen PAM"
	omamobile-omarchy-patches apply --quiet || { omamobile-omarchy-patches status; die "omamobile's Omarchy patches do not apply"; }
	/usr/lib/omamobile-omarchy/lock-pam
	[[ -f /etc/pam.d/omarchy-lock-password ]] || die "no lock screen PAM file"

	say "services, accounts, first start"
	install -m644 /img/pacman.conf $CONF
	rm -f /etc/pacman.d/mirrorlist.build
	bsdtar -xOf /in/keyring/omamobile-sm8150-keyring-*.pkg.tar.zst etc/pacman.d/omamobile-sm8150-mirrorlist > /etc/pacman.d/omamobile-sm8150-mirrorlist
	systemctl enable NetworkManager.service systemd-networkd.service systemd-resolved.service sddm.service >/dev/null 2>&1
	systemctl disable sshd.service >/dev/null 2>&1   # the tarball switches it on; off until the owner wants it
	# a new phone doesn't announce its name in every network. Omarchy's setup, run by the first start, switches avahi on
	# again: the drop-in switches it off behind it
	systemctl disable avahi-daemon.service avahi-daemon.socket >/dev/null 2>&1
	install -Dm644 /img/avahi-off.conf /etc/systemd/system/omamobile-firstboot.service.d/50-avahi-off.conf
	systemctl mask systemd-networkd-wait-online.service NetworkManager-wait-online.service systemd-firstboot.service >/dev/null 2>&1
	[[ $(readlink /etc/systemd/system/rmtfs.service) == /dev/null ]] || die "rmtfs.service is not masked (modem storage)"
	echo omamobile > /etc/hostname
	echo 'LANG=C.UTF-8' > /etc/locale.conf
	ln -sfn /usr/share/zoneinfo/UTC /etc/localtime
	if id alarm >/dev/null 2>&1; then userdel -r alarm >/dev/null 2>&1; fi
	sed -i 's/^root:[^:]*:/root:!*:/' /etc/shadow
	# /home is a subvolume of its own, snapshots too; the start image waits for both (by these names)
	mkdir -p /.snapshots
	cat > /etc/fstab <<-F
	LABEL=pmOS_root /home       btrfs subvol=/@home-omamobile,noatime,compress=zstd:1,nofail,x-systemd.device-timeout=300s 0 0
	LABEL=pmOS_root /.snapshots btrfs subvol=/@snapshots,noatime,compress=zstd:1,nofail,x-systemd.device-timeout=300s 0 0
	F
	# kernels up to package 7.3.11.r13-5 have no ip6t_rt: with these three lines ufw refuses all its rules, the first start fails at
	# "services and firewall" and begins again at every start. Linux drops such packets (routing header 0) by itself.
	if [[ -z $(find /usr/lib/modules -name 'ip6t_rt.ko*') ]]; then
		sed -i '/ -m rt --rt-type 0 -j DROP$/d' /etc/ufw/before6.rules
		! grep -q -- '-m rt ' /etc/ufw/before6.rules || die "ufw's before6.rules still needs ip6t_rt"
	fi
	install -Dm644 /in/from-phone.txt /usr/share/omamobile-image/from-phone.txt
	pacman -Q > /usr/share/omamobile-image/packages.txt

	say "remove what belongs to one machine or one build"
	rm -rf /etc/pacman.d/gnupg            # first start makes the phone's own keyring
	rm -f /etc/ssh/ssh_host_*
	echo uninitialized > /etc/machine-id
	rm -f /var/lib/systemd/random-seed /var/lib/dbus/machine-id /var/cache/ldconfig/aux-cache
	rm -rf /root/.ssh /root/.gnupg /root/.cache /root/.bash_history /etc/NetworkManager/system-connections/* \
		/var/lib/NetworkManager/* /var/cache/pacman/pkg/* /var/log/journal/* /tmp/* /var/tmp/*
	find /var/log -type f -delete
	find /var/lib/pacman/local -name desc -exec sed -i "/^%INSTALLDATE%$/{n;s/.*/$SOURCE_DATE_EPOCH/}" {} +
}

case ${1:-} in
resolve) resolve ;;
install) install_all ;;
*) die "usage: in-root.sh resolve|install" ;;
esac
