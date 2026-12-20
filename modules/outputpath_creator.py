import os
import pathlib


def detect_extension(decrypted_data):
    if decrypted_data is None or len(decrypted_data) == 0:
        return ".bin"

    if decrypted_data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    elif decrypted_data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    elif decrypted_data.startswith((b"GIF87a", b"GIF89a")):
        return ".gif"
    elif decrypted_data.startswith(b"BM"):
        return ".bmp"
    elif decrypted_data.startswith((b"II\x2a\x00", b"MM\x00\x2a")):
        return ".tiff"
    elif decrypted_data.startswith(b"\x00\x00\x01\x00"):
        return ".ico"
    elif (
        len(decrypted_data) >= 12
        and decrypted_data[:4] == b"RIFF"
        and decrypted_data[8:12] == b"WEBP"
    ):
        return ".webp"
    elif (
        len(decrypted_data) >= 12
        and decrypted_data[:4] == b"RIFF"
        and decrypted_data[8:12] == b"AVI "
    ):
        return ".avi"
    elif len(decrypted_data) >= 12 and decrypted_data[4:8] == b"ftyp":
        brand = decrypted_data[8:12]
        if brand == b"qt  ":
            return ".mov"
        elif brand in (b"heic", b"heix", b"hevc", b"hevx"):
            return ".heic"
        elif brand in (b"mif1", b"msf1"):
            return ".heif"
        elif brand in (b"avif", b"avis"):
            return ".avif"
        else:
            return ".mp4"
    elif decrypted_data.startswith(b"\x1a\x45\xdf\xa3"):
        if b"webm" in decrypted_data[:128]:
            return ".webm"
        return ".mkv"
    return ".bin"

def output_path(filepath, decrypted_data=None):
    original_filename = ".".join(pathlib.Path(filepath).stem.split(".")[:-1])
    homefile = pathlib.Path.home()
    finalpath = homefile / "Downloads" / "restored_files"
    os.makedirs(finalpath, exist_ok=True)
    extension = detect_extension(decrypted_data)
    output = finalpath / f"{original_filename}{extension}"
    return output