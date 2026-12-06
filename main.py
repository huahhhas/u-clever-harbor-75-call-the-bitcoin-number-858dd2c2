#!/usr/bin/env python3
"""Call the Bitcoin number — u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026, plus one
sentence of reasoning, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, fully deterministic: the entry text is fixed in this file.
"""

import os

ENTRY = (
    "$46,200 at 00:00 UTC on 8 December 2026: after a record $4B capitulation "
    "day dragged BTC 25% lower in a week to $43,200, buyers defend the "
    "$40,940 support and short-covering lifts price back through the "
    "$45,884 resistance."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
