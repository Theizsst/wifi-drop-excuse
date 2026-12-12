"""Print the router's one-line excuse for dropping the connection."""

import os


LINE = (
    "I didn't drop you: at one bar, 47 devices and the neighbour's microwave "
    "mugged me on channel 6, so I blinked orange and filed for workers' comp."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
