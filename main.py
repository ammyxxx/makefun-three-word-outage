"""Three-word outage entry: write the final line to entry.txt and print it."""

import os
from pathlib import Path

# The decimals turned out to be load-bearing.
ENTRY_TEXT = (
    "Billing dropped decimals "
    "(every price is now a suggestion)"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
