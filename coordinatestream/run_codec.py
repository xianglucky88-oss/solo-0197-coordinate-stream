from fractions import Fraction

from .complex_exact import ExactComplex


def _pair(value):
    return f'{value.numerator:x} {value.denominator:x}'


def encode_record(row, col, value):
    scalar = f'{_pair(value.real)} {_pair(value.imag)}' if isinstance(value, ExactComplex) else _pair(value)
    return f'{row:x} {col:x} {scalar}\n'.encode('ascii')


def decode_records(source):
    for line in source:
        row, col, numerator, denominator, *imag = (int(word, 16) for word in line.split())
        real = Fraction(numerator, denominator)
        yield row, col, ExactComplex(real, Fraction(*imag)) if imag else real
