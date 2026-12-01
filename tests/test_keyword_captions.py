"""Offline tests for optional persistent keyword coloring."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from clipper.captions import build_ass


class KeywordCaptionsTest(unittest.TestCase):
    def test_keyword_and_number_colors(self):
        words = [
            {"word": "Kenya,", "start": 0, "end": 0.4},
            {"word": "42", "start": 0.4, "end": 0.8},
            {"word": "today", "start": 0.8, "end": 1.2},
        ]
        for karaoke in (False, True):
            with self.subTest(karaoke=karaoke):
                result = build_ass(words, 0, 2, {
                    "keywords": ["kenya"], "keyword_color": "#00E5FF",
                    "karaoke": karaoke,
                })
                events = [line for line in result.splitlines() if line.startswith("Dialogue:")]
                self.assertTrue(events)
                for event in events:
                    self.assertEqual(event.count(r"{\c&H00FFE500"), 2)

    def test_disabled_by_default(self):
        words = [{"word": "42", "start": 0, "end": 1}]
        self.assertIn(",,42\n", build_ass(words, 0, 2, {"karaoke": False}))


if __name__ == "__main__":
    unittest.main()
