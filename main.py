#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to entry.txt.

The recipe is a single line within the competition's 180-character
cap: exact coffee and water weights at a 1:8 ratio, a coarse grind
cue, a timed fridge steep, a paper-filter step that keeps bitter
fines out of the cup, and a 1:2 dilution with example weights.
"""

import os
from pathlib import Path

RECIPE = (
    "100g medium-roast coarse coffee (sea-salt grind)+800g cold "
    "water (1:8): stir 10s, cover, fridge 16h. Paper-filter; never "
    "squeeze\u2014fines=bitterness. Dilute 1:2: 60g+120g water/ice."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
