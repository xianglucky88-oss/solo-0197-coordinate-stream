from .faults import MatrixError

class Records:
    def __init__(self, expected):
        self.expected, self.seen = expected, 0

    def add(self, line):
        if self.seen >= self.expected:
            raise MatrixError(line, 'excess', 'record beyond declared count')
        self.seen += 1

    def finish(self, line):
        if self.seen != self.expected:
            raise MatrixError(line, 'truncated', f'expected {self.expected}, received {self.seen}')
