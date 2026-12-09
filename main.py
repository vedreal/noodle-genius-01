#!/usr/bin/env python3
"""Write the winning instant-noodle upgrade line to /output/entry.txt.

The line was chosen by scoring 8 candidates against the judge rubric
(deliciousness, practicality, vivid detail, single-best focus) in
CANDIDATES.md. It is a single sentence, well under the 180-character gate.
"""

import os

ENTRY = (
    "Crack in a jammy soft-boiled egg and let its golden yolk spill into "
    "the steaming broth, the one move that turns cheap noodles into silky, "
    "ramen-shop ramen."
)

MAX_CHARS = 180


def main() -> None:
    text = ENTRY.strip()
    # The gate is 1 to 180 UTF-8 characters, not only whitespace.
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    # Write with a trailing newline stripped: the entry is exactly one line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
