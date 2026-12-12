"""Write one instant-noodle pack's Yelp review to /output/entry.txt."""

import os

LINE = (
    "★★☆☆☆ He bought me in a 12-pack Monday 'for emergencies'; "
    "at 2am Thursday, the emergency was Thursday."
)


def validate(line: str) -> str:
    """Hold the line to the gate: 1-199 characters, one line, not blank."""
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    return line


def main() -> None:
    # The review is the whole entry: the packet rates its owner itself.
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
