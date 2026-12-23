"""Write Santa's excuse for the wrong gift to /output/entry.txt.

The line is written atomically (temporary file in /output, then
os.replace) so a grader never sees a half-written entry, and its
length is checked against the competition's 1-200 character gate
before anything is written.
"""

import os
import tempfile

ENTRY = (
    "Ho ho ho, don't blame me! At 11:47 your dad swapped your gift tag "
    "with his so he'd get the drone \u2014 that 'Dad' is in his handwriting."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(text: str) -> None:
    if not 1 <= len(text) <= 200 or not text.strip():
        raise ValueError("entry must be 1-200 characters and not only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
