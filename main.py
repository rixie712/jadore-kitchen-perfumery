"""J'adore-inspired kitchen perfumery, first draft after team review.
Original inspired-by blend from the public notes, grams for a
100 g bottle, base to heart to top, maceration and patch test.
"""

import os

LINE = "J'adore-inspired perfume, 100 g beginner batch\nBase: musk 2 g, vanilla 1.5 g, cedar 1 g, blackberry 0.5 g.\nHeart: jasmine 2.5 g, lily-of-the-valley 1.5 g, tuberose 1 g, freesia 1 g, rose 1 g, orchid 0.5 g, plum 0.5 g, violet 0.5 g.\nTop: pear 1.5 g, melon 1 g, magnolia 1 g, peach 1 g, mandarin 0.5 g, bergamot 0.5 g.\nPerfumer's alcohol 79 g. Stir base oils into the alcohol first, then the heart florals, then the bright top notes last. Seal in dark glass, macerate 21 days in a cool cupboard, shake gently daily, rest 2 days, filter if cloudy.\nSafety: patch-test one spray on the inner elbow, wait 24 hours, stop if it itches. Flammable; keep from flame, eyes and children; never ingest."


def main() -> None:
    assert len(LINE) <= 900, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
