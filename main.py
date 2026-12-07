#!/usr/bin/env python3
"""One Perfect Dish: Nasi Goreng Kampung (Indonesian fried rice).

make.fun entry for competition u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.
A small program whose output is one concrete Indonesian recipe: the dish,
its ingredients with amounts, and clear steps a home cook can follow.
Writes the recipe to /output/entry.txt and prints it.
The recipe is original work, written for this entry.
"""

from pathlib import Path

RECIPE = """NASI GORENG KAMPUNG — village-style Indonesian fried rice, for 2 hungry people

WHY THIS DISH: the smell of garlic, shallot and shrimp paste hitting a smoking-hot wok is the smell of an Indonesian evening. Day-old rice, a dark sweet-savoury glaze, a crisp fried egg on top — it is street food you can make in fifteen minutes with one pan.

INGREDIENTS
- 400 g cooked jasmine rice, day-old and cold from the fridge (about 3 cups)
- 2 chicken thighs, boneless, cut into bite-size pieces (about 250 g)
- 2 eggs, plus 1 extra egg per person to fry for topping
- 5 shallots, thinly sliced; 4 garlic cloves, minced
- 2 red bird's eye chillies, sliced (leave the seeds in if you like heat)
- 1 tsp shrimp paste (terasi), toasted 30 seconds in a dry pan
- 2 tbsp kecap manis (sweet soy sauce)
- 1 tbsp light soy sauce
- 1 tsp ground white pepper; 1 tsp salt; 1 tsp sugar
- 3 tbsp neutral oil (or chicken fat if you have it)
- 2 spring onions, sliced; 1 small cucumber, sliced; 1 tomato, wedged
- 1 lime, cut into wedges
- Krupuk (prawn crackers) and sambal, to serve

STEPS
1. Pound the bumbu: shallots, garlic, chillies and toasted shrimp paste into a rough paste with a pinch of salt. A mortar is best; a small blender with a splash of oil works.
2. Heat the oil in a wok over the highest flame until it shimmers. Fry the chicken pieces 3 minutes until browned at the edges, then push them to the side.
3. Fry the eggs: crack the 2 eggs into the wok, scramble them hard for 30 seconds until just set in ribbons, and mix them through the chicken.
4. Add the bumbu and fry 1 minute until it smells nutty and the oil turns orange-red. Do not let the garlic burn.
5. Tip in the cold rice, breaking up every clump with the back of the spatula. Toss and press the rice against the hot wok for 2 minutes — you want a few charred, smoky grains.
6. Pour kecap manis and soy sauce around the edge of the wok so they sizzle, then toss everything until every grain is glossy dark brown. Season with white pepper, sugar and salt to taste.
7. Fry the topping eggs sunny-side up in a little oil until the edges go crisp and lacy.
8. Serve the rice in a mound with the fried egg on top, spring onions scattered over, cucumber and tomato at the side, and krupuk for crunch. Squeeze lime over the rice at the table — it wakes the whole dish up. Sambal on the table, always.

COOK'S NOTES: cold rice is non-negotiable — warm rice steams and turns to mush. If your wok is small, fry in two batches so the rice fries instead of steaming. The terasi is the soul of the dish; if you cannot find it, a teaspoon of fish sauce gets you close."""


def main() -> None:
    text = RECIPE.strip()
    assert len(text) > 500, "recipe is suspiciously short"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
