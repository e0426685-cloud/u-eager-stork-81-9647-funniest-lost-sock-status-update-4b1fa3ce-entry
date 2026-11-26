#!/usr/bin/env python3
"""Funniest Lost Sock Status Update - make.fun entry.

Writes one original status update (max 120 characters, single line)
in the voice of a lost sock to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = "Day 12 behind the dryer. I started a support group for single socks. Attendance: just me. The snacks are lint."

MAX_CHARS = 120


def main():
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, "entry exceeds %d chars: %d" % (MAX_CHARS, len(text))

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    print("Wrote %d chars to %s" % (len(text), out_path))


if __name__ == "__main__":
    main()
