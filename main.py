#!/usr/bin/env python3
"""Write the one-line Wi-Fi excuse entry for the make.fun bounty.

The entry is the router speaking in its own voice: a DHCP lease expired,
an eviction notice went up on the blinking amber light, and all five
signal bars were repossessed mid-boss-fight.
"""

import os
from pathlib import Path

ENTRY = (
    "Your DHCP lease expired at 9:41, I posted the eviction notice on my "
    "blinking amber light, and repossessed all five signal bars "
    "mid-boss-fight."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "read-back does not match the entry"
    assert "\n" not in written and "\r" not in written, (
        "entry must be a single line"
    )
    assert written.strip() == written, "entry has edge whitespace"
    assert MIN_CHARS <= len(written) <= MAX_CHARS, (
        f"entry is {len(written)} characters, outside "
        f"{MIN_CHARS}-{MAX_CHARS}"
    )
    print(f"entry.txt written: {len(written)} characters")


if __name__ == "__main__":
    main()
