"""Command-line helper for encrypting an image."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.image_crypto import encrypt_image_file


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Encrypt an image using pixel manipulation")
    parser.add_argument("input_path", help="Path to the image to encrypt")
    parser.add_argument("output_path", help="Destination path for the encrypted image")
    parser.add_argument("secret_key", help="Secret key used for encryption")
    args = parser.parse_args()

    encrypt_image_file(args.input_path, args.output_path, args.secret_key)
    print(f"Encryption completed: {args.output_path}")


if __name__ == "__main__":
    main()
