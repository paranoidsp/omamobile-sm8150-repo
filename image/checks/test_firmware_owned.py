#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""firmware-owned on made-up files, and the two published lists."""
import gzip
import hashlib
import io
import lzma
import os
import shutil
import struct
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECK = HERE / "firmware-owned"
LIST = HERE.parent / "firmware" / "maker-files.toml"
SUMS = HERE.parent / "firmware" / "maker-sums.tsv"
MAKERS = b"made-up amplifier container"
SHA = hashlib.sha256(MAKERS).hexdigest()


def listing(source="odm:firmware/amp.cnt"):
    return (f'[[maker]]\ndevice = "op7"\npath = "usr/lib/firmware/amp.cnt"\nsize = {len(MAKERS)}\n'
            f'sha256 = "{SHA}"\nsource = "{source}"\nfetch = true\n\n'
            '[[never]]\npath = "var/lib/mobile-os/efs-seed/*"\nwhy = "modem storage"\n')


def write(root, path, data=b"x"):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)


def run(tool, *args):
    return subprocess.run([sys.executable, "-I", "-B", str(tool), *map(str, args)], capture_output=True, text=True)


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.list = self.tmp / "list.toml"
        self.list.write_text(listing())


class Check(Base):
    def setUp(self):
        super().setUp()
        self.root = self.tmp / "root"
        write(self.root, "usr/lib/firmware/good.bin")
        write(self.root, "var/lib/pacman/local/linux-firmware-x-1.0-1/files",
              b"%FILES%\nusr/\nusr/lib/firmware/\nusr/lib/firmware/good.bin\n\n")

    def check(self):
        return run(CHECK, self.root, "--list", self.list)

    def test_all_owned_passes(self):
        os.symlink("/run/msm-firmware-loader/target/a.mdt", self.root / "usr/lib/firmware/a.mdt")
        os.symlink("good.bin", self.root / "usr/lib/firmware/also.bin")
        os.symlink("usr/lib", self.root / "lib")
        got = self.check()
        self.assertEqual(got.returncode, 0, got.stdout + got.stderr)
        self.assertIn("PASS", got.stdout)

    def test_bad_image_fails(self):
        """The bad example: the maker's file copied in, one stray file, modem storage."""
        write(self.root, "usr/lib/firmware/amp.cnt", MAKERS)
        write(self.root, "usr/lib/firmware/stray.bin", b"yy")
        write(self.root, "opt/hidden/copy", MAKERS)
        write(self.root, "var/lib/mobile-os/efs-seed/modem_fs1", b"zz")
        got = self.check()
        self.assertEqual(got.returncode, 1, got.stdout)
        for line in ("unowned: usr/lib/firmware/amp.cnt", "maker: usr/lib/firmware/amp.cnt",
                     "unowned: usr/lib/firmware/stray.bin", "maker: opt/hidden/copy",
                     "private: var/lib/mobile-os/efs-seed/modem_fs1"):
            self.assertIn(line, got.stdout)
        self.assertNotIn("good.bin", got.stdout)

    @unittest.skipUnless(shutil.which("mke2fs") and shutil.which("debugfs"), "no e2fsprogs")
    def test_a_bad_ext4_image_fails(self):
        write(self.root, "usr/lib/firmware/amp.cnt", MAKERS)
        image = self.tmp / "root.img"
        with open(image, "wb") as f:
            f.truncate(8 << 20)
        subprocess.run(["mke2fs", "-q", "-t", "ext4", "-d", str(self.root), str(image)], check=True)
        got = run(CHECK, image, "--list", self.list)
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertIn("maker: usr/lib/firmware/amp.cnt", got.stdout)
        self.assertNotIn("good.bin", got.stdout)

    def test_a_package_with_the_makers_file_fails(self):
        write(self.root, "usr/lib/firmware/good.bin", MAKERS)
        got = self.check()
        self.assertEqual(got.returncode, 1)
        self.assertIn("package: usr/lib/firmware/good.bin", got.stdout)

    def test_no_database_is_no_pass(self):
        (self.root / "var/lib/pacman/local/linux-firmware-x-1.0-1/files").unlink()
        (self.root / "var/lib/pacman/local/linux-firmware-x-1.0-1").rmdir()
        (self.root / "var/lib/pacman/local").rmdir()
        (self.root / "usr/lib/firmware/good.bin").unlink()
        got = self.check()
        self.assertEqual(got.returncode, 2, got.stdout)


def tar(files):
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode="w") as t:
        for name, data in files.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            t.addfile(info, io.BytesIO(data))
    return out.getvalue()


def cpio(files):
    out = b""
    for name, data in [*files.items(), ("TRAILER!!!", b"")]:
        head = [0, 0o100644, 0, 0, 1, 0, len(data), 0, 0, 0, 0, len(name) + 1, 0]
        entry = b"070701" + b"".join(b"%08X" % v for v in head) + name.encode() + b"\0"
        entry += b"\0" * (-len(entry) % 4)
        out += entry + data + b"\0" * (-len(data) % 4)
    return out


def start_image(ramdisk, page=2048):
    head = b"ANDROID!" + struct.pack("<9I", 1, 0, len(ramdisk), 0, 0, 0, 0, page, 0)
    pad = lambda b: b + b"\0" * (-len(b) % page)
    return pad(head) + pad(b"k") + pad(ramdisk)


class Download(Base):
    def check(self, name, data, *more):
        (self.tmp / name).write_bytes(data)
        return run(CHECK, self.tmp / name, "--list", self.list, *more)

    def package(self, files):
        return gzip.compress(tar({".PKGINFO": b"pkgname = made-up\n", **files}))

    def test_clean_package_and_start_image_pass(self):
        image = start_image(gzip.compress(cpio({"init": b"#!/bin/sh\n", "usr/lib/firmware/regulatory.db": b"rules"})))
        got = self.check("a-1-1-any.pkg.tar.gz", self.package({"usr/bin/a": b"x", "usr/share/boot.img": image}))
        self.assertEqual(got.returncode, 0, got.stdout + got.stderr)

    def test_makers_file_under_another_name_in_a_package(self):
        got = self.check("a-1-1-any.pkg.tar.gz", self.package({"usr/share/a/sound.dat": MAKERS}))
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertIn("maker: a-1-1-any.pkg.tar.gz!usr/share/a/sound.dat", got.stdout)

    def test_makers_file_compressed_in_a_ramdisk_in_a_package(self):
        inner = gzip.compress(cpio({"first": b"y"})) + gzip.compress(cpio({"lib/a.bin.xz": lzma.compress(MAKERS)}))
        got = self.check("a-1-1-any.pkg.tar.gz", self.package({"usr/share/a/boot.img": start_image(inner)}))
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertIn("boot.img!ramdisk!lib/a.bin.xz: the maker's file", got.stdout)

    def test_archive_in_an_archive(self):
        got = self.check("sources.tar", tar({"x/y.tar.xz": lzma.compress(tar({"fw/amp.cnt": MAKERS}))}))
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertIn("sources.tar!x/y.tar.xz!fw/amp.cnt", got.stdout)

    def test_shallow_compares_what_an_archive_holds_and_opens_nothing_in_it(self):
        inner = lzma.compress(tar({"fw/amp.cnt": MAKERS}))
        (self.tmp / "s.tar").write_bytes(tar({"x/y.tar.xz": inner}))
        got = run(CHECK, "--list", self.list, "--shallow", self.tmp / "s.tar")
        self.assertEqual(got.returncode, 0, got.stdout + got.stderr)
        (self.tmp / "s.tar").write_bytes(tar({"x/amp": MAKERS}))
        got = run(CHECK, "--list", self.list, "--shallow", self.tmp / "s.tar")
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)

    def test_firmware_by_its_name_stops_a_package_but_not_a_source_archive(self):
        got = self.check("a-1-1-any.pkg.tar.gz", self.package({"usr/lib/firmware/other.mbn": b"other version"}))
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertIn("suspect:", got.stdout)
        got = self.check("sources.tar", tar({"src/test.fw": b"a source tree's own"}))
        self.assertEqual(got.returncode, 0, got.stdout + got.stderr)

    def test_sums_from_the_partitions(self):
        other = b"made-up modem part"
        (self.tmp / "sums.tsv").write_text(
            f"# sums\n{len(other)}\t{hashlib.sha256(other).hexdigest()}\top7/modem:image/a.b00\n")
        got = self.check("sources.tar", tar({"a": other}), "--sums", self.tmp / "sums.tsv")
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertIn("op7/modem:image/a.b00", got.stdout)

    def test_what_cannot_be_read_is_no_pass(self):
        got = self.check("a-1-1-any.pkg.tar.gz", gzip.compress(b"0" * 5000)[:-9])
        self.assertEqual(got.returncode, 2, got.stdout + got.stderr)
        self.assertIn("UNREAD", got.stdout)
        got = self.check("sources.tar", tar({"broken.gz": b"\x1f\x8b\x08\0\0\0\0\0\0\x03" + b"\xff" * 40}))
        self.assertEqual(got.returncode, 2, got.stdout + got.stderr)
        self.assertIn("broken.gz", got.stdout)

    def test_one_bad_file_of_several(self):
        (self.tmp / "good.bin").write_bytes(b"fine")
        got = self.check("bad.bin", MAKERS, self.tmp / "good.bin")
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)


class Images(Base):
    def root(self, extra):
        root = self.tmp / "disk"
        system = root / "@omamobile"
        write(system, "var/lib/pacman/local/a-1-1/files", b"%FILES%\nusr/lib/firmware/owned.bin.xz\n\n")
        write(system, "usr/lib/firmware/owned.bin.xz", lzma.compress(extra))
        write(root, "@home-omamobile/.mark", b"x")
        return root

    def image(self, root):
        image = self.tmp / "a.img"
        with open(image, "wb") as f:
            f.truncate(128 << 20)
        subprocess.run(["mkfs.btrfs", "-q", "--rootdir", root, image], check=True, capture_output=True)
        subprocess.run(["zstd", "-q", image, "-o", str(image) + ".zst"], check=True)
        return str(image) + ".zst"

    @unittest.skipUnless(shutil.which("mkfs.btrfs") and shutil.which("zstd"), "no btrfs tools")
    def test_btrfs_image(self):
        got = run(CHECK, self.image(self.root(b"free")), "--list", self.list)
        self.assertEqual(got.returncode, 0, got.stdout + got.stderr)

    @unittest.skipUnless(shutil.which("mkfs.btrfs") and shutil.which("zstd"), "no btrfs tools")
    def test_btrfs_image_with_a_compressed_makers_file_and_one_in_home(self):
        root = self.root(MAKERS)
        write(root, "@home-omamobile/user/backup.bin", MAKERS)
        got = run(CHECK, self.image(root), "--list", self.list)
        self.assertEqual(got.returncode, 1, got.stdout + got.stderr)
        self.assertIn("owned by package a", got.stdout)
        self.assertIn("@home-omamobile/user/backup.bin", got.stdout)


class Lists(unittest.TestCase):
    def test_every_entry_says_where_it_comes_from(self):
        listed = tomllib.loads(LIST.read_text())
        self.assertTrue(listed["maker"] and listed["never"])
        for e in listed["maker"]:
            self.assertRegex(e["sha256"], r"^[0-9a-f]{64}$")
            self.assertTrue(e["path"] and e["source"] and e["size"] > 0)

    def test_the_sums_are_checksums_and_names_only(self):
        rows = [r for r in SUMS.read_text().split("\n") if r and not r.startswith("#")]
        self.assertGreater(len(rows), 1000)
        for row in rows:
            self.assertRegex(row, r"^\d+\t[0-9a-f]{64}\t[\w/.-]+:[^\t]{1,200}$")


if __name__ == "__main__":
    unittest.main()
