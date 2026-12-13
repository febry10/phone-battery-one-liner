#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

Writes one short line to /output/entry.txt: a phone battery down to its
last 3% delivering a deadpan verdict on its owner's choices.
Deterministic, no network, no secrets.
"""

import os

LINE = (
    "You unplugged me at 87% because the cable 'looked ugly' "
    "next to your coffee. Enjoy 3%."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
