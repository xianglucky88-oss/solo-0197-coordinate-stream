from .faults import MatrixError
from .integer import parse_int
from .scalar import parse_value

def parse_entry(words, line, size, header, limits):
    arity = {'pattern': 2, 'complex': 4}.get(header.field, 3)
    if len(words) != arity:
        raise MatrixError(line, 'arity', 'record differs from advertised field')
    r, c = (parse_int(word, line) - 1 for word in words[:2])
    if not (0 <= r < size.rows and 0 <= c < size.columns):
        raise MatrixError(line, 'coordinate', 'out of bounds')
    return r, c, parse_value(words, header.field, line, limits)
