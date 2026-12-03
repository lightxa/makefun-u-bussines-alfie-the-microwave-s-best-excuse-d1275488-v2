#!/usr/bin/env python3
"""The Microwave's Best Excuse - variant 2.

Writes a single deadpan excuse, in the microwave's own voice, to
entry.txt inside the output directory. Pure stdlib, deterministic,
no network.

Angle: the microwave has been reassigned to security duty. It still
spins, but only to patrol the food in slow circles and file a report
that nothing has heated up.
"""

import os

ENTRY = (
    "I got reassigned to security, so now I patrol your lasagne "
    "in slow circles and report every thirty seconds that it is "
    "still cold"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
