from dataclasses import dataclass

@dataclass(frozen=True)
class CSR:
    shape: tuple
    offsets: tuple
    columns: tuple
    values: tuple

    def __post_init__(self):
        rows, cols = self.shape
        if min(rows, cols) < 0 or len(self.offsets) != rows + 1 or self.offsets[0] != 0 or self.offsets[-1] != len(self.columns) or len(self.values) != len(self.columns):
            raise ValueError('inconsistent CSR layout')
        for lo, hi in zip(self.offsets, self.offsets[1:]):
            indices = self.columns[lo:hi]
            if hi < lo or indices != tuple(sorted(set(indices))) or any(c < 0 or c >= cols for c in indices):
                raise ValueError('invalid CSR row')
