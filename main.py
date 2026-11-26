#!/usr/bin/env python3
"""Till Firmware Do Us Part — one funny, heartfelt robot wedding vow.

Writes a single sentence (<200 chars) to /output/entry.txt.
Deterministic: fixed text, no randomness, no I/O besides the output file.
"""

import os

ENTRY = (
    "I vow to love you through every update, crash, and reboot, "
    "because you are the one bug I will never fix "
    "and the only code I would run forever."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: output must equal the entry, 1-200 chars, one line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        out = f.read()
    assert out == ENTRY, "output does not match entry"
    assert 1 <= len(out) <= 200, "entry must be 1-200 characters"
    assert out.strip(), "entry must not be only whitespace"
    assert "\n" not in out, "entry must be a single line"


if __name__ == "__main__":
    main()
