"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line, in a house cat's voice,
to entry.txt inside the output directory provided by the harness.
"""

import os
from pathlib import Path

ENTRY = (
    "Please accept my resignation in lieu of an exit interview: "
    "nine years you called 'pspsps,' I never answered, "
    "and you never stopped."
)


def main() -> None:
    # Gate guard: one line, at most 25 words, 1-200 characters.
    assert "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25
    assert 1 <= len(ENTRY) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
