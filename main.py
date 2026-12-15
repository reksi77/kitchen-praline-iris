"""Kitchen Perfumery entry: an inspired-by La Vie Est Belle recipe.

Writes the recipe text to /output/entry.txt. The blend is an original
kitchen-table interpretation of the perfume's public notes only:
blackcurrant and pear on top, iris, jasmine and orange blossom in the
heart, praline, vanilla, patchouli and tonka bean at the base.
"""

import os

ENTRY = """Inspired by La Vie Est Belle's public notes, not the formula: 30.0g, 15%, from cosmetic-grade fragrance oils.
Top: blackcurrant 0.5g, pear 0.6g. Heart: iris 0.6g, jasmine 0.5g, orange blossom 0.4g. Base: praline 0.9g, vanilla 0.5g, patchouli 0.2g, tonka bean 0.3g. Oils 4.5g + 25.5g perfumer's alcohol.
1) Tare a beaker on a 0.1g kitchen scale; weigh base, heart, then top oils, swirling 10s after each. 2) Add alcohol slowly; stir 1 min, rest 10 min, stir till clear. 3) Funnel into a dark spray bottle; cap and date-label. Macerate 14 days cool and dark; shake daily. Days 7 and 14: spray a blotter, sniff at 10 minutes; praline-vanilla should soften under iris. Too sweet? Next batch swap 0.1g praline for 0.1g iris.
Patch test: spray inner forearm, wait 24 hours; skip it if skin reacts.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
