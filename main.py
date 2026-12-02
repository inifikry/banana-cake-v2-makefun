#!/usr/bin/env python3
"""One-pound banana cake recipe entry.

Writes a complete classic banana cake recipe to /output/entry.txt.
Pure standard library, no network access, no external files.
"""

import os

RECIPE = """Banana Cake, One Pound Each
1 lb (454 g) flour, 1 lb (454 g) butter, 1 lb (454 g) sugar, 1 lb (454 g) eggs (about 8 large), 1 lb (454 g) very ripe bananas.
Heat the oven to 175C (350F). Grease a 9x5-inch loaf pan. Beat the butter and sugar until pale and fluffy. Add the eggs one at a time, then stir in the mashed bananas. Fold in the flour, 1 tsp baking soda and 1/2 tsp salt until just combined. Pour into the pan and bake 55-65 minutes, until a skewer comes out clean and the top is deep gold. Cool in the pan for 10 minutes.
The result is a golden crust and a moist, tender crumb, a caramelised banana aroma, and a deep banana flavour in every slice.
Variations: fold in dark chocolate chips and chopped walnuts; or add cinnamon and nutmeg with a brown sugar crumble top.
Tips: use bananas freckled with black spots, they give the deepest flavour. Do not overmix, or the crumb turns tough and dry. Bake on the middle rack and trust the skewer, not the clock, for an even rise."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
