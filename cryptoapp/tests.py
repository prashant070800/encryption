from django.test import TestCase, Client
from . import views

class CryptoFeatureTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_rsa_roundtrip(self):
        priv, pub = views.generate_rsa_keys()
        plaintext = 'hello rsa'
        ct = views.rsa_encrypt(pub, plaintext)
        pt = views.rsa_decrypt(priv, ct)
        self.assertEqual(pt, plaintext)

    def test_ecc_sign_verify_success(self):
        priv, pub = views.generate_ec_keys()
        msg = 'hello ecc'
        signature = views.ec_sign(priv, msg)
        self.assertTrue(views.ec_verify(pub, msg, signature))

    def test_ecc_sign_verify_failure(self):
        priv, pub = views.generate_ec_keys()
        msg = 'hello ecc'
        badmsg = 'hello bad ecc'
        signature = views.ec_sign(priv, msg)
        self.assertFalse(views.ec_verify(pub, badmsg, signature))

    def test_aes_gcm_roundtrip(self):
        key = views.generate_aes_key()
        plaintext = 'hello aes'
        ct = views.aes_encrypt(key, plaintext)
        pt = views.aes_decrypt(key, ct)
        self.assertEqual(pt, plaintext)

    def test_fernet_roundtrip(self):
        key = views.generate_fernet_key()
        plaintext = 'hello fernet'
        token = views.fernet_encrypt(key, plaintext)
        pt = views.fernet_decrypt(key, token)
        self.assertEqual(pt, plaintext)

    def test_crypto_workbench_get(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('rsa_private_key', response.context)

    def test_crypto_workbench_post_rsa_encrypt(self):
        response = self.client.get('/')
        pub = response.context['rsa_public_key']
        priv = response.context['rsa_private_key']
        response = self.client.post('/', {'algorithm':'rsa', 'action':'encrypt', 'plaintext':'abc', 'rsa_public_key':pub, 'rsa_private_key':priv})
        self.assertEqual(response.status_code, 200)
        self.assertIn('output', response.context)
