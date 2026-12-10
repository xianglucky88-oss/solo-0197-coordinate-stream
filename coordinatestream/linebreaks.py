from .faults import MatrixError

class Lines:
    def __init__(self, limit):
        self.number = 0
        self.tail = bytearray()
        self.limit = limit

    def feed(self, chunk):
        if not isinstance(chunk, bytes):
            raise TypeError('chunks must be bytes')
        start = 0
        while start < len(chunk):
            end = chunk.find(b'\n', start)
            stop = len(chunk) if end < 0 else end
            if len(self.tail) + stop - start > self.limit:
                raise MatrixError(self.number + 1, 'line_limit', 'line exceeds byte budget')
            self.tail.extend(memoryview(chunk)[start:stop])
            if end < 0:
                return
            yield self.finish_line()
            start = end + 1

    def finish_line(self):
        self.number += 1
        data = bytes(self.tail)
        self.tail.clear()
        return self.number, data.removesuffix(b'\r')

    def finish(self):
        if self.tail:
            yield self.finish_line()
