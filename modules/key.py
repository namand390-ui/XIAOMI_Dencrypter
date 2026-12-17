import base64
import os
from dotenv import load_dotenv

load_dotenv()

AES_key = os.getenv("key").strip(" ") #type: ignore
AES_key_Bytes = base64.b64decode(AES_key)[:16] #type: ignore
AES_key_HEX_Bytes = AES_key_Bytes[:16].hex(" ")

AES_IV = os.getenv("IV")
AES_IV_Bytes = bytes(int(i.strip(" ")) for i in AES_IV.split(",")) #type: ignore
initial_value=int.from_bytes(AES_IV_Bytes, byteorder="big") #type: ignore