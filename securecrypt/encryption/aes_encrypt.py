from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64
import hashlib

def generate_key(password):
    return hashlib.sha256(password.encode()).digest()

def encrypt_text(text,password):

    key = generate_key(password)

    cipher = AES.new(key,AES.MODE_EAX)

    ciphertext,tag = cipher.encrypt_and_digest(text.encode())

    encrypted = base64.b64encode(cipher.nonce + tag + ciphertext).decode()

    return encrypted