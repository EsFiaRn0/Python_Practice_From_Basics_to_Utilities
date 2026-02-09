"""
List files in a directory.

Tip: run with `python 8_list_files.py`
"""

from pathlib import Path
from typing import List


def list_files(path: Path) -> List[str]:
    """Return file names (not directories) in the given path."""
    if not path.exists():
        raise FileNotFoundError(f"Directory not found: {path}")
    if not path.is_dir():
        raise NotADirectoryError(f"Not a directory: {path}")

    return [item.name for item in path.iterdir() if item.is_file()]


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    files = list_files(base_dir)
    print(files)
