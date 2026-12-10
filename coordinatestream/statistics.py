from .diagonal import diagonal
from .symmetry import symmetry

def describe(matrix):
    runs = tuple(b-a for a,b in zip(matrix.offsets,matrix.offsets[1:]))
    return {'shape': matrix.shape, 'nonzero': len(matrix.values), 'longest_row': max(runs, default=0), 'symmetry': symmetry(matrix), 'trace': sum(diagonal(matrix))}
