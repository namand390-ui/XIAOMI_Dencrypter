from .cipher import aesoperation

def decrypt_data(encrypted_data: bytes):
    cipher = aesoperation()
    decrypted_data = cipher.decrypt(encrypted_data)

    return decrypted_data