import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from lab import netsec  # noqa: E402


class NetSecTests(unittest.TestCase):
    def test_entropy(self):
        self.assertEqual(netsec.entropy_bits(""), 0.0)
        self.assertGreater(netsec.entropy_bits("Tr0ub4dor&3"), netsec.entropy_bits("password"))

    def test_cidr(self):
        info = netsec.cidr_info("192.0.2.0/24")
        self.assertEqual(info["usable_hosts"], 254)
        self.assertEqual(info["broadcast"], "192.0.2.255")
        self.assertEqual(netsec.cidr_info("198.51.100.7/32")["usable_hosts"], 1)

    def test_sha256(self):
        self.assertEqual(netsec.sha256_hex(b"abc")[:16], "ba7816bf8f01cfea")

    def test_domain(self):
        self.assertTrue(netsec.is_valid_domain("example.com"))
        self.assertFalse(netsec.is_valid_domain("-bad-.example"))
        self.assertFalse(netsec.is_valid_domain("a" * 64 + ".com"))

    def test_b64url(self):
        self.assertEqual(netsec.b64url(b"\xfb\xff"), "-_8")


if __name__ == "__main__":
    unittest.main()
