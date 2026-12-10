import re
from .faults import MatrixError

def parse_int(word, line):
    if not re.fullmatch(r'[+-]?[0-9]{1,1000}', word):
        raise MatrixError(line, 'integer', 'invalid or oversized integer')
    return int(word)
