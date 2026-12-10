"""Error message entry: the cat outranks you now.

Writes one error message (one sentence, 19 words, 111 chars) to
/output/entry.txt or MAKEFUN_OUTPUT_DIR.

Mechanism: a real STATUS_ACCESS_VIOLATION code (0xC0000005) frames an
everyday scene, then the punchline reverses the power: the cat that
blocked the meeting now outranks its owner.
"""

import os

LINE = "Error 0xC0000005: Access violation. Your cat sat on your keyboard during the 9 AM standup and now outranks you."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
