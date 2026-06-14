"""Utility helpers for the image encryption project."""

from __future__ import annotations

import hashlib
from pathlib import Path

from PIL import Image, UnidentifiedImageError


def validate_key(secret_key: str) -> str:
    """Validate that the user provided a non-empty secret key."""
    if secret_key is None or not secret_key.strip():
        raise ValueError("Secret key cannot be empty.")
    return secret_key.strip()


def derive_key_value(secret_key: str) -> int:
    """Create a deterministic key value from the secret key."""
    digest = hashlib.sha256(secret_key.encode("utf-8")).digest()
    return int.from_bytes(digest[:2], byteorder="big") % 200 + 1


def load_rgb_image(image_path: str) -> Image.Image:
    """Open an image and ensure it is converted to RGB format."""
    path = Path(image_path).expanduser().resolve()
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"Image file not found: {image_path}")

    try:
        with Image.open(path) as image:
            return image.convert("RGB")
    except UnidentifiedImageError as exc:
        raise ValueError("Invalid image file. Please provide a valid PNG or JPG image.") from exc
    except OSError as exc:
        raise ValueError("Unable to read the image. The file may be corrupted or unsupported.") from exc


def save_image(image: Image.Image, output_path: str) -> None:
    """Create parent directories and save the image to disk."""
    output = Path(output_path).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output)
