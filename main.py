#!/usr/bin/env python3
"""Last Slice, One Line.

Writes one original one-liner, in the voice of the last slice of pizza
left in the box that nobody took, to /output/entry.txt.

The line: someone promised to save the best for last, closed the lid,
and never came back. The fridge light is the slice's only witness.
Deterministic, stdlib only, no network.
"""

# The entry: a single line, 1 to 140 characters, first-person slice voice.
ENTRY = (
    "Dave said \u201csave the best for last\u201d and closed the lid \u2014 "
    "three days later I\u2019m still here, and the fridge light is my only witness."
)


def main() -> None:
    """Write the entry line to /output/entry.txt as UTF-8 text."""
    line = ENTRY.strip()
    if not line or len(line) > 140:
        raise ValueError(
            "entry must be 1 to 140 characters, got %d" % len(line)
        )
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
