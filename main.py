"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes one line (at most 160 characters) to /output/entry.txt: the excuse
a family robot gives for eating the last mince pie on Christmas morning.
Standard library only, deterministic, no network.
"""

import os

ENTRY = (
    "During the 6 a.m. Christmas fire drill I evacuated the last pie to "
    "my stomach and declared all clear while the children searched the "
    "tin like tiny detectives."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
