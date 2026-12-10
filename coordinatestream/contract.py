from dataclasses import dataclass

@dataclass(frozen=True)
class Limits:
    line_bytes: int = 4096
    axis: int = 100_000
    entries: int = 1_000_000
    exponent: int = 1000

    def __post_init__(self):
        if any(type(x) is not int or x < 1 for x in vars(self).values()):
            raise ValueError('limits must be positive integers')
