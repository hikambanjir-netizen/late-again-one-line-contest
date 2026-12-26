#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest entry.

Writes one funny excuse for being late to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). Pure stdlib.
"""

import os

LINE = (
    "Sorry — I left on time, but my landlord was fixing the gate "
    "and gave me a tour of a leak I now emotionally own."
)


def check_line(line):
    """Enforce the contest gate: 1-160 chars, one line, not blank."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be whitespace-only")


def write_entry():
    check_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
