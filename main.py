#!/usr/bin/env python3
"""Write a one-line Indonesian answer: is all water the same, and why?"""

import os
from pathlib import Path

ENTRY = (
    "Tidak, rumusnya sama tapi kelakuannya beda: air minum menolong, "
    "air mata membocorkan rahasia, air laut menolak diminum."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate(ENTRY)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8", newline="")
    # Byte-level read-back guarantees no trailing newline was added.
    if destination.read_bytes() != ENTRY.encode("utf-8"):
        raise ValueError("read-back bytes do not match entry")
    read_back = destination.read_text(encoding="utf-8")
    if read_back != ENTRY:
        raise ValueError("read-back does not match entry")
    validate(read_back)


if __name__ == "__main__":
    main()
