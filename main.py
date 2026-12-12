#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one original inspired-by home perfume recipe to
entry.txt. The gate accepts 1 to 1000 characters; outside
the grader, MAKEFUN_OUTPUT_DIR stands in for /output. This
is a home blend built from the scent's public notes, not a
copy of any commercial formula.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Proportions are given for a 10 ml finished bottle at about
# 18% strength, using fragrance oils and aroma materials sold
# for home perfumery. Saffron and jasmine open it, amberwood
# and an ambergris-style accord carry the heart, and fir,
# cedar, sugar, ambroxan and oakmoss form the warm base.
RECIPE = """Amber-Saffron Home Perfume (inspired by Baccarat Rouge 540)
Makes 10ml. You need a 10ml spray bottle, perfumer's alcohol,
and fragrance oils/aroma materials from a perfumery supplier.
Blend in this order, in a small glass vial:
4 drops saffron oil, 6 drops jasmine oil, 10 drops amberwood
oil, 6 drops ambergris-style accord, 3 drops fir balsam oil,
5 drops cedarwood oil, 4 drops caramel/sugar-cane accord,
8 drops ambroxan solution (10% in alcohol), 2 drops oakmoss
accord. Swirl gently; rest the concentrate 48 hours, dark.
Add perfumer's alcohol to 10ml total (about 8.2ml). Cap and
macerate 3-4 weeks in a cool dark cupboard, shaking gently
every few days; the saffron edge softens into warm amber.
Wear: 1-2 sprays on pulse points, never rub wrists together.
Patch-test first, keep off broken skin, store away from heat
and sunlight. It blooms sweet-woody and lasts 6-10 hours."""

# Gate limit from the kit rules: 1000 characters, newline included.
LIMIT = 1000


def main() -> None:
    """Validate the recipe length, then write it out."""
    if not RECIPE.strip():
        raise ValueError("entry must not be empty")
    if len(RECIPE) + 1 > LIMIT:
        raise ValueError(f"entry is {len(RECIPE) + 1} chars, limit is {LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    print(f"wrote entry.txt ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
