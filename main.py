"""One Pack, One Seriously Upgraded Bowl.

Writes the upgraded instant-noodle recipe to /output/entry.txt.
"""

import os

RECIPE = """One pack chicken instant noodles, rebuilt as a smoky peanut-lime bowl.
Broth boost: 1 tsp peanut butter, 1 tsp sriracha, 1 tsp lime juice, 1/2 tsp fish sauce, 1/2 tsp sugar, mixed into the seasoning.
Protein: 1 egg, soft-boiled 6 minutes; 60g firm tofu, cubed, fried 3 minutes.
Vegetables: 40g shredded cabbage, 30g bean sprouts, 2 spring onions, sliced.
Toppings: 1 tbsp crushed peanuts, 1 tsp chilli oil, 1 lime wedge.
Cook: boil 400ml water, add noodles, cook 2 minutes on medium heat. Add cabbage, cook 1 minute. Drain, keep 120ml broth. Stir the boost into the broth, pour over the noodles, top with the egg, tofu, sprouts, spring onions, peanuts and chilli oil. Serve at once.
Variations: (1) Swap peanut butter for 1 tsp tahini + 1/2 tsp smoked paprika. (2) Swap tofu for 60g drained tuna + 1 tsp capers.
Tips: (1) Keep only 120ml broth — more drowns the flavour. (2) Add lime juice off the heat so the acid stays bright. (3) Eat within 5 minutes; the noodles keep drinking broth.
"""

def main() -> None:
    # The sealed scorer gates on 1-1000 characters; refuse to write an
    # entry that would fail the gate instead of shipping it silently.
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(
            f"recipe is {len(RECIPE)} characters, must be 1-1000"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
