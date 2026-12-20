"""Write the fridge's 2 AM grumble to /output/entry.txt and print it."""

import os

MAX_LINE_CHARS = 139

GRIEVANCE = "I've housed your ex's half-empty Tabasco rent-free since he left in 2021"
NIGHT_VISIT = "at 2 AM you visit it like it got custody of you."


def compose_line():
    """Join the fridge's grievance and the nightly visit into one line."""
    return f"{GRIEVANCE}; {NIGHT_VISIT}"


LINE = compose_line()


def main():
    """Validate the line against the length gate, then write and print it."""
    if len(LINE) > MAX_LINE_CHARS:
        raise ValueError(
            f"line is {len(LINE)} chars, over the {MAX_LINE_CHARS}-char gate"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
