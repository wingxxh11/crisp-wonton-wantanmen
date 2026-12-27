import os
import sys

ENTRY = (
    "Fry 6 pork wontons till bases crisp; pour 350ml chicken-dashi "
    "broth over 30ml shoyu tare, 120g thin noodles 75s; top wontons "
    "crisp-side up, ajitama, negi; 1 tsp chili oil last, crunch in "
    "every slurp."
)


def validate(text):
    if "\n" in text or "\r" in text:
        raise SystemExit("validation failed: entry contains a newline")
    if text != text.strip():
        raise SystemExit("validation failed: entry has leading or trailing whitespace")
    stripped = text.strip()
    if not (1 <= len(stripped) <= 200):
        raise SystemExit(f"validation failed: entry is {len(stripped)} chars, must be 1-200")
    terminators = ".!?"
    if any(ch in terminators for ch in stripped[:-1]):
        raise SystemExit(f"validation failed: entry contains an internal sentence terminator: {text!r}")
    if stripped[-1] not in terminators:
        raise SystemExit(f"validation failed: entry does not end with a sentence terminator: {text!r}")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
