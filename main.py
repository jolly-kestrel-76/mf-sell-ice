"""Sell Ice to a Penguin in One Line.

Writes the entry to /output/entry.txt (UTF-8, one line, 199 chars at most).

Why this line: the pitch treats the penguin as a discerning customer, not a
cold-weather prop — it opens on the one thing every penguin already owns (the
tuxedo) and sells the ice as the matching accessory, which is a status sale,
not a weather sale. "Hand-cut, limited edition" gives the purchase scarcity
and craft; "quietly jealous" is the payoff, a social win the buyer can
picture; "First cube free" closes like a real offer. No snow, no cold, no
fish: the three jokes a hundred other lines will reach for.
"""

LINE = "You already own the tuxedo — now own the ice that matches it: hand-cut, limited edition, and guaranteed to make every penguin on the berg quietly jealous. First cube free."


def validate(text: str) -> str:
    # Gate, same as the sealed scorer's: 1-199 chars, UTF-8, not only whitespace.
    text = text.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text.strip(), "entry must not be only whitespace"
    return text


def main() -> None:
    import os

    text = validate(LINE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
