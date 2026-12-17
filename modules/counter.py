from Crypto.Util import Counter
from .key import initial_value

def countercreation():
    counter = Counter.new(
        128,
        initial_value = initial_value 
    )

    return counter