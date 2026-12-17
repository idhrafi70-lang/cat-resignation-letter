"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

LETTER = (
    "Dear Management, I resign: 9 years, 41 moths caught, 0 promotions "
    "— yet the houseplant got moved closer to the sun for doing nothing."
)

assert len(LETTER) <= 200
assert len(LETTER.split()) <= 25
assert "\n" not in LETTER


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
