from .contract import Limits
from .streaming import MatrixStream

def read(chunks, limits=Limits()):
    stream = MatrixStream(limits)
    for chunk in chunks:
        stream.feed(chunk)
    return stream.finish()
