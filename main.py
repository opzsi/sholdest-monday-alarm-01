"""Monday alarm excuse, one line."""

import os

ENTRY = (
    "My alarm rang politely in the other room, so Monday dressed me "
    "wrong, hid my keys, and sent me sprinting for the bus holding "
    "toast like a boarding pass."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
