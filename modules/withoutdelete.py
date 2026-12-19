import pathlib
from .lsafile_decrypter import decrypt_file_full, decrypt_LSAfile
from .lsavfile_decrypter import decrypt_file_header, decrypt_LSAVfile
from .outputpath_creator import output_path

def without_delete(filepath, file_extension):
    try:
        if not pathlib.Path(filepath).is_file():
            return "File does not exist!"

        elif file_extension == "lsav":
            decrypted_data = decrypt_file_header(filepath)
            restored_file_path = output_path(filepath, file_extension, decrypted_data)
            if restored_file_path.exists():
                return f"File already exists: {restored_file_path}"
            else:
                decrypt_LSAVfile(restored_file_path, decrypted_data)
                return f"Done! File saved as {restored_file_path}"

        elif file_extension == "lsa":
            decrypted_data = decrypt_file_full(filepath)
            restored_file_path = output_path(filepath, file_extension, decrypted_data)
            if restored_file_path.exists():
                return f"File already exists: {restored_file_path}"
            else:
                decrypt_LSAfile(restored_file_path, decrypted_data)
                return f"Done! File saved as {restored_file_path}"
        else:
            return "Unsupported file format!"

    except FileNotFoundError:
        return "Error: The specified file could not be found!"

    except PermissionError:
        return "Error: Permission denied. Check file access permissions!"

    except OSError as error:
        return f"File system error: {error}"

    except Exception as error:
        return f"Unexpected error: {error}"