"""Write the make.fun Pillow Text bounty entry to the required output path."""

import os


ENTRY_TEXT = "Please wash me. I have seen a thousand nights and at least one of them involved soup."
OUTPUT_DIRECTORY = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIRECTORY, "entry.txt")
MAX_ENTRY_LENGTH = 140


def validate_entry(text: str) -> None:
    """Reject empty, multi-line, or over-limit entry text."""
    if not text:
        raise ValueError("entry text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(f"entry text must be at most {MAX_ENTRY_LENGTH} characters")


def write_entry(text: str, output_directory: str, output_path: str) -> None:
    """Validate and write the exact entry text without adding a newline."""
    validate_entry(text)
    os.makedirs(output_directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as output_file:
        output_file.write(text)


def main() -> None:
    write_entry(ENTRY_TEXT, OUTPUT_DIRECTORY, OUTPUT_PATH)


if __name__ == "__main__":
    main()
