from .complex_exact import ExactComplex
from .expansion import coordinates

def symmetry(matrix):
    if matrix.shape[0] != matrix.shape[1]:
        return 'rectangular'
    entries = {(r, c): v for r, c, v in coordinates(matrix) if v}
    has_imaginary = any(isinstance(value, ExactComplex) and value.imag for value in entries.values())
    if any(isinstance(value, ExactComplex) for value in entries.values()):
        entries = {key: value if isinstance(value, ExactComplex) else ExactComplex(value)
                   for key, value in entries.items()}
    if all(v == entries.get((c, r), 0) for (r, c), v in entries.items()):
        return 'symmetric'
    if all(v == -entries.get((c, r), 0) for (r, c), v in entries.items()):
        return 'skew-symmetric'
    if has_imaginary and all(v == entries.get((c, r), ExactComplex(0)).conjugate()
                             for (r, c), v in entries.items()):
        return 'hermitian'
    return 'general'
