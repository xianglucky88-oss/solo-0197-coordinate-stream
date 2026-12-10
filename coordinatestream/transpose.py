from .expansion import coordinates
from .packing import pack

def transpose(matrix):
    return pack(matrix.shape[::-1], sorted((c, r, v) for r, c, v in coordinates(matrix)))
