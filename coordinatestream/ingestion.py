from .coordinates import parse_entry
from .faults import MatrixError
from .header import parse_header
from .lexical import tokens
from .mirror import expand
from .packing import pack
from .records import Records
from .sizes import parse_size
from .summation import CoordinateSums

class Ingestion:
    def __init__(self, limits, sums=None):
        self.limits, self.header, self.size = limits, None, None
        self.sums = CoordinateSums() if sums is None else sums
        self.last_line = 0

    def accept(self, line, data):
        self.last_line = line
        words = tokens(data, line)
        if self.header is None:
            self.header = parse_header(words, line)
        elif not words or words[0].startswith('%'):
            return
        elif self.size is None:
            self.size = parse_size(words, line, self.header, self.limits)
            self.records = Records(self.size.records)
        else:
            self.records.add(line)
            entry = parse_entry(words, line, self.size, self.header, self.limits)
            for row in expand(entry, self.header.symmetry, line):
                self.sums.add(*row)

    def finish_shape(self):
        line = self.last_line + 1
        if self.size is None:
            raise MatrixError(line, 'truncated', 'matrix header or size missing')
        self.records.finish(line)
        return self.size.rows, self.size.columns

    def output(self):
        return pack(self.finish_shape(), self.sums.ordered())
