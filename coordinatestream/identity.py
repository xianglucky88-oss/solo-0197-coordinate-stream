from hashlib import sha256
from .expansion import coordinates

def fingerprint(matrix):
    out = sha256(f'{matrix.shape[0]},{matrix.shape[1]}\n'.encode('ascii'))
    for r,c,v in coordinates(matrix):
        out.update(f'{r},{c},{v.numerator}/{v.denominator}\n'.encode('ascii'))
    return out.hexdigest()
