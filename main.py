#!/usr/bin/env python3
"""One-line alarm clock review, written half awake."""

import os

LINE = (
    "Five stars: it wakes me like the house is on fire, "
    "then rents me nine minutes to ignore the flames."
)


def main() -> None:
    # The gate wants a single line of 1-140 characters; fail loudly
    # here rather than handing the judge a dud.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
