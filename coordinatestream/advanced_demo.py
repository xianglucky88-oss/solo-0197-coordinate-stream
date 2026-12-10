"""Runnable checks for the advanced algorithm workflows."""

from fractions import Fraction
from tempfile import TemporaryDirectory
from pathlib import Path

from .complex_exact import ExactComplex
from .external import read_external
from .external_runs import SpillLimit, SpillLimits
from .faults import MatrixError
from .identity import fingerprint
from .product import multiply
from .reading import read
from .statistics import describe


PAYLOAD = b'%%MatrixMarket matrix coordinate real general\n3 4 5\n3 3 1e60\n1 2 5\n3 3 -1e60\n3 3 .03\n1 2 -5'


def spill_coalesce():
    result = read_external((bytes([x]) for x in PAYLOAD), spills=SpillLimits(1, 2))
    expected = read([PAYLOAD])
    assert result.matrix == expected and fingerprint(result.matrix) == fingerprint(expected)
    assert result.matrix.values == (Fraction(3, 100),)
    assert result.statistics.initial_runs == 5 and result.statistics.peak_buffer_entries == 1


def enforce_disk_budget():
    with TemporaryDirectory() as scratch:
        try:
            read_external([PAYLOAD], spills=SpillLimits(1, 2, 8), directory=scratch)
        except SpillLimit:
            assert not list(Path(scratch).iterdir())
            return
    raise AssertionError('spill cap was ignored')


def import_hermitian():
    sample = b'%%MatrixMarket matrix coordinate complex hermitian\n2 2 2\n2 1 -2 1.5\n1 1 3 0'
    result = read_external([sample], spills=SpillLimits(1, 2))
    assert describe(result.matrix)['symmetry'] == 'hermitian'
    assert multiply(result.matrix, (1, 1)) == (ExactComplex(1, '-3/2'), ExactComplex(-2, '3/2'))


def fail_late_without_spills():
    with TemporaryDirectory() as scratch:
        try:
            read_external([PAYLOAD + b'\n3 3 1'], spills=SpillLimits(1, 2), directory=scratch)
        except MatrixError as error:
            assert (error.line, error.code) == (8, 'excess')
            assert not list(Path(scratch).iterdir())
            return
    raise AssertionError('extra record was ignored')
