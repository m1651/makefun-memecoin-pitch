#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

The invented coin is OutOfOffice ($OOO): the office's most reliable
employee, a coin that is never available, never replies, and still gets
promoted every year. The program composes the pitch from its parts,
checks it against the gate (1 to 160 UTF-8 characters, not only
whitespace), and writes it to /output/entry.txt.
"""

import os

COIN_NAME = "OutOfOffice"
TICKER = "OOO"

# One sentence, straight face: the coin takes itself completely seriously.
PITCH = (
    f"{COIN_NAME} (${TICKER}): the coin that is never available, "
    "never replies, and still gets promoted every year."
)


def build_pitch() -> str:
    """Assemble the entry line from the coin's name and its promise."""
    return PITCH.strip()


def main() -> None:
    text = build_pitch()
    if not text:
        raise SystemExit("entry is empty")
    if len(text.encode("utf-8")) > 160 or len(text) > 160:
        raise SystemExit(f"entry too long: {len(text)} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
