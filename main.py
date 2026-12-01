"""Last words from a phone at 1% battery."""

import os

LAST_WORDS = "1% left. Just know I died the way I lived: overheating in your pocket while you ignored me."
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LAST_WORDS + "\n")
    print(LAST_WORDS)


if __name__ == "__main__":
    main()
