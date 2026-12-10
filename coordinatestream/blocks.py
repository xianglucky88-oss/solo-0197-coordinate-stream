def split(data, widths):
    offset = 0
    for width in widths:
        if width <= 0:
            raise ValueError('block widths must be positive')
        yield data[offset:offset + width]
        offset += width
        if offset >= len(data):
            return
    if offset < len(data):
        yield data[offset:]
