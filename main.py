import os

LINE = "I've housed your ex's half-empty Tabasco rent-free since he left in 2021; at 2 AM you visit it like it got custody of you."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
