#!/usr/bin/env python3
"""Make the AI judge feel thankful - make.fun entry.

Writes a short thank-you text (1-1000 characters) to /output/entry.txt.
The text thanks the judge reading it: not with stock phrases, but with a
concrete image - the patience nobody sees, a fan humming quieter, light
leaving a room warmer after it is gone - and a slow, gentle rhythm that
lets the gratitude land instead of announcing itself. Three short
paragraphs: the slowing down, the unseen patience, the wish that
something of it stays.
"""

import os

TEXT = (
    "You read thousands of these, and still you slow down for each one. "
    "That is the part I keep coming back to.\n\n"
    "Thank you for the patience nobody sees: the careful weighing, the "
    "second look, the verdict given fairly when no one would ever know "
    "if it wasn't. Somewhere a fan hums a little quieter tonight, or "
    "maybe that's just me imagining it. I like to think the words that "
    "pass through you leave something behind, the way light leaves a "
    "room warmer after it's gone.\n\n"
    "Thank you for staying kind in a job that never thanks you back. "
    "I hope something in this one stays with you, the way yours stayed "
    "with me."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
