# CryptoPlayground: Cryptographic Algorithm Visualizer

## Overview
CryptoPlayground is a web-based Proof of Concept (POC) built with Python and Django. It allows users to interactively explore and understand the differences between Asymmetric (RSA) and Symmetric (AES/Fernet) encryption algorithms. 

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
   git clone [https://github.com/yourusername/cryptoplayground.git](https://github.com/yourusername/cryptoplayground.git)
   cd cryptoplayground
