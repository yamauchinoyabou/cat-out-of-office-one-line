"""One-line entry for the Cat's Out-of-Office comedy contest."""

from pathlib import Path

ENTRY = (
    "Out of office until the 2 PM sunbeam leaves the rug; for urgent matters, "
    "drop a hair tie by the fridge, otherwise your email will be knocked off "
    "the desk in the order received."
)

PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("./entry.txt")


def write_entry(text: str = ENTRY) -> Path:
    """Write the entry line with a trailing newline to /output/entry.txt or ./entry.txt."""
    payload = f"{text}\n"
    for target in (PRIMARY_OUTPUT, FALLBACK_OUTPUT):
        try:
            target.write_text(payload, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("Failed to write entry to primary or fallback path")


def main() -> None:
    """Write and print the contest entry."""
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
