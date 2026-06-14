"""Core image encryption and decryption logic."""

from __future__ import annotations

import random
from typing import List, Tuple

from PIL import Image

from src.utils import derive_key_value, load_rgb_image, save_image, validate_key

Pixel = Tuple[int, int, int]


def _collect_pixels(image: Image.Image) -> List[Pixel]:
    """Collect RGB pixels without relying on deprecated Pillow helpers."""
    width, height = image.size
    return [image.getpixel((x, y)) for y in range(height) for x in range(width)]


def _build_permutation(size: int, secret_key: str) -> List[int]:
    """Create a deterministic pixel permutation using the supplied key."""
    seed = sum(ord(char) for char in secret_key) * 17 + size
    generator = random.Random(seed)
    order = list(range(size))
    generator.shuffle(order)
    return order


def _inverse_permutation(order: List[int]) -> List[int]:
    """Invert a permutation list so that it can be reversed safely."""
    inverse = [0] * len(order)
    for index, value in enumerate(order):
        inverse[value] = index
    return inverse


def _apply_rgb_transform(pixel: Pixel, key_value: int) -> Pixel:
    """Apply a reversible RGB offset to one pixel."""
    red, green, blue = pixel
    return (
        (red + key_value) % 256,
        (green + key_value + 7) % 256,
        (blue + key_value + 13) % 256,
    )


def _reverse_rgb_transform(pixel: Pixel, key_value: int) -> Pixel:
    """Reverse the RGB offset applied during encryption."""
    red, green, blue = pixel
    return (
        (red - key_value) % 256,
        (green - key_value - 7) % 256,
        (blue - key_value - 13) % 256,
    )


def encrypt_image(image: Image.Image, secret_key: str) -> Image.Image:
    """Encrypt an image using a deterministic pixel shuffle and RGB transformation."""
    secret_key = validate_key(secret_key)
    rgb_image = image.convert("RGB")
    pixels = _collect_pixels(rgb_image)
    key_value = derive_key_value(secret_key)

    width, height = rgb_image.size
    order = _build_permutation(width * height, secret_key)
    shuffled_pixels = [pixels[index] for index in order]

    encrypted_pixels = [_apply_rgb_transform(pixel, key_value) for pixel in shuffled_pixels]

    encrypted = Image.new("RGB", rgb_image.size)
    encrypted.putdata(encrypted_pixels)
    return encrypted


def decrypt_image(image: Image.Image, secret_key: str) -> Image.Image:
    """Decrypt an image by reversing the RGB transform and pixel shuffle."""
    secret_key = validate_key(secret_key)
    rgb_image = image.convert("RGB")
    pixels = _collect_pixels(rgb_image)
    key_value = derive_key_value(secret_key)

    width, height = rgb_image.size
    order = _build_permutation(width * height, secret_key)
    inverse_order = _inverse_permutation(order)

    reversed_rgb = [_reverse_rgb_transform(pixel, key_value) for pixel in pixels]
    restored_pixels = [reversed_rgb[inverse_order[index]] for index in range(len(reversed_rgb))]

    decrypted = Image.new("RGB", rgb_image.size)
    decrypted.putdata(restored_pixels)
    return decrypted


def encrypt_image_file(input_path: str, output_path: str, secret_key: str) -> str:
    """Encrypt an image stored on disk and save the result."""
    image = load_rgb_image(input_path)
    encrypted = encrypt_image(image, secret_key)
    save_image(encrypted, output_path)
    return output_path


def decrypt_image_file(input_path: str, output_path: str, secret_key: str) -> str:
    """Decrypt an encrypted image stored on disk and save the result."""
    image = load_rgb_image(input_path)
    decrypted = decrypt_image(image, secret_key)
    save_image(decrypted, output_path)
    return output_path
