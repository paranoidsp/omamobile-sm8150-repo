#!/usr/bin/env python3
"""The installer's first step: judge the phone and save its calibration before anything is written.

  precheck.py --image reader.img --out DIR     check the phone in Fastboot Mode, start the reader image from memory,
                                               read model, battery, both slots and firmware, copy the calibration
                                               partitions into DIR (new, private) with hashes
  precheck.py --look                           only what Fastboot Mode can tell: one phone, model, unlocked, battery
  precheck.py --android --image reader.img [--out DIR]
                                               before going back to Android (back-to-android): model, battery, and that slot a
                                               holds an Android; with --out also the calibration copy
  precheck.py --verify DIR                     what a write step calls first: DIR is whole and is of the phone that is
                                               attached in Fastboot Mode, unlocked and charged. Exit 0 = may write

The only commands it sends to fastboot are devices, getvar and boot. Nothing is written to the phone.
What it demands of the two slots, and why: judge() below.
Exit 0 passed, 1 refused (one sentence says why), 2 usage.
The copy is made by omamobile's nv-backup (MIT): tools/nv-backup beside this file (the installer's folder has it),
--nv-backup or $NV_BACKUP.
DIR holds the IMEI and radio calibration: it stays on the owner's computer and never goes into a report.
Test seams: FASTBOOT, PRECHECK_SHELL (default reader-sh), NV_PHONE_ROOT, PRECHECK_FREE_BYTES, PRECHECK_WAIT.
"""
import argparse, hashlib, json, os, shutil, struct, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
FASTBOOT = os.environ.get("FASTBOOT", "fastboot")
SHELL = os.environ.get("PRECHECK_SHELL", os.path.join(HERE, "reader-sh"))
ROOT = os.environ.get("NV_PHONE_ROOT", "")
NEED_FREE = 200 * 1024 * 1024


class Refused(Exception):
    pass


def fastboot(*args):
    if (args[2] if args[0] == "-s" else args[0]) not in ("devices", "getvar", "boot"):
        raise AssertionError("precheck never writes")
    try:
        r = subprocess.run([FASTBOOT, *args], capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        raise Refused("The phone stopped answering: put it into Fastboot Mode again, check the cable and start again.")
    return r.returncode, r.stdout + r.stderr


def getvar(serial, name):
    out = fastboot("-s", serial, "getvar", name)[1]
    for line in out.splitlines():
        line = line.removeprefix("(bootloader) ")
        if line.startswith(name + ":"):
            return line[len(name) + 1:].strip()
    return ""


def one_phone():
    seen = fastboot("devices")[1]
    if "no permissions" in seen:
        raise Refused("This computer doesn't let you use the phone over USB: install your distribution's Android udev "
                      "rules (android-sdk-platform-tools-common on Debian and Ubuntu, android-udev on Arch) and plug "
                      "the cable in again, or start this with sudo.")
    serials = [l.split()[0] for l in seen.splitlines() if l.strip().endswith("fastboot")]
    if not serials:
        raise Refused("No phone is in Fastboot Mode: put the phone into Fastboot Mode and connect it.")
    if len(serials) > 1:
        raise Refused(f"{len(serials)} phones are in Fastboot Mode: unplug all the others.")
    return serials[0]


def check_fastboot(serial, phone):
    product = getvar(serial, "product")
    if product != phone["fastboot_product"]:
        raise Refused(f"This is not a {phone['name']}: its bootloader says '{product or 'nothing'}'.")
    if getvar(serial, "unlocked") != "yes":
        raise Refused("The bootloader is locked: unlock it first (this erases the phone).")
    if getvar(serial, "battery-soc-ok") == "no":
        raise Refused("The battery is too low: charge the phone and try again.")
    # the reader's kernel has no fuel gauge on the OnePlus 7 (seen 2026-12-31): the bootloader's voltage has to do
    mv = getvar(serial, "battery-voltage")
    mv = int(mv) if mv.isdigit() else None
    if mv is not None and mv < phone["min_battery_mv"]:
        raise Refused(f"The battery is too low ({mv / 1000:.2f} V): charge the phone and try again.")
    return mv


def check_disk(out):
    d = os.path.dirname(os.path.abspath(out))
    while not os.path.isdir(d):
        d = os.path.dirname(d)
    free = int(os.environ.get("PRECHECK_FREE_BYTES") or shutil.disk_usage(d).free)
    if free < NEED_FREE:
        raise Refused(f"The disk is full: {free >> 20} MB free for the copy, {NEED_FREE >> 20} MB are needed.")


def shell(script, timeout=600):
    try:
        r = subprocess.run([SHELL, script], capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return ""
    return r.stdout.decode(errors="replace") if r.returncode == 0 else ""


# Reads only. R is empty on a phone. One "key value" line per fact.
FACTS = r'''R=@ROOT@
for w in $(cat $R/proc/cmdline); do case $w in androidboot.prjname=*|androidboot.serialno=*) echo "${w%%=*} ${w#*=}";; esac; done
for f in $R/sys/class/power_supply/*/capacity; do [ -r "$f" ] && echo "capacity $(cat $f)"; done
dev() { m=$(grep -lx "PARTNAME=$1" $R/sys/class/block/*/uevent 2>/dev/null | head -n 1); m=${m%/uevent}; echo ${m##*/}; }
for p in @START@; do for s in a b; do
d=$(dev ${p}_$s); [ -n "$d" ] || continue
if [ "$(tr -d '\000\377' <$R/dev/$d | head -c 1 | wc -c)" = 0 ]; then echo "start_$s $p blank"
else echo "start_$s $p $(sha256sum <$R/dev/$d | cut -d' ' -f1)"; fi; done; done
for s in a b; do
d=$(dev boot_$s); [ -n "$d" ] && echo "boot_$s $(dd if=$R/dev/$d bs=48 count=1 2>/dev/null | hexdump -v -e '1/1 "%02x"')"
d=$(dev modem_$s); [ -n "$d" ] && dd if=$R/dev/$d bs=1048576 2>/dev/null | strings | grep -o '"modem": *"MPSS[^"]*"' | sort -u | cut -d'"' -f4 | sed "s/^/modem_$s /"
done
for p in system_a vendor_a; do d=$(dev $p)
[ -n "$d" ] && echo "magic_$p $(dd if=$R/dev/$d bs=1 skip=1024 count=58 2>/dev/null | hexdump -v -e '1/1 "%02x"')"; done
echo end facts'''


def facts(phone):
    got = {}
    script = FACTS.replace("@ROOT@", ROOT).replace("@START@", " ".join(phone["start_parts"]))
    for line in shell(script).splitlines():
        key, _, value = line.partition(" ")
        got.setdefault(key, []).append(value)
    if got.get("end") != ["facts"]:
        raise Refused("The phone stopped answering while it was being read: check the cable and start again.")
    return got


def android_in(header_hex):
    """('11.0.0', '2021-12') from a boot image header, or None: no magic, or no version (ours set none)."""
    try:
        h = bytes.fromhex(header_hex)
    except ValueError:
        return None
    if len(h) < 48 or h[:8] != b"ANDROID!":
        return None
    v = struct.unpack_from("<I", h, 44)[0]
    ver, patch = v >> 11, v & 0x7ff
    if not ver:
        return None
    return (f"{ver >> 14}.{(ver >> 7) & 127}.{ver & 127}", f"{2000 + (patch >> 4)}-{patch & 15:02d}")


def android_of(got, phone, mv=None):
    """the checks every use of the reader makes: model, battery, an Android's start image in slot a"""
    one = lambda k: (got.get(k) or [""])[0]
    if one("androidboot.prjname") != phone["prjname"]:
        raise Refused(f"This is not a {phone['name']}: the phone says it is project "
                      f"'{one('androidboot.prjname') or 'unknown'}'.")
    levels = [int(c) for c in got.get("capacity", []) if c.isdigit()]
    if not levels and mv is None:
        raise Refused("The battery level can't be read, so nothing is done.")
    if levels and min(levels) < phone["min_battery"]:
        raise Refused(f"The battery is at {min(levels)} %: charge it to {phone['min_battery']} % and try again.")
    android = android_in(one("boot_a"))
    if not android:
        raise Refused("There is no Android in slot a, so there would be no way back: install the maker's Android there "
                      "first.")
    return android


def judge_android(got, phone, mv=None):
    """Before going back to Android: slot a's start image, and a file system (ext4 or erofs) in its system and vendor."""
    android = android_of(got, phone, mv)
    for p in ("system_a", "vendor_a"):
        magic = (got.get("magic_" + p) or [""])[0]
        if not (magic.startswith("e2e1f5e0") or magic[112:116] == "53ef"):
            raise Refused(f"There is no whole Android in slot a ({p} holds no file system).")
    return android


def judge(got, phone, slots, mv=None):
    """Refuses a phone that lacks something the installation needs. Each demand has its reason:
    slot a  an Android. It is the way back, and what the phone falls back to when slot b doesn't start. Any version.
    slot b  1. whole start programs (start_parts). From the switch to slot b on the phone starts with these, and the
               installer never writes them: with a blank or unsuitable one it may not even reach Fastboot Mode again.
               So they have started this phone before (the bootloader says "successful"), or they are byte for byte
               slot a's, which do. Not asked when slot b is in use already: then nothing is switched.
            2. firmware for the modem. Our system loads Wi-Fi and Bluetooth from slot b; without it the phone can't
               be set up. Any version.
    Returns (Android in slot a, what was never tried on a phone of ours)."""
    one = lambda k: (got.get(k) or [""])[0]
    android = android_of(got, phone, mv)
    start = {s: dict(l.split() for l in got.get("start_" + s, [])) for s in "ab"}
    for p in phone["start_parts"]:
        if start["b"].get(p, "blank") == "blank":
            raise Refused(f"Slot b is not complete ('{p}' is empty): the phone might never start again from there. "
                          "Install the maker's update once more, which fills the other slot, then try again.")
    if slots["current-slot"] != "b" and slots["slot-successful:b"] != "yes" and start["b"] != start["a"]:
        raise Refused("Slot b has never started this phone, and its start programs differ from slot a's: the phone might "
                      "not start from there. Install the maker's update once more, then try again.")
    if not got.get("modem_b"):
        raise Refused("Slot b holds no firmware for the modem: Wi-Fi would not work. Install the maker's update once "
                      "more, then try again.")
    new = [] if list(android) in phone["tried_slot_a_android"] else [f"slot a: Android {android[0]} of {android[1]}"]
    for s in "ab":   # slot a's is only used for the sensors (turning the picture, brightness): said, never refused
        found = got.get("modem_" + s, ["none"])
        new += [f"slot {s}: modem {v}" for v in found if v not in phone[f"tried_slot_{s}_modem"]]
    return android, new


def copy(nv_backup, codename, out):
    env = dict(os.environ, PHONE_SSH=SHELL)
    r = subprocess.run(["bash", nv_backup, "-d", codename, out], env=env, capture_output=True, text=True)
    if r.returncode:
        err = [l for l in r.stderr.splitlines() if l.strip()]
        check_disk(out)
        if "No space left" in r.stderr:
            raise Refused("The disk is full: the copy could not be written, and nothing of it is kept.")
        raise Refused("The calibration copy is not complete, and nothing of it is kept: " + " ".join(err[-3:]))


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while b := f.read(1 << 20):
            h.update(b)
    return h.hexdigest()


def whole(out, phone):
    """every calibration partition is in DIR with the hash written down; returns them"""
    try:
        sums = dict(reversed(l.split()) for l in open(os.path.join(out, "SHA256SUMS")) if l.strip())
        for p in phone["nv_parts"]:
            f = os.path.join(out, p + ".img")
            if not os.path.getsize(f) or digest(f) != sums[p + ".img"]:
                raise Refused(f"The copy in {out} is damaged ({p}): take a new one into a new folder.")
    except (OSError, KeyError, ValueError):
        raise Refused(f"The copy in {out} is incomplete: take a new one into a new folder.")
    return {p: sums[p + ".img"] for p in phone["nv_parts"]}


def start_reader(serial, image):
    """start the reader image from memory and wait until it answers over USB"""
    if fastboot("-s", serial, "boot", image)[0]:
        raise Refused("The phone did not take the reader image: nothing was started.")
    print("reader image sent; waiting for it over USB")
    deadline = time.time() + float(os.environ.get("PRECHECK_WAIT", "180"))
    marker = f"cat {ROOT}/etc/mobile-os-reader"
    while shell(marker, 15).strip() != "1":
        if time.time() > deadline:
            raise Refused("The reader image did not answer over USB. Either the phone did not start it, or this "
                          "computer gave the phone's USB network no address (NetworkManager does that by itself). "
                          "Hold Power until the phone restarts.")
        time.sleep(2)


def run(a, phone):
    serial = one_phone()
    mv = check_fastboot(serial, phone)
    slots = {k: getvar(serial, k) for k in ("current-slot", "slot-successful:b")}
    if a.out:
        check_disk(a.out)
    if a.out and os.path.exists(a.out) and os.listdir(a.out):
        raise Refused(f"{a.out} is not empty: an earlier copy is never overwritten, name a new folder.")
    start_reader(serial, a.image)
    back = "reboot -f"            # refused: to what is installed
    try:
        got = facts(phone)
        if got.get("androidboot.serialno") != [serial]:
            raise Refused("The phone answering over USB is not the one in Fastboot Mode: unplug every other phone.")
        android, new = (judge_android(got, phone, mv), []) if a.android else judge(got, phone, slots, mv)
        for what in new:
            print(f"NOT TRIED BY US: {what}. It should do, but nobody has seen it.")
        if a.out:
            copy(a.nv_backup, a.codename, a.out)
            record = {"phone": a.codename, "serial_sha256": hashlib.sha256(serial.encode()).hexdigest(),
                      "slot_a_android": android, "modem_a": got.get("modem_a"), "modem_b": got.get("modem_b"), **slots,
                      "sha256": whole(a.out, phone)}
            with open(os.open(os.path.join(a.out, "CHECKED.json"), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as f:
                json.dump(record, f, indent=1)
        back = "reboot-bootloader || reboot -f"     # passed: into Fastboot Mode, where the writing goes on
    finally:
        shell(f"(sleep 1; {back}) >/dev/null 2>&1 &", 15)
    if a.android:
        print(f"slot a: Android {android[0]} of {android[1]}")
    saved = f"calibration saved and checked in {a.out}. Keep it, and share it with nobody." if a.out else "checked."
    print(f"PASSED: {phone['name']}, {saved}")


def verify(out, phones):
    try:
        record = json.load(open(os.path.join(out, "CHECKED.json")))
        phone = phones[record["phone"]]
        want = record["serial_sha256"], record["sha256"]
    except (OSError, ValueError, KeyError):
        raise Refused(f"{out} holds no finished check: run the check first.")
    if whole(out, phone) != want[1]:
        raise Refused(f"The copy in {out} changed since the check: take a new one.")
    serial = one_phone()
    if hashlib.sha256(serial.encode()).hexdigest() != want[0]:
        raise Refused("The attached phone is not the one this copy was made from.")
    check_fastboot(serial, phone)
    print("PASSED: the copy is whole and belongs to the attached phone")


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--image")
    p.add_argument("--out")
    p.add_argument("--verify", metavar="DIR")
    p.add_argument("--look", action="store_true")
    p.add_argument("--android", action="store_true")
    p.add_argument("--device", dest="codename", default="guacamoleb")
    p.add_argument("--nv-backup", default=os.environ.get("NV_BACKUP", os.path.join(HERE, "tools/nv-backup")))
    a = p.parse_args()
    phones = json.load(open(os.path.join(HERE, "known-phones.json")))
    try:
        if a.look:
            check_fastboot(one_phone(), phones[a.codename])
            print(f"PASSED: one {phones[a.codename]['name']} or a sister of it, unlocked and charged")
            return
        if a.verify:
            verify(a.verify, phones)
            return
        if not (a.image and (a.out or a.android) and a.codename in phones):
            p.error("--image and --out (or --verify DIR); --device guacamoleb")
        for f in (a.image, a.nv_backup) if a.out else (a.image,):
            if not os.path.isfile(f):
                p.error(f"no such file: {f}")
        run(a, phones[a.codename])
    except Refused as e:
        print(f"REFUSED: {e}\nNothing has been written to the phone.")
        sys.exit(1)


if __name__ == "__main__":
    main()
