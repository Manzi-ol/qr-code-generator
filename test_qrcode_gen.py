import tempfile
import unittest
from pathlib import Path

from qrcode_gen import generate_qr


class GenerateQRTests(unittest.TestCase):
    def test_creates_a_valid_png(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = generate_qr("https://github.com/Manzi-ol", Path(tmp) / "code.png")
            self.assertTrue(path.exists())
            self.assertEqual(path.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_rejects_empty_data(self):
        with self.assertRaises(ValueError):
            generate_qr("   ", "code.png")

    def test_rejects_unknown_error_level(self):
        with self.assertRaises(ValueError):
            generate_qr("hello", "code.png", error="Z")

    def test_rejects_invalid_box_size(self):
        with self.assertRaises(ValueError):
            generate_qr("hello", "code.png", box_size=0)


if __name__ == "__main__":
    unittest.main()