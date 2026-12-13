"""Write the one-line review entry to the output file."""

import os

ENTRY = (
    "Being human: I've waved back at eleven strangers who weren't "
    "waving at me; my neighbour now waves first, out of pity ★☆☆☆☆"
)


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
