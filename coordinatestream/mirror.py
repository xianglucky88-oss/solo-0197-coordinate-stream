from .faults import MatrixError

def expand(entry, symmetry, line):
    row, col, value = entry
    if symmetry == 'general':
        return (entry,)
    if col > row or (symmetry == 'skew-symmetric' and col == row and value):
        raise MatrixError(line, 'triangle', 'invalid lower-triangular record')
    if col == row:
        if symmetry == 'hermitian' and value.imag:
            raise MatrixError(line, 'triangle', 'Hermitian diagonal must be real')
        return (entry,)
    if symmetry == 'hermitian':
        return entry, (col, row, value.conjugate())
    return entry, (col, row, value if symmetry == 'symmetric' else -value)
