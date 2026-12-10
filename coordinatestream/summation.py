class CoordinateSums:
    def __init__(self):
        self.values = {}

    def add(self, row, col, value):
        key = row, col
        total = self.values.get(key, 0) + value
        if total:
            self.values[key] = total
        else:
            self.values.pop(key, None)

    def ordered(self):
        return tuple((r, c, self.values[r, c]) for r, c in sorted(self.values))
