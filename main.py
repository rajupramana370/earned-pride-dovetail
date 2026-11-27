"""One Line of Earned Pride - a make.fun entry by @raju-pramana.

The whole entry is a single line written to /output/entry.txt. The
competition asks for a quiet, earned moment of pride: a concrete
scene, a real person, a long effort finally landing - and the line
must be 1 to 240 characters long.

The scene here is a carpenter's workshop. An apprentice has ruined
board after board learning the dovetail, the corner joint that only
holds when both halves are cut true. This morning the joint closed
without a gap for the first time. The old carpenter does not make a
speech. He taps the joint once and says the one sentence that tells
the boy the work will outlive both of them. That restraint is the
pride: earned over months, announced in eleven words.

Why this line works as a single read: the effort is visible (first
dovetail, after all the failed ones), the judge in the scene is the
person whose verdict actually matters, and the praise is measured
in the work's lifespan, not in compliments.
"""

import os

LINE = (
    "The apprentice's first dovetail finally closed without a gap, "
    "and the old carpenter just tapped it once and said, 'That'll "
    "outlive us both.'"
)

MIN_CHARS = 1
MAX_CHARS = 240
OUTPUT_DIRS = ("/output", "output")


def check_line(line: str) -> None:
    """Refuse to write a line the gate would reject anyway."""
    if line != line.strip() or "\n" in line:
        raise SystemExit("line must be a single line without padding")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"line is {len(line)} chars; gate wants {MIN_CHARS}-{MAX_CHARS}"
        )


def write_entry(line: str) -> str:
    """Write the line to entry.txt in the first writable output dir."""
    for base in OUTPUT_DIRS:
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


def main() -> None:
    check_line(LINE)
    path = write_entry(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
