import re
from fractions import Fraction
from .faults import MatrixError
from .integer import parse_int

DECIMAL = re.compile(r'[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE]([+-]?[0-9]+))?')

def parse_real(word, line, cap):
    match = DECIMAL.fullmatch(word)
    if len(word) > 1000 or match is None:
        raise MatrixError(line, 'real', 'finite decimal required')
    if match[1] is not None and abs(parse_int(match[1], line)) > cap:
        raise MatrixError(line, 'real', 'decimal exponent exceeds limit')
    return Fraction(word)
