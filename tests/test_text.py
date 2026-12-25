import unittest

from irl_toolkit.text import clean_text, slugify, word_stats


class TextTests(unittest.TestCase):
    def test_slugify_german_and_punctuation(self):
        self.assertEqual(slugify("Grüße aus Köln!"), "gruesse-aus-koeln")
        self.assertEqual(slugify("  Hello,   World  "), "hello-world")
        self.assertEqual(slugify("Café déjà vu"), "cafe-deja-vu")

    def test_word_stats_basic(self):
        stats = word_stats("Hello world\nSecond line")
        self.assertEqual(stats["words"], 4)
        self.assertEqual(stats["lines"], 2)
        self.assertEqual(stats["chars"], 23)
        self.assertEqual(stats["reading_minutes"], 1)

    def test_clean_text_collapses_whitespace(self):
        raw = "a   b\r\n\r\n\r\n\r\nc\n"
        self.assertEqual(clean_text(raw), "a b\n\nc")

    def test_clean_text_removes_zero_width_space(self):
        self.assertEqual(clean_text("he\u200bllo"), "hello")


if __name__ == "__main__":
    unittest.main()
