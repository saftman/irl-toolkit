# IRL Toolkit

Small offline tools for everyday text and link tasks. One command, no dependencies outside the Python standard library.

## Install

```bash
pip install git+https://github.com/saftman/irl-toolkit
# or run it without installing:
python -m irl_toolkit --help
```

## Commands

```bash
irl links "Read https://example.com/post?utm_source=news&id=7 and https://example.com"
# https://example.com/post?id=7
# https://example.com

irl links --keep-tracking "https://example.com/?utm_source=news"
irl links --strip "https://example.com/?utm_source=news&id=7"

irl slug "Grüße aus Köln"          # gruesse-aus-koeln
irl words notes.txt --json         # {"words": 120, ...}
irl clean copied.txt               # normalizes whitespace, removes zero-width chars
```

Every command reads a file path, literal text, or `-` for standard input.

## Tests

```bash
python -m unittest discover -s tests
```

## License

MIT
