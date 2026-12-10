#!/usr/bin/env python3
"""Brown-Butter Glazed Brioche Donuts — entry for Donut Duel on make.fun.

Writes one complete, cookable donut recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, deterministic.
"""

import os

RECIPE = """Brown-Butter Glazed Brioche Donuts — makes 12

Dough: 300 g bread flour, 7 g instant yeast, 40 g sugar, 6 g salt, 1 egg (50 g), 150 ml warm milk (38 C), 40 g soft butter, 1 tsp vanilla.
Glaze: 60 g butter, 150 g icing sugar, 2 tbsp milk, 1/2 tsp vanilla, pinch of salt.

1. Whisk flour, yeast, sugar and salt in a large bowl.
2. Add egg, milk and vanilla; knead 8 min until smooth and elastic.
3. Knead in the butter a spoonful at a time, about 4 min more, until glossy.
4. Cover and rise 60-90 min until doubled in size.
5. Roll 1.5 cm thick; cut 12 rings with an 8 cm cutter and a 3 cm hole.
6. Rest 10 min, then proof 30-40 min until puffy; a dent springs back slowly.
7. Fry in 5 cm of oil at 175 C, 60-75 sec per side, 3 at a time. Drain on a wire rack.
8. Melt butter over medium heat 3-4 min until amber and nutty; cool 5 min.
9. Whisk in icing sugar, milk, vanilla and salt. Dip warm donuts; set 10 min. Best eaten the same day."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path}: {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
