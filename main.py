import pathlib
from modules.lsafile_decrypter import decrypt_file_full, decrypt_LSAfile
from modules.lsavfile_decrypter import decrypt_file_header, decrypt_LSAVfile
from modules.outputpath_creator import output_path
import send2trash

file = str(input("Enter your file path:\n"))
filepath = file.strip()

filepath = filepath.strip('"')

filepath = filepath.replace("\\", "/")
file_extension = pathlib.Path(filepath).suffix.lstrip(".").lower()

try:
    if not pathlib.Path(filepath).is_file():
        print("File does not exist!")

    elif file_extension == "lsav":
        decrypted_data = decrypt_file_header(filepath)
        restored_file_path = output_path(filepath, file_extension)

        if restored_file_path.exists():
            print(f"File already exists: {restored_file_path}")
        else:
            decrypt_LSAVfile(restored_file_path, decrypted_data)
            print(f"Done! File saved as {restored_file_path}")

            try:
                send2trash.send2trash(str(pathlib.Path(filepath).resolve()))
                print("Original encrypted file moved to Recycle Bin.")
            except Exception as error:
                print(f"Could not move original file to Recycle Bin: {error}")

    elif file_extension == "lsa":
        decrypted_data = decrypt_file_full(filepath)
        restored_file_path = output_path(filepath, file_extension)

        if restored_file_path.exists():
            print(f"File already exists: {restored_file_path}")
        else:
            decrypt_LSAfile(restored_file_path, decrypted_data)
            print(f"Done! File saved as {restored_file_path}")

            try:
                send2trash.send2trash(str(pathlib.Path(filepath).resolve()))
                print("Original encrypted file moved to Recycle Bin.")
            except Exception as error:
                print(f"Could not move original file to Recycle Bin: {error}")

    else:
        print("Unsupported file format!")

except FileNotFoundError:
    print("Error: The specified file could not be found!")

except PermissionError:
    print("Error: Permission denied. Check file access permissions!")

except OSError as error:
    print(f"File system error: {error}")

except Exception as error:
    print(f"Unexpected error: {error}")
