"""Your Umbrella Broke in the Rain: one-sentence excuse.

Writes a single sentence (200 characters or fewer) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
The umbrella, flipped inside out by a gust, insists it resigned.
"""

import os

ENTRY = (
    "I didn't quit in that storm; the gust flipped me inside out, "
    "filled me like a soup bowl, and after a hundred drizzles I "
    "finally took the hint and resigned."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
