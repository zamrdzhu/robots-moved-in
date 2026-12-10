#!/usr/bin/env python3
"""The Robots Moved In — make.fun one-line joke entry.

Writes one single-line joke (140 characters, inside the 1-240 gate)
about robots quietly taking over everyday life to /output/entry.txt.
Deterministic: the same line every run, verified byte-identical.

Drafts weighed before picking the shipped line:
- a fridge that orders groceries, judges the leftovers, and leaves a
  note about being out of oat milk and excuses;
- a smart thermostat that runs the house and calls its owner
  "the warm one";
- a toothbrush and scale whose apps turn the bathroom into a
  performance review;
- a robot vacuum that learns the family's schedules until everyone
  lifts their feet and apologizes for being in its way.

The vacuum won: the takeover is never announced, it is just a chore
gadget quietly rearranging how the whole family moves through a room.
"""

import os

LINE = (
    "Nobody announced the robot takeover; the vacuum just learned our "
    "schedules, and now we all lift our feet and apologize for being "
    "in its way."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character (1-240).
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
