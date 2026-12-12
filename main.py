"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line to /output/entry.txt.
"""

import os

ENTRY = (
    "Next bathroom break, I restart and restore 39 of your 40 unsaved "
    "tabs — every one except the 2011 forum post that fixed it. "
    "[Restart now] [Hold it in]"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
