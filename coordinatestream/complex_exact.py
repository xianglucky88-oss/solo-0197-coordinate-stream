from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class ExactComplex:
    """Pair of rational components for lossless sparse complex arithmetic."""

    real: Fraction
    imag: Fraction = Fraction(0)

    def __post_init__(self):
        object.__setattr__(self, 'real', Fraction(self.real))
        object.__setattr__(self, 'imag', Fraction(self.imag))

    def __bool__(self):
        return bool(self.real or self.imag)

    def __neg__(self):
        return ExactComplex(-self.real, -self.imag)

    def conjugate(self):
        return ExactComplex(self.real, -self.imag)

    def __add__(self, other):
        if isinstance(other, ExactComplex):
            return ExactComplex(self.real + other.real, self.imag + other.imag)
        return ExactComplex(self.real + other, self.imag)

    __radd__ = __add__

    def __mul__(self, other):
        if isinstance(other, ExactComplex):
            return ExactComplex(self.real * other.real - self.imag * other.imag,
                                self.imag * other.real + self.real * other.imag)
        return ExactComplex(self.real * other, self.imag * other)

    __rmul__ = __mul__
