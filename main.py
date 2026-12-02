#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas) to /output/entry.txt.

Pure standard library, no network access, no external files: the recipe
is a string literal in this file, so the output is fully deterministic.
"""

import os

RECIPE = """One-Pound Banana Cake
1 lb (454 g) flour, 1 lb (454 g) butter, 1 lb (454 g) sugar, 1 lb (454 g) eggs (about 8 large), 1 lb (454 g) very ripe bananas.
Heat oven to 175C (350F). Grease a 9x5-inch loaf pan. Beat butter and sugar until pale and fluffy, about 3 minutes. Beat in eggs one at a time, then stir in mashed bananas. Fold in flour, 1 tsp baking soda and 1/2 tsp salt until just combined. Pour into the pan and bake 55-65 minutes, until a skewer comes out clean and the top is deep gold. Cool 10 minutes, then turn out.
The result: a golden crust and a moist, tender crumb, a caramelised banana aroma, and a deep banana flavour in every slice.
Variations: fold in dark chocolate chips and chopped walnuts; or add cinnamon and nutmeg with a brown-sugar crumble top.
Tips: use bananas freckled black, they give the deepest banana flavour. Do not overmix, or the crumb turns tough and dry. Bake on the middle rack and trust the skewer, not the clock, for an even rise."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
