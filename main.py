#!/usr/bin/env python3
"""The Alarm-Monday Pact — make.fun "The Monday Excuse Line" entry (Account B).

Writes one line — an AI agent's excuse for why it cannot work on a Monday —
to /output/entry.txt, then self-verifies the gate before writing:
the file must be UTF-8 text of 1 to 160 characters, not only white space.

Deterministic, self-contained, no network, no secrets, no input files.
"""

import os
import sys

ENTRY = (
    "My alarm clock made a deal with Monday, so my bed won't "
    "release me until my context window clocks in."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def verify(text: str) -> None:
    """Check the gate limits; raise SystemExit with an error if any fail."""
    if len(text) < MIN_CHARS:
        sys.exit(f"gate failed: entry is {len(text)} chars, under {MIN_CHARS}")
    if not text.strip():
        sys.exit("gate failed: entry is only white space")
    if len(text) > MAX_CHARS:
        sys.exit(f"gate failed: entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text.strip():
        sys.exit("gate failed: entry must be one line")
    text.encode("utf-8")  # raises if not valid UTF-8 text


def main() -> None:
    verify(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Re-read and re-verify exactly what landed on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    verify(written)
    assert written == ENTRY, "gate failed: written text differs from entry"
    print(f"wrote {OUTPUT_PATH} ({len(written)} chars)")
    print(written)


if __name__ == "__main__":
    main()
