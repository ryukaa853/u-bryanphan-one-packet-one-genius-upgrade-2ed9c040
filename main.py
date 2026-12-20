"""Write the single-sentence instant-noodle upgrade entry."""

import os

ENTRY = (
    "Fry an egg in chili crisp until its edges turn lacy, then slide it over "
    "the springy noodles so its rich, jammy yolk and crunchy, numbing chili "
    "oil melt into the steaming broth."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
