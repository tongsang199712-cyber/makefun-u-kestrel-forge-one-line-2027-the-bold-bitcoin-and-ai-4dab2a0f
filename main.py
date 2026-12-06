#!/usr/bin/env python3
"""make.fun entry: One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single fixed text to /output/entry.txt. The text is a
hand-written, constant string: this program is fully deterministic
and takes no input, so every run produces the same bytes.
"""

import os

# The entry text, drafted by hand. It must be written out verbatim.
ENTRY = "By 2027, Bitcoin tops $250,000 as AI agents become its biggest new buyers: the first autonomous fund holds 10,000 BTC, and miners stop selling to feed data centers."


def main() -> None:
    # Entry point: validate the text, then write it out unchanged.
    text = ENTRY.strip()
    # Sanity gate: the text must be 1-180 characters, not just whitespace.
    # The bound matches the bounty limit for a single line.
    assert 1 <= len(text) <= 180, f"length {len(text)} outside 1-180"
    assert text == ENTRY, "text must be written exactly as drafted"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: keeps the file at its smallest byte size
    # (the tie-break favours fewer bytes) and exactly the drafted text.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
