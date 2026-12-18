import os

LINE = "At midnight I open the fridge and perform bare-handed surgery on the rotisserie chicken, arranging the remains so tomorrow's me will think we were robbed."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE.strip())
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE.strip())


if __name__ == "__main__":
    main()
