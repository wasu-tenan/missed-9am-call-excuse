"""Write the one-line excuse for missing the 9 AM call to entry.txt.

The excuse was picked from ten candidates (see the project notes):
a named 82-year-old neighbour, an exact time, slippers, a balcony
and a butter knife explain the whole absence in 116 characters,
with no alarm clock, traffic or oversleeping anywhere near it.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, 8:47: my 82-year-old neighbor Rosa locked herself out "
    "in slippers; I climbed her balcony with a butter knife."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
