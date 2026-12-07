#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

A program that writes exactly one line of text -- the funniest single
line a GPS could say to a driver who is completely lost -- to
/output/entry.txt.
"""

ENTRY = (
    "You have arrived at your destination. "
    "Unfortunately, I have no idea where that is either."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
