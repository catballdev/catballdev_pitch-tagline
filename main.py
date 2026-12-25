"""Emit the make.fun tagline contest entry into the target output directory.

Reads ``line.txt`` beside this script and writes a world-readable ``entry.txt``
copy deterministically.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt next to this script into the configured output directory."""
    # Resolve relative to this script so execution from any working directory works.
    source_path = Path(__file__).resolve().parent / "line.txt"
    # Read raw bytes so line endings and UTF-8 encoding are preserved verbatim.
    entry_bytes = source_path.read_bytes()

    # Honour MAKEFUN_OUTPUT_DIR when non-empty; fall back to /output for grading.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Ensure the grading harness can read the output regardless of process umask.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
