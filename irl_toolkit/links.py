"""Extract links from text and remove common tracking parameters."""

from __future__ import annotations

import re
from urllib.parse import unquote_plus, urlsplit, urlunsplit

URL_RE = re.compile(r"https?://[^\s<>\"']+")

# Exact query keys that only track the click.
TRACKING_KEYS = frozenset({
    "fbclid", "gclid", "dclid", "msclkid", "igshid", "mc_cid", "mc_eid",
    "twclid", "ttclid", "yclid", "wickedid", "vero_id", "s_cid",
})
# Prefixes: any key that starts with one of these is tracking (utm_source, ...).
TRACKING_PREFIXES = ("utm_",)

# Punctuation that usually sits after a link in running text.
_TRAILING = ".,;:!?)]}>\"'"


def is_tracking_key(key: str) -> bool:
    """Return True when the query key is a known tracking parameter."""
    key = key.lower()
    return key in TRACKING_KEYS or key.startswith(TRACKING_PREFIXES)


def _trim_trailing(url: str) -> str:
    """Drop sentence punctuation after a link, but keep balanced brackets."""
    while url and url[-1] in _TRAILING:
        if url[-1] == ")" and url.count("(") >= url.count(")"):
            break
        url = url[:-1]
    return url


def strip_tracking(url: str) -> str:
    """Return url without tracking query parameters, keeping all other parts."""
    parts = urlsplit(url)
    if not parts.query:
        return url
    kept = []
    for pair in parts.query.split("&"):
        if not pair:
            continue
        key = unquote_plus(pair.split("=", 1)[0])
        if not is_tracking_key(key):
            kept.append(pair)
    return urlunsplit((parts.scheme, parts.netloc, parts.path,
                       "&".join(kept), parts.fragment))


def extract_links(text: str, keep_tracking: bool = False) -> list[str]:
    """Return unique http(s) links from text in order of first appearance."""
    found: list[str] = []
    for match in URL_RE.finditer(text):
        url = _trim_trailing(match.group(0))
        if not keep_tracking:
            url = strip_tracking(url)
        if url not in found:
            found.append(url)
    return found
