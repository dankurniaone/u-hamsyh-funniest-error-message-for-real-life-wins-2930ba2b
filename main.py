import os

LINE = (
    "Error 451: Unavailable for legal reasons — after Tuesday's third "
    "missed watering, the houseplant has retained counsel."
)


def main():
    assert 1 <= len(LINE) <= 180 and LINE.strip()
    assert len(LINE.split()) <= 25 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
