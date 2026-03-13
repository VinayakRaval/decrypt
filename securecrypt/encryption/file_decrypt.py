from cryptography.fernet import Fernet

def decrypt_file(file_path,key):

    cipher = Fernet(key)

    with open(file_path,"rb") as f:
        data = f.read()

    decrypted = cipher.decrypt(data)

    original_file = file_path.replace(".enc","")

    with open(original_file,"wb") as f:
        f.write(decrypted)

    return "File Decrypted Successfully"