"""coordinate-stream algorithm library."""

from .reading import read
from .streaming import MatrixStream
from .contract import Limits
from .faults import MatrixError
from .sparse import CSR
from .product import multiply
from .transpose import transpose
from .serialize import write_integer
from .partition import slice_rows
from .identity import fingerprint

from .external import read_external
from .external_runs import SpillLimits, SpillLimit
from .complex_exact import ExactComplex

__all__ = [
    'read',
    'MatrixStream',
    'Limits',
    'MatrixError',
    'CSR',
    'multiply',
    'transpose',
    'write_integer',
    'slice_rows',
    'fingerprint',
    'read_external',
    'SpillLimits',
    'SpillLimit',
    'ExactComplex',
]
