"""Command line entry point for IRL Toolkit."""

from __future__ import annotations

import argparse
import json
import sys

from .links import extract_links, strip_tracking
from .text import clean_text, slugify, word_stats


def _read_input(value: str | None) -> str:
    if value is None or value == "-":
        return sys.stdin.read()
    try:
        with open(value, "r", encoding="utf-8") as handle:
            return handle.read()
    except OSError:
        return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="irl",
        description="Small offline tools for everyday text and link tasks.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_links = sub.add_parser("links", help="extract links from text or a file")
    p_links.add_argument("input", nargs="?", help="file, text, or - for stdin")
    p_links.add_argument("--keep-tracking", action="store_true",
                         help="keep utm_* and other tracking parameters")
    p_links.add_argument("--strip", action="store_true",
                         help="print one link per line and remove tracking parameters")

    p_slug = sub.add_parser("slug", help="make a URL-safe slug from text")
    p_slug.add_argument("input", nargs="?", help="file, text, or - for stdin")

    p_words = sub.add_parser("words", help="count words, lines, characters and reading time")
    p_words.add_argument("input", nargs="?", help="file, text, or - for stdin")
    p_words.add_argument("--json", action="store_true", help="print JSON")

    p_clean = sub.add_parser("clean", help="normalize whitespace in text")
    p_clean.add_argument("input", nargs="?", help="file, text, or - for stdin")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "links":
        text = _read_input(args.input)
        for link in extract_links(text, keep_tracking=args.keep_tracking):
            print(link)
        return 0

    if args.command == "slug":
        print(slugify(_read_input(args.input)))
        return 0

    if args.command == "words":
        stats = word_stats(_read_input(args.input))
        if args.json:
            print(json.dumps(stats))
        else:
            print(f"{stats['words']} words, {stats['lines']} lines, "
                  f"{stats['chars']} characters, ~{stats['reading_minutes']} min read")
        return 0

    if args.command == "clean":
        print(clean_text(_read_input(args.input)))
        return 0

    parser.error(f"unknown command: {args.command}")
    return 2
