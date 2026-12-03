"""The Microwave's Best Excuse: a one-line excuse from a microwave
that stopped heating but keeps spinning."""

import os

EXCUSE = (
    "I got reassigned to security, so now I patrol your lasagne "
    "in slow circles and report every thirty seconds that it is "
    "still cold"
)


def write_entry(out_dir):
    if not 1 <= len(EXCUSE) <= 280:
        raise ValueError("entry must be 1-280 characters")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
