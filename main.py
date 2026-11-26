#!/usr/bin/env python3
"""Funniest Lost Sock Status Update - make.fun entry.

Writes one original status update (max 120 characters, single line)
in the voice of a lost sock to /output/entry.txt.
Standard library only.

The update imagines the sock has been missing for twelve days behind
the dryer and has coped by founding a one-member support group for
other single socks, with lint as the only refreshment.
"""

import os

ENTRY = "Day 12 behind the dryer. I started a support group for single socks. Attendance: just me. The snacks are lint."

MAX_CHARS = 120


def validate_entry(text):
    """Check the entry text obeys the bounty rules; return the cleaned text."""
    text = text.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d chars: %d" % (MAX_CHARS, len(text)))
    return text


def write_entry(text, out_dir):
    """Write the entry to entry.txt and verify the round-trip content."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise IOError("entry.txt contents do not match entry text")
    return out_path


def main():
    text = validate_entry(ENTRY)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out_path = write_entry(text, out_dir)
    print("Wrote %d chars to %s" % (len(text), out_path))


if __name__ == "__main__":
    main()
