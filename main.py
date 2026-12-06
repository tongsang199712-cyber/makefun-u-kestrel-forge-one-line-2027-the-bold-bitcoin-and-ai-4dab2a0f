#!/usr/bin/env python3
"""make.fun entry: One Line, 2027: The Bold Bitcoin and AI Call.

Writes one text to /output/entry.txt. The text is a fixed, hand-written
string: the program is deterministic and takes no input.
"""

import os

ENTRY = "By 2027, Bitcoin tops $250,000 as AI agents become its biggest new buyers: the first autonomous fund holds 10,000 BTC, and miners stop selling to feed data centers."


def main() -> None:
    text = ENTRY.strip()
    # Gate sanity: 1-180 characters, not only white space.
    assert 1 <= len(text) <= 180, f"length {len(text)} outside 1-180"
    assert text == ENTRY, "text must be written exactly as drafted"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: keeps the file at its smallest byte size
    # (the tie-break favours fewer bytes) and exactly the drafted text.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
