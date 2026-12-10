from .faults import MatrixError

def tokens(raw, line):
    if any(b < 32 and b != 9 or b > 126 for b in raw):
        raise MatrixError(line, 'encoding', 'expected printable ASCII and tabs')
    return raw.decode('ascii').split()
