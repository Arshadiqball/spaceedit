import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import keystrokepairs

class KeystrokePairsTests(unittest.TestCase):
    def test_diff_mentions_removed_and_added_lines(self):
        pair = keystrokepairs.capture("alpha\nbeta\n", "alpha\nbeta\ngamma\n")
        self.assertIn("+gamma", pair["diff"])
        self.assertIn("--- draft", pair["diff"])
        self.assertEqual(pair["final"].splitlines()[-1], "gamma")

    def test_replacement(self):
        pair = keystrokepairs.capture("keep the cache\n", "skip the cache\n")
        self.assertIn("-keep the cache", pair["diff"])
        self.assertIn("+skip the cache", pair["diff"])

    def test_identical_text_rejected(self):
        with self.assertRaises(ValueError):
            keystrokepairs.capture("same", "same")

    def test_blank_draft_rejected(self):
        with self.assertRaises(ValueError):
            keystrokepairs.capture("  ", "final")

if __name__ == "__main__":
    unittest.main()
