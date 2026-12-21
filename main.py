"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

Writes the <=1000-character inspired-by perfume recipe to
/output/entry.txt. Standard library only, no network, no input.
"""

import os

RECIPE = """Good Girl, Inspired: Kitchen Perfume Oil, 50.0 g, inspired-by, not the original. Use cosmetic-grade, skin-safe aroma oils/extracts; scentless carrier adds no note.
Bright floral heart: jasmine sambac 1.5 g; tuberose 1.3 g. Coffee-cacao middle: coffee 1.0 g; cacao 0.9 g. Sweet base: almond 0.8 g; tonka bean 1.0 g; vanilla 1.0 g. Carrier: fractionated coconut oil 42.5 g (15% aroma; total 50.0 g).
Method: 1) Wash, dry, label a dark glass bottle; tare on a 0.1 g scale. 2) Add base, middle, then heart, swirling 20 seconds after each. 3) Add carrier in 3 pours, cap, roll gently 1 minute. 4) Macerate cool and dark 14 days: roll daily for 7 days, then rest. Test on paper days 7 and 14; cure 7 more days if sharp.
Safety: Patch-test 1 drop inside elbow for 24 hours; stop if redness, itching or burning. Keep off broken skin/eyes, away from children. Never substitute bitter-almond essential oil; do not increase tonka. Use less if a supplier's skin limit is lower. Wear 1-2 drops on pulse points."""

NOTES = [
    "almond", "coffee", "tuberose", "jasmine sambac",
    "tonka bean", "cacao", "vanilla",
]
GRAMS = [1.5, 1.3, 1.0, 0.9, 0.8, 1.0, 1.0, 42.5]


def check(text: str) -> None:
    # Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    for note in NOTES:
        assert note in text, note
    assert abs(sum(GRAMS) - 50.0) < 1e-9
    assert "14 days" in text and "Patch-test" in text and "24 hours" in text


def main() -> None:
    check(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
