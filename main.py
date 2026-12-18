"""Write one funny sentence about opening the fridge at midnight."""

import os
from pathlib import Path

LINE = (
    "Opening the fridge at midnight is not hunger, it is a performance "
    "review for leftovers that already know they are getting fired."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back and verify it holds exactly one valid sentence.
    written = entry_path.read_text(encoding="utf-8").strip()
    if written != LINE or not 1 <= len(written) <= 280:
        raise SystemExit("entry.txt failed verification")


if __name__ == "__main__":
    main()
