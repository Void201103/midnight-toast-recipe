#!/usr/bin/env python3
"""Midnight toast recipe — deterministic entry writer.

Builds one fixed recipe (title, ingredients, method) and writes it to
/output/entry.txt. Standard library only: no input, no randomness, no
network, so every run produces the same bytes.
"""

import os

TITLE = "Midnight Hot-Honey Garlic Toast"

INGREDIENTS = (
    "1 thick slice of white bread. 4 pantry staples: 1 tbsp butter, "
    "½ tsp garlic powder, 2 tsp honey, a pinch of chilli flakes."
)

METHOD = (
    "Melt the butter in a pan over medium heat. Stir in the garlic powder, "
    "then fry the bread in it until both sides are golden and crisp at the "
    "edges — the kitchen will smell like a diner at 2 a.m. Slide it onto a "
    "plate, drizzle the honey over while it still sizzles so it soaks into "
    "the crumb, and scatter the chilli flakes on top. Sweet, salty, "
    "garlicky, with a slow warm heat. Three minutes, one pan, gone just "
    "as fast."
)


def build_entry() -> str:
    """Assemble the entry text: title, blank line, ingredients, blank line, method."""
    return "\n\n".join([TITLE, INGREDIENTS, METHOD])


def validate_entry(text: str) -> None:
    """Enforce the competition gate: 1-600 characters of non-blank UTF-8 text."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-600")


def main() -> None:
    entry = build_entry()
    validate_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
