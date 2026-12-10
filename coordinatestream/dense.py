from .expansion import coordinates

def dense(matrix, cell_limit=100_000):
    rows, columns = matrix.shape
    if rows * columns > cell_limit:
        raise ValueError('dense cell budget exceeded')
    result = [[0] * columns for _ in range(rows)]
    for row, col, value in coordinates(matrix):
        result[row][col] = value
    return tuple(map(tuple, result))
