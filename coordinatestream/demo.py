from .advanced_demo import (
    spill_coalesce,
    enforce_disk_budget,
    import_hermitian,
    fail_late_without_spills,
)
from fractions import Fraction
from .blocks import split
from .contract import Limits
from .dense import dense
from .faults import MatrixError
from .identity import fingerprint
from .partition import slice_rows
from .product import multiply
from .reading import read
from .serialize import write_integer
from .stacking import stack_rows
from .statistics import describe
from .transpose import transpose

GENERAL = b'%%MatrixMarket matrix coordinate integer general\r\n% lines\r\n3 4 3\r\n1 4 2\r\n2 1 -3\r\n3 2 5'

def chunks():
    expected = read([GENERAL])
    for cut in range(len(GENERAL)+1):
        assert read(split(GENERAL, [cut] if cut else [])) == expected
    assert read(bytes([b]) for b in GENERAL) == expected
    return fingerprint(expected)[:12]

def parse():
    matrix = read([b'%%MatrixMarket matrix coordinate pattern general\n2 3 1\n2 3'])
    assert read([write_integer(matrix)]) == matrix
    assert describe(matrix)['nonzero'] == 1
    return matrix.shape

def symmetric():
    matrix = read([b'%%MatrixMarket matrix coordinate integer skew-symmetric\n2 2 1\n2 1 8'])
    assert dense(matrix) == ((0,-8),(8,0)) and describe(matrix)['symmetry'] == 'skew-symmetric'
    return multiply(matrix, [2,3])

def coalesce():
    matrix = read([b'%%MatrixMarket matrix coordinate real general\n2 2 4\n1 2 1e40\n1 2 -1e40\n1 2 .10\n2 2 0'])
    assert matrix.values == (Fraction(1,10),)
    return fingerprint(matrix)[:12]

def csr():
    matrix = read([GENERAL])
    expected = (8,-3,10)
    assert multiply(matrix,[1,2,3,4]) == expected
    assert transpose(transpose(matrix)) == matrix
    assert stack_rows([slice_rows(matrix,0,2),slice_rows(matrix,2,3)],4) == matrix
    return expected

def invalid():
    outcomes = []
    for chunk, limits in [(GENERAL,Limits(entries=1)),(GENERAL,Limits(line_bytes=10)),(GENERAL.rsplit(b'\r\n',1)[0],Limits())]:
        try:
            read([chunk],limits)
        except MatrixError as exc:
            outcomes.append((exc.line,exc.code))
    assert outcomes == [(3,'size'),(1,'line_limit'),(6,'truncated')]
    return outcomes


WORKFLOWS = {
    'spill_coalesce': spill_coalesce,
    'enforce_disk_budget': enforce_disk_budget,
    'import_hermitian': import_hermitian,
    'fail_late_without_spills': fail_late_without_spills,

    'chunks': chunks,
    'parse': parse,
    'symmetric': symmetric,
    'coalesce': coalesce,
    'csr': csr,
    'invalid': invalid,
}


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workflow', choices=tuple(WORKFLOWS) + ('all',))
    args = parser.parse_args()
    selected = WORKFLOWS if args.workflow == 'all' else (args.workflow,)
    for name in selected:
        WORKFLOWS[name]()
        print(f'OK {name}')


if __name__ == '__main__':
    main()
