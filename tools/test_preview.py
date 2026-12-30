import unittest
from unittest.mock import patch
from preview import resolve, spec, known


class PreviewTests(unittest.TestCase):
    def test_minimal(self):
        self.assertEqual(resolve("minimal")["resolved"], [])

    def test_all_options(self):
        for key in known:
            self.assertIn(key, resolve("minimal", [key])["resolved"])

    def test_no_ad_sdk(self):
        self.assertNotIn("ads", resolve("minimal", ["purchases"])["resolved"])

    def test_bundle(self):
        self.assertIn("hints", resolve("portfolio")["inferred"])

    def test_exclusion(self):
        self.assertNotIn("audio", resolve("offline", [], ["audio"])["resolved"])

    def test_conflicts(self):
        with self.assertRaisesRegex(ValueError, "daily -> saves"):
            resolve("minimal", ["daily"], ["saves"])

    def test_unknown(self):
        with self.assertRaises(ValueError):
            resolve("minimal", ["unknown"])

    def test_cycle(self):
        with patch.dict(spec["requires"], {"saves": ["daily"]}):
            with self.assertRaisesRegex(ValueError, "daily -> saves -> daily"):
                resolve("minimal", ["daily"])
