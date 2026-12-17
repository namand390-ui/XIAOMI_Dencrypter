from .decrypter import decrypt_data

def decrypt_file_full(file_path):
    with open(file_path, "rb") as file:
        encrypted_data = file.read()

    return decrypt_data(encrypted_data)

def decrypt_LSAfile(output_path, decrypted_data):
    with open(output_path, "wb") as file:
        file.write(decrypted_data)

    return output_path