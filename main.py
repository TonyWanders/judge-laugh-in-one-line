"""Make the Judge Laugh in One Line.

Writes a single funny line (200 characters or fewer) to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
"""

from pathlib import Path
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = "I told my houseplants I was proud of them, and now they refuse to die out of pure guilt."

OUTPUT_PATH = Path("/output/entry.txt")


def resolve_output_path() -> Path:
    """First argument wins, then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return OUTPUT_PATH


def write_entry(path: Path, text: str) -> None:
    """Create the output directory and write the entry text to path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    write_entry(resolve_output_path(), LINE)


if __name__ == "__main__":
    main()
