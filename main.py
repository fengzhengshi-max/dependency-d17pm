"""Write the one-line entry for the Just One More Dependency bounty."""

import os

LINE = (
    "Just one more dependency — a 2MB uninstaller for the other 847; "
    "it hasn't been updated since 2016 and, naturally, depends on all of them."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
