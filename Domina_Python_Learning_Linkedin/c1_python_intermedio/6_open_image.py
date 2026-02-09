"""
Open an image using Pillow.

Requires: pip install pillow
Tip: run with `python open_image.py`
"""

from pathlib import Path
from typing import Union

from PIL import Image, UnidentifiedImageError

PathLike = Union[str, Path]


def open_image(path: PathLike) -> None:
    """Open and display an image file, printing basic metadata."""
    image_path = Path(path)
    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    try:
        with Image.open(image_path) as image:
            print(f"Format: {image.format}")
            print(f"Size: {image.size[0]}x{image.size[1]}")
            print(f"Mode: {image.mode}")
            image.show()
    except UnidentifiedImageError as exc:
        raise ValueError(f"Not a valid image file: {image_path}") from exc


if __name__ == "__main__":
    # Use a path relative to this script so it works from any CWD
    script_dir = Path(__file__).resolve().parent
    image_path = script_dir / "Image" / "watermelon.jpg"
    open_image(image_path)
