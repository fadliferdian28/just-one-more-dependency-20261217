"""Just One More Dependency: one-line excuse entry.

Writes the single judged line to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output), directly at its final path.
"""

import os

LINE = (
    "I can't trust my own three lines of code; I need a stranger's "
    "three lines and their 700 transitive strangers."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
