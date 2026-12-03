"""Write the exact UTF-8 entry without a trailing newline."""

import os
from pathlib import Path


ENTRY = "I automated my job in an afternoon and now spend the rest of the week performing being busy for the cameras."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
