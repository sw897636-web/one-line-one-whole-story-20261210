"""One Line, One Whole Story — make.fun bounty entry.

Writes a single line holding a complete tiny story to entry.txt
in the output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

STORY = (
    "It took me six months to learn my wife's favorite song, "
    "and she sat through the whole thing with her coat still on, "
    "and at the last note she said, 'I wrote it for someone else.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
