# Task-02: Pixel Manipulation for Image Encryption

## Prodigy InfoTech Cyber Security Internship

### Objective
This project demonstrates a simple image encryption tool built with Python and Pillow. It uses deterministic pixel shuffling and reversible RGB transformations to show how basic pixel-level manipulation can encrypt and decrypt images.

### Features
- Encrypt images with a user-defined secret key
- Decrypt images using the same key
- Support for PNG and JPG files
- CLI-based menu interface
- Modular Python architecture with reusable functions

### Technologies Used
- Python 3
- Pillow

### Installation
Install the dependencies with:

```bash
pip install -r requirements.txt
```

### Running the Project
Start the CLI application with:

```bash
python main.py
```

### Important Note About File Paths
This project works on one image at a time. The encryption and decryption process reads one image file, transforms its pixels, and writes a new output image file.

When you select the output path with the file chooser, the program asks you to choose a file path for the encrypted or decrypted image. It is normal to choose a new output file name, not an existing image that you want to keep unchanged.

If you choose the same image file again as the output path, the original file will be overwritten because the program saves the result to that location. This is expected behavior for the current implementation.

### How to Use the Program
1. Run the application with `python main.py`.
2. Choose option `1` to encrypt an image or option `2` to decrypt an image.
3. When the program asks for an image path, you can type a full Windows path such as `C:\Users\YourName\Pictures\sample.jpg`.
4. If you prefer, type `browse` and select the image using the Windows file explorer.
5. When the prompt asks for the output path, type a new output file name, for example:
   - `C:\Users\YourName\Pictures\sample_encrypted.png`
   - `C:\Users\YourName\Pictures\sample_decrypted.png`
6. Use the same secret key for decryption that you used during encryption.
7. Keep the original image file separate from the encrypted/decrypted output files.

### Recommended Workflow
- Keep your original image in one location.
- Save the encrypted version in a separate output file.
- Save the decrypted version in another output file.
- Do not use the same path for both input and output in the same run.

### Encryption Workflow
1. Load the image
2. Convert it to RGB
3. Derive a deterministic key value
4. Shuffle pixel positions using the secret key
5. Apply reversible RGB shifts
6. Save the encrypted image

### Decryption Workflow
1. Load the encrypted image
2. Reverse RGB shifts
3. Undo the pixel shuffle using the same secret key
4. Save the recovered original image

### Folder Structure
```text
Task-02-Pixel_Manipulation_for_Image_Encryption/
├── src/
│   ├── image_crypto.py
│   ├── encrypt.py
│   ├── decrypt.py
│   └── utils.py
├── sample_images/
│   ├── original/
│   └── encrypted/
├── screenshots/
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

### Example Usage
```bash
python src/encrypt.py sample_images/original/input.png sample_images/encrypted/output.png secret-key
python src/decrypt.py sample_images/encrypted/output.png sample_images/original/restored.png secret-key
```

You can also use full Windows paths in the CLI:

```bash
python src/encrypt.py "C:\Users\YourName\Pictures\sample.jpg" "C:\Users\YourName\Pictures\sample_encrypted.png" secret-key
python src/decrypt.py "C:\Users\YourName\Pictures\sample_encrypted.png" "C:\Users\YourName\Pictures\sample_decrypted.png" secret-key
```

### Screenshots Section
Screenshots captured during testing are stored in the screenshots/ folder.

### Learning Outcomes
- Understand basic pixel manipulation for encryption
- Explore reversible transformations and deterministic key usage
- Practice modular Python project design

### Future Improvements
- Add stronger encryption algorithms and AES integration
- Support additional image formats
- Build a GUI version for easier interaction

### Author

