#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""no-our-ids on made-up start images."""
import gzip
import os
import struct
import subprocess
import sys
import tempfile
import unittest

TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "no-our-ids")
UUID = b"01234567-89ab-cdef-0123-456789abcdef"


def start_image(cmdline=b"quiet", ramdisk=b"usr/bin/unlock-lib"):
    page, packed = 4096, gzip.compress(ramdisk)
    head = bytearray(page)
    head[:48] = b"ANDROID!" + struct.pack("<10I", 1, 0, len(packed), 0, 0, 0, 0, page, 0, 0)
    head[64:64 + len(cmdline)] = cmdline
    return bytes(head) + b"k".ljust(page, b"\0") + packed


class NoOurIds(unittest.TestCase):
    def check(self, data, *options):
        with tempfile.NamedTemporaryFile() as f:
            f.write(data)
            f.flush()
            r = subprocess.run([sys.executable, TOOL, *options, f.name], capture_output=True, text=True)
        return r.returncode

    def test_clean(self):
        self.assertEqual(self.check(start_image(ramdisk=b"for w in pmos_root_uuid=*) usr/bin/unlock-lib")), 0)

    def test_id_on_the_command_line(self):
        self.assertEqual(self.check(start_image(b"quiet pmos_root_uuid=" + UUID)), 1)

    def test_id_in_the_ramdisk(self):
        self.assertEqual(self.check(start_image(ramdisk=b"x pmos_boot_uuid=" + UUID)), 1)

    def test_pin_screen(self):
        self.assertEqual(self.check(start_image(), "--pin-screen"), 0)
        self.assertEqual(self.check(start_image(ramdisk=b"init"), "--pin-screen"), 1)

    def test_no_start_image_is_no_pass(self):
        with tempfile.TemporaryDirectory() as root:
            r = subprocess.run([sys.executable, TOOL, root], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
