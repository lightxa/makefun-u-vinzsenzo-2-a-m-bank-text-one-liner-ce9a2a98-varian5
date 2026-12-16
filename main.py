"""Bank text one-liner entry.

A 2 a.m. alert that turns a declined, cat-free purchase into
a small shared disappointment with an imaginary cat.
"""

from pathlib import Path

# The alert is assembled from its beats so each fact stays
# visible: time, amount, purchase, balance, and verdict.
_BEATS = (
    "2:05 AM: $699.99 for a self-cleaning litter box.",
    "You don't own a cat.",
    "Balance $11.47, rent due Friday.",
    "I asked the imaginary cat.",
    "We're both disappointed.",
)


def compose() -> str:
    """Join the beats into the single bank-text line."""
    return " ".join(_BEATS)



def main() -> None:
    line = compose()
    assert len(line) < 180, len(line)
    assert "\n" not in line
    print(line)
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
