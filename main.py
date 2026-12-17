"""Write a one-line excuse for eating the last Christmas cookie."""

import os

LINE = (
    "Grandma put her teeth in and eyed the last Christmas cookie, "
    "so I ate it before this became a fair fight."
)


def main() -> None:
    # The plate allows one short excuse, never a rambling confession.
    if not 1 <= len(LINE) <= 120:
        raise ValueError("the excuse must fit the one-line limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
