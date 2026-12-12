"""Write the dog's one-line Yelp review of living with its owner.

Four stars: dinner is eleven minutes late and the good slipper is
behind a closed door, but the owner apologizes to the tail itself
every single time he steps on it. Would live here again, obviously.
"""

from pathlib import Path

LINE = (
    "★★★★☆ Dinner is 11 minutes late, the good slipper is behind a "
    "closed door, but he apologizes to my tail every time he steps "
    "on it — would live here again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE and LINE == LINE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
