from .packing import pack
from .slicing import row

def slice_rows(matrix, start, stop):
    if not 0 <= start <= stop <= matrix.shape[0]:
        raise ValueError('invalid row range')
    triples = [(r - start, c, v) for r in range(start, stop) for c, v in row(matrix, r)]
    return pack((stop - start, matrix.shape[1]), triples)
