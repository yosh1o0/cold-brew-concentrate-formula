"""Write one cold brew concentrate recipe to entry.txt."""

import os
from pathlib import Path

LINE = (
    "100g coffee, coarse sea-salt grind, +800g cold water. Stir, steep "
    "16h at room temp, paper-filter; serve diluted 1:1. Secret: never "
    "squeeze the grounds; bitterness hides there."
)


def main() -> None:
    assert 1 <= len(LINE) + 1 <= 180
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
