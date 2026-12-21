"""Express in Velvet — Santa's late delivery excuse for make.fun.

Santa at the door, parcel in hand: the whole planet in one night,
in velvet, counts as express. Writes the excuse to entry.txt.
"""

import os

# The excuse itself: 95 characters, inside the 1-140 character gate.
TEXT = "Late? This is express delivery for a man covering every house on Earth in one night, in velvet."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
