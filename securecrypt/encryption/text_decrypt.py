from cryptography.fernet import Fernet, InvalidToken

def decrypt_text(text,key):

    cipher = Fernet(key)

    try:
        decrypted = cipher.decrypt(text.encode())
        return decrypted.decode()

    except InvalidToken:
        return "Invalid encrypted text"