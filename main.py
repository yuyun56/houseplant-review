#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Houseplant's One-Line Review of You.

Writes a single-line review, in the voice of the houseplant, to
/output/entry.txt (falling back to output/entry.txt when the absolute
path is not writable). The gate requires UTF-8 text of 1-199 characters,
not only whitespace, on one line.
"""

import os

ENTRY = (
    "Two stars. He waters me when he remembers, calls it 'self-care "
    "Sunday,' and rotated me exactly once, in March \u2014 so half of me "
    "now leans toward a window he never opens."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the competition gate: 1-199 chars, one line, not blank.

    Also rejects control characters other than the line ending checks
    below, so the entry is clean UTF-8 prose the scorer can read as-is.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to a local output/ dir."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(preferred, "a", encoding="utf-8"):
            pass
        return preferred
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Re-read the file and re-validate what actually landed on disk.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    assert written == ENTRY, "written entry differs from ENTRY"
    print(f"wrote {len(ENTRY)} chars to {path} (verified)")


if __name__ == "__main__":
    main()
