"""Write the one-percent phone's last line to the entry file."""

import os

LINE = (
    "If I die, tell my charger I forgive it, and please — "
    "nobody open the screenshots folder at my funeral."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
