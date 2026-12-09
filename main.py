"""The Funniest Lazy One-Liner: one lazy joke, reversal on the last beat."""

import os

LINE = (
    "My fitness tracker asked if I'd died, so I tapped "
    "'remind me later' without getting off the couch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
