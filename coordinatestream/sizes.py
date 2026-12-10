from dataclasses import dataclass
from .faults import MatrixError
from .integer import parse_int

@dataclass(frozen=True)
class Size:
    rows: int
    columns: int
    records: int

def parse_size(words, line, header, limits):
    if len(words) != 3:
        raise MatrixError(line, 'size', 'expected rows columns records')
    r, c, n = (parse_int(word, line) for word in words)
    if not (0 <= r <= limits.axis and 0 <= c <= limits.axis and 0 <= n <= limits.entries):
        raise MatrixError(line, 'size', 'dimension or record limit exceeded')
    if header.symmetry != 'general' and r != c:
        raise MatrixError(line, 'size', 'symmetry requires a square matrix')
    return Size(r, c, n)
