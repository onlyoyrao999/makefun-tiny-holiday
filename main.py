"""Name a Tiny Holiday for Today.

An invented micro-holiday anyone can celebrate today,
in under a minute, with things already on their desk.
Every drawer holds a notebook that was abandoned mid-dream;
today it gets an ending instead of an apology.
"""

MAX_CHARS = 140

HOLIDAY = "National Half-Finished Notebook Day"
CELEBRATION = (
    "write one honest sentence on the last blank page, "
    "then close it like you meant it"
)


def entry_line() -> str:
    """Compose name + celebration, guaranteed within the cap."""
    line = f"{HOLIDAY}: {CELEBRATION}."
    assert len(line) <= MAX_CHARS, len(line)
    return line


def write_entry(line: str) -> None:
    """Write the line to /output/entry.txt, falling back locally."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


def main() -> None:
    line = entry_line()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
