#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes - one-line changelog entry.

Writes a single patch-note line for Planet Earth v2.0 to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to $MAKEFUN_OUTPUT,
then /output/entry.txt). Python 3 stdlib only, no network.
"""

import os

ENTRY = (
    "Fixed: the Moon no longer drifts 3.8 cm farther away each year. "
    "It has been placed on a performance improvement plan."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT"
    )
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
