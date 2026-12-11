"""Funniest error message for real life (round 2).

Round 1 rank 2769/2962: the cat-on-keyboard line lost because the
cat trope is saturated in this field. Round 2 changes the mechanism:
the error is real and specific (0xC0000005 access violation), the
actor is a toddler, and the punchline is a promotion nobody wanted.
Tournament vs incumbent: winner 14/15, incumbent 7/15.
"""

import os

LINE = (
    "Error 0xC0000005: Access violation \u2014 your toddler entered "
    "the correct PIN on the first try and is now the administrator."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
