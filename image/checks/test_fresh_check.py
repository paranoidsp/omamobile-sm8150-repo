#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""fresh-check on small made-up systems. The words here are invented."""
import gzip
import io
import lzma
import os
import struct
import subprocess
import sys
import tarfile
import tempfile
import unittest

TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fresh-check")
WORDS = "\n".join("\t".join(r) for r in (
    ("name", r"(?i)\bzorblat\b", "a test name"),
    ("initials", r"\bQZ\b", "test initials"),
    ("push", r"(?i)\bfrobhost\b", "a test host"),
    ("fresh", r"(?i)@zorb\.invalid\b", "a test mail address"),
    ("fresh", r"(?i)zorb/private\b", "a test repository"),
    ("fresh-package", r"^zz-", "a package made for us"),
)) + "\n"
# SHA-512-crypt of "1234" (a well-known default) and of nothing anybody would try
DEFAULT_HASH = "$6$saltsalt$/alWecYH7Ry7BmdtYwV3ObFkYwJ96i4zoGSMR09J7xkAoFGB7iwoQytRgpR6rkCCVBVNkvTdkdDjhKYVJ8L2T."
OTHER_HASH = "$6$saltsalt$" + "a" * 86


def put(root, rel, text=""):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


def enable(root, unit, text, scope="system", target="multi-user.target"):
    put(root, f"usr/lib/systemd/{scope}/{unit}", text)
    wants = os.path.join(root, f"etc/systemd/{scope}/{target}.wants")
    os.makedirs(wants, exist_ok=True)
    os.symlink(f"/usr/lib/systemd/{scope}/{unit}", os.path.join(wants, unit))


def package(root, name, files=()):
    put(root, f"var/lib/pacman/local/{name}-1-1/desc", f"%NAME%\n{name}\n\n%VERSION%\n1-1\n")
    put(root, f"var/lib/pacman/local/{name}-1-1/files", "%FILES%\n" + "".join(f + "\n" for f in files))


def clean(root):
    put(root, "etc/machine-id", "uninitialized\n")
    put(root, "etc/passwd", "root:x:0:0::/root:/bin/bash\n")
    put(root, "etc/shadow", "root:!*:1::::::\n")
    put(root, "etc/ssh/sshd_config", "")
    package(root, "bash")
    # things that look close and are fine
    put(root, "usr/share/doc/other/AUTHORS", "Zorblat QZ wrote a part of this\n")
    enable(root, "local.socket", "[Socket]\nListenStream=/run/x.sock\nListenStream=127.0.0.1:631\n", target="sockets.target")
    put(root, "usr/lib/systemd/system/sshd.service", "[Service]\nExecStart=/usr/bin/sshd -D\n")    # there, not on
    put(root, "etc/omamobile/backup.conf", "# SEND=on\nSEND=off\n")


def cpio(files):
    out = b""
    for name, data in [*files, ("TRAILER!!!", b"")]:
        n = name.encode() + b"\0"
        head = b"070701" + b"".join(b"%08x" % v for v in (1, 0o100644, 0, 0, 1, 0, len(data), 0, 0, 0, 0, len(n), 0))
        out += (head + n).ljust((len(head + n) + 3) // 4 * 4, b"\0") + data.ljust((len(data) + 3) // 4 * 4, b"\0")
    return out


def boot_image(kernel, ramdisk):
    page = 4096
    head = (b"ANDROID!" + struct.pack("<10I", len(kernel), 0, len(ramdisk), 0, 0, 0, 0, page, 2, 0)).ljust(page, b"\0")
    return head + b"".join(x.ljust((len(x) + page - 1) // page * page, b"\0") for x in (kernel, ramdisk))


def zst(data):
    return subprocess.run(["zstd", "-qc"], input=data, capture_output=True, check=True).stdout


def kernel_files(host):
    """what a kernel package holds, with `host` as the name of the computer that built it"""
    image = gzip.compress(b"\0" * 64 + b"Linux (omamobile@" + host + b") (clang)\0" * 3)
    module = b"\x7fELF\0\0built on " + host + b"\0"
    ramdisk = gzip.compress(cpio([("etc/motd", b"hello"), ("lib/x.ko.zst", zst(module))]))
    return {"Image.gz": image + b"\xd0\x0d\xfe\xed tree", "x.ko.zst": zst(module), "y.ko.xz": lzma.compress(module),
            "boot.img": boot_image(image, ramdisk)}


class FreshCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = os.path.join(self.tmp.name, "root")
        self.words = os.path.join(self.tmp.name, "words.tsv")
        put(self.tmp.name, "words.tsv", WORDS)
        clean(self.root)

    def check(self, *args):
        r = subprocess.run([sys.executable, TOOL, "--words", self.words, *(args or (self.root,))],
                           capture_output=True, text=True, timeout=60)
        return r.returncode, r.stdout

    def test_clean_system_passes(self):
        self.assertEqual(self.check(), (0, ""))

    def test_one_of_each_kind_is_found(self):
        r = self.root
        package(r, "zz-prefs", ["etc/zz.conf"])
        put(r, "etc/zz.conf", "owner=Zorblat\n")                                  # name
        put(r, "etc/motd", "ask QZ\n")                                            # initials
        put(r, "usr/bin/sync-thing", "#!/bin/sh\nssh frobhost\n")                 # a host, anywhere
        put(r, "usr/share/x/README", "mail me@zorb.invalid\n")                    # mail address
        put(r, "etc/sudoers.d/zorblat-nopasswd", "x\n")                           # name in a file name
        put(r, "home/u/.ssh/authorized_keys", "ssh-ed25519 AAAA test\n")          # key
        put(r, "var/lib/omamobile/profile/current.json", "{}")                    # profile
        put(r, "etc/passwd", "root:x:0:0::/root:/bin/sh\nu:x:1000:1000::/home/u:/bin/sh\ne:x:1001:1001::/:/bin/sh\n")
        put(r, "etc/shadow", f"root:!*:1::::::\nu:{OTHER_HASH}:1::::::\ne::1::::::\nd:{DEFAULT_HASH}:1::::::\n")
        enable(r, "sshd.service", "[Service]\nExecStart=/usr/bin/sshd -D\n")      # listens
        enable(r, "web.socket", "[Socket]\nListenStream=8080\n", target="sockets.target")
        enable(r, "omamobile-health.timer", "[Timer]\nOnBootSec=1min\n", target="timers.target")  # agent
        enable(r, "helper.service", "[Service]\nExecStart=/usr/bin/claude -p x\n", scope="user", target="default.target")
        put(r, "etc/omamobile/backup.conf", "SEND=on\n")                          # sender
        code, out = self.check()
        self.assertEqual(code, 1, out)
        for want in ("package: zz-prefs:", "name: etc/zz.conf: line 1 holds a test name",
                     "name: etc/motd: line 1 holds test initials", "name: usr/bin/sync-thing: line 2 holds a test host",
                     "name: usr/share/x/README: line 1 holds a test mail address", "name: etc/sudoers.d/***-nopasswd:",
                     "key: home/u/.ssh/authorized_keys:", "profile: var/lib/omamobile/profile/current.json:",
                     "account u: a password that every phone", "account e: empty password",
                     "account d: a well-known default password", "listens: sshd.service (system)",
                     "listens: web.socket (system)", "agent: omamobile-health.timer (system)",
                     "agent: helper.service (user)", "sender: etc/omamobile/backup.conf:"):
            self.assertIn(want, out)
        for word in ("zorblat", "Zorblat", "QZ", "frobhost", "zorb.invalid"):
            self.assertNotIn(word, out)
        self.assertNotIn("AUTHORS", out)
        self.assertNotIn("local.socket", out)

    def test_set_up_phone_may_have_its_own_password(self):
        put(self.root, "etc/machine-id", "0123456789abcdef0123456789abcdef\n")
        put(self.root, "etc/passwd", "u:x:1000:1000::/home/u:/bin/sh\n")
        put(self.root, "etc/shadow", f"u:{OTHER_HASH}:1::::::\n")
        self.assertNotIn("password:", self.check("--running", self.root)[1])
        self.assertIn("password:", self.check("--image", self.root)[1])

    def test_running_system(self):
        r = self.root
        enable(r, "sshd.service", "[Service]\nExecStart=/usr/bin/sshd -D\n")
        put(r, "proc/1/cmdline", "sshd: /usr/bin/sshd -D [listener]\0")
        put(r, "proc/2/cmdline", "/usr/bin/other\0")
        os.makedirs(os.path.join(r, "proc/1/fd"))
        os.makedirs(os.path.join(r, "proc/2/fd"))
        os.symlink("socket:[11]", os.path.join(r, "proc/1/fd/3"))
        os.symlink("socket:[12]", os.path.join(r, "proc/2/fd/3"))
        row = "  0: {}:{:04X} 00000000:0000 0A 0:0 0:0 0 0 0 {}\n"
        put(r, "proc/net/tcp", "head\n" + row.format("00000000", 22, 11) + row.format("00000000", 8000, 12)
            + row.format("0100007F", 631, 13))
        for name in ("tcp6", "udp", "udp6"):
            put(r, f"proc/net/{name}", "head\n")
        put(r, "etc/NetworkManager/system-connections/Somebodys Wifi.nmconnection", "x")
        out = self.check("--running", r)[1]
        self.assertIn("listens: other: listening now on tcp 8000", out)
        self.assertNotIn("listening now on tcp 22", out)
        self.assertNotIn("631", out)
        self.assertIn("1 saved network", out)
        self.assertNotIn("Somebodys", out)

    def test_avahi_switched_on_or_open_is_found(self):
        enable(self.root, "avahi-daemon.socket", "[Socket]\nListenStream=/run/avahi-daemon/socket\n", target="sockets.target")
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertIn("listens: avahi-daemon.socket (system): switched on: mDNS", out)
        os.unlink(os.path.join(self.root, "etc/systemd/system/sockets.target.wants/avahi-daemon.socket"))
        enable(self.root, "avahi-daemon.service", "[Service]\nExecStart=/usr/bin/avahi-daemon -s\n")
        code, out = self.check()
        self.assertIn("listens: avahi-daemon.service (system): switched on: mDNS", out)

    def test_avahi_running_but_not_enabled_is_found(self):
        put(self.root, "proc/7/cmdline", "avahi-daemon: running [x.local]\0")
        os.makedirs(os.path.join(self.root, "proc/7/fd"))
        os.symlink("socket:[99]", os.path.join(self.root, "proc/7/fd/3"))
        head = "  sl  local_address rem_address   st tx rx tr tm retr uid timeout inode\n"
        for proto in ("tcp", "tcp6", "udp6"):
            put(self.root, f"proc/net/{proto}", head)
        put(self.root, "proc/net/udp", head + "   0: 00000000:14E9 00000000:0000 07 0:0 0:0 0 0 0 99 2\n")
        code, out = self.check("--running", self.root)
        self.assertEqual(code, 1, out)
        self.assertIn("listens: avahi-daemon: listening now on udp 5353", out)

    def test_masked_unit_is_off(self):
        enable(self.root, "sshd.service", "[Service]\nExecStart=/usr/bin/sshd -D\n")
        os.symlink("/dev/null", os.path.join(self.root, "etc/systemd/system/sshd.service"))
        self.assertEqual(self.check(), (0, ""))

    def test_link_out_of_the_root_is_not_followed(self):
        put(self.tmp.name, "outside", "zorblat\n")
        os.symlink(os.path.join(self.tmp.name, "outside"), os.path.join(self.root, "etc/outside"))
        os.symlink("../../../outside", os.path.join(self.root, "etc/outside2"))
        self.assertNotIn("line 1", self.check()[1])

    @unittest.skipIf(os.geteuid() == 0, "root reads everything")
    def test_unreadable_is_said_and_does_not_pass(self):
        os.chmod(os.path.join(self.root, "etc/shadow"), 0)
        code, out = self.check()
        self.assertEqual(code, 2, out)
        self.assertIn("unread: etc/shadow:", out)

    def test_nothing_is_written(self):
        def state():
            return sorted((p, os.lstat(os.path.join(p, f)).st_mtime_ns, f)
                          for p, d, files in os.walk(self.root) for f in files + d)
        before = state()
        self.check()
        self.assertEqual(before, state())

    def put_kernel(self, host):
        for name, data in kernel_files(host).items():
            os.makedirs(os.path.join(self.root, "usr/lib/k"), exist_ok=True)
            with open(os.path.join(self.root, "usr/lib/k", name), "wb") as f:
                f.write(data)

    def test_compressed_files_are_opened(self):
        self.put_kernel(b"frobhost")
        code, out = self.check()
        self.assertEqual(code, 1, out)
        for where in ("Image.gz", "x.ko.zst", "y.ko.xz", "in its kernel: holds", "in its ramdisk, lib/x.ko.zst: holds"):
            self.assertIn(where, out)

    def test_clean_compressed_files_pass(self):
        self.put_kernel(b"buildhost")
        self.assertEqual(self.check(), (0, ""))

    def test_a_compressed_file_that_is_cut_off_is_no_pass(self):
        with open(os.path.join(self.root, "usr/x.gz"), "wb") as f:
            f.write(gzip.compress(b"words " * 1000)[:-20])
        code, out = self.check()
        self.assertEqual(code, 2, out)
        self.assertIn("could not be opened", out)

    def test_release_packages_are_searched_inside(self):
        put(self.tmp.name, "release.toml", '[[package]]\nname = "linux-omamobile-x"\ngroup = "ours"\nfilename = "k.pkg.tar.zst"\n')
        listing = os.path.join(self.tmp.name, "release.toml")
        args = ("--release", listing, "--packages", self.tmp.name)
        self.assertEqual(self.check(*args)[0], 2)      # the package file is not there
        for host, code in ((b"frobhost", 1), (b"buildhost", 0)):
            raw = io.BytesIO()
            with tarfile.open(fileobj=raw, mode="w") as t:
                for name, data in kernel_files(host).items():
                    info = tarfile.TarInfo("usr/lib/k/" + name)
                    info.size = len(data)
                    t.addfile(info, io.BytesIO(data))
            with open(os.path.join(self.tmp.name, "k.pkg.tar.zst"), "wb") as f:
                f.write(zst(raw.getvalue()))
            got, out = self.check(*args)
            self.assertEqual(got, code, out)
            self.assertEqual("linux-omamobile-x, usr/lib/k/boot.img" in out, bool(code), out)

    def test_release_list(self):
        put(self.tmp.name, "release.toml",
            '[[package]]\nname = "zz-tools"\nsource = "zorb/private@1:layers/x"\n'
            '[[package]]\nname = "good"\nsource = "zorb/public@1:packages/good"\n')
        code, out = self.check("--release", os.path.join(self.tmp.name, "release.toml"))
        self.assertEqual(code, 1)
        self.assertEqual(out, "package: zz-tools: a package made for us, built from a source of ours\n"
                              "name: release.toml, line 3: holds a test repository\n")

    def test_release_list_and_its_notes_name_nothing_of_ours(self):
        toml = os.path.join(self.tmp.name, "v1.toml")
        put(self.tmp.name, "v1.toml", '[[package]]\nname = "good"\nrecipe = "built here"\n')
        put(self.tmp.name, "v1.md", "# v1\n\nAll well.\n")
        self.assertEqual(self.check("--release", toml), (0, ""))
        put(self.tmp.name, "v1.md", "# v1\n\nbuilt on frobhost\n")
        self.assertEqual(self.check("--release", toml), (1, "name: v1.md, line 3: holds a test host\n"))

    def test_a_word_list_that_is_not_there_is_no_pass(self):
        os.unlink(self.words)
        self.assertEqual(self.check()[0], 2)

    def test_without_a_word_list_the_rest_is_checked_and_that_is_said(self):
        put(self.root, "etc/motd", "ask QZ\n")
        run = lambda: subprocess.run([sys.executable, TOOL, self.root], capture_output=True, text=True, timeout=60)
        r = run()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("names were not looked for", r.stderr)
        put(self.root, "home/u/.ssh/authorized_keys", "ssh-ed25519 AAAA test\n")
        self.assertEqual(run().returncode, 1)


if __name__ == "__main__":
    unittest.main()
