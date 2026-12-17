import os
from .decrypter import decrypt_data

def decrypt_file_header(file_path):
    file_size = os.path.getsize(file_path)

    header_size = max(min(1024, file_size), 16)

    with open(file_path, "rb") as file:
        encrypted_header = file.read(header_size)
        remaining_data = file.read()

    decrypted_header = decrypt_data(encrypted_header)

    return decrypted_header + remaining_data

def decrypt_LSAVfile(output_path, decrypted_data):
    with open(output_path, "wb") as file:
        file.write(decrypted_data)

    return output_path