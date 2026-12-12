"""Write the instant noodles' one-line Yelp review to /output/entry.txt."""

import os

ENTRY = "★★☆☆☆ He bought me in a 12-pack Monday 'for emergencies'; at 2am Thursday, the emergency was Thursday."


def validate(text):
    """Check the entry against the gate rules before writing it.

    The gate requires UTF-8 text of 1-199 characters on a single
    non-blank line, with no leading or trailing padding spaces.
    Raising here keeps a malformed review from ever reaching disk.
    """
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have padding spaces")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
