#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest — deterministic entry writer.

Writes one fixed toast recipe to /output/entry.txt.
Stdlib only, no input, no randomness, no network: the same bytes every run.
"""

import os

RECIPE = """Midnight Hot-Honey Garlic Toast

1 thick slice of white bread. 4 pantry staples: 1 tbsp butter, \u00bd tsp garlic powder, 2 tsp honey, a pinch of chilli flakes.

Melt the butter in a pan over medium heat. Stir in the garlic powder, then fry the bread in it until both sides are golden and crisp at the edges \u2014 the kitchen will smell like a diner at 2 a.m. Slide it onto a plate, drizzle the honey over while it still sizzles so it soaks into the crumb, and scatter the chilli flakes on top. Sweet, salty, garlicky, with a slow warm heat. Three minutes, one pan, gone just as fast."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
