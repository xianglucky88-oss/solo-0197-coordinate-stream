from .faults import MatrixError

def expand(entry, symmetry, line):
    row, col, value = entry
    if symmetry == 'general':
        return (entry,)
    if col > row or (symmetry == 'skew-symmetric' and col == row and value):
        raise MatrixError(line, 'triangle', 'invalid lower-triangular record')
    if col == row:
        return (entry,)
    return entry, (col, row, value if symmetry == 'symmetric' else -value)
