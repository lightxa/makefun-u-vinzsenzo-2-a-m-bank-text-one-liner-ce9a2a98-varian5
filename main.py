"""2 A.M. Bank Text: one line from the account itself."""

import os

ENTRY = (
    "2:05 AM: $699.99 for a self-cleaning litter box. "
    "You don't own a cat. "
    "Balance $11.47, rent due Friday. "
    "I asked the imaginary cat. We're both disappointed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 179, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
