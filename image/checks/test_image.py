#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""in-root.sh: the shell it refuses, and the drop-in that keeps avahi off. bootimg and reader/reboot.c. Nothing is built;
needs pacman's vercmp for the first, qemu-aarch64-static and clang for the last."""
import os
import pathlib
import re
import shutil
import struct
import subprocess
import tempfile
import unittest

IMAGE = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = (IMAGE / "in-root.sh").read_text()


class InRoot(unittest.TestCase):
    @unittest.skipUnless(shutil.which("vercmp"), "no vercmp (pacman)")
    def test_an_older_shell_is_refused(self):
        least = re.search(r"^SHELL_MIN=\S+", (IMAGE / "build").read_text(), re.M)[0]
        part = "die() { echo \"$*\" >&2; exit 1; }\n" + least + "\n" + "".join(re.findall(r"^need_shell\(\).*\n", SCRIPT, re.M))
        run = lambda v: subprocess.run(["bash", "-c", part + 'need_shell "$1"', "-", v], capture_output=True, text=True)
        for old in ("0.2.189-1.56", "0.2.189-1.58", "0.2.188-9", ""):
            r = run(old); self.assertEqual(r.returncode, 1, old); self.assertIn("needs 0.2.189-1.60 or newer", r.stderr)
        for new in ("0.2.189-1.60", "0.2.189-1.62", "0.2.190-1"):
            self.assertEqual(run(new).returncode, 0, new)
        self.assertIn('need_shell "${swap[omamobile-shell]', SCRIPT)

    def test_avahi_is_off_in_the_image_and_after_the_first_start(self):
        self.assertRegex(SCRIPT, r"(?m)^\tsystemctl disable avahi-daemon\.service avahi-daemon\.socket")
        self.assertNotRegex(SCRIPT, r"systemctl (enable|mask)[^\n]*avahi")
        self.assertIn("/img/avahi-off.conf /etc/systemd/system/omamobile-firstboot.service.d/", SCRIPT)
        off = (IMAGE / "avahi-off.conf").read_text()
        for key in ("ExecStartPost", "ExecStopPost"):
            self.assertRegex(off, rf"(?m)^{key}=.*systemctl disable --now avahi-daemon\.service avahi-daemon\.socket")


class StartImages(unittest.TestCase):
    def setUp(self):
        self.t = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.t)

    def bootimg(self, *args):
        return subprocess.run([IMAGE / "bootimg", *args], cwd=self.t, capture_output=True, text=True).returncode

    def test_apart_and_together(self):
        head = b"ANDROID!" + struct.pack("<10I", 5, 0x8000, 7, 0x1000000, 0, 0xf00000, 0x100, 4096, 0, 0)
        img = (head.ljust(64, b"\0") + b"quiet splash").ljust(4096, b"\0") + b"KERNE".ljust(4096, b"\0") + b"RAMDISK".ljust(4096, b"\0")
        (self.t / "a").write_bytes(img)
        self.assertEqual(self.bootimg("unpack", "a", "d"), 0)
        self.assertEqual([(self.t / "d" / n).read_bytes() for n in ("kernel", "ramdisk", "cmdline")], [b"KERNE", b"RAMDISK", b"quiet splash"])
        long = "x" * 700                                    # goes on in the header's second field
        (self.t / "r").write_bytes(b"n" * 5000)
        self.assertEqual(self.bootimg("pack", "a", "b", "--ramdisk", "r", "--cmdline", long), 0)
        self.assertEqual(self.bootimg("unpack", "b", "e"), 0)
        self.assertEqual([(self.t / "e" / n).read_bytes() for n in ("kernel", "ramdisk", "cmdline")], [b"KERNE", b"n" * 5000, long.encode()])
        self.assertEqual((self.t / "b").read_bytes()[20:44], img[20:44])    # the addresses stay
        self.assertEqual(self.bootimg("pack", "a", "c", "--cmdline", "x" * 1536), 1)
        (self.t / "cut").write_bytes(img[:8192])
        self.assertEqual(self.bootimg("unpack", "cut", "f"), 1)

    @unittest.skipIf(os.getuid() == 0, "never as root: the kernel would do it")
    @unittest.skipUnless(shutil.which("clang") and shutil.which("ld.lld") and shutil.which("qemu-aarch64-static"), "clang, lld, qemu-aarch64-static")
    def test_what_the_reader_asks_the_kernel_for(self):
        """run as an ordinary user, whom the kernel refuses: what counts is the question"""
        make = (IMAGE / "reader/make").read_text()
        flags = re.search(r"^clang (.*?) \\$", make, re.M)[1].split()
        subprocess.run(["clang", *flags, "-o", self.t / "r", IMAGE / "reader/reboot.c"], check=True)
        said = subprocess.run(["qemu-aarch64-static", "-strace", self.t / "r"], capture_output=True, text=True)
        self.assertEqual(said.returncode, 1)
        self.assertRegex(said.stderr, r"(?s)sync\(.*reboot\(%d,672274793,%d," % (0xfee1dead, 0xa1b2c3d4))
        self.assertIn(b"bootloader\0", (self.t / "r").read_bytes())


if __name__ == "__main__":
    unittest.main()
