"""Entry: a dog's one-line Yelp review of living with its human.

Revision: rating, complaint, and the cheese it keeps coming back for.
"""
import os

TEXT = (
    "★★★★☆ Would live here again: walks run late and the vacuum is a sworn enemy, "
    "but the human drops cheese with the reliability of a vending machine."
)


def main():
    assert 1 <= len(TEXT) <= 199, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
