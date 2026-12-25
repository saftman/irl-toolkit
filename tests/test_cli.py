import io
import json
import unittest
from contextlib import redirect_stdout
from unittest import mock

from irl_toolkit.cli import main


class CliTests(unittest.TestCase):
    def run_cli(self, *argv, stdin=""):
        out = io.StringIO()
        with mock.patch("sys.stdin", io.StringIO(stdin)), redirect_stdout(out):
            code = main(list(argv))
        return code, out.getvalue()

    def test_links_from_text(self):
        code, out = self.run_cli("links", "go to https://example.com?utm_source=x. bye")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "https://example.com")

    def test_slug(self):
        code, out = self.run_cli("slug", "Grüne Welt")
        self.assertEqual((code, out.strip()), (0, "gruene-welt"))

    def test_words_json(self):
        code, out = self.run_cli("words", "--json", stdin="one two three")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["words"], 3)

    def test_links_rejects_removed_strip_flag(self):
        with self.assertRaises(SystemExit) as ctx:
            self.run_cli("links", "--strip", "https://example.com/")
        self.assertEqual(ctx.exception.code, 2)

    def test_links_keep_tracking(self):
        url = "https://example.com/?utm_source=news"
        code, out = self.run_cli("links", "--keep-tracking", url)
        self.assertEqual((code, out.strip()), (0, url))

    def test_clean(self):
        code, out = self.run_cli("clean", stdin="a   b")
        self.assertEqual((code, out), (0, "a b\n"))


if __name__ == "__main__":
    unittest.main()
