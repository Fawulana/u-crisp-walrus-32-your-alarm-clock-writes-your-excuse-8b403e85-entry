#!/usr/bin/env python3
"""Write the alarm clock's excuse note to /output/entry.txt."""

import os
import sys

LINE = (
    "My fault he's late \u2014 I rang at 7:00, he slapped my snooze button nine times, "
    "I mistook the rhythm for applause, took a bow, and let him sleep."
)


def write_to(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main():
    try:
        write_to("/output/entry.txt")
    except OSError:
        try:
            write_to(os.path.join("output", "entry.txt"))
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
