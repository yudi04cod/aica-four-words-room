#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one regretted out-loud line (one sentence of context, then the
quoted line of direct speech) to /output/entry.txt.
"""

import os

ENTRY = (
    "I'd just finished presenting to the whole team.\n"
    '"Well, that went great \u2014 did anyone else notice I just made all of that up?"'
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 140 characters, not only
    # whitespace, so refuse to write anything outside that range.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
