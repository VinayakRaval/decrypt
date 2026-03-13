from cryptography.fernet import Fernet
import os

def generate_key():

    if not os.path.exists("secret.key"):

        key = Fernet.generate_key()

        with open("secret.key","wb") as f:
            f.write(key)

    else:

        with open("secret.key","rb") as f:
            key = f.read()

    return key