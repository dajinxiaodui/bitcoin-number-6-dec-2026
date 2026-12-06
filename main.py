#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call to /output/entry.txt: a definite price
for 00:00 UTC on 8 December 2026, followed by one sentence of reasoning.

No network, no input files, no randomness: the call is fixed at build
time and the program only assembles and writes it, so every run
produces byte-identical output.
"""

from pathlib import Path

# The call: the Bitcoin price at 00:00 UTC on 8 December 2026.
PRICE_USD = 44_800
TARGET = "00:00 UTC on 8 December 2026"

# The reasoning, in one sentence. Anchors, as the market stood on
# 6 December 2026 with Bitcoin trading near $43,200:
#   - Bitcoin had fallen about 28% over the previous seven days;
#   - the sell-off bottomed intraday near $40,800;
#   - the 4 December daily close was $45,500, the nearest overhead level.
# The call sits between spot and that resistance: a partial rebound,
# not a full reclaim, which is what the capped-recovery story supports.
REASON = (
    "After a 28% weekly slide to a $40,800 low, dip buyers and "
    "short-covering lift price back toward the $45,500 4 December close, "
    "but thin weekend volume caps the rebound just short of it."
)

ENTRY = f"Bitcoin: ${PRICE_USD:,} at {TARGET}. {REASON}"


def main() -> None:
    text = ENTRY.strip()
    # The kit's gate: /output/entry.txt must be UTF-8 text of 1-280
    # characters, not only white space.
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, gate allows 1-280")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
