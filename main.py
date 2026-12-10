#!/usr/bin/env python3
"""Entry for make.fun's "Phone Dies at 1%: One-Line Joke Contest" bounty."""
import os

ENTRY = (
    "At 1%, my phone becomes an honest friend: it shows me exactly who I "
    "would text if I had ten seconds and no dignity left."
)
LIMIT = 199


def main():
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= LIMIT, len(ENTRY)
    assert "1%" in ENTRY and "phone" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
