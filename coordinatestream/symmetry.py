from .expansion import coordinates

def symmetry(matrix):
    if matrix.shape[0] != matrix.shape[1]:
        return 'rectangular'
    entries = {(r, c):v for r, c, v in coordinates(matrix)}
    if all(v == entries.get((c, r), 0) for (r, c), v in entries.items()):
        return 'symmetric'
    if all(v == -entries.get((c, r), 0) for (r, c), v in entries.items()):
        return 'skew-symmetric'
    return 'general'
