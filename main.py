"""Office Artifacts: The One-Line Placard Contest.

Writes a single museum-placard line (at most 180 characters) for an
ordinary office object treated as an ancient artifact, to
/output/entry.txt. Deterministic: the same line every run.
"""

import os

LINE = (
    "Microwave oven, enamelled steel, c. 2004. Shrine of reheating; "
    "supplicants offered cold lunches and received them, lukewarm, "
    "from the god within. Gift of the night shift."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
