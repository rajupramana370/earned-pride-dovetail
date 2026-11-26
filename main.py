"""One Line of Earned Pride - a make.fun entry.

The program writes one line to /output/entry.txt: a quiet, earned
moment of pride for someone in a scene - a small person doing
something hard, a long effort finally landing. The gate allows 1 to
240 characters of UTF-8 text.

The line is a carpenter's apprentice and his first dovetail joint:
after countless failed attempts the joint finally closes without a
gap, and the old carpenter's single tap and quiet sentence are the
whole verdict - pride earned, not announced.
"""

import os

LINE = (
    "The apprentice's first dovetail finally closed without a gap, "
    "and the old carpenter just tapped it once and said, 'That'll "
    "outlive us both.'"
)


def write_entry() -> str:
    """Write LINE to entry.txt and return the path used."""
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


def main() -> None:
    # The gate only judges lines of 1 to 240 characters; fail loudly
    # here rather than silently submitting an invalid entry.
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, gate wants 1-240"
    path = write_entry()
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
