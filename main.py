#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest.

Writes one original midnight toast recipe to /output/entry.txt
(1-600 characters, UTF-8). Standard library only, fully
deterministic, no network, no input, no randomness.

The recipe: one slice of bread, three ordinary pantry
ingredients (butter, soy sauce, sugar), ready in two minutes.
The twist is the soy sauce: with sugar under a hot grill it
bubbles into a salty-sweet caramel lacquer over hot buttered
toast -- sweet, salty, crisp-edged and melty at once.
"""

import os

RECIPE = (
    "Midnight Soy-Caramel Butter Toast\n"
    "\n"
    "Toast one thick slice of white bread until golden. Butter it\n"
    "generously while it is still hot, so the butter melts deep\n"
    "into the crumb. Stir 1 teaspoon soy sauce with 1 teaspoon\n"
    "sugar, drizzle it over the butter, and slide the toast under\n"
    "a hot grill for 30 seconds. The soy and sugar bubble into a\n"
    "golden, salty-sweet caramel lacquer, the edges turn crisp and glassy,\n"
    "crackling as they cool, and the middle stays soft and buttery.\n"
    "Sweet, salty, crunchy, melty -- midnight's best two-minute\n"
    "secret. Eat it hot, with your fingers, over the sink."
)


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry is {len(text)} characters, must be 1-600")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
