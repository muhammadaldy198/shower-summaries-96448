"""Write the redo15 one-line joke to /output/entry.txt."""
import os

LINE = "My smart shower learned my singing and shuts off every chorus, so I bathe in summaries."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
