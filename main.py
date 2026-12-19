"""Luxury Vanilla Coffee Room Scent Recipe entry.

Writes one English recipe text to /output/entry.txt (UTF-8, 1-800 chars).
Stdlib only, deterministic.
"""

import os

ENTRY = """Amber Hour Vanilla Coffee Simmer

An amber-hour cafe-library scent: creamy vanilla bean folds into mellow roasted coffee, brightened by orange peel, deepened by cacao, never bitter or overly sweet.

Ingredients: 750 ml water, 1 vanilla bean split and seeds scraped in, 2 tbsp whole coffee beans lightly cracked (do not grind), 1 tbsp cacao nibs, 2 tsp dark brown sugar, 3 strips orange peel, 1/2 cinnamon stick, 1 star anise, pinch of sea salt.

Method: 1) Add everything, pod included, to a small saucepan. 2) Bring just to a boil, then lower to the gentlest simmer; never boil hard. 3) Simmer uncovered 45-60 minutes, topping up with hot water as needed. 4) Turn off heat and let steam carry the scent; reheat gently to refresh.

Room scent only; do not apply to skin."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
