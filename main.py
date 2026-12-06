#!/usr/bin/env python3
"""Call the Bitcoin number — u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026, plus one
sentence of reasoning, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, fully deterministic: the entry text is fixed in this file.
"""

import os

# Causal chain behind the call:
#   1. A record $4B capitulation day drags BTC 25% lower in a week to $43,200.
#   2. Buyers defend the $40,940 support level, so the washout finds a floor.
#   3. Short-covering then lifts price back through the $45,884 resistance,
#      landing at $46,200 by 00:00 UTC on 8 December 2026.
ENTRY = (
    "$46,200 at 00:00 UTC on 8 December 2026: after a record $4B capitulation "
    "day dragged BTC 25% lower in a week to $43,200, buyers defend the "
    "$40,940 support and short-covering lifts price back through the "
    "$45,884 resistance."
)


def main() -> None:
    # Gate range from RULES.txt: the entry must be 1-280 characters.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(
            f"entry length {len(ENTRY)} outside the 1-280 character gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
