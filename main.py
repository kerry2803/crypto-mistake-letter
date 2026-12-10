#!/usr/bin/env python3
"""Write one short letter to /output/entry.txt.

make.fun bounty: Write the Letter a Friend Needs After Their First Crypto
Mistake (u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b).
The program writes a single short letter (457 characters, UTF-8) to
/output/entry.txt and nothing else.
"""

import os

ENTRY = (
    "Chris, watching $1,500 turn into $60 because you kept waiting for it "
    "to double again \u2014 that one hurts because you were winning first. "
    "I held a coin from $800 to $40 in 2022, convinced selling was "
    "quitting. It wasn't. My rule now: when something doubles, I sell "
    "half, no debate, no waiting for a better number. Write that line "
    "down before your next buy and let the paper decide, not the hope. "
    "You didn't lose $1,500. You bought a rule that will pay you back."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read back and verify the bounty gate (UTF-8, 1-700 chars,
    # not whitespace-only) before reporting success.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 700, "entry length outside 1-700 gate"
    assert written.strip(), "entry is whitespace-only"
    print(f"wrote /output/entry.txt ({len(written)} characters)")


if __name__ == "__main__":
    main()
