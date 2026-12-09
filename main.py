"""Small Refactor, 214 Files, One Line.

Writes one deadpan commit message to /output/entry.txt: an AI agent's
understatement after a "small refactor" that quietly touched 214 files.

Pure standard library, deterministic, no network at runtime.
"""

import os
from pathlib import Path

MESSAGE = "small refactor: renamed one variable, updated 214 files to match"


def output_path() -> Path:
    """Where the harness expects the entry; overridable for local tests."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(path: Path) -> str:
    """Write the single-line entry as UTF-8 and return it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(MESSAGE + "\n", encoding="utf-8")
    return MESSAGE


def main() -> None:
    write_entry(output_path())


if __name__ == "__main__":
    main()
