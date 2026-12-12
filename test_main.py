import os
import unittest

from main import LINE, main


class TestEntry(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(LINE) <= 240)
        self.assertEqual(LINE.strip(), LINE)
        self.assertNotIn("\n", LINE)

    def test_output(self):
        main()
        with open("/output/entry.txt", encoding="utf-8") as f:
            data = f.read()
        self.assertEqual(data, LINE)
        self.assertFalse(data.endswith("\n"))


if __name__ == "__main__":
    unittest.main()
