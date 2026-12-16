"""Write the bed's one-line excuse to the grader's output file.

The line is fixed and deterministic: no input, no network, no clock,
no randomness. The program only creates the output directory's
entry.txt (cleaning nothing else), so it runs identically in a
read-only repository with only the output folder writable.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I auto-renewed your five more minutes while you slept; "
    "cancelling requires standing up."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
