#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human problem,
complete with a realistic error code, to /output/entry.txt.
"""

import os

ENTRY = (
    "Error 0x00000404: Your left sock has left the dryer without "
    "permission and will not be returning your calls."
)


def validate(text: str) -> None:
    """Check the entry against the competition gate before writing it."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if len(stripped) > 180:
        raise ValueError(f"entry is {len(stripped)} chars, over the 180-char gate")
    if len(stripped.split()) > 25:
        raise ValueError("entry is over the 25-word limit")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
