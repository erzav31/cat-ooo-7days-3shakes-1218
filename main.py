import os

LINE = "Out of office for 7 days while my human vacations without me; urgent matters only — shake the treat jar 3 times and I will sprint over, remember I'm management now, and walk away."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
