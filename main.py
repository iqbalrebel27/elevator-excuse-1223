#!/usr/bin/env python3
"""Mr. Cho's Left Shoe — a one-line excuse, told by the elevator.

Mr. Cho wedges the doors with his left shoe every single day. Today
the elevator kept the shoe, stopped between 8 and 9, and opened
negotiations. His wife has just offered the right one.

Running this file writes that excuse, as exactly one line, to
entry.txt wherever the grader looks for it. Standard library only,
no network, same output every run.
"""

import os

# The whole entry: one line, first-person elevator, 123 characters.
EXCUSE = (
    "We're between 8 and 9: Mr. Cho wedges my doors with his left "
    "shoe daily, so I kept it; his wife just offered the right one."
)

# Shorter stand-in, used only if the line above ever breaks the gate.
STAND_IN = "We're between 8 and 9 because I kept Mr. Cho's left shoe."


def destinations():
    """Every entry.txt location worth trying, most official first."""
    places = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        places.append(os.path.join(output_dir, "entry.txt"))
    places.append("/output/entry.txt")
    places.append(os.path.join("output", "entry.txt"))
    places.append("entry.txt")
    # Drop duplicates (e.g. output dir == ".") without reordering.
    return list(dict.fromkeys(os.path.normpath(p) for p in places))


def checked(line):
    """Enforce the bounty format: a single line of 1-160 characters,
    no wrapping quotes, no title, nothing after it."""
    flat = " ".join(line.split())
    if 1 <= len(flat) <= 160 and not flat.startswith(('"', "'")):
        return flat
    return STAND_IN


def main():
    line = checked(EXCUSE)
    for place in destinations():
        try:
            folder = os.path.dirname(place)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(place, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
        except OSError:
            continue  # unwritable spot; the next destination may work
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
