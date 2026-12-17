import os
import pathlib

def output_path(filepath, fileExtension):
    original_filename = ".".join(pathlib.Path(filepath).stem.split(".")[:-1])
    homefile = pathlib.Path.home()
    finalpath = homefile / "Downloads" / "restored_files"
    os.makedirs(finalpath, exist_ok=True)
    if fileExtension == "lsav":
        output = finalpath / f"{original_filename}.mp4"
    else:
        output = finalpath / f"{original_filename}.jpg"

    return output