#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line — make.fun entry.

Writes one funny, realistic, wholesome prediction about ordinary
life in 2030 to /output/entry.txt (fallbacks: argv[1], ./entry.txt).
"""

import os
import sys

LINE = (
    "In 2030, my dog's collar will translate his barks, track his walks, "
    "and expose his three-year scam: breakfast at both neighbors' houses."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    if len(sys.argv) > 1:
        out = sys.argv[1]
    elif os.path.isdir("/output"):
        out = "/output/entry.txt"
    else:
        out = "./entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
