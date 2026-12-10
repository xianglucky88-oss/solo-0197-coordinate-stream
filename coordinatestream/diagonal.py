from .slicing import row

def diagonal(matrix):
    return tuple(dict(row(matrix, i)).get(i, 0) for i in range(min(matrix.shape)))
