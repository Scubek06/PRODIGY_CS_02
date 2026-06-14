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

