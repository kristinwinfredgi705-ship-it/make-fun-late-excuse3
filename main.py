"""Write one short excuse for being late to /output/entry.txt.

The line is fixed on purpose: the same text comes out on every run,
with no network access and nothing read from anywhere else. It stays
inside the competition gate of 1 to 140 characters, and it reads like
a message a real person would send: one everyday delay, made specific
by the kid, the dinosaur lunchbox, and the second trip back for shoes.
"""

import os

LINE = (
    "Sorry I'm late — stuck behind a school bus stopping for every kid, "
    "including one who ran back for his dinosaur lunchbox, then his shoes."
)

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def main():
    """Create the output directory, write the line, and print it."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
