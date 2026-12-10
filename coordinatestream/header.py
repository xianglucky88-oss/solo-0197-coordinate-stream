from dataclasses import dataclass
from .faults import MatrixError

@dataclass(frozen=True)
class Header:
    field: str
    symmetry: str

def parse_header(words, line):
    words = [word.lower() for word in words]
    if len(words) != 5 or words[:3] != ['%%matrixmarket', 'matrix', 'coordinate']:
        raise MatrixError(line, 'header', 'expected Matrix Market matrix coordinate')
    field, symmetry = words[3:]
    if field not in {'integer', 'real', 'pattern'} or symmetry not in {'general', 'symmetric', 'skew-symmetric'}:
        raise MatrixError(line, 'header', 'unsupported field or symmetry')
    if symmetry == 'skew-symmetric' and field == 'pattern':
        raise MatrixError(line, 'header', 'pattern cannot describe skew signs')
    return Header(field, symmetry)
