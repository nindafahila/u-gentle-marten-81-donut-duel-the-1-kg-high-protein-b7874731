"""Cloud-Soft Donuts entry writer for the make.fun Donut Duel bounty.

Writes the complete recipe to ``entry.txt`` inside the output directory
given by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

Deterministic: stdlib only, no network, no randomness, no clock.
Every run writes exactly the same bytes.

Run it with: MAKEFUN_OUTPUT_DIR=<dir> python3 main.py
"""

import os
from pathlib import Path

# The recipe text. Em-dashes are written as \u2014 so the source stays
# plain ASCII; the output file itself contains the real em-dash characters.
# The text ends at "soft for 2 days." with no trailing newline.
RECIPE = (
    "Cloud-Soft Donuts \u2014 1 kg High-Protein Flour\n"
    "\n"
    "INGREDIENTS\n"
    "1 kg high-protein flour, 11 g instant yeast, 120 g sugar, 15 g salt, "
    "3 eggs, 420 ml milk (35-38 C), 80 g butter, 1 tsp vanilla, oil for frying.\n"
    "\n"
    "METHOD\n"
    "1. Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; knead 8 min until smooth.\n"
    "2. Add butter gradually; knead 10-12 min until silky and stretchy (windowpane test).\n"
    "3. Cover; proof 60-75 min at 26-28 C until doubled.\n"
    "4. Roll 1.5 cm thick; cut 8 cm rings; proof 30-40 min until puffy.\n"
    "5. Fry at 175-180 C, 60-75 sec per side, until deep golden. Drain on rack.\n"
    "\n"
    "TOPPINGS\n"
    "- Vanilla glaze: 200 g icing sugar + 3 tbsp milk + 1/2 tsp vanilla; dip warm.\n"
    "- Cinnamon sugar: toss hot donuts in 100 g sugar, 2 tsp cinnamon.\n"
    "\n"
    "3 FAIL-PROOF TIPS\n"
    "- Not greasy: hold oil 175-180 C; cooler soaks in, hotter burns outside, raw inside.\n"
    "- Fully risen: proof until a poke springs back slowly; under-proofed donuts stay dense.\n"
    "- Stay soft: never refrigerate; keep cooled donuts sealed \u2014 soft for 2 days."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
