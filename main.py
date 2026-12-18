"""One-line entry: the cat's out-of-office reply."""

from pathlib import Path

LINE = (
    "Out of office until the 2 PM sunbeam leaves the rug; for urgent matters, "
    "drop a hair tie by the fridge, otherwise your email will be knocked off "
    "the desk in the order received."
)


def write_entry() -> None:
    for candidate in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
