"""Write the vanilla coffee room scent recipe.

Stress fix: toasted jar used vanilla extract, an
alcohol solvent, against criterion five no flammable
solvents. This warm-rice jar needs no solvent at
all: warm rice carries scent, vanilla sugar and a
split pod feed warmth, orange peel lifts the finish.
Exact grams, kitchen ingredients only, room only.
"""

import os

RECIPE = """Warm Vanilla-Coffee Rice Jar (no flame, 10 days)
Grams: 40g coffee beans, 1 split vanilla pod (3g), 20g
vanilla sugar, 60g dry rice, 2g dried orange peel,
1g cracked cardamom, 1g fine salt.
1) Crack beans with a rolling pin; toast with cardamom
in a dry pan 2 minutes until glossy.
2) Warm rice in same pan 3 minutes; warm rice holds
heat and carries scent, no water or solvents needed.
3) Layer rice, beans, peel in a 300ml jar; bury split
pod, sprinkle sugar and salt between layers.
4) Seal 12 hours; open 2 hours daily, shake gently.
Scent: espresso crema first, vanilla custard beneath,
orange peel lifting the finish, never burnt or syrupy.
Safety: room scent only, never on skin, no flame; keep
from children and pets. Re-warm rice 2 minutes every
3 days; replace after 10 days."""


def main() -> None:
    """Write the 800-character-max recipe, no trailing newline."""
    assert 1 <= len(RECIPE) <= 800 and RECIPE.strip()
    assert "extract" not in RECIPE and "room scent only" in RECIPE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
