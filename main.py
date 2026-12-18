"""Entry: the excuse texted to a boss after waking two hours late."""

import os

EXCUSE = (
    "Sorry boss, my alarm clock filed for divorce at dawn and "
    "kept the snooze button in the settlement."
)


def validate(line: str) -> str:
    """Enforce the form: one message under 25 words and 180 characters."""
    if "\n" in line.strip():
        raise ValueError("excuse must be a single line")
    if len(line.split()) >= 25:
        raise ValueError("excuse must stay under 25 words")
    if len(line) > 180:
        raise ValueError("excuse must fit in 180 characters")
    if "sorry" not in line.lower():
        raise ValueError("excuse should at least start with sorry")
    return line


def main() -> None:
    line = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
