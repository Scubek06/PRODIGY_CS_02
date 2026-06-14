"""Main user interface for the image encryption project."""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog

from src.image_crypto import decrypt_image_file, encrypt_image_file
from src.utils import load_rgb_image, validate_key


def show_menu() -> None:
    print("=" * 38)
    print("IMAGE ENCRYPTION TOOL")
    print("=" * 38)
    print("1. Encrypt Image")
    print("2. Decrypt Image")
    print("3. Exit")
    print("=" * 38)


def prompt_text(label: str) -> str:
    return input(f"{label}: ").strip()


def browse_for_path(label: str, save_mode: bool = False) -> str:
    """Open a Windows-style file chooser for image input or output paths."""
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    try:
        if save_mode:
            selected = filedialog.asksaveasfilename(
                title=f"Select output file for {label}",
                defaultextension=".png",
                filetypes=[
                    ("PNG files", "*.png"),
                    ("JPG files", "*.jpg;*.jpeg"),
                    ("All files", "*.*"),
                ],
            )
        else:
            selected = filedialog.askopenfilename(
                title=f"Select image file for {label}",
                filetypes=[
                    ("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif;*.tif;*.tiff"),
                    ("All files", "*.*"),
                ],
            )
    finally:
        root.destroy()

    return selected


def prompt_for_path(label: str, save_mode: bool = False) -> str:
    """Allow manual entry or browsing to any absolute system path."""
    raw_value = prompt_text(f"{label} (type 'browse' to use file explorer)")
    if not raw_value:
        raw_value = browse_for_path(label, save_mode=save_mode)
    elif raw_value.lower() == "browse":
        raw_value = browse_for_path(label, save_mode=save_mode)

    return Path(raw_value).expanduser().resolve().as_posix() if raw_value else ""


def main() -> None:
    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            try:
                input_path = prompt_for_path("Enter image path")
                output_path = prompt_for_path("Enter encrypted output path", save_mode=True)
                secret_key = prompt_text("Enter secret key")
                validate_key(secret_key)
                load_rgb_image(input_path)
                encrypt_image_file(input_path, output_path, secret_key)
                print("Encryption completed successfully.")
            except FileNotFoundError as exc:
                print(f"Error: {exc}")
            except ValueError as exc:
                print(f"Error: {exc}")
            except PermissionError:
                print("Error: Permission denied while writing the output file.")
            except Exception as exc:
                print(f"Unexpected error: {exc}")

        elif choice == "2":
            try:
                input_path = prompt_for_path("Enter encrypted image path")
                output_path = prompt_for_path("Enter decrypted output path", save_mode=True)
                secret_key = prompt_text("Enter secret key")
                validate_key(secret_key)
                load_rgb_image(input_path)
                decrypt_image_file(input_path, output_path, secret_key)
                print("Decryption completed successfully.")
            except FileNotFoundError as exc:
                print(f"Error: {exc}")
            except ValueError as exc:
                print(f"Error: {exc}")
            except PermissionError:
                print("Error: Permission denied while writing the output file.")
            except Exception as exc:
                print(f"Unexpected error: {exc}")

        elif choice == "3":
            print("Exiting the application. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
