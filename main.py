"""One Pack, One Seriously Upgraded Bowl.

Writes a complete upgraded instant-noodle recipe for ONE pack to
/output/entry.txt (UTF-8, 1-1000 characters). Standard library only.
"""

import os

RECIPE = """PEANUT-LIME CHICKEN NOODLE BOWL - 1 pack instant noodles
Broth: 500ml water, pack seasoning, 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp soy sauce, 1/2 lime, juiced at the end.
Protein: 100g sliced chicken thigh. Veg: 1 handful spinach, 1 carrot, shredded. Egg: 1 egg. Toppings: 1 spring onion, sliced; 1 tsp fried garlic.
1. Boil water on high; whisk in peanut butter, chilli crisp, soy sauce, seasoning. 2. Add chicken; simmer medium 5 min. 3. Add noodles; cook medium-high 3 min. 4. Stir in spinach and carrot; 30 sec. 5. Boil egg in a second pot 6.5 min; peel, halve. 6. Pour into a bowl; top with egg, spring onion, fried garlic; lime over last.
Variations: (1) Spicy miso: 1 tbsp miso for the peanut butter, double chilli crisp. (2) Breakfast: fry the egg; melt 1 slice cheese into the broth.
Tips: (1) Pull noodles 30 sec early; they finish in the hot bowl. (2) Lime goes in off the heat, so the acid stays bright. (3) Toppings stay on top, never stirred in, so nothing goes soggy."""


def main():
    text = RECIPE.strip()
    if not text or len(text) > 1000:
        raise SystemExit(f"gate failed: {len(text)} characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
