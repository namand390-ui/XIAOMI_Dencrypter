import os
import pathlib

def output_path(filepath, fileExtension, decrypted_data=None):
    original_filename = ".".join(pathlib.Path(filepath).stem.split(".")[:-1])
    homefile = pathlib.Path.home()
    finalpath = homefile / "Downloads" / "restored_files"
    os.makedirs(finalpath, exist_ok=True)

    if fileExtension == "lsav":
        extension = ".mp4"
    elif decrypted_data and decrypted_data.startswith(b"\xff\xd8\xff"):
        extension = ".jpg"
    elif decrypted_data and decrypted_data.startswith(b"\x89PNG\r\n\x1a\n"):
        extension = ".png"
    else:
        extension = ".bin"

    output = finalpath / f"{original_filename}{extension}"

    return output