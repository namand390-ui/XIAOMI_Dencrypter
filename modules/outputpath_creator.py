import os
import pathlib

def output_path(filepath, fileExtension, decrypted_data=None):
    original_filename = ".".join(pathlib.Path(filepath).stem.split(".")[:-1])
    homefile = pathlib.Path.home()
    finalpath = homefile / "Downloads" / "restored_files"
    os.makedirs(finalpath, exist_ok=True)

    if decrypted_data is None:
        extension = ".bin"

    elif decrypted_data.startswith(b"\xff\xd8\xff"):
        extension = ".jpg"

    elif decrypted_data.startswith(b"\x89PNG\r\n\x1a\n"):
        extension = ".png"

    elif len(decrypted_data) >= 12 and decrypted_data[4:8] == b"ftyp":
        extension = ".mp4"

    elif decrypted_data.startswith(b"\x1a\x45\xdf\xa3"):
        extension = ".mkv"

    elif decrypted_data.startswith((b"GIF87a", b"GIF89a")):
        extension = ".gif"

    elif (
        len(decrypted_data) >= 12
        and decrypted_data[:4] == b"RIFF"
        and decrypted_data[8:12] == b"WEBP"
    ):
        extension = ".webp"

    else:
        extension = ".bin"

    output = finalpath / f"{original_filename}{extension}"

    return output