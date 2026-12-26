"""Write the one-line ramen recipe entry to /output/entry.txt."""

import os

LINE = (
    "While 750ml chicken stock simmers 15 min with ginger, shiitake, "
    "brown 2 tbsp miso in 2 tsp sesame oil till nutty, whisk in, "
    "1 tbsp soy, boil 90g ramen 2 min, top 6½-min egg, scallions, "
    "chili crisp."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one sentence on one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    # Completeness: broth, noodles, seasoning, toppings, and the trick
    # (browned miso) must all be named in the single sentence.
    for part in ("chicken stock", "ramen", "miso", "soy", "egg"):
        assert part in LINE, part
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
