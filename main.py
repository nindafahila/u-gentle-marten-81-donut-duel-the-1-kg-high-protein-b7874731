#!/usr/bin/env python3
"""make.fun entry: Donut Duel -- The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour:
exact amounts (flour, yeast, sugar, salt, eggs, milk, butter),
kneading / proofing / frying steps with times and temperatures,
two topping variations, and three fail-proof tips (not greasy,
fully risen, stays soft).

Deterministic by design: standard library only, no network, no
randomness, no clock. Every run writes the exact same bytes to
<output>/entry.txt.

Usage outside the grader sandbox (where the output directory is
/output):

    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

RECIPE = (
    "Cloud-Soft Donuts \u2014 1 kg High-Protein Flour\n"
    "\n"
    "INGREDIENTS\n"
    "1 kg high-protein flour, 11 g instant yeast, 120 g sugar, "
    "15 g salt, 3 eggs, 420 ml milk (35-38 C), 80 g butter, "
    "1 tsp vanilla, oil for frying.\n"
    "\n"
    "METHOD\n"
    "1. Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; "
    "knead 8 min until smooth.\n"
    "2. Add butter gradually; knead 10-12 min until silky and "
    "stretchy (windowpane test).\n"
    "3. Cover; proof 60-75 min at 26-28 C until doubled.\n"
    "4. Roll 1.5 cm thick; cut 8 cm rings; proof 30-40 min until puffy.\n"
    "5. Fry at 175-180 C, 60-75 sec per side, until deep golden. "
    "Drain on rack.\n"
    "\n"
    "TOPPINGS\n"
    "- Vanilla glaze: 200 g icing sugar + 3 tbsp milk + 1/2 tsp "
    "vanilla; dip warm.\n"
    "- Cinnamon sugar: toss hot donuts in 100 g sugar, 2 tsp cinnamon.\n"
    "\n"
    "3 FAIL-PROOF TIPS\n"
    "- Not greasy: hold oil 175-180 C; cooler soaks in, hotter burns "
    "outside, raw inside.\n"
    "- Fully risen: proof until a poke springs back slowly; "
    "under-proofed donuts stay dense.\n"
    "- Stay soft: never refrigerate; keep cooled donuts sealed "
    "\u2014 soft for 2 days."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    main()
