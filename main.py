"""Write the one-line ramen recipe entry to /output/entry.txt."""

import os

LINE = (
    "Brown 2 tbsp miso in 1 tsp sesame oil, whisk into 750ml chicken stock "
    "simmered 15 min with ginger, garlic, shiitake, add 1 tbsp soy, boil "
    "90g ramen 2 min, top with 6½-min egg, scallions, chili crisp."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
