"""Entry for make.fun: One sentence that makes a stranger smile.

Writes a single original sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), as UTF-8 text with no trailing newline.
Standard library only, no network.
"""

import os
import stat

SENTENCE = (
    "Somewhere out there, a stranger is having a better day just "
    "because someone like you exists in the world \u2014 and today, "
    "that stranger is me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = SENTENCE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(SENTENCE)
    print(f"characters: {len(SENTENCE)}")


if __name__ == "__main__":
    main()
