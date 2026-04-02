# CryptoPlayground: Cryptographic Algorithm Visualizer

GitHub repo: https://github.com/prashant070800/encryption

## Overview
CryptoPlayground is a web-based Proof of Concept (POC) built with Python and Django. It allows users to interactively explore and understand the differences between Asymmetric (RSA/ECC) and Symmetric (AES-GCM/Fernet) encryption algorithms.

This tool was built to demonstrate full-stack development skills alongside practical implementation of modern cryptographic standards using the Python `cryptography` library.

## Features
* **Symmetric Encryption (Fernet/AES):** Generate a shared secret key to encrypt and decrypt payloads.
* **Asymmetric Encryption (RSA):** Generate Public/Private key pairs. Encrypt data with the Public Key and decrypt with the Private Key.
* **Interactive UI:** A clean frontend to visualize the transformation of Plaintext -> Ciphertext -> Plaintext.

## Tech Stack
* **Backend:** Python 3.x, Django
* **Cryptography:** Python `cryptography` package
* **Frontend:** HTML5, CSS3, Django Templates

## Local Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/cryptoplayground.git
   cd cryptoplayground
   ```
2. **Create environment and install dependencies:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Run migrations:**
   ```bash
   python manage.py migrate
   ```
4. **Start app:**
   ```bash
   python manage.py runserver
   ```
5. **Open UI:**
   - http://127.0.0.1:8000/

---

## For developers

- `cryptoapp/views.py`: business logic for RSA, ECC, AES-GCM, and Fernet operations.
- `cryptoapp/templates/cryptoapp/index.html`: input fields and algorithm selection.
- `POC_Crypto_Project.md`: detailed POC notes and step-by-step guide.

