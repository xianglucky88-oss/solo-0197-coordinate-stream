from .contract import Limits
from .ingestion import Ingestion
from .linebreaks import Lines

class MatrixStream:
    def __init__(self, limits=Limits()):
        self.lines = Lines(limits.line_bytes)
        self.parser = Ingestion(limits)
        self.state = 'open'

    def feed(self, chunk):
        if self.state != 'open':
            raise RuntimeError('parser is closed')
        try:
            for line, data in self.lines.feed(chunk):
                self.parser.accept(line, data)
        except (ValueError, TypeError):
            self.state = 'failed'
            raise

    def finish(self):
        if self.state != 'open':
            raise RuntimeError('parser is closed')
        self.state = 'failed'
        for line, data in self.lines.finish():
            self.parser.accept(line, data)
        result = self.parser.output()
        self.state = 'complete'
        return result
