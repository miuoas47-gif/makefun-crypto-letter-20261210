"""Write a short letter to my future self about one crypto lesson.

No arguments. Writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold at 2 a.m. because the chart was falling "
    "and the whole timeline was panicking? You locked in the loss, then "
    "watched it climb back by morning \u2014 and the sting wasn't the money, "
    "it was realising you'd let strangers' fear spend yours.\n"
    "\n"
    "So hold this: never trade at 2 a.m. Sleep first. Your plan was written "
    "on a calm day for a reason.\n"
    "\n"
    "Love, past you\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
