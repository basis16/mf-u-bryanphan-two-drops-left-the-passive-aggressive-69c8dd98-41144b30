import os
import tempfile
import unittest

import main


class TestEntry(unittest.TestCase):
    def test_note_within_180_characters(self):
        self.assertTrue(1 <= len(main.ENTRY) <= 180)
        self.assertTrue(main.ENTRY.strip())
        self.assertIn("two drops", main.ENTRY)

    def test_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            self.assertEqual(main.main([out]), 0)
            with open(out, encoding="utf-8") as fh:
                text = fh.read().strip()
            self.assertEqual(text, main.ENTRY)
            self.assertLessEqual(len(text), 180)


if __name__ == "__main__":
    unittest.main()
