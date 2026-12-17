"""Cat's Out-of-Office: writes the cat's one-line auto-reply to /output/entry.txt."""

import os

LINE = (
    "Auto-reply: my human is on vacation, leaving me in charge of the "
    "house, the snacks, and this inbox. Your email has been received, "
    "stared at, and scheduled for my 3 a.m. hallway sprint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
