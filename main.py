"""A Dog's One-Line Yelp Review -- make.fun entry.

Writes one short, funny Yelp review, written by a dog about the
vacuum cleaner, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only.
"""

import os

ENTRY = (
    "1 star: the vacuum ate my crumbs, stole my favorite smell, "
    "and left nothing to sniff, but I barked at it for an hour, "
    "so 5 stars for the workout."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
