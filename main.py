import os

RECIPE = """CHARRED CORN, CURED-YOLK FRIED RICE
3 cups cold day-old rice.
Sauce: 1 tbsp soy, 1 tbsp fish sauce, 1 tsp lime, 1 tsp sugar, 1/2 tsp sesame oil.
Protein: 150g pork belly, diced.
Veg: 100g corn; 3 spring onions, sliced.
Aromatics: 3 garlic cloves, minced; 1 tsp ginger; 1 chilli, sliced.
Egg: 2 eggs, beaten, pinch salt; 1 cured yolk, grated.
1. Wok high 2 min till smoking; 1 tbsp oil.
2. Pork 4 min high till crisp; remove.
3. Garlic, ginger, chilli, onion whites 30 sec; corn 1 min high till charred.
4. Rice in; press flat, 2 min high untouched for a crust; toss.
5. Push aside; eggs 45 sec medium-high, fold in.
6. Pork and sauce in; toss 2 min high till glistening.
7. Off heat; fold in onion greens 10 sec, shower with cured yolk.
VARIATIONS: 1) Chicken: 150g thigh, 3 min. 2) Veggie: 150g halloumi, 2 min, 1 tsp smoked paprika.
TIPS: 1) Day-old rice only; fresh rice clumps. 2) Leave the rice alone: the crust is the smoke. 3) Sauce down the wok's hot edge, not on rice, so it caramelises.
"""


def main():
    # House gate: entry.txt must be UTF-8 text of 1 to 1000 characters,
    # not only white space. Fail loudly here rather than shipping invalid.
    RECIPE.encode("utf-8")
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise ValueError(f"recipe fails gate: {len(RECIPE)} chars")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
