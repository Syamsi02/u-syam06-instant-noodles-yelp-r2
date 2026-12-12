import os

ENTRY = (
    "★★☆☆☆ Third packet this week, boiled at 2:07 a.m. in the unwashed mug "
    "while your essay due at nine sits blank — I'm the only deadline "
    "you've met all semester, and I came with instructions."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
