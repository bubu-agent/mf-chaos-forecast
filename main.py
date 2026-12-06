#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — MakeFun entry.

Writes one line (<=140 characters) forecasting how chaotic the 2027
economic crisis will be to /output/entry.txt.

The line is fixed at build time: no network, no clock, no randomness,
so the graded run reproduces it byte for byte.
"""

import os

ENTRY = (
    "March 2027: bread $9 a loaf, mortgage rates at 11%, and a laid-off "
    "coder sells his GPU on the curb shouting, 'Cash only, no crypto!'"
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Guard: verify the written file round-trips exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        raise ValueError("written entry does not match the forecast line")


if __name__ == "__main__":
    main()
