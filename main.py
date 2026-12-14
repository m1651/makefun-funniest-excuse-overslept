import os

LINE = (
    "At 7:00 I asked my alarm for five more minutes and woke up "
    "having signed a two-hour lease extension with my pillow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
