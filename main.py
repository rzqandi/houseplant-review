import os

ENTRY = "Two stars. You water me like a fire alarm \u2014 panic, flood, drought \u2014 and call my brown leaf 'character.'"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
