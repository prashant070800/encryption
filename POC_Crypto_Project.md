# CryptoPlayground POC - Asymmetric + Symmetric Crypto Learning

## Objective
Build an interactive proof-of-concept (POC) to learn asymmetric and symmetric cryptography in Python.

- Asymmetric algorithms: RSA (encrypt/decrypt), ECC (sign/verify)
- Symmetric algorithms: AES-GCM (encrypt/decrypt), Fernet (encrypt/decrypt)
- Django backend + HTML templates for user interaction.

---

## Project layout

- `manage.py` - Django CLI entrypoint.
- `crypto_poc/` - Django project settings + URL configuration.
- `cryptoapp/` - Main app with views and templates.
- `cryptoapp/templates/cryptoapp/index.html` - UI to choose algorithm and actions.
- `requirements.txt` - Django + cryptography dependency.

---

## Concepts in depth

### 1. RSA (Asymmetric encrypt/decrypt)
- Public/private key pair (2048-bit RSA).
- `RSA-OAEP` + `SHA-256` for safe hybrid encryption.
- `encrypt` uses public key, `decrypt` uses private key.

### 2. ECC (Asymmetric sign/verify)
- `secp256r1` curve.
- `ECDSA` + `SHA-256`: sign a message and verify signature.
- Not direct data encryption; demonstrates authenticity and non-repudiation.

### 3. AES-GCM (Symmetric encryption)
- AES 256-bit key.
- Galois/Counter Mode for confidentiality + integrity.
- Random nonce, output bundle = nonce + ciphertext.

### 4. Fernet (Symmetric easy-to-use)
- High-level from `cryptography` package.
- AES CBC + HMAC and versioning.

---

## Running locally

1. Create venv:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py migrate
```

3. Start server:
```bash
python manage.py runserver
```

4. Open: http://127.0.0.1:8000/

---

## Usage flow

1. Generate keys by visiting page (auto-filled).
2. Select algorithm.
3. Write plaintext.
4. Encrypt/Sign.
5. Copy ciphertext/signature.
6. Select Decrypt/Verify and submit with ciphertext.

---

## Resume bullets

- Designed and implemented an interactive Django-based cryptography lab to demonstrate RSA, ECC, AES-GCM, and Fernet.
- Integrated `cryptography` library for secure key generation, asymmetric encryption/decryption, signature verification, and symmetric cipher flows.
- Built front-end templates for user-driven algorithm selection, key management, and real-time crypto transformation inspection.

---

## Next steps (Symmetric focus)

- Add password-based key exchange using PBKDF2.
- Add `ChaCha20-Poly1305`.
- Add key storage safe mode (encrypted config file).
- Add user authentication + per-user keypairs.
