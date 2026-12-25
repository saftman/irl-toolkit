"""Everyday text helpers: slugs, word counts and cleanup."""

from __future__ import annotations

import math
import re
import unicodedata

# German letters with a multi-letter ASCII spelling.
_UMLAUTS = {
    "ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss",
    "Ä": "Ae", "Ö": "Oe", "Ü": "Ue",
}

# Invisible characters that sneak in from copied text.
_ZERO_WIDTH_RE = re.compile("[\u200b\u200c\u200d\u2060\ufeff]")

WORDS_PER_MINUTE = 200


def slugify(text: str) -> str:
    """Turn text into a lowercase ASCII slug: 'Grüße aus Köln' -> 'gruesse-aus-koeln'."""
    for src, dst in _UMLAUTS.items():
        text = text.replace(src, dst)
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def word_stats(text: str) -> dict[str, int]:
    """Count words, lines, characters and an estimated reading time in minutes."""
    words = [w for w in text.split() if any(ch.isalnum() for ch in w)]
    lines = len(text.splitlines())
    return {
        "words": len(words),
        "lines": lines,
        "chars": len(text),
        "reading_minutes": math.ceil(len(words) / WORDS_PER_MINUTE),
    }


def clean_text(text: str) -> str:
    """Normalize line endings and whitespace and drop zero-width characters."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = _ZERO_WIDTH_RE.sub("", text)
    text = re.sub(r"[ \t]+", " ", text)
    lines = [line.strip() for line in text.split("\n")]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()
