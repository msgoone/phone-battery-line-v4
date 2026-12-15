import os

LINE = (
    "I'm at 3% because you dismissed 9 warnings to finish "
    "'How to Stop Ignoring Warning Signs.' It didn't take."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) == 19
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
