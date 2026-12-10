from .expansion import coordinates
from .packing import pack

def stack_rows(matrices, columns):
    entries, base = [], 0
    for matrix in matrices:
        if matrix.shape[1] != columns:
            raise ValueError('incompatible column counts')
        entries.extend((base+r,c,v) for r,c,v in coordinates(matrix))
        base += matrix.shape[0]
    return pack((base, columns), entries)
