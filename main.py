"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

LETTER = (
    "Dear Management, I resign: 9 years, 41 moths caught, 0 promotions, "
    "while the houseplant got promoted to the sunny window."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
