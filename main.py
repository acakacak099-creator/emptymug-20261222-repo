#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single text message from an empty desk mug begging its
owner for an afternoon refill to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

ENTRY = (
    "3 PM. Empty since the 10 AM standup, holding nothing but your "
    "optimism and a coffee ring. Refill me, or I'm dating the water "
    "bottle now. She hydrates."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
