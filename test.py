from pathlib import Path
import send2trash

filepath = Path(r"C:\Users\NAMAN\Downloads\instagram_1776497485841_110328.3e751332435bfad27569ca4efed1b602.lsav")

send2trash.send2trash(str(filepath.resolve()))