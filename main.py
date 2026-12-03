import os

LINE = "Most meetings aren't held to make a decision — they're held so everyone can be seen agreeing with one that was already made."


def main():
    os.makedirs("/output", exist_ok=True)
    # Write exactly one sentence, no trailing newline, so the file is the line itself.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
