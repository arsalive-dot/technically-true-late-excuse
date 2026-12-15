import os

ENTRY = (
    "Sorry I'm late: one goose crossed in front of my car, then six "
    "goslings in single file, then the adult in charge waddled back "
    "for the one they'd forgotten."
)


def main():
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be between 1 and 180 characters")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    final_path = os.path.join(output_dir, "entry.txt")
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(temp_path, 0o644)
    os.replace(temp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
