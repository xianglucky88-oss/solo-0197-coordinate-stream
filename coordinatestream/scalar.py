from fractions import Fraction
from .complex_exact import ExactComplex
from .integer import parse_int
from .real import parse_real

def parse_value(words, field, line, limits):
    if field == 'pattern':
        return Fraction(1)
    if field == 'integer':
        return Fraction(parse_int(words[2], line))
    real = parse_real(words[2], line, limits.exponent)
    return ExactComplex(real, parse_real(words[3], line, limits.exponent)) if field == 'complex' else real
