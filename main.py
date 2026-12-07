#!/usr/bin/env python3
"""Entry for The 2027 Chaos Forecast Open.

Writes one forecast line (at most 140 characters) to /output/entry.txt.
The line is a single concrete scene: a neighbourhood bakery, an empty
flour shelf, and a sign whose promise keeps slipping week after week.
"""

from pathlib import Path

MAX_CHARS = 140

ENTRY = (
    "March 2027: the corner bakery tapes a sign to its empty flour shelf "
    "\u2014 'Back Tuesday' \u2014 and it has read 'Back Tuesday' since January."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-140"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    # Round-trip check: what the judge reads must be exactly this line.
    assert out.read_text(encoding="utf-8").strip() == text


if __name__ == "__main__":
    main()
