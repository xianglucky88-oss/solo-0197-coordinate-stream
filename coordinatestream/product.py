from .slicing import row

def multiply(matrix, vector):
    if len(vector) != matrix.shape[1]:
        raise ValueError('vector width does not match matrix')
    return tuple(sum(v * vector[c] for c, v in row(matrix, r)) for r in range(matrix.shape[0]))
