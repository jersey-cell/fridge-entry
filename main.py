"""Write the one-line fridge complaint entry to /output/entry.txt."""

import os

ENTRY = (
    "Since May I have chilled your running shoes, one onion, and Sari's "
    "wedding cake; at 2:14 a.m. you ate the tiny bride, left the groom "
    "facing my light, and called it cardio: witnessed."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
