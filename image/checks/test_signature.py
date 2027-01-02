#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""good_signer in image/build, install and back-to-android: which answers of gpg count as a good signature. Once with made-up
answers, once with gpg itself and throwaway keys. No phone, no network."""
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

IMAGE = Path(__file__).resolve().parents[1]
FILES = ("build", "installer/install", "installer/back-to-android")
F, O = "A" * 40, "B" * 40
GOOD, VALID = b"[GNUPG:] GOODSIG 1234 some body\n", f"[GNUPG:] VALIDSIG {O} 2027-01-02 1 0 4 0 22 8 00 {F}\n".encode()


def function(name):
    return re.search(r"^good_signer\(\) \{\n.*?^\}$", (IMAGE / name).read_text(), re.M | re.S)[0]


def signer(text):
    return subprocess.run(["bash", "-c", function(FILES[0]) + "\ngood_signer"], input=text, capture_output=True, check=True).stdout.decode().strip()


class Signature(unittest.TestCase):
    def test_all_three_have_the_same(self):
        self.assertEqual(len({re.sub(r"\s+", " ", function(f)) for f in FILES}), 1)

    def test_a_good_answer(self):
        self.assertEqual(signer(b"[GNUPG:] NEWSIG\n[GNUPG:] KEY_CONSIDERED x 0\n" + GOOD + VALID + b"[GNUPG:] TRUST_UNDEFINED 0 pgp\n"), F)

    def test_answers_that_dont_count(self):
        for bad in (b"", GOOD, VALID, GOOD + GOOD + VALID, GOOD + VALID + VALID, b"x" + GOOD + VALID, GOOD + b" " + VALID, VALID + b"GOODSIG\n",
                    b"[GNUPG:] EXPKEYSIG 1234 [GNUPG:] GOODSIG 1234 x\n" + VALID, b"[GNUPG:] REVKEYSIG 1234 GOODSIG\n" + VALID,
                    b"[GNUPG:] REVKEYSIG 1234 x\r[GNUPG:] GOODSIG 1\n" + VALID, GOOD + VALID.replace(F.encode(), F[:39].encode()),
                    *(GOOD + VALID + b"[GNUPG:] %s 99 x\n" % w for w in (b"ERRSIG", b"BADSIG", b"EXPSIG", b"EXPKEYSIG", b"REVKEYSIG", b"NODATA", b"PLAINTEXT"))):
            self.assertEqual(signer(bad), "", bad)

    def test_gpg_itself(self):
        d = Path(tempfile.mkdtemp(prefix="sig."))
        self.addCleanup(shutil.rmtree, d, True)
        self.addCleanup(subprocess.run, ["gpgconf", "--homedir", str(d), "--kill", "all"], capture_output=True)

        def gpg(*a, **k):
            return subprocess.run(["gpg", "--homedir", str(d), "-q", "--batch", "--yes", "--pinentry-mode", "loopback", "--passphrase", "", *a],
                                  capture_output=True, text=True, **k).stdout

        def said(sig, name):
            return signer(subprocess.run(["gpg", "--homedir", str(d), "--batch", "--status-fd", "1", "--verify", str(d / sig), str(d / name)],
                                         capture_output=True).stdout)

        past = ("--faked-system-time", "20250101T000000")
        keys = {}
        # names that look like gpg's answers
        for who, more, days in (("ours", (), "never"), ("[GNUPG:] GOODSIG 1 x", (), "never"), (f"[GNUPG:] VALIDSIG {F}", past, "1d")):
            before = set(keys.values())
            gpg(*more, "--quick-gen-key", who, "ed25519", "sign", days)
            keys[who] = next(l.split(":")[9] for l in gpg("--list-keys", "--with-colons").splitlines() if l.startswith("fpr") and l.split(":")[9] not in before)
        ours, second, ended = keys.values()
        odd = "[GNUPG:] GOODSIG 1 x\n[GNUPG:] GOODSIG 2 y"     # a file's name with a line of its own
        for n in ("f", odd):
            (d / n).write_text("data\n")
            gpg("-u", ours, "-o", str(d / n) + ".sig", "--detach-sign", str(d / n))
        self.assertEqual(said("f.sig", "f"), ours)
        self.assertEqual(said(odd + ".sig", odd), ours)
        gpg("-u", second, "-o", str(d / "other.sig"), "--detach-sign", str(d / "f"))
        self.assertEqual(said("other.sig", "f"), second)     # another fingerprint: the scripts compare it
        gpg(*past, "-u", ended, "-o", str(d / "ended.sig"), "--detach-sign", str(d / "f"))
        self.assertEqual(said("ended.sig", "f"), "")
        (d / "two.sig").write_bytes((d / "f.sig").read_bytes() + (d / "other.sig").read_bytes())
        self.assertEqual(said("two.sig", "f"), "")           # one signature, not two
        # a whole signed message in place of the signature: signed by us, but it says nothing about the file beside it
        (d / "message").write_text("something else\n")
        gpg("-u", ours, "-o", str(d / "message.sig"), "--sign", str(d / "message"))
        self.assertEqual(said("message.sig", "f"), "")
        (d / "f").write_text("changed\n")
        self.assertEqual(said("f.sig", "f"), "")


if __name__ == "__main__":
    unittest.main()
