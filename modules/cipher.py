from Crypto.Cipher import AES
from Crypto.Util import Counter
from .key import AES_key_Bytes
from .counter import countercreation

def aesoperation():
    cipher = AES.new(
        AES_key_Bytes,
        AES.MODE_CTR,
        counter = countercreation()
    )

    return cipher