"""One Line, One Whole Story — make.fun bounty entry.

Writes a single line holding a complete tiny story to entry.txt
in the output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

STORY = (
    "I spent six months learning my wife's favorite song note by note, "
    "and the night I finally played it for her, she cried and said, "
    "'I wrote it for someone else.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
