"""Write the one-line excuse to the entry file."""

from pathlib import Path

ENTRY = (
    "It works on my machine because my .env, March cache, and lucky "
    "admin123 row all live there rent-free; at 9:01 our CFO clicked Checkout "
    "twice and met production."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT
    assert ENTRY.strip() == ENTRY
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"{len(ENTRY)}/{LIMIT} chars")


if __name__ == "__main__":
    main()
