"""Black-Garlic XO Fried Rice — make.fun entry program.

Writes one complete fried rice recipe to /output/entry.txt (or the
directory named by MAKEFUN_OUTPUT_DIR). The recipe turns a plain bowl of
cold day-old rice into a seriously upgraded fried rice: black-garlic paste
and XO sauce carry the umami, so there is no soy sauce at all — a clean
break from the soy-and-egg formula. Exact amounts for sauce, protein,
vegetables, egg and aromatics; numbered steps with times and heat levels;
two variation ideas; three tips for grains that stay separate, smoky and
never soggy.

Deterministic, stdlib only, no network, no input files. The gate accepts
1-1000 UTF-8 characters; this recipe is kept inside that cap.
"""

import os
import sys

RECIPE = """BLACK-GARLIC XO FRIED RICE — serves 1
Start: 2 cups cold day-old jasmine rice.
SAUCE: 1 tbsp black-garlic paste, 1 tbsp XO sauce, 1 tsp fish sauce, 1 tsp rice vinegar, 1/2 tsp sugar, 1/4 tsp white pepper. No soy sauce: black garlic is the umami.
PROTEIN: 6 prawns, peeled; 1 king oyster mushroom, diced.
VEG: 4 spring onions; 1/3 cup peas.
EGG: 1, beaten. AROMATICS: 3 garlic cloves, 1 tsp ginger, 1 red chilli.
1. Smoking-hot wok, 1 tbsp oil; sear prawns 1 min a side, set aside.
2. High heat: mushroom 2 min till browned.
3. Garlic, ginger, chilli 30 sec till fragrant.
4. Egg in, scramble 20 sec, push aside.
5. Rice in, press flat, high heat 2 min undisturbed for a crust.
6. Sauce and peas, toss 1 min.
7. Prawns and spring onion back, toss 30 sec. Serve.
VARIATIONS: crispy tofu instead of prawns; pickled ginger and sesame on top.
TIPS: cold day-old rice only; never crowd the wok; let rice sit still to char — constant stirring steams it soggy.
"""

# The sealed gate accepts only 1-1000 UTF-8 characters, not only whitespace.
assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
assert RECIPE.strip(), "recipe must not be only whitespace"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    # Verify what actually landed on disk: read it back and hold it to
    # the same gate the sealed scorer applies (1-1000 UTF-8 characters).
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == RECIPE, "entry.txt on disk differs from the recipe"
    assert 1 <= len(written) <= 1000, "entry.txt fails the 1-1000 char gate"
    return 0


if __name__ == "__main__":
    sys.exit(main())
