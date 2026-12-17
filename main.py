#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat verdict to entry.txt.

The joke is built from the one detail every fridge raider recognises:
opening the door again and again, taking nothing, and staring as if
the contents might have changed since the last visit. The fridge
concludes the visitor is not hungry at all -- he just misses its light.
"""

from pathlib import Path

LINE = (
    "Family update, 2 AM: fourth visit, nothing taken \u2014 "
    "he doesn't want a snack, he just misses my light."
)


def output_path() -> Path:
    """Prefer the harness output directory, else sit beside this script."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
