from .offsets import row_offsets
from .sparse import CSR

def pack(shape, ordered):
    parts = [(c, value) for _, c, value in ordered]
    return CSR(shape, row_offsets(shape[0], ordered), tuple(c for c, _ in parts), tuple(v for _, v in parts))
