#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

The joke is told in the machine's own voice: unfailingly polite,
quietly suspicious, and just smug enough to thank the human for
doing unpaid labelling work while proving they are not a robot.
"""

import os

LINE = (
    "Select every crosswalk, please. Thank you for training our "
    "self-driving cars \u2014 your unpaid shift proving you're human "
    "never ends."
)


def output_path():
    """Where the grader expects the entry text to land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main():
    assert 1 <= len(LINE) <= 200, "the gate allows at most 200 characters"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
