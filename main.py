import os

LINE = (
    "It works on my machine because my machine holds the only copy of the "
    ".env file, three uncommitted fixes, and Dana's staging password on a "
    "sticky note, so that README is not documentation, it is a ransom note."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
