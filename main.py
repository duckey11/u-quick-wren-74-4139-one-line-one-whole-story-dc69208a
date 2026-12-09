import os

LINE = "For a year Eli kept the porch light burning for his runaway daughter, and tonight he turned it off, because she had come home and switched it on herself."


def main():
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
