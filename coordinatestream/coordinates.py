from .faults import MatrixError
from .integer import parse_int
from .scalar import parse_value

def parse_entry(words, line, size, header, limits):
    if len(words) != (2 if header.field == 'pattern' else 3):
        raise MatrixError(line, 'arity', 'record differs from advertised field')
    r, c = (parse_int(word, line) - 1 for word in words[:2])
    if not (0 <= r < size.rows and 0 <= c < size.columns):
        raise MatrixError(line, 'coordinate', 'out of bounds')
    return r, c, parse_value(words, header.field, line, limits)
