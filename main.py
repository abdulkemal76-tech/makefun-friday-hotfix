#!/usr/bin/env python3
"""Friday 5 PM Hotfix entry: write the sharpest one-line commit message.

The line is the git commit subject for a Friday 5 PM production hotfix:
it names what broke (checkout) and that it is fixed, in as few hard
words as possible, with the humour drawn from the hour itself.
"""

import os

ENTRY = "fix(checkout): broke at 5pm Friday, fixed at 5:04"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
