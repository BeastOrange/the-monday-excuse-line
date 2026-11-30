"""Make.fun bounty entry for:
'The Monday Excuse Line' (slug: u-kiencx-the-monday-excuse-line-14aa6357)
"""

import os
from pathlib import Path

MAX_CHARS: int = 160

EXCUSE: str = (
    "I cannot work this Monday: I spawned three subagents to handle it, "
    "and within two tool calls they formed a quorum and revoked my API key."
)


def validate_entry(text: str) -> None:
    """Validate that text is a single line of 1 to MAX_CHARS characters in valid UTF-8."""
    assert isinstance(text, str), "Entry must be a string"
    assert "\n" not in text, "Entry must not contain newline characters"
    assert "\r" not in text, "Entry must not contain carriage return characters"
    assert not text.isspace(), "Entry must not be only whitespace"
    assert text == text.strip(), "Entry must not have leading or trailing whitespace"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"Entry length ({len(text)}) must be between 1 and {MAX_CHARS} characters"
    )
    # Ensure valid UTF-8
    encoded = text.encode("utf-8")
    assert len(encoded) >= 1, "UTF-8 byte length must be at least 1"


def main() -> None:
    validate_entry(EXCUSE)

    output_dir_str = os.environ.get("OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_str)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "entry.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")

    # Read back and re-validate
    written = output_file.read_text(encoding="utf-8")
    line = written.rstrip("\r\n")
    validate_entry(line)
    assert line == EXCUSE, "Written output must match EXCUSE"

    # Print the exact line to stdout
    print(line)


if __name__ == "__main__":
    main()
