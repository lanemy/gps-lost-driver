#!/usr/bin/env python3
"""Entry for make.fun bounty
'The GPS Has No Idea Where You Are'.

Writes exactly one joke line (133 chars) — a single line of
dialogue in the voice of a GPS unit speaking to a driver who
is completely lost — to /output/entry.txt. No network access
needed. Deterministic.
"""

LINE = (
    "You have arrived at your destination: a field. I have no "
    "idea whose field this is, but the cows seem friendly, so "
    "let's call it home."
)

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
