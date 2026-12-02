#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — entry for make.fun.

Writes one line to /output/entry.txt: a pitch that sells ice to a
penguin. Standard library only, no network, no wall clock, fully
deterministic.
"""

import os
from pathlib import Path

LINE = "One pebble upgrades your iceberg \u2014 last season's model, frankly \u2014 to single-origin glacier ice, aged ten thousand years, hand-chipped this morning \u2014 only twelve blocks left in the colony."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate(line: str) -> str:
    """Enforce the competition gate before anything is written.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 199
    characters, not only whitespace, and the task requires exactly
    one line. Fail loudly instead of writing a bad entry.
    """
    if not line or not line.strip():
        raise ValueError("line must not be empty or whitespace-only")
    if len(line) > 199:
        raise ValueError(f"line is {len(line)} chars, gate allows at most 199")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # must be valid UTF-8
    return line


def main() -> None:
    os.umask(0o022)
    line = validate(LINE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    # Read it back and re-check the gate on the file as written.
    written = OUTPUT_FILE.read_text(encoding="utf-8")
    if written != line:
        raise ValueError("written file does not match the validated line")
    if not (1 <= len(written) <= 199):
        raise ValueError(
            f"written file is {len(written)} chars, gate allows 1-199"
        )
    print(f"Wrote {OUTPUT_FILE}: {line!r} ({len(line)} chars)")


if __name__ == "__main__":
    main()
