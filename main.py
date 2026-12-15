#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The 5 A.M. Alarm Clock Text-Off — one-line entry for make.fun.

Writes the winning line to entry.txt in $MAKEFUN_OUTPUT_DIR (or /output).
"""

import os
from pathlib import Path

ENTRY = (
    "It's 5 a.m. I've screamed for you every day for years "
    "and somehow I'm the toxic one."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not ENTRY.endswith("."):
        raise ValueError("entry must end with a period")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    # Round-trip verification: read back exactly what was written.
    written = out_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("round-trip check failed: entry.txt does not match ENTRY")
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
