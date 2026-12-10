from hashlib import sha256
from .complex_exact import ExactComplex
from .expansion import coordinates

def fingerprint(matrix):
    out = sha256(f'{matrix.shape[0]},{matrix.shape[1]}\n'.encode('ascii'))
    for r,c,v in coordinates(matrix):
        if isinstance(v, ExactComplex):
            scalar = f'{v.real.numerator:x}/{v.real.denominator:x},{v.imag.numerator:x}/{v.imag.denominator:x}'
        else:
            try:
                scalar = f'{v.numerator}/{v.denominator}'
            except ValueError:
                scalar = f'hex:{v.numerator:x}/{v.denominator:x}'
        out.update(f'{r},{c},{scalar}\n'.encode('ascii'))
    return out.hexdigest()
