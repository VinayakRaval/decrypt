from Crypto.Cipher import AES
import base64
import hashlib

def generate_key(password):
    return hashlib.sha256(password.encode()).digest()

def decrypt_text(encrypted,password):

    data = base64.b64decode(encrypted)

    key = generate_key(password)

    nonce = data[:16]
    tag = data[16:32]
    ciphertext = data[32:]

    cipher = AES.new(key,AES.MODE_EAX,nonce=nonce)

    decrypted = cipher.decrypt_and_verify(ciphertext,tag)

    return decrypted.decode()