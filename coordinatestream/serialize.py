from .complex_exact import ExactComplex
from .expansion import coordinates

def write_integer(matrix):
    entries = coordinates(matrix)
    if any(isinstance(v, ExactComplex) or v != int(v) for _, _, v in entries):
        raise ValueError('integer writer requires integral entries')
    header = f'%%MatrixMarket matrix coordinate integer general\n{matrix.shape[0]} {matrix.shape[1]} {len(entries)}\n'
    return header.encode('ascii') + b''.join(f'{r+1} {c+1} {int(v)}\n'.encode('ascii') for r,c,v in entries)
