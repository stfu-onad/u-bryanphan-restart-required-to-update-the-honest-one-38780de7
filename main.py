"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart popup line: the update that waited
until the worst possible moment, 40 unsaved tabs deep.
"""

import os

LINE = (
    "Restart required to install updates \u2014 we waited until you had "
    "40 unsaved tabs and one document you swore you'd save, then chose "
    "now. See you in 20 minutes. Maybe."
)


def main():
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
