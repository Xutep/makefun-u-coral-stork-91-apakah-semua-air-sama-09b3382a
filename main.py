#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line answer writer.

Writes a single line of Indonesian text answering whether all water
is the same, and why, to /output/entry.txt.

Deterministic, standard library only. No network, no randomness.
"""

from pathlib import Path

LINE = "Tidak \u2014 air mata asin, air zamzam mustajab, air got bikin muntah: H\u2082O-nya sama, nasibnya beda."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("answer must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
