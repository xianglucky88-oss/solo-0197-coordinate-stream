def row(matrix, index):
    if not 0 <= index < matrix.shape[0]:
        raise IndexError('row index outside matrix')
    start, stop = matrix.offsets[index:index + 2]
    return tuple(zip(matrix.columns[start:stop], matrix.values[start:stop]))
