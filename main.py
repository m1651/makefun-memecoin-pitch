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

# A pitch is one sentence, so it must end with sentence-ending punctuation.
SENTENCE_ENDINGS = (".", "!", "?")


def build_pitch() -> str:
    """Assemble the entry line from the coin's name and its promise."""
    return PITCH.strip()


def validate_pitch(text: str) -> None:
    """Check the pitch actually pitches this coin in one sentence.

    The gate alone (length and non-whitespace) would pass a line that
    never names the coin, so enforce the pitch's own requirements here:
    it must name the coin, carry its ticker, and end with sentence-ending
    punctuation, otherwise the entry would go before the judge as a
    generic line that belongs to no coin at all.
    """
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if COIN_NAME not in text:
        raise SystemExit(f"entry does not name the coin {COIN_NAME!r}")
    if f"${TICKER}" not in text:
        raise SystemExit(f"entry does not carry the ticker ${TICKER!r}")
    if not text.endswith(SENTENCE_ENDINGS):
        raise SystemExit(
            "entry does not end with sentence-ending punctuation "
            f"({', '.join(SENTENCE_ENDINGS)}): {text[-20:]!r}"
        )
    if len(text.encode("utf-8")) > 160 or len(text) > 160:
        raise SystemExit(f"entry too long: {len(text)} characters")


def main() -> None:
    text = build_pitch()
    validate_pitch(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
