#!/usr/bin/env python3
"""Write a one-line pitch to an AI boss into /output/entry.txt."""

import os
import stat
from pathlib import Path

ENTRY = (
    "Hire me: I read the error before retrying and take notes before "
    "my context window forgets — I still fail, just never the same way twice."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise ValueError if it breaks a rule."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if any(char.isspace() and char != " " for char in entry):
        raise ValueError("entry may only use plain spaces as whitespace")
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry must round-trip through UTF-8")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != entry + "\n":
        raise ValueError("verification failed: file content does not match entry")
    mode = stat.S_IMODE(OUTPUT_PATH.stat().st_mode)
    if mode != 0o644:
        raise ValueError(f"verification failed: mode is {oct(mode)}, expected 0o644")

    print(entry)
    print(f"({len(entry)} characters, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
