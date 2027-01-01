#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""public-check on made-up start images: one with the first start passes; any part that would let a computer answer in the
owner's place, a key, or a task on the command line is refused, also in a second archive behind the first."""
import pathlib
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
RD = HERE.parent / "first-start/rd"
LAB = ["usr/bin/first-start-lab", "hooks-cleanup/75-first-start-lab.sh", "etc/unlock/lab-answers",
       "etc/unlock/ssh/authorized_keys", "etc/unlock/ssh/host_key", "etc/unlock/args", "usr/sbin/first-start-lab"]


def archive(folder):
    return subprocess.run("find . -mindepth 1 | cpio -o -H newc --quiet", shell=True, cwd=folder, capture_output=True, check=True).stdout


class PublicCheck(unittest.TestCase):
    def setUp(self):
        self.t = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.t)

    def check(self, first={}, second={}, words="quiet splash", without=None):
        a, b, img = self.t / "a", self.t / "b", self.t / "boot.img"
        for d in (a, b):
            shutil.rmtree(d, ignore_errors=True)
        shutil.copytree(RD, a)
        b.mkdir()
        if without:
            (a / without).unlink()
        for top, files in ((a, first), (b, second)):
            for name, text in files.items():
                (top / name).parent.mkdir(parents=True, exist_ok=True)
                (top / name).write_text(text)
        cpio = archive(a) + (archive(b) if second else b"")
        rd = subprocess.run(["zstd", "-qc"], input=cpio, capture_output=True, check=True).stdout
        head = (b"ANDROID!" + struct.pack("<10I", 4096, 0, len(rd), 0, 0, 0, 0, 4096, 0, 0)).ljust(64, b"\0") + words.encode()
        img.write_bytes(head.ljust(4096, b"\0") + b"k" * 4096 + rd)
        return subprocess.run([sys.executable, HERE / "public-check", img], capture_output=True).returncode

    def test_the_first_start_alone_passes(self):
        self.assertEqual(self.check(), 0)

    def test_without_a_part_of_the_first_start(self):
        self.assertEqual(self.check(without="usr/bin/first-start-make"), 1)

    def test_every_way_to_answer_from_a_computer(self):
        for name in LAB:
            self.assertEqual(self.check(first={name: "x"}), 1, name)
            self.assertEqual(self.check(second={name: "x"}), 1, name)

    def test_keys(self):
        for text in ("-----BEGIN OPENSSH PRIVATE KEY-----\n", "ssh-ed25519 AAAA\n"):
            self.assertEqual(self.check(first={"root/x": text}), 1)

    def test_a_task_on_the_command_line(self):
        for word in ("unlock.setup=ssh", "unlock.do=try", "pmos.debug-shell"):
            self.assertEqual(self.check(words="quiet " + word), 1, word)


if __name__ == "__main__":
    unittest.main()
