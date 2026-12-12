import os

LINE = "At 1%, my phone turns hostage-taker: \"You have 60 seconds to find a charger, or the unsent 'haha' gets it.\""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
