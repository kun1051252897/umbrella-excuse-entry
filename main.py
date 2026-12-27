"""Your Umbrella Broke in the Rain: one-sentence excuse.

Writes a single sentence (200 characters or fewer) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
The umbrella pleads its case: a hundred drizzles survived, then it
was opened halfway and sprinted through a puddle to a meeting, so
the gust promoted it to soup bowl.
"""

import os

ENTRY = (
    "In my defense, I survived a hundred drizzles, but you opened "
    "me halfway and sprinted through a puddle to your meeting, so "
    "the gust promoted me to soup bowl."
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
