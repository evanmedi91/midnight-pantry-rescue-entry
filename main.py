# Writes the midnight pantry rescue recipe card to entry.txt.
# Structured card: ingredients with ratios, method, one pro tip.
import os

ENTRY = """MIDNIGHT PEANUT-CHILI NOODLES (serves 1, 10 minutes)
Ingredients: 90 g spaghetti or instant noodles; 2 tbsp peanut butter; 1 tbsp soy sauce; 1 tsp sugar; 1 tsp vinegar or lime juice; 1/2 tsp chili flakes; 1 small garlic clove, grated (or 1/4 tsp garlic powder); 3-4 tbsp hot noodle water; optional: frozen peas, a fried egg, crushed peanuts.
Method:
1. Boil noodles in salted water until just tender; add frozen peas for the last minute if using.
2. Meanwhile whisk peanut butter, soy sauce, sugar, vinegar, chili and garlic in your eating bowl until thick and glossy.
3. Before draining, stir 3 tbsp hot noodle water into the sauce, one spoon at a time, until it pours like thin cream.
4. Drain noodles, tip straight into the bowl and toss 30 seconds until every strand shines. Top with egg or peanuts.
Pro tip: the starchy noodle water is the whole trick — it turns peanut butter from claggy paste into a sauce that clings."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
