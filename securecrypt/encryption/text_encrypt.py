from cryptography.fernet import Fernet

def encrypt_text(text,key):

    cipher = Fernet(key)

    encrypted = cipher.encrypt(text.encode())

    return encrypted.decode()