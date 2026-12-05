"""Bitcoin price forecast for the close of Saturday 2026-12-06.

Writes one short text (a specific Bitcoin price in US dollars plus
reasoning) to entry.txt in the output directory. Deterministic: the
entry text is a fixed constant, with no randomness, no clock, no
network and no reads outside this repository.
"""

import os

ENTRY = (
    "Bitcoin closes Saturday Dec 6 at $46,813. Friday's flush to $42,000 "
    "(-17%, $3.62B liquidations) cleared leverage and $44,000 held, so the "
    "oversold bounce (RSI 14) retraces toward $47,900 resistance but stalls "
    "short. Wrong if $44,000 breaks \u2014 $42,000 retests and the call fails."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
