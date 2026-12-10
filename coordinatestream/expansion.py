from .slicing import row

def coordinates(matrix):
    return tuple((r, c, v) for r in range(matrix.shape[0]) for c, v in row(matrix, r))
