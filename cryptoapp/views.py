import os
import base64
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding, ec
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidSignature
from cryptography.fernet import Fernet


def to_b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode('utf-8')


def from_b64(data: str) -> bytes:
    return base64.urlsafe_b64decode(data.encode('utf-8'))


def generate_rsa_keys():
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return private_pem.decode(), public_pem.decode()


def rsa_encrypt(public_pem: str, plaintext: str):
    public_key = serialization.load_pem_public_key(public_pem.encode())
    ciphertext = public_key.encrypt(
        plaintext.encode('utf-8'),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
    return to_b64(ciphertext)


def rsa_decrypt(private_pem: str, ciphertext_b64: str):
    private_key = serialization.load_pem_private_key(private_pem.encode(), password=None)
    ciphertext = from_b64(ciphertext_b64)
    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
    return plaintext.decode('utf-8')


def generate_ec_keys():
    private_key = ec.generate_private_key(ec.SECP256R1())
    public_key = private_key.public_key()

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return private_pem.decode(), public_pem.decode()


def ec_sign(private_pem: str, message: str):
    private_key = serialization.load_pem_private_key(private_pem.encode(), password=None)
    signature = private_key.sign(message.encode('utf-8'), ec.ECDSA(hashes.SHA256()))
    return to_b64(signature)


def ec_verify(public_pem: str, message: str, signature_b64: str):
    public_key = serialization.load_pem_public_key(public_pem.encode())
    signature = from_b64(signature_b64)
    try:
        public_key.verify(signature, message.encode('utf-8'), ec.ECDSA(hashes.SHA256()))
        return True
    except InvalidSignature:
        return False


def generate_aes_key():
    return to_b64(AESGCM.generate_key(bit_length=256))


import os

def aes_encrypt(key_b64: str, plaintext: str):
    key = from_b64(key_b64)
    aesgcm = AESGCM(key)
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, plaintext.encode('utf-8'), None)
    return to_b64(nonce + ciphertext)


def aes_decrypt(key_b64: str, ciphertext_b64: str):
    key = from_b64(key_b64)
    data = from_b64(ciphertext_b64)
    nonce, ct = data[:12], data[12:]
    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(nonce, ct, None)
    return plaintext.decode('utf-8')


def generate_fernet_key():
    return Fernet.generate_key().decode('utf-8')


def fernet_encrypt(key: str, plaintext: str):
    f = Fernet(key.encode('utf-8'))
    return f.encrypt(plaintext.encode('utf-8')).decode('utf-8')


def fernet_decrypt(key: str, token: str):
    f = Fernet(key.encode('utf-8'))
    return f.decrypt(token.encode('utf-8')).decode('utf-8')


@require_http_methods(['GET', 'POST'])
def crypto_workbench(request):
    context = {
        'message': '',
        'rsa_private_key': '',
        'rsa_public_key': '',
        'ec_private_key': '',
        'ec_public_key': '',
        'aes_key': '',
        'fernet_key': '',
        'output': '',
    }

    if request.method == 'GET':
        rsa_private, rsa_public = generate_rsa_keys()
        ec_private, ec_public = generate_ec_keys()
        aes_key = generate_aes_key()
        fernet_key = generate_fernet_key()

        context.update({
            'rsa_private_key': rsa_private,
            'rsa_public_key': rsa_public,
            'ec_private_key': ec_private,
            'ec_public_key': ec_public,
            'aes_key': aes_key,
            'fernet_key': fernet_key,
        })

    else:
        algo = request.POST.get('algorithm', 'rsa')
        action = request.POST.get('action', 'encrypt')
        plaintext = request.POST.get('plaintext', '')

        context.update({
            'rsa_private_key': request.POST.get('rsa_private_key', ''),
            'rsa_public_key': request.POST.get('rsa_public_key', ''),
            'ec_private_key': request.POST.get('ec_private_key', ''),
            'ec_public_key': request.POST.get('ec_public_key', ''),
            'aes_key': request.POST.get('aes_key', ''),
            'fernet_key': request.POST.get('fernet_key', ''),
            'plaintext': plaintext,
        })

        try:
            if algo == 'rsa':
                if action == 'encrypt':
                    context['output'] = rsa_encrypt(context['rsa_public_key'], plaintext)
                else:
                    context['output'] = rsa_decrypt(context['rsa_private_key'], request.POST.get('ciphertext', ''))

            elif algo == 'ecc':
                if action == 'sign':
                    context['output'] = ec_sign(context['ec_private_key'], plaintext)
                else:
                    valid = ec_verify(context['ec_public_key'], request.POST.get('signed_text', ''), request.POST.get('signature', ''))
                    context['output'] = 'Signature valid' if valid else 'Signature invalid'

            elif algo == 'aes':
                if action == 'encrypt':
                    context['output'] = aes_encrypt(context['aes_key'], plaintext)
                else:
                    context['output'] = aes_decrypt(context['aes_key'], request.POST.get('ciphertext', ''))

            elif algo == 'fernet':
                if action == 'encrypt':
                    context['output'] = fernet_encrypt(context['fernet_key'], plaintext)
                else:
                    context['output'] = fernet_decrypt(context['fernet_key'], request.POST.get('ciphertext', ''))

        except Exception as e:
            context['output'] = f'Error: {e}'

    return render(request, 'cryptoapp/index.html', context)
