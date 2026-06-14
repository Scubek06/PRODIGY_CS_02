"""Main user interface for the image encryption project."""

from __future__ import annotations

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


def main() -> None:
    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            try:
                input_path = prompt_text("Enter image path")
                output_path = prompt_text("Enter encrypted output path")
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
                input_path = prompt_text("Enter encrypted image path")
                output_path = prompt_text("Enter decrypted output path")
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
