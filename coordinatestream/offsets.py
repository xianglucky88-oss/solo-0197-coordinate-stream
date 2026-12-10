from itertools import accumulate

def row_offsets(rows, ordered):
    counts = [0] * rows
    for r, _, _ in ordered:
        counts[r] += 1
    return tuple(accumulate(counts, initial=0))
