import os
import tempfile
import unittest

from PIL import Image

from src.image_crypto import encrypt_image_file, decrypt_image_file


def _collect_pixels(image: Image.Image):
    width, height = image.size
    return [image.getpixel((x, y)) for y in range(height) for x in range(width)]


class ImageCryptoTest(unittest.TestCase):
    def test_encrypt_and_decrypt_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            original = os.path.join(tmp_dir, "original.png")
            encrypted = os.path.join(tmp_dir, "encrypted.png")
            decrypted = os.path.join(tmp_dir, "restored.png")

            Image.new("RGB", (4, 2), (10, 20, 30)).save(original)

            encrypt_image_file(original, encrypted, "secret-key")
            decrypt_image_file(encrypted, decrypted, "secret-key")

            original_img = Image.open(original).convert("RGB")
            decrypted_img = Image.open(decrypted).convert("RGB")

            self.assertEqual(_collect_pixels(original_img), _collect_pixels(decrypted_img))

    def test_wrong_key_does_not_restore_image(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            original = os.path.join(tmp_dir, "original.jpg")
            encrypted = os.path.join(tmp_dir, "encrypted.jpg")
            decrypted = os.path.join(tmp_dir, "restored.jpg")

            Image.new("RGB", (3, 2), (255, 0, 128)).save(original)

            encrypt_image_file(original, encrypted, "alpha")
            decrypt_image_file(encrypted, decrypted, "wrong")

            original_img = Image.open(original).convert("RGB")
            decrypted_img = Image.open(decrypted).convert("RGB")

            self.assertNotEqual(_collect_pixels(original_img), _collect_pixels(decrypted_img))


if __name__ == "__main__":
    unittest.main()
