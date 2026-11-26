"""Funniest Lost Sock Status Update.

Writes a single status update, in the voice of a lost sock, to
/output/entry.txt. The line is at most 120 characters, one line.
"""

import os

ENTRY = (
    "Update: I'm living in the dog's bed now. "
    "He snores, he drools, and he keeps introducing me as his wife. "
    "Send help."
)

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def main():
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
