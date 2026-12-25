import unittest

from irl_toolkit.links import extract_links, is_tracking_key, strip_tracking


class LinkTests(unittest.TestCase):
    def test_extracts_links_in_order_without_duplicates(self):
        text = "See https://example.com/a and https://example.com/b. Again https://example.com/a"
        self.assertEqual(extract_links(text),
                         ["https://example.com/a", "https://example.com/b"])

    def test_strips_sentence_punctuation(self):
        text = "(https://example.com/page), done."
        self.assertEqual(extract_links(text), ["https://example.com/page"])

    def test_removes_tracking_parameters_and_keeps_others(self):
        url = "https://shop.example/p?utm_source=news&id=7&fbclid=abc#top"
        self.assertEqual(strip_tracking(url), "https://shop.example/p?id=7#top")

    def test_keeps_tracking_when_asked(self):
        url = "https://shop.example/p?utm_source=news"
        self.assertEqual(extract_links(url, keep_tracking=True), [url])

    def test_tracking_key_names(self):
        self.assertTrue(is_tracking_key("utm_medium"))
        self.assertTrue(is_tracking_key("fbclid"))
        self.assertFalse(is_tracking_key("id"))


if __name__ == "__main__":
    unittest.main()
