import os

ENTRY = (
    "Sorry, I dropped you because the neighbour's microwave was screaming "
    "on my channel and I refuse to lose an argument to a reheated potato."
)


def entry_path(output_dir):
    return os.path.join(output_dir, "entry.txt")


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = entry_path(output_dir)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
