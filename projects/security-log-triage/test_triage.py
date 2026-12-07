import tempfile
import unittest
from pathlib import Path

from triage import summarize


class TriageTests(unittest.TestCase):
    def test_demo(self):
        sample = Path(__file__).with_name("sample.csv")
        self.assertEqual(summarize(sample), [("lab-user", "192.0.2.10", 3)])
        self.assertEqual(summarize(sample, 4), [])

    def test_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.csv"
            path.write_text("bad_header\nvalue\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                summarize(path)
        with self.assertRaises(ValueError):
            summarize("unused.csv", 0)


if __name__ == "__main__":
    unittest.main()
